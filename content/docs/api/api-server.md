---
weight: 730
title: API Server API
description: Every route of the api-server's companion API - masters, bestia orders, map, letters, auction, workshop, push and more - rendered from its OpenAPI document.
---

The api-server answers the [Companion App](/docs/mechanics/companion-app/) and serves the game client's map tiles,
emblems and texts. Most routes act for one master, `/v1/companion/masters/{masterId}/...`, and are answered by the
zone over the Valkey bus; [API Server](/docs/server/services/api-server/) explains how. The WebSocket for live events
is not part of this document. Click an operation to open it.

{{< openapi spec="companion" >}}
