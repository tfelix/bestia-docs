---
weight: 227
title: Maps, Charts & Notebook
description: How charts record what a master has surveyed, how the zone renders map tiles and masks them by those charts, what a map may show, and the notebook that keeps routes, marks and preferences for both clients.
---

A master sees on the map only what their charts cover. The zone owns all of it: the charts, the map tiles and the
notebook. The api-server serves the tiles and the notebook to both clients and asks the zone over the bus (see
[API Server](/docs/server/services/api-server/#the-map)). The client side is on [Map](/docs/client/ui/map/), the
shapes drawn on top on [Map Markers](/docs/server/services/map-markers/). The code lives in
`servers/zone-server/.../cartography/`, `notebook/` and `poi/`.

# Charts

A chart is an item instance that records which part of the world its surveyor mapped.

- **The grid.** `SurveyGrid` cuts the world into 64 m cells, and a chart is one bit per cell: walked into range of, or
  under fog. That is the whole fog model. The cell size is a fixed trade between bytes and how ragged a chart's edge
  looks on the minimap, not a setting.
- **The storage.** `Coverage` is sparse in blocks and dense inside one: a map from 4.1 km block to a bitmask, 512 bytes a
  block. A chart covers a few discs, so most blocks are absent, but inside a survey the bits are solid.
- **Surveying.** Casting Cartography at the master's own theodolite spends paper and ink and opens a needle game
  (`TheodoliteSurveys`); the survey size in kilometres is unlocked by the skill level. A won game starts ten minutes of
  work, after which the chart can be collected. One survey per theodolite at a time. The web client can run the game
  too.
- **Merging and copying.** `MergeCharts` joins two held charts into a new one; every master knows it, so charts are
  worth trading. `CopyChart` copies a chart onto empty paper and comes with Cartography 2. A new master starts with a
  chart of 5 km around their spawn (`cartography.starter-chart-radius-metres`).

`ChartService` makes, joins and reads charts, always off the tick. A chart's ground never changes once written.
`SurveyService` shows the new chart in the live inventory after the write, so the client learns its real instance id
at once. `HeldCharts` answers on the tick what the charts in a played master's bag show, reading which charts count
from the live inventory every time, so a chart dropped, sold or looted stops counting at once. `ChartsChangedEvent`
tells the api-server to drop what it cached for the master.

# Map tiles

`MapTileService` answers "what may this master see of this tile" and produces the bytes. There are three answers, and
they cost three different amounts of work:

| Answer     | When                                     | What is served                                                     |
| ---------- | ---------------------------------------- | ------------------------------------------------------------------ |
| **Base**   | Everything around the tile is charted    | The same bytes for everyone, from disk, cacheable forever          |
| **Absent** | Nothing in the tile is charted           | A 404; never rendered, so not even its size leaks                  |
| **Masked** | Anything in between                      | A render keyed by the coverage bits inside the tile only, so two players on the same frontier share it |

The test for "everything charted" looks at the area the fog fade reaches, not the tile's own bounds, because coverage
that stops on a tile edge still fades inside it.

The renderer (`cartography/render/`) draws a parchment map: terrain, coastlines, water, roads, place names, glyphs for
forests and hills. Its coast and lakes come from the same ground and water rule the chunks are built with, so the
map shows water where a player finds it. Baked tiles are kept under `cartography.cache-dir`, keyed by world shape,
pipeline and style version, so the directory can be deleted at any time and costs only render time.

## What a map may show

A map is a disclosure channel. `MapVisibility` decides what each kind of world feature may become on a player's map,
as an exhaustive `when` over every `FeatureKind` with no default: a feature kind added later does not appear on maps
until someone decides it should, so an ore body can never be drawn by accident. `MapService` does the same for
services (where to buy, sleep, pray or come back to life): every trade in the business catalogue is mapped to a kind
or deliberately kept off, and a test fails the build when a trade has no entry.

`TownMapSystem` puts every standing player town on the map with its post office and auction house. `HabitatLayer`
paints where a species lives for the compendium: a tint over its biomes and a haze around its dens, each centred up to
some distance off its den by a fixed offset, so asking again cannot average the offset away.

# Points of interest

`PoiService` raises the points of interest the generator placed (graves, standing stones, waystones and others) as
entities on every boot, so their stats, effects and scripts always follow the current `prop-kinds.yml`. Only their
destruction is stored: `PoiDeathSystem` records a destroyed POI, and it stays gone for the rest of the world.

# The notebook

The notebook is one store for what a player keeps: saved routes, map marks, map preferences. One store instead of a
table, a message set and an endpoint per feature. Both clients read and write it: the game over the socket
(`NotebookListCMSG`, `NotebookPutCMSG`, `NotebookDeleteCMSG`), the web client through the api-server.

- **Collections.** Each kind of entry is a `NotebookCollection`, a Spring bean with an id. The notebook stores every
  entry as JSON and knows nothing of what is in it; the collection says what a body is read as, what it may contain
  (`validate`) and what clients are shown (`present`). Settings that belong to one device (graphics, audio) do not
  belong here.
- **Revisions.** `NotebookHead` counts the writes to one owner's collection and is locked for every write, so the
  writes are numbered one after the other. Each write publishes a `NotebookChangedEvent` with its revision, and the
  other app hears of it at once (`NotebookChangedSMSG` in the game, the WebSocket in the web client). A client that
  sees a gap in the numbers knows it missed a write and fetches the whole collection.
- **Off the tick.** `NotebookService` reads and writes the database on every call, so it never runs on the tick.

A new collection is a new `NotebookCollection` subclass; nothing else on the server changes.
