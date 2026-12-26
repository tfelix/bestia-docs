---
weight: 160
title: Development Scenes
description: The harness scenes under Dev/ that show one part of the client without a server, how to run them interactively or for a single screenshot, and the in-game render debug panel.
---

Most of the client only shows something once a server has sent a world. The scenes under `clients/godot/src/Dev/`
stage one thing each, with made-up data, so it can be tuned or checked without a server. None of them is part of the
game flow.

# Running one

Each harness says how to run it at the top of its script. There are two ways:

- **Interactive**: open the scene in the editor and press F6, or run it from a shell:

  ```shell
  godot --path clients/godot/src res://Dev/ArrowHarness/ArrowHarness.tscn
  ```

- **One screenshot, then quit**: pass `--out` after `--`. Most harnesses accept further options there, such as
  `--pose=` or `--shots=`.

  ```shell
  godot --path clients/godot/src --resolution 1280x800 res://Dev/CardFaceHarness/CardFaceHarness.tscn -- --out=/tmp/cards.png
  ```

Screenshots need a real window: the headless renderer draws nothing. On Linux that means `DISPLAY=:0` in front.

# The harnesses

| Scene                   | What it stages                                                                                   |
| ----------------------- | ------------------------------------------------------------------------------------------------ |
| `ArrowHarness`          | Arrows shot between two placeholder bestias, to judge the tracer's size, arc and speed           |
| `BoosterOpeningHarness` | Booster packs opened one after another, every second one with an Ultra Rare card                 |
| `CardBoardHarness`      | The card board with a made-up match; `--pose=guarding` and `--pose=ended` for other moments      |
| `CardChallengeHarness`  | A card match challenge in the invitation tray and the deck picker                                |
| `CardFaceHarness`       | Card faces of every kind and element, with a hover preview                                        |
| `DeckBuilderHarness`    | The deck builder with an owned deck and a draft that breaks the rules                            |
| `EntityFxHarness`       | A master and a bestia with a panel to play, scrub and hand-drive every [entity effect](/docs/client/world/entity-effects/) knob, weather switchable |
| `GrassBench`            | A meadow with the shipping terrain and grass, to measure what the grass costs                    |
| `LightingCompare`       | Every tree model under the game's light, with groups of light settings swapped out               |
| `PlaceholderHarness`    | One placeholder bestia per shape next to the Deathbringer, to see species without art tell apart |
| `SkyHarness`            | The sky at fixed hours and weathers, from a sky camera and the game camera's angle               |
| `StructureHarness`      | Town buildings and loose building pieces, with the cells a door lets a body through marked        |
| `TerrainTestbed`        | A patch of terrain with every texture slot, meshed in the editor, to tune the terrain shader     |
| `TreeStageHarness`      | Every tree model at each growth stage: stump, sapling, young, grown                              |
| `WaterHarness`          | A pond with rocks under fixed weathers, to judge the water shader                                |
| `WorldEndHarness`       | The world end overlay over a master and a bestia, with a made-up summary of either ending        |

`TerrainTestbed` and `GrassBench` run the shipping mesher and material, not stand-ins. The testbed has its own copy of
the terrain material, and its **Copy tuning to terrain.tres** button in the inspector moves the artist-facing numbers onto
`Game/World/Shader/terrain.tres`; textures are never copied.

# The render debug panel

`Dev/RenderDebug` is not a harness but a panel inside `Game.tscn`. **F1** opens it in the running game. It has
switches for everything that can make a shadow flicker while the camera moves (SDFGI and its screen-space passes, the
sun's cascade blending, the grass level of detail, the cloud shadow decals) and a frame-time readout with the .NET
runtime's own counters (`ManagedStats.cs`). Switching one off at a time shows which one causes a flicker, without a
restart or a rebuild. See [Render Budget](/docs/client/world/render-budget/) for what to measure.

# Adding a harness

Put the scene and its script in a new folder under `Dev/`. Start the script with a comment that says what the scene
shows and the exact command lines to run it, as the existing ones do, and build the made-up server data in the script
rather than reaching for a running zone.
