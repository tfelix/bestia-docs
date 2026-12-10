---
weight: 730
title: API Server API
description: Every route of the api-server's web client API - masters, bestia orders, map, letters, auction, workshop, push and more - rendered from its OpenAPI document.
---

The api-server answers the [Web Client](/docs/mechanics/web-client/) and serves the game client's map tiles,
emblems and texts. Most routes act for one master, `/v1/web-client/masters/{masterId}/...`, and are answered by the
zone over the Valkey bus; [API Server](/docs/server/services/api-server/) explains how. The WebSocket for live events
is not part of this document. Click an operation to open it.

{{< openapi spec="web-client" >}}
