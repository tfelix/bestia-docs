---
weight: 10
title: Overview
description: Technical map of Bestia's server side — independent Kotlin/Spring Boot services, how they split responsibilities, the modules of the monorepo, and where every subsystem is documented.
---

The server side of Bestia is **not** Godot — Godot only exists on the client
([clients/godot](/docs/client/overview)). The backend is independent **Kotlin / Spring Boot**
JVM services with no shared database:

- **`login-server`** — a REST service. Its job is turning a passkey sign-in into signed tokens. It never
  touches game state.
- **`zone-server`** — the actual game: a Netty TCP socket, a hand-rolled ECS running a fixed-tick
  simulation loop, world generation/streaming, AI, combat, inventory, party and chat. It runs no web server.
- **`api-server`** — the world's HTTP face: the [API Server](/docs/server/services/api-server/) behind the web
  client, and the game client's map. It asks the zone for everything over a message bus in the zone's Valkey.

```mermaid
graph LR
  subgraph Client [clients/godot - Godot]
    C[GDScript + C#]
  end

  subgraph Backend [bestia-behemoth monorepo]
    LOGIN["login-server<br/>Spring Boot REST, issues JWT"]
    ZONE["zone-server<br/>Netty TCP, protobuf Envelope, ECS tick loop"]
    API["api-server<br/>REST + WebSocket"]
    V[("Valkey<br/>owned by the zone")]
  end

  C -- "HTTPS POST /api/v1/auth/..." --> LOGIN
  C <-- "TCP, length-prefixed Envelope frames" --> ZONE
  C -- "HTTP, the map" --> API
  LOGIN <-- "kick orders, GM commands" --> V
  API <-- "requests, events, kicks, GM commands" --> V
  ZONE <-- "answers, events, kicks" --> V
```

Trust between login and zone is carried in a signed JWT. There is no shared database and no service
discovery between `login-server` and `zone-server`. The one message between them goes from login to zone,
over the zone's Valkey, to kick an account. The API Server sends GM actions to the login server over the same
Valkey. See [Authentication](/docs/server/services/authentication) for the full handoff, the GM actions and the kick.

To run all of this on your own machine, follow the [Quickstart](/docs/quickstart/).

# Tech stack

| Concern                       | Technology                                                                                                                                   |
| ----------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| Language / runtime            | Kotlin on the JVM, all three servers are Spring Boot applications                                                                            |
| Client transport              | Raw TCP (Netty), length-prefixed [Protocol Buffers](/docs/server/architecture/networking/)                                                   |
| Login and API transport       | HTTPS REST + JSON; the web client also gets a WebSocket                                                                                   |
| Bus between the servers       | Valkey streams and channels, owned by the zone (`bus` module)                                                                                |
| Persistence                   | MariaDB via JPA, one database per server; the zone has no migrations yet (`ddl-auto: update`) — see [Persistence](/docs/server/architecture/persistence/) |
| Game loop                     | Custom [ECS](/docs/server/architecture/ecs/), single dedicated tick thread, default 20 Hz                                                    |
| Metrics                       | Micrometer, scraped as Prometheus text from a loopback port — see [Metrics and Logs](/docs/server/services/observability/)                   |
| World generation              | Standalone `worldgen` Gradle module, invoked at boot — see [World Generation](/docs/server/world/world-generation/)                          |
| Wire protocol source of truth | `protocol` (`libs/protocol/`), a Gradle module generating both the Kotlin (server) and C# (client) protobuf classes from the same `.proto` files           |

This corrects an older version of these docs, which described an Akka actor-cluster with a
Cassandra/MariaDB backend. That design was abandoned; nothing in the current codebase uses Akka,
Cassandra, or a graph database.

# Repository layout

The server code lives in the `bestia-behemoth` monorepo (Gradle multi-module, `settings.gradle`), alongside the client.
Folders are grouped by kind into `servers/`, `libs/` and `clients/`; Gradle project names stay flat (`:zone-server`, `:protocol`):

