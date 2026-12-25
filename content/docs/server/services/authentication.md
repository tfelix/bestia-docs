---
weight: 210
title: Authentication
aliases: ["/docs/server/authentication/"]
description: How a player signs in with a passkey in the system browser, which tokens login-server issues, how zone-server checks them on its own, and how the login server kicks an account from the zones.
---

`login-server` and `zone-server` share no database and no service discovery. A login is trusted through a signed
JWT that the client carries from one to the other, and the zone checks it without asking the login server. Two kinds
of message cross the zone's Valkey to or from the login server: a GM action from the
[API Server](/docs/server/services/api-server/) (see [GM actions](#gm-actions)), and a kick from the login server to the zones
and the API Server (see [Kicking an account](#kicking-an-account)).

```mermaid
sequenceDiagram
  participant C as Game client
  participant B as System browser
  participant L as login-server
  participant Z as zone-server

  C->>L: POST /api/v1/auth/game/start (loopback redirect, PKCE challenge)
  L-->>C: session id, login URL
  C->>B: open the login URL
  B->>L: passkey ceremony (/api/v1/webauthn/**)
  B->>L: POST /api/v1/auth/session/complete
  L-->>B: redirect to the loopback listener with a one-time code
  B->>C: code
  C->>L: POST /api/v1/auth/game/exchange (code, PKCE verifier)
  L-->>C: zone token, refresh token
  C->>Z: TCP connect, Authentication(token, clientVersion, protocolVersion)
  Z->>Z: LoginTokenValidator (shared secret, no call to login)
  Z-->>C: AuthenticationSuccess (with an HTTP ticket)
```

# Signing in: a passkey in the system browser

Passkeys (WebAuthn) are the only way to sign in, and the game client never touches them. It starts a login session,
opens the returned URL with the operating system's browser, and waits on a loopback listener for the code that
comes back. Everything WebAuthn needs is the browser's problem: there is no native passkey code on any platform and
no custom URI scheme, which RFC 8252 advises against and Safari and Firefox refuse anyway.

| Endpoint                                      | Called by | Purpose                                                                       |
| --------------------------------------------- | --------- | ----------------------------------------------------------------------------- |
| `POST /api/v1/auth/game/start`                | game      | Opens a login session: loopback `redirect_uri`, PKCE challenge, state nonce    |
| `GET /game-login`                             | browser   | The login page the game opens                                                  |
| `GET /terms`                                  | browser   | The code of conduct and terms, readable without a login session               |
| `POST /api/v1/webauthn/assert/{options,verify}`    | browser   | Signs in with an existing passkey                                         |
| `POST /api/v1/webauthn/register/{options,verify}`  | browser   | Creates an account and its first passkey; answers its recovery code       |
| `POST /api/v1/webauthn/credentials/{options,verify}` | browser | Adds another passkey to the account that just signed in (owner passkey)   |
| `POST /api/v1/webauthn/recover/options`       | browser   | Checks the recovery code and starts the ceremony for a replacement passkey    |
| `POST /api/v1/account/security/*`             | browser   | The account security page: passkeys, recovery code, recent activity          |
| `POST /api/v1/auth/session/complete`          | browser   | Mints the one-time code once the player is ready to return to the game        |
| `POST /api/v1/auth/game/exchange`             | game      | Trades the code and the PKCE verifier for tokens                              |
| `POST /api/v1/auth/game/refresh`              | game      | Trades a refresh token for new tokens, without the browser                    |
| `POST /api/v1/auth/game/revoke`               | game      | Signs this client out: ends the chain its refresh token belongs to            |

The client is untrusted throughout. It chooses the redirect target, which must be a loopback literal
(`RedirectUriValidator`), the PKCE challenge, which it must later open, and the state nonce, which is only echoed
back. Nothing it sends decides which account signs in.

**The browser half** (`BrowserLoginService`) is bound to the browser that opens the link first, by a cookie the
login server mints itself and never takes from the request, so a cookie planted in someone else's browser cannot
claim their login. A login method checks the session before its ceremony and hands the account it proved to
`BrowserLoginService.authenticate` afterwards; binding, account checks and the code stay shared, so a new method
only has to prove an account. A login session lives `game-login.session-ttl-seconds` (300).

**The code** is minted by `/api/v1/auth/session/complete`, not at the end of the ceremony: it lives
`game-login.authorization-code-ttl-seconds` (60), and the page in between may still show a recovery code to save
or offer a second passkey. One ceremony gives one code, and a code is redeemed once.

**Accounts and passkeys.** An account may hold any number of passkeys. They are joined to it by one WebAuthn user
handle, which is why a synced passkey made on one machine signs into the same account on another: the server has
no idea of a device. Every passkey has a role: an `OWNER` passkey signs in and manages the account, a `GUEST` passkey
only signs in, until its `expires_at`. Nothing creates a guest passkey yet; sharing an account with a friend is meant
to work that way. The login session records which passkey signed it in (`login_session.credential_id`), and only an
owner's may add a passkey or use the security page.

**Code of conduct and terms.** Nobody gets an account without agreeing to them. Every client signs up on the login
page, so that page has the checkbox and no client needs its own. `register/options` must carry the version the
player agreed to, and any other than `TermsOfUse.VERSION` is refused with `terms_not_accepted`. The account keeps the
version (`account.accepted_terms_version`). The text is served at `/terms`, without a login session. Changing its
meaning means raising the version. Accounts that agreed to an older version are not asked again.

## Recovery

A new account gets **one recovery code**, shown once next to the account name, with a download and a copy button;
the page lets the player go on only after they tick that it is saved. The code is six groups of four characters from
an alphabet without I, L, O and U, 120 bits. A new code replaces the old one.

A valid code (`/api/v1/webauthn/recover/options`, at most 5 tries per address in 15 minutes) ends every session
of the account and kicks it from the zones, then opens a ceremony for a replacement passkey. The code is spent only when
that passkey is stored, so a player who closes the browser's dialog can start again. Of two recoveries begun with one
code only the first to finish counts. The new passkey does not sign in yet: `PendingRecoveryService` keeps an `account_recovery` row for `account.recovery-wait` (72 hours; 2 minutes
under the `dev` profile). Whoever recovers is shown the date and a new recovery code, and has nothing to return to.

During the wait the account's other passkeys still sign in. An owner who signs in sees the waiting recovery on the
page and can cancel it, which removes the recovery's passkey and issues a new code, so the one handed out to the
recoverer stops working. A stolen code is a notice to the owner, not a takeover. When the wait is over, the job
`completeDue` (every minute) or the recovery's passkey signing in completes it: every other passkey of the account
is removed and its sessions end again. From that moment the old passkeys are refused even if the job has not run.

## The account security page

The web client's settings open the login page with intent `MANAGE`; the game has no button for it yet. After a
passkey ceremony the page shows the account's passkeys (with name, synced or not, last use), its
recovery code state, a waiting recovery, and the last 50 entries of the account's security log. An owner may name a
passkey, remove any passkey but the one it signed in with and the recovery's, add a passkey and make a new recovery
code. A `MANAGE` session stays usable `game-login.manage-session-seconds` (900) after its sign-in instead of the
login session's five minutes, and adding a passkey is not held to the two minutes after a sign-in there.

The security log (`account_security_event`) replaces the email a player does not give: account creation, every
sign-in with its client, passkeys added, named and removed, recovery codes issued and used, and every step of a
recovery. It keeps `account.security-event-retention-days` (180).

The sign-in endpoints are rate limited per client address (`RateLimiter`), behind the TLS proxy by the forwarded
address, which Tomcat takes from `X-Forwarded-For` only when the proxy sent it. An IPv6 caller is counted by the /64
network, because a provider gives one customer at least that many addresses (`ClientNetwork`). One address may start
`webauthn.sign-ups-per-address-and-day` (50) sign-ups a day; a dormitory or a mobile network shares one address.

## Bot check

A per-address limit does not stop a flood spread over many addresses. So the three calls that start a ceremony and
are open to anyone (`assert/options`, `register/options`, `recover/options`) also need a solved
[ALTCHA](https://altcha.org/) proof of work in their `altcha` field. ALTCHA is open source (MIT) and made in the EU.
It runs only on the login server: no third party sees a player, the page sets no cookie for it, and nobody clicks on
pictures.

1. The page fetches a challenge from `GET /api/v1/webauthn/challenge`, right when it opens, so a click rarely waits.
2. Workers (`pow-worker.js`, up to four) search the number whose SHA-256 with the challenge's salt is the challenge.
   A browser tries about 50,000 numbers a second per core.
3. `ProofOfWorkService` checks the signature, the expiry (`proof-of-work.challenge-ttl-seconds`, 120) and that the
   solution was not spent before. A refused check answers `400 {"error": "proof_of_work"}`, and the page tries once
   more with a fresh challenge.

The difficulty is the largest number the search may have to try; it tries half of it on average. It starts at
`proof-of-work.base-difficulty` (50,000) and follows the accepted solutions of all addresses together over the last
minute: above `calm-ceremonies-per-minute` (120) it rises in proportion, up to `max-difficulty` (1,000,000). Only
accepted solutions count, so raising the difficulty costs an attacker real work. A challenge carries the difficulty
it was issued with, and a solution four times easier than the current difficulty is refused, so challenges
stockpiled in a calm hour cannot be spent in a burst. `login_pow_difficulty` and `login_pow_verified_total` show
both on Prometheus.

Every route of the login-server is listed in the [Login Server API](/docs/api/login-server/) reference.

# Tokens

Three tokens, each with an audience that is matched exactly, so none stands in for another. All but the web client
token are signed with `jwt.secret`, which the zone holds as `zone.jwt-auth-secret-key`.

| Token           | Audience       | Lifetime                                | Used for                                                     |
| --------------- | -------------- | --------------------------------------- | ------------------------------------------------------------ |
| zone token      | `zone`         | `jwt.login-token-minutes` (2)           | the socket handshake, once (`jti`)                           |
| refresh token   | none: opaque, stored as a digest | `game-login.refresh-token-days` (30), sliding | `/refresh`, rotated on every use            |
| web client token | `web-client`    | `jwt.web-client-token-minutes` (15)      | the web client's calls to the [API Server](/docs/server/services/api-server/), signed with `jwt.web-client-secret` |

The zone token only has to survive the walk from the login server to the socket: the socket checks it once at the
handshake, and the game's HTTP calls carry the session's own ticket (below).

## Refresh: rotation and replay

`/refresh` spends the presented token and returns a successor with a full lifetime, so a player who keeps playing
is never sent back to the passkey ceremony (`RefreshTokenService`). The bound on a stolen token is not its age but
the replay check: as soon as the real client refreshes, one of the two presents a spent token. Which of them is the
thief cannot be known, so the whole chain (the token's family) is revoked and both sign in again.

Because nothing of the ceremony is repeated, `LoginGrants.refresh` re-examines what could have changed since: the
token may have been revoked and the account may have been banned. A banned account presenting a refresh token ends
all its sessions, as a ban does. A refused grant tells the client only `INVALID_GRANT`; whether the token was
unknown, expired or spent stays in the log.

# zone-server: checking the token on its own

The zone never contacts the login server. On a connection's first message,
`ClientMessageHandler.authenticateChannel` runs these checks in order:

1. **Protocol version.** The message's `protocol_version` must equal `ProtocolVersion.PROTOCOL_VERSION_CURRENT` in
   `authentication.proto`, the one value both sides compile against. Any other version, including a client built
   before the field existed (which sends 0), is refused with `PROTOCOL_MISMATCH` and the client shows "client
   outdated". Nothing is released yet, so it stays put while the game is in development: messages change in
   place, and the version is raised only after the first release.
2. **The token.** `LoginTokenValidator` checks the signature, issuer `login` and audience exactly `zone`, and takes
   the account from the subject and the role from its claim. A token is accepted once, by its `jti`
   (`SingleUseTokenIds`). `KickedAccounts` refuses a token issued before the account's last kick.
3. **Readiness.** A login that arrives before world generation and the entity reload have finished is refused with
   `SERVER_NOT_READY` (`ZoneReadinessService`), not let into a half-loaded world.

On success the channel is registered in `ChannelRegistry` by account, and `AuthenticationSuccess` carries an HTTP
ticket (`HttpTicketService`): an opaque value bound to this socket and forgotten when it closes, which the game
sends as `Authorization: Ticket <ticket>` when it fetches its map from the
[API Server](/docs/server/services/api-server/). An `AccountConnectedEvent` registers the account's authorities in
`ConnectionInfoService`. No game entity is spawned yet: that happens once the client sends `SelectMasterCMSG`. See
[Networking](/docs/server/architecture/networking/) for what happens to messages after this.

`Role` and `Authority` (`libs/shared/.../account/`) are the one piece of account code both servers share. Everything else
about an account is kept apart: each server has its own `Account` entity, linked only by the account id.

# Bans, recovery and GM actions

`AccountLoginGuard` decides whether an account may have tokens at all: an active account may, a permanently banned
one may not, and one banned until a date may not before that date. It is checked for every login method and every
refresh.

`AccountSessionTerminator` ends every way into an account that does not need a new passkey ceremony: its refresh
tokens, a browser login that already passed its ceremony, a code waiting to be exchanged, and an unfinished passkey
enrolment. It runs on

- an **account recovery** (`KickReason.RECOVERED`), once when the code is accepted and again when the recovery
  completes: the owner lost their passkeys, so whoever is still signed in may hold a stolen one;
- a **ban** (`BANNED`), by a GM or found on refresh;
- a **GM kick** (`GM_KICK`): the player may sign in again.

and then kicks the account from the zones.

## GM actions

A GM kicks or bans from the [Web Client](/docs/mechanics/web-client/):
`POST /v1/web-client/gm/accounts/{id}/kick` or `.../ban` on the [API Server](/docs/server/services/api-server/), with the
web client token. A kick takes a note; a ban takes a note and a duration in hours (none for good, at most ten years).

The API Server knows no roles, so it does not judge the call. It sends a `LoginCommand` to the login server over the
zone's Valkey, with the caller as the actor, and waits up to `bus.request-timeout-millis` (5 s) for the outcome. The
login server owns the accounts, so it does all the checks: `GmActionService` checks the note and the duration, reads
the actor from the database on every call, needs the action's `Authority`, needs the actor to outrank the target
(`Role.outranks`), checks the actor before looking up the target so nobody without the authority can probe for ids,
and writes a `gm_action` row. A GM who was demoted or banned a minute ago is refused at once.

| Outcome           | HTTP | Meaning                                                                  |
| ----------------- | ---- | ------------------------------------------------------------------------ |
| `DONE`            | 204  | the sessions are ended and the kick is sent                              |
| `INVALID`         | 400  | an empty or too long note, or a duration out of range                    |
| `NOT_ALLOWED`     | 403  | the caller is unknown, banned, lacks the authority or does not outrank   |
| `NO_SUCH_ACCOUNT` | 404  | the target does not exist                                                |
| `FAILED`          | 502  | the login server failed while acting; the action may or may not have run |
| no login server   | 503  | nobody listens on `login:commands`                                       |
| no answer in time | 504  | the action may or may not have run; a kick or ban may be sent again      |

The command travels on pub/sub: the API Server publishes to `login:commands`, the login server answers on
`login:replies:<instance>`. Only the `api` Valkey user may publish commands, so the login server trusts the actor in
them. The login server subscribes in the background and retries until Valkey answers, so it still starts and signs
players in while Valkey is down. With several login servers, each receives every command and only the one that
claims it (`login:claim:<id>`, a key set once) acts.

# Kicking an account

Once the termination has been committed, `ZoneKickListener` appends a `KickOrder` (account, reason, kick time) to
the `kicks` stream in the zone's Valkey. After the commit, because a kick the database then rolled back would leave
the player kicked with their tokens still valid. The login server connects as the Valkey user `login`, which may
append to that stream and do nothing else (`servers/zone-server/valkey/users.acl`), and waits at most
`bus.command-timeout-millis` (2 s) inside the request that caused the kick. When Valkey cannot take the order, it is
kept in memory and sent again every 5 s. Until then the player goes on playing, but cannot sign in again, because their
tokens are already gone. A restart of the login server loses the orders it still keeps.

Every zone node reads the stream in a consumer group of its own, `kicks-<node id>`, because the login server cannot
see which node a player is on and every node has to see every kick. A node that was down works through the orders
appended meanwhile. `KickOrderListener` then:

- remembers the kick in `KickedAccounts` for `zone.kick-memory-seconds` (300, longer than a zone token lives), even
  when the account does not play here: it may be on its way with a token issued before the kick. The kick time is
  the login server's, as a token's issue time is, so the two compare on one clock.
- closes the account's connection (`ConnectionTerminator`), with the reason. Only for a kick made after the node
  started: an older one is being read on catching up, and any connection here is younger, so it belongs to a player
  who signed in again.

The [API Server](/docs/server/services/api-server/) follows the same stream, so a kick also locks the account out of the
web client at once, not when its web client token runs out. Every instance tails the whole stream as the Valkey
user `api`, which may read it but not append to it. On start it replays the kicks of the last
`web-client.kick-memory-minutes` (20, longer than a web client token lives). Its own `KickedAccounts` makes
`WebClientTokenVerifier` refuse a web client token issued before the kick, and the account's open sockets are closed
with code 4000: the app tries a refresh, which fails, because the kick ended the account's sessions.

# The web client

The [Web Client](/docs/mechanics/web-client/) signs in through the same passkey page as the game, under
`/api/v1/auth/web-client/{start,exchange,refresh,logout}`. Every login session and every refresh token records which
client it is for, `GAME` or `WEB_CLIENT` (`login_session.client`, `refresh_token.client`), and a grant is refused for
the other client: a web client code cannot be exchanged for a zone token, and a game refresh token cannot open a
web client session.

| Step     | Game                                        | Web client                                                   |
| -------- | ------------------------------------------- | --------------------------------------------------------------- |
| Redirect | a loopback literal (`RedirectUriValidator`) | exactly one of `web-client-login.redirect-uris`                  |
| Token    | zone token, `jwt.secret`                    | web client token, audience `web-client`, `jwt.web-client-secret`   |
| Refresh  | the client stores the refresh token         | an httpOnly, SameSite=Strict cookie on `/api/v1/auth/web-client` |

The web client token is checked by the [API Server](/docs/server/services/api-server/), which holds the web client key and
not the zone's, so it cannot mint a zone token. The app keeps its access token in memory only, and refreshes in one
tab at a time (the Web Locks API), because two tabs presenting the same cookie would look like a stolen copy and
end the session.

`LoginGrants` holds the checks both clients share: claiming the code, PKCE, the account, bans.

# Deployment guard

`LoginDeploymentGuard` refuses to boot outside the `dev` and `test` profiles with settings that are only safe on a
developer's machine: a sign-up role above `USER`, the committed `jwt.secret` or one shorter than 32 bytes, relaxed
WebAuthn origin ports, the committed Valkey password, the committed `proof-of-work.hmac-key` or one shorter than 32
bytes, and, with web client login on, a web client key that is the
committed one, shorter than 32 bytes or the same as `jwt.secret`. A server started without a profile runs as `dev`.

# Known gaps

- The zone token is signed with a secret both servers hold. It is meant to move to a key pair, the login server
  signing and the zones only verifying, before production.
- Rate limits, the bot check's load and its spent solutions, and `KickedAccounts` are kept per process, so a second
  login server, zone node or API Server keeps its own.
- `POST /api/v1/auth/game/start` and the web client's `start` need no bot check yet: the game and the app call them
  before the page opens. They are limited per address only, and each one writes a login session row.
- A kick that Valkey cannot take is lost rather than retried (see above).
- `AuthenticationSuccess.permissions` is defined in the protobuf schema but never filled
  (`// TODO Send the available permissions to the client` in `ClientMessageHandler`).
