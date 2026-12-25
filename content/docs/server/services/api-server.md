---
weight: 220
title: API Server
aliases: ["/docs/server/api-server/", "/docs/server/api-service/"]
description: How the web client's REST API and WebSocket run as their own service next to the zone - the Valkey bus they talk over, how a question reaches the zone and an event reaches a phone, the map it also serves the game, the push notifications and the stores.
---

The [Web Client](/docs/mechanics/web-client/) talks to one service: `api-server`, a Spring Boot module of its
own next to `login-server` and `zone-server`. It serves a REST API (JSON) and a WebSocket, and it never touches the
game's database. Every question about the world goes to the zone over a message bus, and the zone answers it. The
game client gets its map here too: the api-server is the world's one HTTP surface, and the zone runs no web server.
Every route, with its parameters and DTOs, is listed in the [API Server API](/docs/api/api-server/) reference.

{{< alert context="info" text="Version 1 is built: sign-in, Masters, Bestia, bags, the map, live events and push notifications, and changing a Bestia's standing order. What the [Web Client](/docs/mechanics/web-client/) page describes beyond that waits for the game systems it needs." />}}

# Why a separate service

- **A web fault must not stop the game.** A crash, a slow phone or an attack on the API touches no tick.
- **There will be several zone nodes.** One service looks up which node holds an account; the nodes do not each
  run the same web code.
- **The game owns its data.** The api-server has no read access to the zone's tables. A web tier that reads a
  game's tables breaks quietly with every update of the game, so it asks instead, and the zone answers from its
  repositories and its live world.

