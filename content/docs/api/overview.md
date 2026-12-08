---
weight: 710
title: Overview
description: The two HTTP APIs next to the game socket - the login-server's sign-in API and the api-server's companion API - how they authenticate, and how these pages are generated.
aliases:
  - /docs/api/rest-api/
---

The game itself runs over the zone's TCP socket (see [Networking](/docs/server/architecture/networking/)). Two
services beside it speak HTTP and JSON:

| Service | Base path | Who calls it | Reference |
| ------- | --------- | ------------ | --------- |
| login-server | `/api/v1/auth/...`, `/api/v1/webauthn/...` | The game client and the companion app to sign in; the browser's passkey page | [Login Server API](/docs/api/login-server/) |
| api-server | `/v1/companion/...` | The [Companion App](/docs/mechanics/companion-app/); the game client for map tiles, emblems, texts and bug reports | [API Server API](/docs/api/api-server/) |

Neither is a public API for third parties yet. Both may change with every release.

# Authentication

- **login-server:** the sign-in itself. A client opens a login session with a PKCE challenge, the passkey ceremony
  runs on the server's own page in the browser, and the client trades the returned one-time code for tokens. Refresh
  tokens rotate. The whole flow is in [Authentication](/docs/server/services/authentication/).
- **api-server:** every call under `/v1/companion/` names its account in the `Authorization` header:
  - `Bearer <companion token>`: the companion app's token from the login-server, good for every route;
  - `Ticket <ticket>`: the game client's ticket from its socket handshake, good for the map, guild emblems, texts and
    bug reports only.

  The OpenAPI document and the push key are public. See [API Server](/docs/server/services/api-server/) for the bus
  behind the routes, the WebSocket and push notifications, which the reference below does not cover.

# How these pages are made

Both servers describe their routes themselves with [springdoc](https://springdoc.org/), from the controllers and
DTO classes. A running server serves its document:

- login-server: `/api/v1/openapi.json`
- api-server: `/v1/companion/openapi.json`, also the source of the companion app's TypeScript types

The reference pages render a copy kept in this repository under `data/openapi/`. To refresh it after an API change:

```bash
# in bestia-behemoth (needs Docker)
./gradlew :login-server:test --tests net.bestia.login.scenario.OpenApiDocumentScenario
./gradlew :api-server:test --tests net.bestia.api.OpenApiDocumentTest
# in bestia-docs
python3 tools/sync_openapi.py ../bestia-behemoth
```

The tags are the controller classes, and a schema's name is its DTO class. Descriptions per route are not written
yet; the server pages linked above explain what the routes are for.