| Folder          | Role                                                                                                                         |
| --------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `servers/zone-server` | The game server: sockets, ECS, AI, combat, world                                                                             |
| `servers/login-server` | REST auth with passkeys — see [Authentication](/docs/server/services/authentication/)                                       |
| `servers/api-server` | REST and WebSocket for the web client, and the game client's map — see [API Server](/docs/server/services/api-server/)   |
| `libs/bus` | The contract and Valkey transport between zone, api-server and login-server                                                  |
| `libs/protocol` | Protobuf message contracts — the wire format shared by client and server                                                     |
| `libs/shared` | A handful of Kotlin types shared by the servers (`Role`, `Authority`, `KickReason`) — **not** a shared database              |
| `libs/worldgen` | Standalone terrain/world generation pipeline, consumed by `zone-server` at boot                                              |
| `clients/web` | The web client (SvelteKit PWA, npm; not a Gradle subproject) — see [Web Client](/docs/mechanics/web-client/)    |
| `clients/godot` | The Godot (C#/GDScript) game client (separate build, not a Gradle subproject) — see the [client docs](/docs/client/overview) |

# The sections

**[Architecture](/docs/server/architecture/)** — how the zone-server runs.

- [Boot Sequence & Code Layout](/docs/server/architecture/code-layout/): the ordered boot runners, and the slices and tiers the code is cut into
- [Persistence](/docs/server/architecture/persistence/): the three databases, and how the zone writes without blocking the tick
- [Threads and the Tick](/docs/server/architecture/threading/): the tick thread that owns the world, the inbox, leases and the DB executor
- [Entity Component System](/docs/server/architecture/ecs/): `World`, component stores, the wave scheduler and area of interest
- [Networking](/docs/server/architecture/networking/): the Netty pipeline, the `Envelope` wire format and message dispatch
- [Scripting](/docs/server/architecture/scripting/): the script registries behind skills, status effects, items and equipment
- [Path to a Cluster](/docs/server/architecture/cluster-path/) and [Spatial Cells](/docs/server/architecture/spatial-cells/): how the zone could grow past one process — design only

**[Services & Operations](/docs/server/services/)** — everything around the zone.

- [Authentication](/docs/server/services/authentication/): passkeys, tokens, the zone's own check, bans and kicks
- [API Server](/docs/server/services/api-server/): the web client's REST API and WebSocket, push notifications and the map
- [Map Markers](/docs/server/services/map-markers/): shapes on the world map, kept by the zone and served by the api-server
- [Maps, Charts & Notebook](/docs/server/services/maps-and-notebook/): charts and the fog, map tiles and what they may show, points of interest, and the notebook both clients share
- [Metrics and Logs](/docs/server/services/observability/): what the zone measures about itself and how to add a meter
- [Releases and Deployment](/docs/server/services/releases/): cutting a release and running it on one host

**[World](/docs/server/world/)** — the terrain and its story.

- [World Generation](/docs/server/world/world-generation/): the worldgen pipeline from plate tectonics through settlements
- [Chunk Storage & Streaming](/docs/server/world/chunk-storage/): what is stored and what is regenerated, and how a chunk reaches the client
- [Chunk Caching](/docs/server/world/chunk-caching/): the hot and encoded chunk caches
- [Structure Collision](/docs/server/world/structure-collision/): how player-built structures block movement, sight and water
- [Movement & Pathfinding](/docs/server/world/movement/): from a click to a path, walking on the tick, and the local and macro tiers of pathfinding
- [Weather & World Time](/docs/server/world/weather-and-time/): the Bestia calendar, the weather field, how it reaches a player, and what it does to bodies and creatures
- [History Generation](/docs/server/world/history-generation/) and [Name Generation](/docs/server/world/name-generation/): the thousand years before play, and the names of everything in it

**[Gameplay Systems](/docs/server/gameplay/)** — rules the zone enforces.

- [Battle System](/docs/server/gameplay/battle/): how an attack resolves, the damage formulas, line of sight and how modifiers stack
- [Party, Guild & Chat](/docs/server/gameplay/party-guild-chat/): rosters, EXP and loot shares, ranks and the guild tax, chat routing and bad words
- [Items & Inventory](/docs/server/gameplay/items-and-inventory/): containers and instances, the live bag and the database, equipment, item scripts and loot
- [Item Stats](/docs/server/gameplay/item-stats/) and [Item Enchantments](/docs/server/gameplay/item-enchantments/): random stats and enchantments on gear
- [Crafting, Work EXP & Fishing](/docs/server/gameplay/crafting/): recipes, crafts and station queues, discovery and repair, EXP for work, fishing
- [Capture & Breeding](/docs/server/gameplay/capture-and-breeding/): traps and the catch, breeding farms, eggs and incubators
- [Mail, Trade & Markets](/docs/server/gameplay/mail-trade-markets/): letters, parcels and couriers, face-to-face trades, street stalls and auction houses
- [Honor](/docs/server/gameplay/honor/), [Chat Commands](/docs/server/gameplay/chat-commands/) and [Card Matches](/docs/server/gameplay/card-matches/)

**[Quests & Stories](/docs/server/quests/)** — how a generated world gets its stories.

- [From History to Quests](/docs/server/quests/history-to-quests/): the big picture, from the simulated history to a quest in the log
- [Quest System](/docs/server/quests/quest-system/): the quest core, objectives, tracking and the blackboard
- [Quest Manager](/docs/server/quests/quest-manager/): quests planned from the history and from live events
- [Dynamic Text](/docs/server/quests/dynamic-text/): the texts a language model writes per world
- [Quest Ideas](/docs/server/quests/quest-ideas/): quest shapes not built yet, and quest lines that branch

**[NPCs & AI](/docs/server/npcs/)** — who lives in the world, and how they think.

- [Artificial Intelligence](/docs/server/npcs/ai/): the GOAP and behaviour-tree pipeline behind every creature
- [Long-Distance Travel](/docs/server/npcs/long-distance-travel/): journeys of masters, bestias and NPCs across the world
- [Spawning & World Bosses](/docs/server/npcs/spawning/): dens, ambient sites and haunts, sleeping dens, what a kill pays, and the world bosses in lairs and seals
- [Townsfolk AI](/docs/server/npcs/townsfolk-ai/): occupations, daily schedules, homes and workplaces
- [Dialog & NPC Conversation](/docs/server/npcs/dialog/): stateless conversations, what a person knows, rumours

**[World Simulation](/docs/server/simulation/)** — the world-scale simulations beside the tick's entities.

- [Settlement Simulation](/docs/server/simulation/settlement-simulation/): the simulation tiers, the ledger and its invariants
- [Economy Simulation](/docs/server/simulation/economy/) and [Money Supply](/docs/server/simulation/money-supply/): treasuries, the NPC gold pool and how much gold a world holds
- [World Events](/docs/server/simulation/world-events/): the living mana field, provinces, the World Event Director and rifts
- [World Boss Agenda](/docs/server/simulation/world-bosses/): the day of a world boss without a body, raids, the body near players
- [Doomsday](/docs/server/simulation/doomsday/): the doom clock, the world end and the rebirth

# Known gaps

Worth knowing before you go looking for something that isn't there:

- `AuthenticationSuccess.permissions` is defined in the protobuf schema but never populated — there's
  an explicit `TODO` for it in `ClientMessageHandler`.
- Login and zone share one HMAC secret for the login token. It is meant to become an asymmetric key pair
  (the login-server signs, the zones only verify) before production.
- A **destroyed building never comes back**: no building kind has a regrowth time, so its divergence
  row is terminal and the loss survives every future boot. Tracked in
  [Settlement Simulation](/docs/server/simulation/settlement-simulation/#known-blockers).
