---
weight: 225
title: Blood Stains
description: How the client draws the blood of a death, and an editor to tune how it looks.
---

Where something dies, blood stays on the ground, so a fight can still be seen hours later. The server keeps how
much blood lies on each square metre. The client draws a stain for each death: a pool with spatter that is painted
onto the ground and the grass, and never onto the characters standing in it.

# Editor

Click on the ground to kill something there. Drag to turn the camera.

{{< blood-editor >}}

# Bring a look into the game

1. Press **Copy values**.
2. Open `Game/World/Blood/blood_look.tres` in a text editor and replace the lines below the `script` line. Or open
   it in Godot and type the values into the inspector, which has the same names.
3. Start the client. It paints the stains from these values, so there is no texture to export.

# What the values do

| Value      | Effect                                                                             |
| ---------- | ---------------------------------------------------------------------------------- |
| Masks      | The kind of splat the pool is stamped from.                                        |
| Size       | Width of the main pool. The spatter reaches further.                               |
| Spread     | How far out the smaller pools and drops land.                                      |
| Spray      | How much of the spatter flies one way: `0` is a ring all around, `1` a single jet. |
| Layers     | Number of smaller pools around the main one.                                       |
| Drops      | Number of drops.                                                                   |
| Soft       | How soft the edge is.                                                              |
| Fresh, Dry | The colour when it is spilled, and the colour it dries to.                         |
| Core       | How much darker fresh blood is where it is deep.                                   |
| Rim        | How dark the edge is. It shows more once the blood is dry.                         |
| Opacity    | How much of the ground is covered.                                                 |
| Gloss      | How much fresh blood shines. Dry blood never does.                                 |
| Blades     | How strongly the blood colours the grass standing in it.                           |
| Flat       | How far the grass in it lies down.                                                 |

# How it works

- **Four shapes.** The client paints four different stains and turns each one its own way. Every client picks the
  same shape and turn for the same place, so all players see the same stain.
- **Ageing.** Blood can be seen for about 32 real hours. It dries first, loses its shine, and then wears away in patches.
- **Deaths nobody saw.** A player who arrives later gets the blood levels from the server. The client places a stain
  where the level is highest.
- **Limits.** At most 40 stains are drawn, up to 70 m from the camera, and at most four on one spot.

The editor imitates the game's light and grass, so colours can look slightly different in the client.

_The splat shapes come from [Kenney's Splat Pack](https://kenney-assets.itch.io/splat-pack) (CC0). The soil texture in
the editor is from [Stylized Grass and Dirt](https://juliovii.itch.io/ftpgrass-dirt) by Julio Sillet (CC-BY), the blade
of grass from the [Stylized Grass Shader](https://stayathomedev.itch.io/stylized-grass-shader) by StayAtHomeDev (MIT)._
