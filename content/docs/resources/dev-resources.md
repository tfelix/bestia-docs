---
weight: 910
title: Development Resources
description: The look of the game and where its assets come from, and the papers, talks and articles the designs on these pages build on.
---

# Look and Feel

Bestia is stylized and low poly: readable shapes and flat, slightly hand-painted colours rather than photo realism.
That ages better and lets a small team, or one person with free asset packs, fill a world. The camera sits far out
(10 to 45 m), so a model needs few triangles; the [Render Budget](/docs/client/world/render-budget/) sets the numbers new
art is made to.

## Fonts

| Font | Used for | Licence |
| ---- | -------- | ------- |
| [Open Sans](https://fonts.google.com/specimen/Open+Sans) SemiBold | The whole client UI | SIL OFL 1.1 |
| [Lilita One](https://fonts.google.com/specimen/Lilita+One) | Damage numbers | SIL OFL 1.1 |

The Bestia logo is set in [Long Shot](https://www.dafont.com/long-shot.font).

# Assets

{{< alert context="warning" text="Bestia and its assets are released under free licences, so a new asset's licence must allow bundling and sharing it. [CC0](https://creativecommons.org/publicdomain/zero/1.0/) or public domain is preferred, CC-BY and MIT are fine. Every third-party asset gets an entry in the client's `CREDITS.txt` (title, author, source, licence)." />}}

What the client uses today, and where more of the same comes from:

- [Quaternius](https://quaternius.com) - CC0 low poly models; the trees, rocks and pebbles come from the Stylized
  Nature MegaKit.
- [KayKit by Kay Lousberg](https://kaylousberg.itch.io/) - CC0 characters and props; the masters are built from the
  Adventurers pack.
- [Kenney](https://kenney.nl/assets) - CC0 assets of every kind; the mouse cursors are Kenney's.
- [Tabler Icons](https://tabler.io/icons) - MIT line icons for the UI buttons.
- [Game-icons.net](https://game-icons.net/) - CC BY 3.0 icons, a good match for skills and items.
- [itch.io game assets](https://itch.io/game-assets) - many free and cheap packs; check each licence.
- [Stylized Grass Shader](https://stayathomedev.itch.io/stylized-grass-shader) by StayAtHomeDev (MIT) - the base of the
  client's grass.

# Papers and Talks

Work the designs on these pages draw from. Each entry names the page that uses it.

## Quests and Narrative

- E. S. de Lima, B. Feijó, A. L. Furtado (2022):
  [Procedural generation of branching quests for games](https://doi.org/10.1016/j.entcom.2022.100491).
  Quests as plans of steps with conditions, a motif and a tension arc, whose endings start the next quest. The basis
  of the [Quest Manager](/docs/server/quests/quest-manager/), without its genetic search.
- V. Prins, J. Prins, M. Preuss, M. Gómez-Maureira (2023):
  [StoryWorld: Procedural Quest Generation Rooted in Variety & Believability](https://doi.org/10.1145/3582437.3587181).
  A quest comes from a real event and a need and leaves a lasting change; also used by the
  [Quest Manager](/docs/server/quests/quest-manager/).
- R. Cardona-Rivera, C. Martens (GDC 2017):
  [Procedural Narrative Generation](http://www.gdcvault.com/play/1024143/Procedural-Narrative). An overview of
  planners, simulations and grammars for generated stories.
- S. G. Ware, R. M. Young (2014): [Glaive](https://nil.cs.uno.edu/projects/glaive/), a narrative planner where
  characters act on their own intentions and come into conflict.
- [Procedural Puzzles and Plot Generation](http://pcg.wikidot.com/pcg-algorithm:procedural-puzzles-and-plot-generation)
  on the PCG Wiki - a collection of approaches.

## Economy

- S. Hogan-Hennessy, P. Xenopoulos, C. Silva (2022):
  [Market Interventions in a Large-Scale Virtual Economy](https://arxiv.org/abs/2210.07970). Measured effects of a
  transaction tax and an item sink in Old School RuneScape; why the [Economy Simulation](/docs/server/simulation/economy/)
  measures before it tunes.
- R. Koster: [The evolution of UO's economy](https://www.raphkoster.com/games/snippets/the-evolution-of-uos-economy/)
  and [AGC: MMO economies](https://www.raphkoster.com/2006/09/07/agc-mmo-economies/) - why a closed NPC economy
  failed, and why faucets outrun fixed drains.
- Wurm Online: [Money distribution](https://www.wurmonline.com/2013/09/20/money-distribution/) - a king's coffers that
  pay NPC traders, the model for the [Money Supply](/docs/server/simulation/money-supply/).
- [Balancing the Economy for Albion Online](https://www.youtube.com/watch?v=aX8f1lE09uY) (talk) - a player-driven
  economy where everything is crafted.

## World Generation

- M. O'Leary: [Terrain Map Generation](http://mewo2.com/notes/terrain/) with its
  [reference implementation](https://github.com/mewo2/terrain) - erosion and rivers on an irregular mesh, an early
  inspiration for the [world generator](/docs/server/world/world-generation/).
- [Surface Nets](https://en.wikipedia.org/wiki/Marching_cubes#Related_algorithms) - the smooth voxel meshing of the
  [client's terrain](/docs/client/world/terrain/).

## Creatures and Balancing

- [Designing Monsters](https://www.a5e.tools/node/995), [Base stats](https://bulbapedia.bulbagarden.net/wiki/Base_stat),
  the [Warhammer Online design diaries](https://gamebanshee.com/kpuw4) and the
  [GDC 2011 talk on RPG math](https://www.engadget.com/2011-10-12-gdc-austin-2011-kingsisles-sara-jensen-schubert-talks-rpg-math.html) -
  the prior art of [Bestia Design](/docs/mechanics/bestias/bestia-design/#prior-art).
