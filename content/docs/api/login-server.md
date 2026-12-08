---
weight: 720
title: Login Server API
description: Every route of the login-server's REST API - passkey ceremonies, the game client's and the companion app's sign-in, refresh and sign-out - rendered from its OpenAPI document.
---

The login-server signs players in with a passkey and hands out the tokens the zone and the api-server accept. The
flow these routes belong to, with the token lifetimes and the refresh rotation, is in
[Authentication](/docs/server/services/authentication/). Click an operation to open it.

{{< openapi spec="login" >}}
