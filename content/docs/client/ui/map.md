---
weight: 325
title: Map
description: The minimap and the full map overlay, the map tiles they fetch from the api-server, the player's own marks and the notebook they are kept in.
---

The map has two views and one source. Both views draw tiles that the api-server renders; neither draws the world from
the chunks the client holds. Everything lives in `Game/UI/Map/`.

# Charts are the map knowledge

A player sees on the map only what their charts cover. The server answers `404` for a tile the player has charted
none of and leaves the rest of a tile transparent where their charts stop. The fog is simply what the client paints
underneath. There is no fog mask on the client, because a mask would mean the client had been sent the picture under
it.

For the same reason, the minimap is only shown and the full map only opens while the master carries a chart. Without
one, both would show nothing but fog.

# The two views

`map_view.gd` draws a window onto the world map out of tiles. It is used twice:

- **The minimap** (`Minimap.tscn`, `minimap.gd`), in the HUD corner under the clock. It shows about a kilometre around
  the player at four metres per pixel, follows the player and does not pan or zoom. The lower left corner has the
  player's [grid reference](#grid-references); its tooltip has the voxel position, in the order `/carve` takes it.
- **The full map** (`MapOverlay.tscn`, `map_overlay.gd`), over the whole screen, opened with **M**. It dims the game
  behind it without pausing it. It opens centred on the player, then stays where the player pans it; reopening
  centres it again but keeps the zoom.

Zoom is discrete. Each level is a fixed number of metres per pixel, so a tile is always drawn at its own size and the
hand-drawn line work stays sharp. Zooming fetches another level instead of scaling what is there.

A click on the full map opens `map_context_card.gd` beside it: what is at that spot, where it is, and what the player
can do (travel there, add it to a route, mark it). `travel_panel.gd` is the side panel a journey is planned in: which of
the player's entities to send, where it is going now, and the stops of its next journey (see
[Long-Distance Travel](/docs/server/npcs/long-distance-travel/)).

# Tiles over HTTP

`map_source.gd` fetches the tiles and keeps them in memory and on disk. One source is shared by both views, so panning
the full map also warms the minimap.

Tiles come over HTTP from the api-server, not over the game socket: a screen of map is a few hundred kilobytes of PNG,
and HTTP already offers conditional requests, a cache that survives a restart, and a transfer that cannot hold up a
movement packet. The request carries the **HTTP ticket** the zone hands out in `AuthenticationSuccess`, which lives
exactly as long as the connection; the api-server asks the zone whose ticket it is. See
[API Server](/docs/server/services/api-server/) for the server side.

The server does not say when the player's charts change. It does not have to: a chart is an item, so the inventory
already carries the news, and `ui.gd` hands the source a new chart signature whenever the set of charts held changes.

Once the source knows the world and the charts, it walks every charted tile in the background, from the coarsest
level down, and keeps them on disk. Together with the last `/meta` answer kept beside them, that lets the map open
while the api-server is down.

# Marks and the notebook

A master can put their own marks on the map: right-click on bare ground asks for a name (`mark_name_popup.gd`) and
places a mark, right-click on a mark asks whether to remove it (`mark_delete_popup.gd`). Removing asks first, because
it is the one map action that cannot be undone.

`map_marks.gd` holds the marks and the master's map preferences (hidden service kinds, the grid). They are not kept on
the client: they live in the master's **notebook** on the server, which the web client reads and edits too.
`notebook.gd` is the client's copy of it: routes, map marks and map preferences, as collections of
`{key, revision, value}` entries.

- A write is sent, never applied locally. It appears when the server confirms it, the same way a change made in the
  web client does.
- The server numbers every write to a collection. An entry one revision ahead is applied; an older one is dropped;
  anything further ahead means a write was missed, and the whole collection is fetched again.

# Grid references

`grid_ref.gd` writes and reads short references such as `H12 41 37`. Squares are 8 km, named by a column letter from
the west and a row number from the south; the digits inside a square are equal halves east and north, more digits for
a finer cell. It is a copy of the server's `GridRef.kt`, and both are held to the same cases in
`libs/shared/src/test/resources/gridref-cases.tsv`.

# Sensed marks

`sensed_marks.gd` holds what Resource Sense and Echo Sounding found until it fades. The compass and the chat show these
marks; nothing is put on the map for good.
