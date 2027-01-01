---
weight: 345
title: Building Prefabs & Interiors
description: "How a town's houses are built from the same wall, doorway, floor, stair and roof pieces players build with: hand-written prefabs, how worldgen sets them down square to the world, how the server walks them and the client draws them, the roof cut-away, and who lives inside."
---

{{< alert context="info" text="Built: pieces as chunk data, the doorway and roof pieces, prefabs, solid town buildings, the client drawing them, pitched roofs, the roof cut-away, beds one can lie down in, townsfolk in their beds and at their counters. Still design: everything under Later." />}}

A town's houses are not boxes. Every generated building is a **prefab**: a fixed set of the same
[structure pieces](/docs/server/world/structure-collision/) a player builds with, written by hand in a YAML file.
The world sets a prefab down on each plot. The server walks it like any wall a player put up, so a house has a
door you go through and walls you do not. The client draws the same pieces and opens the roof when you stand
under it. Nothing is instanced: a house is part of the open world.

Randomised buildings come later and will produce the same thing a prefab file does.

# Pieces are chunk data

A house is a hundred pieces or more, and a city has over a thousand houses. One entity per piece would cost a
city a hundred thousand entities, rows and network objects. So **no piece is an entity**:

| | Player piece | Town piece |
|---|---|---|
| Stored | One `player_structure` row: kind, cell, turns, owner, missing HP | Nothing. It follows from the building feature and its prefab. |
| On the wire | One entry in its column's `ChunkStructuresSMSG` | One `PrefabInstance` line per building in the column its centre is in |
| Changes | `StructureDeltaSMSG`: added, removed, damaged, once per column per tick | The column is sent again when the building is destroyed or rebuilt |
| Walk table, sight, shelter | Cells in `StructureCellIndex` | Cells from `PrefabCells`, merged into the same snapshot |

A player piece only becomes an entity while somebody **targets** it: an attack, a skill or a repair promotes that
one piece under its own id, so the whole battle path works unchanged, and it folds back into its row ten seconds
after its health last changed. An **area** never promotes: it queues a hit on every piece it can see from its
centre, at most 24 per cast and tick, and `PieceDamageSystem` writes them in one go. A wall shields the room
behind it.

A town building stays **one entity** for its health, its destruction, its honor and the map. Destroying it takes
all its pieces with it; its walls cannot be broken one at a time yet.

# Prefab files

One file per prefab in `servers/zone-server/src/main/resources/prefabs/`. The prefab's own grid: x runs along the street
front, y runs back from it, z is up, in metres from the south-west corner at floor level. The door is the
doorway in the front wall: 2 m wide, over the cells `door-x` and `door-x + 1`.

```yaml
id: 2                       # content id: the next one goes on the end
name: house
functions: [RESIDENCE]
width: 8
depth: 12
storeys: 2
door-x: 2
roof: GABLE

pieces:
  - { kind: WALL, x: 0, y: 0, z: 0, turns: 1, repeat-x: 1 }
  - { kind: DOORWAY, x: 2, y: 0, z: 0, turns: 1 }
  - { kind: FLOOR, x: 0, y: 0, z: 3, repeat-x: 4, repeat-y: 5 }
  - { kind: STAIRS, x: 0, y: 10, z: 0 }
  - { kind: STAIRS, x: 0, y: 11, z: 0 }
  - { kind: ROOF, x: 0, y: 0, z: 6, repeat-x: 4, repeat-y: 6 }

anchors:
  - { kind: HEARTH, x: 5, y: 5 }
  - { kind: BED, x: 6, y: 1, z: 3, facing: 3 }
```

- `kind` is a piece without its `STRUCTURE_` prefix. `turns` are quarter turns; one turn takes x+ to y−.
- `repeat-x` and `repeat-y` copy a piece along the grid, `step` metres apart (2 by default), so a wall run is one
  line.
- A stairwell is two metres wide and a flight one, so two flights lie side by side in it.
- `anchors` are spots inside: `BED`, `COUNTER`, `WORK`, `HEARTH` for the people, and the temple's furnishings
  (`ALTAR`, `IDOL`, `BRAZIER`, `PEW`, `OFFERING`, `BANNER`). `facing` counts quarter turns like `turns`: 0 looks to
  x+, 1 to y−, 2 to x−, 3 to y+. A bed faces the side one gets in from; its head is a quarter turn on from there.

- `wings` lists the rectangles an L or T shaped house stands on, each as `x`, `y`, `width`, `depth`. Without it
  the house is its whole `width` by `depth` box. The box is what a plot must hold; the corner the wings leave free
  is the yard. Each wing gets its own pitched roof.