This service is not the [gateway role](/docs/server/architecture/spatial-cells/#the-gateway-role). That role owns the game
socket. The api-server owns HTTP and WebSocket for the app. They share no process.

# Shape

```mermaid
graph TB
  A["Web client<br/>PWA · phone"] -->|"/api/v1/auth/web-client"| L["<b>login-server</b><br/>passkeys · web client token"]
  A -->|"/v1/web-client · REST + WebSocket"| API["<b>api-server</b><br/>auth · cache · push"]
  G["Game client"] -->|"map and emblems, with its socket's ticket"| API
  L <-->|"kick orders,<br/>GM commands"| V
  API <-->|"requests, replies, events,<br/>directory, kicks, GM commands"| V[("Valkey<br/>owned by the zone")]
  Z["Zone nodes"] <-->|"answer, publish,<br/>register sessions"| V
  API --> DB[("bestia_api<br/>push subscriptions")]
  Z --> ZDB[("bestia_zone")]
```

A reverse proxy puts the app, `/api/v1/auth/web-client` (login-server) and `/v1/web-client` (api-server) on one
origin, so nothing is cross-origin and the refresh cookie is first-party. The dev server of `clients/web/`
plays that proxy on `localhost:5173`.

Every API path starts with its version: `/v1/web-client/...`.

# The bus

Valkey belongs to the zone: `servers/zone-server/compose.yaml` runs it, and `servers/zone-server/valkey/users.acl` gives each
service a user that reaches only its own keys and channels. A cluster of zone nodes needs it anyway; the
api-server and the login server are its clients. The contract both sides speak lives in the `bus` module: Kotlin classes for
every request, answer and event, serialized as JSON, with a map tile's PNG framed beside the JSON rather than in
base64.

| What                  | Valkey                                        | Written by  | Read by                       |
| --------------------- | --------------------------------------------- | ----------- | ----------------------------- |
| Who is in the world   | `dir:account:{id}`, a key with a 30 s TTL     | zone        | api-server                   |
| Who has an app open   | `app:account:{id}`, a key with a 30 s TTL     | api-server  | zone                         |
| Questions             | pub/sub channel `zone:{node}:requests`        | api-server | that zone node                |
| Answers               | pub/sub channel `api:{instance}:replies`      | zone        | the asking api-server        |
| Events                | stream `events`, the newest 10 000 kept       | zone        | api-server, twice (see below) |
| Writes already done   | `bus:idem:{account}:{key}`, 10 minutes        | zone        | zone                          |
| Kicks                 | stream `kicks`, the newest 10 000 kept        | login-server | every zone node, a group each; every api-server, a tail each |
| GM commands           | pub/sub channel `login:commands`              | api-server  | the login server that claims it (`login:claim:{id}`) |
| GM outcomes           | pub/sub channel `login:replies:{instance}`    | login-server | the asking api-server       |

The app marks are the only keys the api-server writes. Its ACL user may `SET` them and nothing else, through a
selector, so it cannot overwrite the directory or the event stream.

**The tick never waits for Valkey.** The zone appends events from a bounded outbox on its own thread; a full
outbox drops and counts. Requests are answered on virtual threads, at most 64 at a time per node; one more is
answered "busy" at once rather than queued.

# A question to the zone

1. The api-server looks the account up in the directory. No entry means the account is not in the world, and
   the question goes to the realm's default node (one node today).
2. It publishes `{correlationId, replyTo, deadline, accountId, idempotencyKey?, query}`. The account is the one
   the api-server authenticated; nothing in the query can name another.
3. The zone checks every master in the query against `master.account_id`. Absent and not yours read the same:
   `NOT_FOUND`.
4. It answers on `replyTo`. A question nobody listens to fails at once (`503`); one with no answer in five
   seconds is a `504`.

| Reply          | HTTP                    |
| -------------- | ----------------------- |
| `OK`           | 200                     |
| `NOT_MODIFIED` | 304                     |
| `NOT_FOUND`    | 404                     |
| `INVALID`      | 400                     |
| `BUSY`         | 503 with `Retry-After`  |

A Master being played is read where it stands in the world; any other from its row, with the time of its last
save as `asOf`. Bestia stay in the world when their Master leaves, so they are mostly read live.

# Writes

A write carries an `Idempotency-Key`. The zone stores its reply under that key for ten minutes, and a repeat gets
the same reply without running again, so an app can safely resend after a `504`. The first request claims the key before
it runs; a repeat that comes while it still runs is answered `BUSY`.

The writes run in the account's inbox, so they are ordered with whatever the game client sends at the same
moment.

- **A Bestia's standing order** takes effect at once, as in the game: the zone stores it and rebuilds the creature's
  agent, through the same service the game's own handler uses.
- **A line of party or guild chat**, `POST /v1/web-client/masters/{id}/chat` with `{channel, text}`, goes out through
  the same code as a line typed in the game. Members being played see it in their chat window, and every member gets
  a `ChatLine` event. The rules are the game's: Basic Skill Lv. 2, read from the Master's last save when nobody
  plays it (`403`); a Master in no such party or guild is refused (`409`); a line is 1 to 200 characters, with
  control characters stripped. Local say has no app counterpart, because the Master is not in the world to be heard.
  The answer is empty, and the line itself comes back over the socket like everybody else's.
- **A whisper**, `POST /v1/web-client/masters/{id}/chat/whisper` with `{targetName, text}`, goes out through the same
  code as `/w` in the game. It reaches a Master that is played or whose account has an app open, and both sides get a
  `ChatLine` event. A name nobody has and a player who is away get the same `409`, so whispers cannot tell who
  exists. Basic Skill Lv. 2 and the line length hold as for group chat.
- **A Bestia's journey**, `PUT /v1/web-client/masters/{id}/bestias/{bestiaId}/journey` with waypoints in
  metres, or a saved route's id and `reverse`, sends it off as a map click in the game does; `DELETE` stops it.
  A Bestia out of the world after a restart answers `404` until its Master is selected again. The roster lists
  where each Bestia is travelling. See [Long-Distance Travel]({{< ref "docs/server/npcs/long-distance-travel" >}}).
- **Saved routes**, `GET`/`POST /v1/web-client/masters/{id}/routes` and `PATCH`/`DELETE .../routes/{routeId}`,
  keep a Master's routes by name. Every write answers with the whole list; `400 ROUTE_LIMIT` means it keeps
  as many as it may.

# Events

The zone appends to the `events` stream:

| Event            | When                                                                 |
| ---------------- | -------------------------------------------------------------------- |
| `HomeFell`       | A Master's home town fell and it was given a new one                  |
| `BestiaDiedAway` | An owned Bestia died while nobody played its Master                   |
| `ConstructionDone` | A player's construction site became a structure                     |
| `StanceChanged`  | A Bestia was given a new standing order, from the game or the app     |
| `Presence`       | An account entered or left the world (from the directory heartbeat)  |
| `ChartsChanged`  | What a Master can see of the map may have changed                     |
| `CompendiumChanged` | A Master saw or caught a species for the first time                |
| `ChatLine`       | A line of party or guild chat, from the game or the app: one per member, played or not, the sender included. A whisper (`WHISPER`): one to its target, one to its writer, which names the target in `targetName` |
| `JourneyEnded`   | A Bestia's journey ended: arrived, or stuck, without a known way, or dead, and where |

The api-server reads the stream twice:

- **Every instance follows it** and sends each event to the account's open sockets, and drops the account's
  cached answers, except on `ChatLine`, which changes none. A socket that reconnects sends the last event id it saw
  and gets what it missed, the newest 500 events at most, as far as the stream still holds. That is the only chat
  history there is: the zone keeps none, and the app keeps what it heard in the browser.
- **One consumer group, `webpush`,** turns events into notifications for accounts that are not in the world and
  have no socket open. An event is acknowledged once handled, so each is notified once however many instances
  run. Chat is never a notification, and neither is a journey's end the player saw in the game.

# The WebSocket

`/v1/web-client/ws`. A browser cannot put a header on a WebSocket handshake, so the first frame authenticates:
`{"type":"auth","token":...,"lastEventId":...}`. The app never names what it wants to hear; it hears its own
account's events. A socket lives as long as its token and is then closed with code 4001, and the app reconnects
with a fresh token. One that does not sign in within ten seconds is closed.

Each socket has its own queue (`SocketOutbox`), so a phone on a bad line delays nobody else. A socket with 1,000 waiting
events is closed; the app reconnects and asks for what it missed.

While an instance holds a socket of an account, it renews `app:account:{id}` every 10 seconds, and at once when the
socket opens. The zone reads it to tell whether a whisper to a player away from the game has anywhere to go. A mark
outlives its socket by up to 30 seconds; a whisper in that gap waits in the stream until the app reconnects.

# Push notifications

Web Push, with the payload encrypted to the browser's keys (RFC 8291) and the sender proven by VAPID (RFC 8292),
both in the api-server itself on the JDK's own cryptography. Subscriptions and preferences are the only data the
api-server stores, in `bestia_api`.

- A subscription may only point at a known push service (FCM, Mozilla, Apple, Windows). It is a URL this service
  will POST to, so without that list any player could aim it at an internal address.
- Each account chooses its categories and quiet hours, in its own time zone.
- At most six notifications an hour per account; the rest of the hour's events are dropped.
- A push service that answers 404 or 410 has forgotten the subscription, and it is deleted.

On iPhone and iPad a web app receives notifications only once it is on the Home Screen. The app says so.

# The map

The map is asked of the zone, because the world is not static: the zone renders tiles from the live world and the
Master's charts, with the same rules as the game client's map. A fully charted tile is the same bytes for everyone
and immutable; a partly charted one revalidates against an ETag that carries the coverage digest; a 404 is ground
the Master has not charted.

## Zoom levels and prerendering

A zoom level is a fixed scale: level 0 is 1 m per pixel, and each level up doubles that. The zone serves only the
levels named in its configuration, and `map/meta` lists them as `levels`, finest first. Both clients zoom between
these levels and no others. One step of the wheel goes to the next level in the list, also when that is a jump
from level 3 to level 6.

| Key (`cartography.*`) | Default             | Meaning                                                                  |
|-----------------------|---------------------|--------------------------------------------------------------------------|
| `levels`              | `[0, 2, 4, 6]`      | The levels with tiles. Empty serves every level, 0 to 7.                 |
| `prerender`           | `false`             | Render every tile of every level in the background after boot.           |
| `prerender-threads`   | `1`                 | Threads of that job. They run at the lowest priority.                    |
| `cache-dir`           | `./build/map-cache` | Where the tiles are kept, under one folder per world and map style.      |

A tile is stored once, the same for every player. Without `prerender` it is rendered when it is first asked for
and kept from then on. With `prerender` the zone renders all of them after the world stands, coarsest level first.
Tiles already on disk are skipped, so a job that was stopped goes on at the next boot. A request for a tile the
job has not reached yet is rendered at once, as before.

The fog of a Master's charts is not part of the stored tile. It is laid over the stored tile as a mask when the
tile is sent, so prerendered tiles serve every player.

The tiles lie in a folder named after the world's seed and size, the generator version and the version of the
code that draws the map. Every boot deletes all other folders in `cache-dir`. So a world born after a
[doomsday](/docs/server/simulation/doomsday/), a changed generator and a changed map drawing all start with an
empty folder: the tiles are rendered anew, and the prerender job starts again after that boot.

Both clients draw shops, inns and other services on levels 0 to 3 only, so the list should hold one or two of
those. Houses and streets are drawn up to level 3; coarser levels show terrain.

Fine levels are large. Level 0 of a 128 km world is about 250,000 tiles; the default four levels are about
267,000. `prerender` is off by default, so a local run does not write them for every new world.

The api-server keeps tile bytes by ETag. A repeat request goes to the zone as a conditional one, and a 304 from
the zone is enough to answer from the cache, so a PNG crosses the bus once. A `ChartsChanged` event drops the
Master's cached ETags.

The game client's map comes from here as well, on the same routes, under the Master the player has selected. It has
no web client token: it sends `Authorization: Ticket <ticket>`, the opaque value the zone handed it in
`AuthenticationSuccess`, bound to its socket and forgotten when the socket closes. The api-server accepts a ticket on
the map and [emblem](#guild-emblems) routes only, never for a standing order or push, and asks the zone whose it is (`ZoneQuery.WhoseTicket`);
the answer is kept for 30 seconds and dropped when the account leaves the world. The zone then checks the Master is
that account's, as for the app.

A habitat overlay, `map/h/{species}/{level}/{x}/{y}.png`, lies over a tile of the same path and shows where a species
lives (see [Bestia Compendium](/docs/mechanics/bestias/bestia/#habitat-on-the-map)). It is masked by the charts like
the tile, and the zone answers 404 for a species the Master has not seen. It is always `private, no-cache`: who may
see it depends on the Master's compendium, so it is never cached publicly and never kept by the api-server.

# Guild emblems

`GET /v1/web-client/emblems/{hash}.png` is a guild's [emblem](/docs/mechanics/society/party-guild/#emblem), named by the
SHA-256 of its PNG. The zone keeps emblems with the guilds; the api-server asks for one by hash
(`ZoneQuery.GuildEmblem`, the PNG in the reply's body, as for a tile) and keeps it, so it crosses the bus once. A hash
names one picture forever, so the answer is public and immutable, and every client keeps its copy for good: a new
emblem is a new hash.

The emblem is not checked against the asker: it shows on every member's name tag, so whoever can see one may see the
picture. The leader uploads it over the game socket, not here, so the zone checks the rank and the Guild Emblem
skill and stores the picture in one transaction. A 32 × 32 PNG of at most 8 KiB is decoded and written out again,
so nothing hidden in the upload is ever served.

`GET /v1/web-client/masters/{id}/guild` is the Master's guild as the game's guild window shows it: name, level,
message of the day, emblem hash, and every member with rank, level, and, for one offline, where and when it left.

# Sign-in

The web client signs in like the game: PKCE, the login server's own passkey page, a single-use code. See
[Authentication](/docs/server/services/authentication/#the-web-client). What comes out is a web client token, audience
`web-client`, signed with a key of its own (`jwt.web-client-secret`) that only the login server and the api-server
hold. The api-server therefore cannot mint a zone token.

# Stores and ports

| Service     | HTTP | Database                 | Valkey user |
| ----------- | ---- | ------------------------ | ----------- |
| login-server | 8080 | `bestia_login`, 3307    | `login`, which may append kicks and answer GM commands |
| zone-server | metrics only, 8092 on loopback (game socket 8090) | `bestia_zone`, 3306 | `zone` |
| api-server | 8095 | `bestia_api`, 3308       | `api`       |
| Valkey      | 6379 | from `servers/zone-server/compose.yaml` | |

The api-server and the login server need the zone's Valkey, so in development the zone starts first. The login
server starts without Valkey: it connects on its first kick, and subscribes to GM commands in the background until
Valkey answers. Its kicks wait and GM actions answer 503 until Valkey is up.

# Availability

Valkey has the same failover as Redis, **Sentinel**: one primary, one or two replicas and three Sentinels. When a
majority agree the primary is down, they promote a replica. Replication is asynchronous, so a failover can lose the
newest writes: directory entries heal on the next heartbeat, a lost question times out, and a lost write is safe
to resend because of its idempotency key. Development runs a single instance.

# Licence

The stack keeps to open source licences. That rules out Redis 7.4 to 7.8 (RSALv2 and SSPLv1). Redis 8 added AGPLv3,
which is open source but copyleft with a network clause. **Valkey** is the fork of Redis 7.2.4 under BSD-3-Clause,
run by the Linux Foundation, and everything the bus uses - TTL keys, pub/sub, streams, consumer groups, ACL users -
is part of that baseline. Lettuce talks to it unchanged.

See the [Redis licences](https://redis.io/legal/licenses/) and the [history of Valkey](https://valkey.io/topics/history/).

# Next

1. A read model fed by the events, if questions to the zone ever grow heavy.

# Open problems

- **Notifications across instances.** Whether an account has a socket open is known per instance, so with several
  api-server instances an account connected to another one can still be notified.
- **A refresh lost in flight.** Refresh tokens rotate on every use and a spent one ends the session. An app killed
  between the server's rotation and storing the new cookie is signed out and signs in again with its passkey.
- **Chat in a shared stream.** Every group line is one event per member on the `events` stream, which keeps the
  newest 10 000. A busy guild can push a sleeping phone's other events out before it reconnects.
- **The session epoch after a failover.** The epoch of the cluster design lives in the directory, and a failover
  can count it back.
