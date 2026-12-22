---
weight: 225
title: World Detail
description: What the client draws on and beside the chunk mesh - marks on the ground, footprints and ground fire, grass and trees, water and shore, buildings, props and points of interest.
---

[Terrain](/docs/client/world/terrain/) covers the chunk mesh: the voxels, their streaming and their colliders. This
page covers what is drawn on top of it and beside it. Most of it arrives with the chunk, per column, and leaves with
it: when a chunk drops out of the manifest, every node that belongs to it is removed with it.

# Marks on the ground

The ground remembers what happened on it. There are five kinds of lasting mark (`Game/World/GroundLayer.cs`, the mirror
of the server's `GroundLayer`): **scorched**, **worn**, **bloodied**, **disturbed** and **corrupted**. Each is a
level per square metre.

They reach the screen through two textures that the terrain shader samples by world position, so a mark never costs a
remesh:

- `GroundMarkTexture.cs`: one texel per square metre, one channel per layer. It covers more ground than the view can
  ever show and wraps around, so walking scrolls through it instead of re-uploading it. It is uploaded at most once
  a frame.
- `GroundDisturbanceTexture.cs`: sixteen texels per metre over a smaller area near the camera, as a height field.
  This is where a footprint gets its outline; at one texel per metre a print would be a stain.

`ClientGroundMarks.cs` owns the records. The client lays footprints, wear and blood **itself**, from what it sees
walk and die, so a print appears under the foot instead of a round trip later. The server's snapshots
(`ChunkGroundLayersSMSG`, `ChunkGroundStampsSMSG`) then replace what the client derived. Nothing is laid until
`GroundMarkRulesSMSG` has said how much each footfall wears which block: a client guessing at the numbers would draw
marks that disagree with the server's. `GroundFootfall.cs` derives a print's heading and shape exactly as the server
does, so a local print and the server's are recognised as the same one; when they disagree, every print shows twice,
and the drift log counts it. Scorch is never derived; it is kept as the server sent it.

Prints age on their own clock, which runs faster while snow falls, so fresh snow covers old tracks.

## Ground fire

`ChunkGroundOverlaySMSG` says which cells of a column are burning now. The shaders need to know when a cell caught
fire and when it went out, so `ClientGroundFire.cs` records those times when a cell's bit sets and clears, on
`GroundFireClock.cs`. A cell that has gone out is kept a little longer, so its flames can fade and its grass can burn
down. `GroundFlames.cs` draws the flames as one multimesh per column, `GroundSmoke.cs` the smoke and sparks as a
pair of particle systems per column. The scar left behind is the scorched layer above.

# Grass

`TerrainGrass.cs` scatters decorative grass over ground that is drawn as grass. It is purely visual: no ids, no
collision, nothing on the server.

Distant grass keeps its shape. `GrassBlades.cs` makes cheaper tufts by removing whole blades from the one tuft model,
and `GrassLod.cs` decides how many blades a cell keeps as distance grows. Every remaining blade is in the place and at
the size it was, so the silhouette of the field does not change. Past the last level the terrain shader paints the
grass onto the ground itself.

Herbs, shrubs and reeds look like grass but are something else: server entities with ids, health and a `collect`
block, drawn as static entities (below).

# Static entities: trees, ground cover, crystals

`ChunkStaticEntitiesSMSG` lists a column's props: trees, ground cover, mana crystals and wound spires, stones,
village fixtures such as fences, wells and signposts, crafting stations, shrines, points of interest, and more than a
hundred other kinds. `StaticEntityRenderer.cs` draws them in per-chunk
`MultiMesh` batches, one shared material per kind. `PropAppearance.cs` is the table of how each server
`StaticEntityKind` is drawn; its order must match `StaticEntityKind.kt`, and a new kind needs a client release
because the client cannot invent a look for it.

A single prop can change on its own: `StaticEntityRemovedSMSG` removes a felled tree or a picked herb. A removed tree
comes back as a stump and grows through a sapling and a young tree (`GrowthStage` in the message), each with its
reduced height. `PropVisualBuilder.cs` builds the art for one lone prop that needs its own material, for example to
fade out.

Points of interest (`Game/World/Poi/`) are hand-made scenes: lost grave, standing stones, broken obelisk, waystone,
petrified tree and sunken idol. `PropAppearance` names their scene instead of a mesh.

# Water and shore

Water and lava are meshed by the same mesher as the ground, as separate surfaces of the chunk, and drawn with their
own material (`TerrainRenderer.WaterMaterial`, normally `Shader/water.tres`). `water.gdshader` reads the scene behind
the surface: the bed shows through shallow water, deep water absorbs it, and the surface reflects the opaque scene. It
is two-sided, so a swimming player sees it from below. Under heavy overcast it turns grey-green.

On a shallow coast the voxel grid would draw the waterline as a notched zig-zag. `Mesh/ShoreField.cs` computes the
shore as a smooth curve per chunk instead, and the mesher shapes the ground to it: the beach dips clearly under the
water along the curve, and the water runs on under the land.

# Buildings

Buildings are chunk data, not entities (see [Structure Collision](/docs/server/world/structure-collision/) and
[Building Prefabs](/docs/server/world/building-prefabs/)). `ChunkStructuresSMSG` carries a column's pieces and prefab
placements; `StructureDeltaSMSG` carries a change to them. `ChunkStreamManager.cs` takes both:

- A **prefab placement** arrives as one line, a prefab id with origin, floor and turns.
  `Prefabs/PrefabCatalogue.cs` expands it into its pieces from `Prefabs/prefabs.json`, the client's copy of the
  server's catalogue, which the server's `BuildingPrefabCatalogueTest` writes. `Prefabs/PitchedRoof.cs` builds the
  roof.
- A **piece** is drawn by `StructurePieceVisual.cs` as exactly the cells it blocks: a box for a filled cell and a
  thin panel for a wall. This is a placeholder until pieces have models, but an honest one, because it is what the
  server and `Mesh/WalkRules.cs` walk by.

`BuildingPlaces.cs` is the client's copy of the server's placement rules, so a building kit's ghost shows a refusal
before the click. The server still decides; both copies are checked against the same golden file.

# Senses

Some skills show the world rather than change it. `OreSonar.cs` lights up ore and gem blocks within a radius through
the rock; the skill is passive and the server sends nothing for it, because the client already holds every block.
`TreasureShimmerSMSG` puts a faint shimmer over caches that Treasure Sense found, for the caster only.