Twenty-eight prefabs ship. Plain ones: cottage, house, townhouse, two shops, two workshops, two inns, two
warehouses, farmhouse, barn, chapel, temple, guildhouse, hall, market hall, hut, small house, longhouse, large
house and manor. L and T shaped ones: L cottage, L house, T house, L workshop and L inn.

## Boot checks

`BuildingPrefabCatalogue` refuses to boot on a prefab that:

- disagrees with worldgen's outline of it (see below),
- uses something that is not a piece, or reaches outside its footprint,
- overlaps itself: two filled cells, or two walls on one border,
- has a piece hanging in the air, by the same stability rule a player's kit is held to,
- has a ground floor open anywhere but its door, or a door that is walled,
- has an anchor off its floors, a bed with no room beside it, or a temple without exactly one altar and one idol.

## The outline in worldgen

Worldgen reads no files, so it keeps only what it needs to fit a plot: each prefab's id, functions, size, storeys
and door, in `civ/BuildingPrefabs`. The zone checks every file against that row at boot. Adding a prefab is
both.

# Setting a prefab down

`Zoning.buildingFor` picks, for each plot, the **largest prefab of the building's function that fits**, the one
with storeys nearest the town's own among equals. A trade with no prefab that fits keeps house in the largest
dwelling that does. Then:

- The prefab is **turned to the world axis nearest the plot's facing**, so its pieces sit on the voxel grid, and
  its origin is set on whole metres.
- It may use its **whole plot**, and the half metre of snapping may spill into the gap between plots.
  `TownStage` refuses a building that overlaps one already placed.
- A farmhouse keeps to the front half of its plot. The barn stands centred behind the yard.

Square buildings fill a plot on an angled street badly. Fitting against the shrunken building box first halved
the server's world, from 1469 buildings to 766, and emptied six hamlets. Against the whole plot it keeps 1434.
`./gradlew :worldgen:town -Pcensus -Pgenesis` prints the count per settlement.

The building feature carries four channels for it: `prefab`, `prefab_turns`, `prefab_origin_x` and
`prefab_origin_y`. Its footprint, door and storeys are the prefab's. Fortifications have no prefab and stay voxels.
`TownStage` is at version 19.

# On the server

`PrefabCells` works a column's cells out from the building features the first time it is asked: each prefab
turned and set at its origin, standing in the voxel its floor surface is in. It remembers a bounded number of
columns. A destroyed building has no cells, and any change to a building's divergence row rebuilds the walk
tables of every chunk it touches.

The structure layer only states the interface, `GeneratedStructureCells`, and the prop layer answers it, which keeps
the layering of the zone's packages.

Because the cells are the same as a player's, everything that reads cells sees the houses: walking and path
searches, line of sight, roof shelter from the weather, and the check that refuses a player piece built into a
house.

# On the client

The client keeps its own copy of the prefabs, `Game/World/Prefabs/prefabs.json`. The server's
`BuildingPrefabCatalogueTest` writes it with `UPDATE_GOLDEN=1` and fails when it is stale. `PrefabCatalogue`
places a prefab with the server's rotation, and its pieces go into the walk cells and the drawing like a
player's.

Every piece has a model, and a player's pieces use the same ones. `tools/client/build_structure_pieces.py` builds them
from a CC0 kit into `Game/World/Prefabs/Pieces/`. A column draws **one multimesh per model**, and all models share one
material: their textures are layers of one texture array.

- **The door stands on the grid.** The double door fills its 2 m piece: 1.56 m clear between the posts, 2.5 m high,
  with both leaves standing open to the inside. It is drawn exactly where the server lets a body through. An unseen
  wall on the same border draws the door shut, which only the intro uses.
- **Walls are closed at the top** and on their ends with a plank, for the storey cut open above the player.
- **Windows** are a variant of the wall model and change no rule. `PrefabCatalogue` puts one in every second wall
  along a side and never next to a corner. A player's walls have none.
- **Corner posts** are not pieces. `WallPosts` puts one wherever walls end or turn, which hides the open joint.

An auction house keeps its click target. `Dev/StructureHarness` shows houses and loose pieces without a server.

## Pitched roofs

The prefab's `roof` names the roof the client draws over it. The flat roof pieces stay where they are: they still
decide walking, line of sight and shelter on server and client alike. Under a pitched roof they are only left out
of the drawing.

| `roof` | Drawn as | Prefabs |
|---|---|---|
| `GABLE` | Two slopes meeting in a ridge along the long side, closed by gable walls in the wall colour | Cottage, house, townhouse, shops, workshops, inns, farmhouse, barn |
| `HIP` | Four slopes; the ridge is shorter than the building by its width | Warehouses, chapel, temple, guildhouse, hall |
| `FLAT` | The roof pieces themselves | Market hall |

