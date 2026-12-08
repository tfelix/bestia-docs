---
weight: 700
title: Render Budget
description: Triangle and draw call budgets for new art, and the render optimizations planned for the end of development.
---

This page has two parts. The **budgets** apply now: new models should be made to them, because fixing a model
later costs more than making it right once. The **optimizations** come at the end of development. They are
listed here so they are not lost, with the numbers that motivate them.

All numbers are estimates from reading the code and the asset files (December 2026). None of them was measured
in a running game. Measure before an optimization starts, see [How to measure](#how-to-measure).

# Targets

- **Mid-tier hardware** (for example GTX 1660 or RX 6600): 60 fps.
- **Low-tier hardware** (an integrated GPU, like the Raptor Lake-U laptop the grass bench ran on): playable with
  lower settings.
- **Crowd stress case:** 100 buildings, 50 bestias and 100 masters in view, for example a town market or a guild
  siege. A normal scene has 10 to 20 masters.

# How big things are on screen

The camera orbits 10 to 45 m from the player with a vertical field of view of 50°
(`Game/SpringArmCamera/camera_spring_arm.gd`). This is a Ragnarok-style view, much farther out than an
over-the-shoulder camera, so models can be cheaper than in such games. At 1080p:

| Camera distance | Pixels per metre | 1.8 m master | 1 m sword                 |
| --------------- | ---------------- | ------------ | ------------------------- |
| 10 m (closest)  | ~116             | ~210 px      | ~115 px long, ~10 px wide |
| 20 m (default)  | ~58              | ~105 px      | ~58 px long, ~5 px wide   |
| 45 m (farthest) | ~26              | ~47 px       | ~26 px long, ~2 px wide   |

A triangle that covers only a few pixels wastes GPU work, because the GPU shades pixels in 2 × 2 blocks. Detail
that is smaller than a few pixels at the default zoom is not worth triangles. Put it into the texture instead.

# Every mesh is drawn several times

The sun casts shadows with four cascades, and the Forward+ renderer draws a depth pre-pass before the colour pass.
So an opaque mesh is drawn about **3 to 4 times per frame**: depth, colour, and once per shadow cascade it falls
into. Each material on a mesh is its own draw in each pass. Both triangle counts and draw calls below must be read
with this factor in mind.

# Frame budget

On-screen triangles per frame, before the shadow passes:

| Part                  | Mid tier                                | Low tier         |
| --------------------- | --------------------------------------- | ---------------- |
| **Total**             | ~3-4 M                                  | ~1-1.5 M         |
| Draw calls            | below ~2,000-3,000                      | below ~1,000     |
| Grass                 | 2 M (the current `MaxVisibleTriangles`) | ~0.5 M           |
| Terrain               | ~0.3-0.5 M (not measured)               | same             |
| Trees                 | at most 0.6 M                           | at most 0.3 M    |
| 100 buildings         | ~0.3 M                                  | same             |
| 50 bestias            | 0.1-0.2 M                               | same             |
| 100 masters           | ~0.4 M                                  | ~0.15 M with LOD |
| Effects and particles | ~0.1 M                                  | ~0.05 M          |

Triangles are not the first limit for crowds. **Draw calls and skinning are**, see
[Masters are built from too many meshes](#masters-are-built-from-too-many-meshes).

# Budgets for new art

Triangle counts for the full-detail model. The look is stylized low poly, so the lower end of each range is often
enough.

## Masters

| Part                                | Triangles       | Note                                |
| ----------------------------------- | --------------- | ----------------------------------- |
| **Dressed master, total**           | **3,000-4,500** |                                     |
| Base body (head, torso, arms, legs) | 1,500-2,000     |                                     |
| Head and face                       | 400-600         |                                     |
| Hair                                | 200-600         |                                     |
| Chest armor                         | 600-1,200       | replaces the torso and upper arms   |
| Legs                                | 400-700         | replaces the legs                   |
| Boots, pair                         | 150-300         | replaces the feet                   |
| Gloves, pair                        | 100-250         | replaces the hands                  |
| Helmet                              | 200-500         | attached to a bone                  |
| Shoulders, pair                     | 100-300         | attached to bones                   |
| One-hand weapon                     | 100-300         | only ~5 px wide at the default zoom |
| Two-hand weapon, staff, bow         | 200-500         |                                     |
| Shield, cape                        | 100-300         |                                     |

A master has 23 bones today. Use **one material** per part where possible. Skin and hair tint already come from
shader parameters (`Game/Master/master_parts.gd`), so they do not need their own material.

## Bestias

| Size                                      | Triangles    | Bones    |
| ----------------------------------------- | ------------ | -------- |
| `SMALL` (~35 px tall at the default zoom) | 500-1,200    | 20-40    |
| `MEDIUM`                                  | 1,500-3,000  | 30-50    |
| `BIG`                                     | 3,000-6,000  | 40-80    |
| Boss (Leviathan, Behemoth)                | 8,000-20,000 | up to 80 |

Bosses are rare and few are on screen at once, so they may spend more.

## Props and buildings

| Asset                          | Triangles    | Note                                     |
| ------------------------------ | ------------ | ---------------------------------------- |
| Tree                           | 1,500-3,000  | plus a far stand-in, see [Trees](#trees) |
| Rock                           | 100-500      | the current rocks fit                    |
| Clutter (barrel, crate, fence) | 50-300       |                                          |
| Building piece (wall, roof)    | 50-400       |                                          |
| Small house, all pieces        | 2,000-5,000  |                                          |
| Large building, all pieces     | 5,000-15,000 |                                          |

## Building a tree

Trees are the most common big prop, so these rules apply to every new tree now. They let the
[one-shader tree](#one-shader-for-bark-leaves-and-inner-crown) come later without re-modelling.

**A solid inner crown with leaf cards on it.** The crown is a closed, smooth mesh of about 200 triangles, sitting
about 30 cm inside the leaf cards. The leaf cards lie on it. The inner crown hides the holes between the cards, so a
tree needs fewer cards, and no card has to float far out to close a gap.

- A card's corners stay within about 60 cm of the inner crown. Cards that stick out further read as floating
  leaves. Tilt them toward lying flat on the crown.
- Branches that are fully inside the inner crown are not visible. Leave them out.
- Check the crown from the game camera (about 50° down), from all sides. The top is what the camera sees most.

A test with `CommonTree_1` went from 6,265 to 2,018 triangles this way: 656 bark, 202 inner crown, 580 cards
(1,160 triangles). At the default zoom it is hard to tell apart from the original. It was rendered in Blender only,
not checked in Godot.

**One texture atlas per tree family** (common, pine, ...), with a fixed layout:

| Part            | Where in the atlas             | Size                |
| --------------- | ------------------------------ | ------------------- |
| Leaf cards      | left half                      | 1024 × 1024         |
| Bark colour     | right half                     | 512 × 512 is enough |
| Bark normal map | same place in a second texture | 512 × 512           |
| Inner crown     | a solid patch in the leaf half | a few pixels        |
| Stump end grain | right half, below the bark     | 256 × 256           |

Leave a few pixels of padding between parts, so mipmaps do not bleed. At the default zoom a trunk is about 60-100 px
wide, so the current 2048 × 2048 bark texture is far more than the screen can show.

The shader will tell bark from leaf by which half of the atlas the UV is in. So a model needs no extra vertex data,
but every part must be in its own half.

## Armor replaces body parts, it does not cover them

Split the body into regions: head, torso, arms, hands, legs, feet. An armor piece **replaces** its region and
carries the skin that still shows, for example the neck above a chest piece. Most MMOs work like this. It saves
the hidden body triangles under the armor and avoids skin poking through it.

Rigid items do not need skinning. Helmets, shoulders, weapons, shields and back items hang on a bone and move with
it.

For a cheap and comic look, some armor can be only a texture on the body region, with a few geometry variants for
sleeves, a robe skirt or boot cuffs.

## LOD for new art

Do **not** make LOD models by hand for masters, bestias or props. Make the full model to the budget above and keep
`meshes/generate_lods=true` in the import settings (the default, and set on all current models). Godot then picks
a simpler version by screen size.

Trees are the exception, see [Trees](#trees).

# What the current assets cost

Counted from the `.glb` and `.gltf` files in `bestia-client/src/Game`:

| Asset                               | Triangles                                    | Against the budget         |
| ----------------------------------- | -------------------------------------------- | -------------------------- |
| Trees (`Terrain/Trees`)             | 1,600-6,300, mostly 3,500-6,000, 2 materials | about 2 × over             |
| Stumps                              | 190-280                                      | fine                       |
| Rocks                               | 130-520                                      | fine                       |
| Grass tufts                         | 72 and 130                                   | fine                       |
| Master body parts                   | 832 body, 1,344 arms, 1,152 legs, 718 head   | fine                       |
| Faces                               | 380-570, `Face_10` 1,410                     | `Face_10` over             |
| Hair                                | 330-1,830                                    | `Hair_3` and `Hair_4` over |
| `Gear_NoviceBoots`                  | 2,736                                        | about 10 × over            |
| `Gear_NoviceArmor`                  | 1,976, drawn on top of the body              | over, and layered          |
| `Gear_IronHelmet`, `Gear_IronSword` | 846, 300                                     | helmet over                |
| `Mage.glb`                          | 5,683 in 12 meshes                           | over                       |
| `Bark_NormalTree` (colour + normal) | 2048 × 2048 each, shared by all trees        | about 4 × too big          |

A master in novice gear shows about **10,000-11,000 triangles in about 10 skinned meshes** with up to 3 materials.
Bestias are still placeholder shapes, so they have no cost yet.

# Optimizations for later

In order of expected gain.

## Masters are built from too many meshes

`MasterParts` keeps every part as its own `MeshInstance3D` and shows or hides them. Each visible part is a separate
skinned mesh: it is skinned on its own and drawn on its own in every pass. In the crowd case this is about
100 masters × 10 parts × up to 3 materials × 3-4 passes, which is **several thousand draw calls** for players
alone. The 1.1 M triangles are the smaller problem.

The fix:

1. Armor replaces body regions instead of covering them (see above). This also removes the hidden triangles.
2. When a master's look or gear changes, **merge all skinned parts into one mesh with one material**. They share
   one skeleton, so this is possible. That gives about one draw per pass per master instead of about thirty.
3. A mesh built at runtime has no automatic LODs. Generate them when merging, for example with `ImporterMesh`.
   Check that this works in an exported build, not only in the editor.

Bestias and townsfolk that use more than one mesh get the same treatment.

## Trees

Trees are not batched today. `PropAppearance` gives them scenes, and `StaticEntityRenderer.AddSceneProp` makes
one node per tree. Only ground cover and placeholder props are batched, as one `MultiMesh` per chunk and kind.

How many trees the camera sees, from `VegetationScatter` in worldgen:

- Trees stand on 4 m cells. A 32 × 32 m chunk has 64 cells.
- At most 0.9 of the cells hold a tree (`maxDensity`), and `entityShare = 0.25` of those become real entities.
  That is about **14 trees per chunk** in a dense forest, about 8 m apart.
- The clump factor goes up to about 2, so a clump reaches about **29 trees per chunk**.
- At a shallow camera angle the view reaches 220 m (the shadow distance and the end of the fog). A 16:9 view
  covers about 33,000 m² of ground, so **about 400-450 trees** in a forest.

That is about 2 M triangles and, with 2 materials and about 3 passes per tree, **about 2,500-3,000 draw calls** for
trees alone.

**A multimesh per chunk alone does not help much.** A multimesh needs one mesh, and there are 10 tree models. With
14 trees split over 5 to 10 models, each batch holds only 1.5 to 3 trees.

**Far trees are the problem.** The visible area grows with the square of the distance. Trees within 80 m are only
about (80 / 220)² ≈ 13 % of the trees in view. The other 87 % are a few pixels each.

The plan:

1. **Near ring, up to about 60-80 m:** keep the scenes. Picking, felling, stumps and later animations stay as
   they are. That is about 50-60 trees. Draw them with
   [one shader for bark, leaves and inner crown](#one-shader-for-bark-leaves-and-inner-crown).
2. **Far ring, about 80-220 m:** draw a stand-in (an impostor): crossed quads or an octahedral impostor of about
   4-8 triangles, with all tree models in one texture atlas. All far trees of a chunk then share one mesh, so one
   `MultiMesh` per chunk holds 14-29 trees. About 30 visible far chunks cost about 100 draw calls.
3. **Fade between the rings** with `visibility_range_begin`, `visibility_range_end` and their fade margins, so
   trees do not pop.
4. **Batch several chunks together only if a measurement asks for it**, for example 2 × 2 chunks per multimesh.
   A bigger batch makes felling and streaming updates cost more. Removing one instance already works by moving it
   to zero scale (`StaticEntityRenderer`).

Expected result: about 400-500 tree draw calls instead of about 3,000, and about 0.3 M tree triangles instead of
about 2 M.

Godot picks the LOD of a `MultiMeshInstance3D` once for the whole batch, from its bounding box. For a 32 m chunk
seen from up to 220 m this is fine.

### One shader for bark, leaves and inner crown

Today a tree has two materials, and they differ in every way:

|              | Bark                                                   | Leaves                                                            |
| ------------ | ------------------------------------------------------ | ----------------------------------------------------------------- |
| Material     | imported glTF `StandardMaterial3D`                     | `tree_leaves.gdshader` (`leaves_common.tres`, `leaves_pine.tres`) |
| Textures     | 2048² colour + 2048² normal map                        | leaf mask                                                         |
| Render state | opaque, back faces culled                              | alpha scissor, `cull_disabled`                                    |
| Normals      | real normals + normal map                              | bent 85 % toward the crown shape                                  |
| Weather      | gets a `WeatherOverlay`, one more draw in rain or snow | done in the shader                                                |

The comic look comes from the shader code (bent crown normals, the dark-to-light crown colours, wrap lighting), not
from having two materials. So one `tree.gdshader` can draw all parts:

- **The UV picks the part.** Left half of the atlas is leaf, right half is bark, see
  [Building a tree](#building-a-tree). Neighbouring pixels almost always take the same branch, so it is cheap.
- **Leaf:** crown normals, crown colours, cut-out and sway, as today.
- **Bark:** its own normals and normal map, and the same sway weighted by height, so the trunk top moves with the
  crown.
- **Inner crown:** the leaf path on the solid patch. It shades exactly like the cards, so it does not look like
  smooth plastic where it shows.
- **Weather:** `weather_cover.gdshaderinc` for the bark too. Trees then need no `WeatherOverlay`.

The cost: bark pixels run through the cut-out path and lose back-face culling, because one material has one render
state. The trunk is a small part of a tree on screen, so this should cost less than the draws it saves. Measure it.

**Shadows decide how many meshes a tree has.** Godot switches shadow casting per mesh node, not per material. Leaf
cards in a shadow pass must read their texture for every pixel, in every cascade. The inner crown is solid and can
cast the tree's shadow instead. The shadow edge gets softer, which is hardly visible at this camera height.

| Setup                                                                        | Draws per tree, about (depth + colour + 2 shadow cascades) |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------- |
| Today: 2 materials, both cast shadows                                        | ~8, every leaf draw cut-out                                |
| 1 material, 1 mesh                                                           | ~4, but the whole shadow pass is cut-out                   |
| **1 material, 2 meshes:** cards (no shadow) + trunk and inner crown (shadow) | **~5, and the shadow pass is opaque**                      |

Use the last one. Trees are scenes, so the second mesh is one more node per tree.

### Texture atlases

**One atlas per tree family is enough for the near ring.** An atlas does not merge draws: Godot draws each
different mesh on its own, even with a shared material. All trees using the same shader already avoids switching
shader programs. Only the bound texture changes between families, which is cheap. An atlas of all trees would only
add work: each new species changes it, and the per-family crown colours (`crown_low`, `colour_low`, ...) would have
to move into per-instance data.

**The far ring needs one atlas of all species.** Its point is one `MultiMesh` per chunk for every far tree, of any
species, and a `MultiMesh` has one mesh and one texture. Impostors are a few pixels each, so one 2048 × 2048 atlas
holds many species. Generate it from the finished trees.

If one material for all near trees is ever wanted, use a `Texture2DArray` with one layer per family rather than one
big atlas. Adding a family is then adding a layer, and nothing bleeds between families.

## Grass on low-tier hardware

The grass budget is 2 M counted triangles (`TerrainGrass.MaxVisibleTriangles`). Godot's automatic mesh LOD draws
fewer than that, so judge the grass by frame time, not by the counted number. A low graphics setting should lower
the budget to about 0.5 M.

## Shadows

Every shadow cascade draws its casters again. Things to try when shadows show up in a profile:

- Leaf cards do not cast shadows; the solid inner crown does, see
  [One shader for bark, leaves and inner crown](#one-shader-for-bark-leaves-and-inner-crown).
- Far tree stand-ins and small clutter do not cast shadows, or only in the far cascades.
- Import with `meshes/generate_shadow_meshes=true`, so shadow passes draw a vertex-only copy of the mesh.
- A lower graphics setting uses fewer cascades or a smaller shadow atlas. Do not just lower
  `directional_shadow_max_distance`: `Game/Environment/environment.gd` explains why that makes the shadows near the
  player worse.

# How to measure

Before an optimization, measure the scene it is for. After it, measure again.

- **Draw calls and triangles:** `Performance.RenderTotalDrawCallsInFrame` and
  `Performance.RenderTotalPrimitivesInFrame`, or the debugger's monitors in the editor.
- **Frame time:** the F8 readout of the grass bench (`Dev/GrassBench`). On the iGPU laptop, frame times swing by
  5-8 ms between runs, so compare runs on the same machine and only relative to each other.
- **Scenes worth a bench:**
  - A crowd: 100 masters in mixed gear and 50 bestias in a town, at the farthest zoom.
  - A dense forest at a shallow camera angle, looking far.
  - The grass at its default density.
