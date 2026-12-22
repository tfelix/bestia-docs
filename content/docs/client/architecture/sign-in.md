---
weight: 130
title: Sign-in
description: How the client gets a zone token from the login-server - the passkey in the system browser, the stored refresh token - and presents it on the zone socket, and the HTTP ticket it gets back for the api-server.
---

Signing in has two halves: getting a zone token from `login-server`, then presenting it on the zone socket. The
routes the client calls are listed in the [Login Server API](/docs/api/login-server/); the server's side of the flow
is [Authentication](/docs/server/services/authentication/).

# The handshake

The first half lives in C# under `src/Auth/`, the second in `ConnectionManager`.

```mermaid
sequenceDiagram
  participant C as Client (ConnectionManager + PasskeyLoginService)
  participant B as System browser
  participant L as login-server
  participant Z as zone-server (BnetSocket)

  alt first start, or the stored session is gone
    C->>L: POST /api/v1/auth/game/start (loopback redirect, PKCE challenge)
    L-->>C: login URL
    C->>B: open the login URL
    B->>L: passkey ceremony
    L-->>B: redirect to http://127.0.0.1:port/callback with a one-time code
    B->>C: code (LoopbackCallbackServer)
    C->>L: POST /api/v1/auth/game/exchange (code, PKCE verifier)
  else stored session
    C->>L: POST /api/v1/auth/game/refresh (refresh token)
  end
  L-->>C: zone token, refresh token, addresses of the zone and the api-server
  C->>Z: TCP connect
  Z-->>C: ConnectionStatusChanged(Connected)
  C->>Z: Authentication(token, clientVersion, protocolVersion)
  Z-->>C: AuthenticationSuccess (with an HTTP ticket)
  Note over C: scene transition to Master Select unblocks here
```

1. **Getting a token.** The main menu's **Sign in** calls `ConnectionManager.resume_session()` when
   `has_stored_session()` says a refresh token is stored, and `login_with_passkey()` otherwise.
   `PasskeyLoginService` (`src/Auth/PasskeyLoginService.cs`) does the rest:
   - **Passkey:** it binds `LoopbackCallbackServer` to a free port on `127.0.0.1`, opens a login session with a
     PKCE challenge (`Pkce.cs`), hands the returned URL to the system browser and waits. The WebAuthn
     ceremony, and creating an account, happen entirely in the browser; the game has no passkey code of its own.
     The redirect brings back a one-time code, which `AuthApiClient.ExchangeAsync` trades for tokens.
   - **Resume:** one `AuthApiClient.RefreshAsync` call with the refresh token `RefreshTokenStore` keeps in
     `user://`, one file per login server. No browser, no listener. If the server refuses the token, the menu falls back to
     the passkey path on its own (`session_resume_unavailable`).

   Both paths end in `LoginSucceeded(token)`, and **Sign out** (`sign_out()`) revokes the refresh token on the
   server and deletes the file.
2. **Connecting.** `_accept_login_token()` keeps the JWT, starts a **blocking** scene transition to Master
   Select (see [App Structure](/docs/client/architecture/app-structure/#scenemanager-scene-transitions)), points `BnetSocket` at the zone the
   login server named and calls `_socket.ConnectToServer()`.
3. **Socket auth.** Once `BnetSocket` reports `Connected`, `ConnectionManager` sends an
   `Authentication(token, clientVersion)` CMSG as the _first_ message on the socket. The C# wrapper adds the
   protocol version itself (`ProtocolVersion.Current`):

   ```gdscript
   if status == 1: # Connected
       if _connection_state == ConnectionState.DISCONNECTED:
           _connection_state = ConnectionState.CONNECTED_NOT_AUTHED
           var auth_msg = Authentication.new(_login_token, SettingsManager.VERSION)
           _socket.SendMessage(auth_msg)
   ```

   The connection state machine (`DISCONNECTED` → `CONNECTED_NOT_AUTHED` → `CONNECTED_AUTHED`)
   only reaches "ready to send" once `zone-server` replies `AuthenticationSuccess` — that's also
   the signal `SceneManager` waits for before it finishes swapping into Master Select. The HTTP ticket in that
   reply is what the map and the emblem cache send to the api-server (`ConnectionManager.http_ticket()`); it
   lives exactly as long as the connection.

# Another login server

`login_server_url` in the settings is the one address a player changes to play on another server. There is no menu for
it yet; it is a line in `user://settings.json`. Everything else follows from it (`LoginServer`,
`src/Settings/login_server.gd`):

- **Zone and api-server:** each login answer names them (`zone_endpoint`, `api_url`). What it does not name is looked
  for at the login server's own address. The addresses in the settings only count for the server the client was built
  for, so a token or ticket of one server never goes to another.
- **Stored login:** the refresh token is kept per login server and only ever sent to the one that issued it.
- **Caches:** map tiles and written texts are kept per login server.
- **Bug and crash reports** exist only on the server the client was built for, because only there do they reach the
  developers. Anywhere else the button and the setting are gone, and nothing is written down or sent.

The operator sets the api-server's address with `GAME_LOGIN_API_BASE_URL`; the Compose file does so from
`BESTIA_HOST`.

# What the zone checks

zone-server validates the JWT's signature on its own — see
[Authentication](/docs/server/services/authentication/). The client never re-derives trust locally; it just
carries the token across.