`PitchedRoof` builds the roof from the footprint the prefab covers once turned, with the eaves on top of the last
storey. It rises 0.7 m per metre, about 35°, and reaches 0.4 m past the walls, so an eight-metre-wide house carries a
ridge 3.1 m above its eaves: 2.8 m of slope on a 0.3 m seat that lifts it clear of the walls. `RoofShell` dresses it
with rows of tiles, ridge tiles, verge boards and a timbered gable. The roofs of a column are one mesh in the pieces'
shared material, drawn from both sides.

## Seeing inside

The client opens the building the player is in, and only that one. They go in under a roof - a filled cell from head
height up to seven voxels above the feet, the server's shelter rule, which reaches the roof of a two-storey house from
the foot of its stairs - and stay in until they leave the building's ground. A town house's ground is its prefab's
wings (`BuildingFootprint`). A player's building is everything under the roofs and floors that join on to the one
overhead, up to a town house it touches.

What stands over the player's storey dissolves from the ridge down in 0.8 s and comes back from the walls up when they
leave (`BuildingCutaway`). The roofs go pixel by pixel, a wall or floor piece all at once. Two buildings can be on the
move at a time, so one house closes while the next one opens. Rain, snow and sand are left out of the open room and keep
falling around it: `building_cutaway.gdshaderinc` gives the pieces' and the precipitation's shaders the same footprint.

Beds and bodies on a storey that is left out are hidden with it. A bed can only be clicked from inside, on its own
storey.

The camera also leans in, see [Mouse & Camera](/docs/client/ui/mouse-and-camera/#camera).

## Walking between storeys

Pieces have no collider, so `StructurePointer` follows the click's ray through the cells instead and passes the
pieces that are cut away. What it meets decides the walk:

- **A floor** is the goal itself, on its own storey.
- **The stairs** lead to their other end: up for a player below, down for one above, whichever step was clicked.

The click sends the goal with its height. The server walks to that storey when somebody can stand within a voxel of
the height, and keeps the walker's own storey otherwise, as for a click on the map. A walk to another storey searches
18 voxels around both ends, because the stairs may be at the far end of the house. The client does not predict a
way that its own straight line would end on the wrong storey; it waits for the server's.

# Who lives inside

`HouseholdPlacement` reads the anchors through `BuildingAnchors`:

- **Each resident has a bed** of their own in the house, shared round when the household outnumbers the beds. The
  bed is their home: they are spawned there, go there at night, and wander from there by day.
- **The workplace is a counter or a workbench** inside, turned with the building. Two households of one trade in one
  building take its spots in turn. Shops, inns and post offices follow their keeper, so they move inside with them.
- The **doorstep** stays for sheltering from a fight and as the inn's respawn point.

Going to bed costs nothing while nobody is about: the townsperson is taken off the map and remembered in
`IndoorRegistry`. With a player within 24 m they lie down in the bed and sleep the night through instead, so
nobody sees a person vanish.

## Beds

`HouseBeds` stands a `BED` prop on every bed anchor, as part of the chunk's static entities. The bed is one of
Quaternius' models. It goes when its building is destroyed: a site names its building with `buildingId`.

A click on a bed runs its script. A prop kind names one with `script:` in `prop-kinds.yml`, and every prop of that kind
gets it. `BedScript` lays the player down and a second click gets them up, as does walking off. The pose names the bed
(`on_entity_id`), so every client draws the body in it. A resident asleep on a bed's tile is drawn on its mattress.

Nothing keeps two bodies out of one bed yet.

# Adding a prefab

1. Add its row at the end of `BuildingPrefabs.ALL` in worldgen, with the next id.
2. Write its file in `prefabs/`. Boot, or `BuildingPrefabCatalogueTest`, says what is wrong with it.
3. Run `BuildingPrefabCatalogueTest` with `UPDATE_GOLDEN=1` and commit the client's `prefabs.json` with it.
4. Bump `TownStage.version`: a new prefab changes which building stands where. Worlds regenerate.

# Later

- **Materials.** Every house is plaster, timber and red tiles, whatever its wall and roof materials say.
- **Walking on a pitched roof.** The slope is only drawn; anything that walks or lands up there stands on the flat
  roof pieces below it.
- **Windows to look through, and doors that close.** Both need a wall edge with a third state; see
  [Doors, later](/docs/server/world/structure-collision/#doors-later).
- **Breaking one wall of a town house.** Its pieces are not addressable yet, so the building is destroyed whole.
- **Player pieces on town walls.** The stability check does not know generated pieces, so nothing a player builds
  can rest on one.
- **Interior light at night**.
- **Randomised buildings** that emit what a prefab file does.
