---
weight: 343
title: Town Layout
description: "How the world generator lays out a town: one street system from quarter edges, main streets to an open market square, plots that face the street, houses on the world grid, bridges, fields with tracks - and the generators and papers the design is taken from."
---

A town is laid out by the `towns` stage of [World Generation](/docs/server/world/world-generation/). Its houses are
[prefabs](/docs/server/world/building-prefabs/) set square to the world. This page says what a town should look
like, which rules get it there, and where the rules come from.

# Goals

- No small street loops and no dead ends without a reason.
- Few, wide main streets. Every way out of town leads somewhere.
- An open market square, with room around it for the market hall (the auction house), the temple, the hall and
  the post office.
- Houses face their street and keep some space between them for a garden or a fence.
- Houses stand on the world grid. A house may be L or T shaped, but it is still made of grid cells so it can be
  placed as props.
- Bridges where townsfolk need to cross a river.
- Fields are mostly rectangles on the grid, of many sizes, with tracks between them and lanes to the town.
- Density varies: tight rows in a slum or a craft street, loose plots in a rich quarter.

# Why the old layout fell short

The reference is Watabou's Medieval Fantasy City Generator. Its towns read well because of four rules. The old
layout broke each one.

| Rule in the reference | Old layout |
|---|---|
| One street system: streets are only the edges of the quarters, and short edges are merged away first. | Two systems on top of each other: quarter edges and a freely grown network. This made stubs, slivers and tiny loops. |
| A main street is the shortest path from a gate to the market square. So there are few, and none ends blind. | Main streets were whatever the grown network produced. Streets stopped at the town edge. |
| The market quarter builds nothing. It is the square. | The market quarter was cut into plots and about half were left empty at random. |
| A plot that does not touch its block's edge is removed and becomes a courtyard. Houses grow as cell shapes from the street side. | Plots followed their own longest side, and inner plots were kept. Every house was one rectangle. |

# Steps

1. **One street system and an open square.** Quarters cover the whole built area of a town or city. Short edges
   and near-junctions are merged, and a junction sharper than about 30° is refused. Main streets are the shortest
   paths from each approach road to the square. The central quarter stays open.
2. **Places for important buildings.** Large plots on the square are reserved before any housing. The market hall
   (the auction house), the temples, the halls and the inns are placed first. Each takes the best plot it really
   stands on: level, dry and clear of roads. Where no plot is large enough, two neighbours are joined. The post
   office and the bestia center each get a hall, so every village has both.
3. **Plots that face the street.** A block is cut into a ring of plots along its streets; the inside is yards.
   Frontage, depth, side gap and setback are set per quarter.
4. **Grid-shaped houses.** A house is a prefab of 2 m pieces. An L or a T plan is two rectangles, its wings; the
   corner they leave free is the yard. About three plots in ten that can hold such a house get one. Dwellings,
   shops and workshops come in every size their plot holds, from a 6 m hut to a manor, and about one plot in
   eight is two joined, for a larger house.
5. **Bridges in town.** Every main street that meets the river gets one, and lanes add more so no long stretch of
   river in town is without a crossing.
6. **Fields.** Fields lie on one or two sides of a town, the most level and open ones, not all round it. The
   ground is cut into uneven rectangles on the grid, so hardly two fields are the same size, and now and then one
   has a corner cut off. A field never stands alone, and slivers beside a road or a wood are dropped. Tracks run
   between the fields and join the town's streets. No tree grows on a field.
7. **Ways out of town.** A street that reaches the edge continues as a lane or trail to a real target, or is cut
   back to its last junction.

Villages and hamlets keep their roadside layout and take steps 3, 4, 6 and 7.

# Sources

What each source gave the design.

**Watabou, Medieval Fantasy City Generator** - the four rules above, the block cut, the cell-grown house shapes,
the bridge rule and the field cut.

- [TownGeneratorOS](https://github.com/watabou/TownGeneratorOS/tree/master/Source/com/watabou/towngenerator), the
  open 2017 version: patches on a spiral, streets by shortest path over patch edges, `createAlleys`.
- [Current generator script](https://watabou.github.io/city-generator/mfcg.js): blocks, lots that must touch the
  block edge, cell-grid building plans, canals and bridges, farm fields.
- [Devlog](https://watabou.itch.io/medieval-fantasy-city-generator/devlog): which version changed what.

**Street networks**

- Parish and Müller, [Procedural Modeling of Cities](https://cgl.ethz.ch/Downloads/Publications/Papers/2001/p_Par01.pdf)
  (2001): street growth with snapping. This is what the old grown network did; it has no rule against sharp
  junctions.
- t-mw, [Procedural City Generation](https://www.tmwhere.com/city_generation.html): the same idea as a priority
  queue, with a 30° minimum junction angle.
- Chen et al., [Interactive Procedural Street Modeling](https://web.engr.oregonstate.edu/~zhange/images/street_sig08.pdf)
  (2008): streets traced through a tensor field. Clean, but too regular for an old town core.
- Kelly and McCabe, [Citygen](http://www.citygen.net/files/citygen_gdtw07.pdf) (2007): main roads first, then
  fill each enclosed cell.
- Emilien et al., [Procedural Generation of Villages on Arbitrary Terrains](https://perso.liris.cnrs.fr/egalin/Articles/2012-villages.pdf)
  (2012): roads as cheapest paths that prefer to re-use existing roads.

**Plots**

- [CityEngine block parameters](https://doc.arcgis.com/en/cityengine/2019.1/help/help-layers-block-parameters.htm),
  after Vanegas et al. 2012: a ring of street-facing plots with an open inside, and a recursive cut that keeps
  street access.
- [Burgage](https://en.wikipedia.org/wiki/Burgage): the house stands on the street, the garden lies behind.

**Fields**

- [Open-field system](https://en.wikipedia.org/wiki/Open-field_system),
  [Ridge and furrow](https://en.wikipedia.org/wiki/Ridge_and_furrow): blocks of parallel strips, with headlands as
  access. No published generator makes these; the field cut here is our own, close to Watabou's.
