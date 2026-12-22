---
title: World Exploration
weight: 1100
aliases: ["/docs/mechanics/map/"]
description: Explains how players explore and map the game world, including cartography mechanics, difficulty factors, and how explored maps are stored and rendered.
---

Most of **Bestia**'s world is generated automatically, but very little of it starts explored. That gap is the point:
charting new territory is how players uncover unique resources, stumble on new items, and piece together the stories
behind how those items came to be.

{{< alert context="info" text="This page covers the player-facing exploration and mapping loop. For how the underlying terrain, biomes and navigation graph are generated in the first place, see the server-side [World Generation](/docs/server/world/world-generation/) page." />}}

A charted map isn't just a picture of the world. Three things need charted ground:

1. **Spells aimed at a spot on the map.** [Scry](/docs/mechanics/master/scholar-tree/#skill-scry) can only look at
   a spot your charts show. Senses that only point somewhere, such as
   [Resource Sense](/docs/mechanics/master/survival-tree/#skill-resource-sense), point at the nearest find whether
   its ground is charted or not.
2. **Routes planned on the map.** Every stop you set on the map, in the game or in the
   [web client](/docs/mechanics/web-client/), and every stop of a saved route has to lie on ground your charts
   show. The way between two stops may cross uncharted ground. Walking by hand needs no chart: clicking the ground
   in front of you always works, so you can walk out of your charts, one click at a time.
3. **World events.** [Public world events](/docs/mechanics/world/questing/#world-events) show on your map only where
   your charts show the ground.

Prospecting and mining work everywhere, charted or not.

Charts are items, so they can be traded, merged and copied. See [Merging and Copying Charts](#merging-and-copying-charts).

To generate the visuals of the player map, **Bestia** uses the algorithm described in
[Terrain Map Generation](http://mewo2.com/notes/terrain/) and its
[reference implementation on GitHub](https://github.com/mewo2/terrain).

# Cartography

New ground is charted at a **theodolite**, a sighting scope on a tripod. A master places a {{< item "theodolite_kit" >}} on open
ground like a workbench. Each theodolite belongs to the master who placed it and runs one survey at a time.

1. Stand next to your own idle theodolite and use [Cartography](/docs/mechanics/master/survival-tree/#skill-cartography).
   Pick how wide to survey. Each try spends one {{< item "chart_blank" >}} and one Ink.
2. A needle game opens. The needle swings across a half circle, and you stop it inside a green arc, once in each of
   three rounds. A miss in any round fails the survey; the paper and ink are gone, and you may try again at once.
3. A won game starts **10 minutes of work** at the theodolite. The work only goes on while you, or one of your own
   bestias, stand at it. Leave a bestia there and walk away if you like.
4. When the work is done, use the theodolite to collect the chart: a disc of the chosen size around the theodolite.

There are three sizes. Each one has a base difficulty and needs a Cartography level:

{{< table >}}

| Range | Difficulty | Cartography |
| ----- | ---------- | ----------- |
| 1km   | 30         | Lv. 1       |
| 3km   | 50         | Lv. 3       |
| 5km   | 80         | Lv. 5       |

{{< /table >}}

The difficulty `d` then changes:

- For every km from land you have already charted, difficulty increases by `10`.
- For every 1% of [mana density](/docs/mechanics/world/environment/#mana-concentration) at the theodolite,
  difficulty increases by `0.5`.
- Every level of [Cartography](/docs/mechanics/master/survival-tree/#skill-cartography) reduces difficulty by `10`.

`d` sets the needle game. At `d = 0` the needle takes 2.4 s for a full swing and the arc is 40° wide. At `d = 120`
and above it takes 0.7 s and the arc is 6° wide. Values in between scale evenly.

The [web client](/docs/mechanics/web-client/#charting-from-the-app) can start a survey at your theodolites
and play the needle game too.

# Explored World Map

<figure class="figure d-block my-4">
  <a href="/images/artwork/world-map.jpg"><img class="figure-img img-fluid rounded" src="/images/artwork/world-map.jpg" alt="Concept art: the world at dusk" loading="lazy"></a>
  <figcaption class="figure-caption">The world at dusk</figcaption>
</figure>

A map is an item. Each **chart** records the ground it covers as a grid of 64 m cells, and what a player sees on their
map is everything covered by all the charts they carry. Charts come from surveying with
[Cartography](/docs/mechanics/master/survival-tree/#skill-cartography), and every new master starts with a chart of the 5 km around
their home. The explored area belongs to the chart, not to the player, so a chart that is traded, dropped or looted
takes its ground with it.

The server draws a single base map of the whole world, and each player's map is cut out of it:

1. Ground no chart covers is never sent, not even as an empty picture, so nothing about it reaches the client.
2. Ground that is fully charted is the same picture for everyone and can be cached for good.
3. At the edge of a chart, the map fades out over the last 160 m instead of stopping at a hard line.

## Merging and Copying Charts

**Merging** joins two charts into one. Anyone can do it, no skill needed. Use a chart in the inventory: a window
opens with a slot for a second chart. Drag a chart into the slot, or pick one from the list, and press Merge. After
a 3 s cast both charts are used up and you hold one new chart that shows the ground of both. Moving or being hit
during the cast stops it, and nothing is lost.

**Copying** makes a second chart of the same ground on empty paper, so a chart can be sold without giving up what
it shows. It needs [Copy Chart](/docs/mechanics/master/survival-tree/#skill-copy-chart), which every master learns by
itself on reaching Cartography Lv. 2. The skill asks which chart to copy, takes a 5 s cast and spends one
{{< item "chart_blank" >}} and one Ink.

The [web client](/docs/mechanics/web-client/#the-charthouse) merges and copies too, by the same rules but
without a cast, because your master may not be in the world.

## What a Map Shows

On charted ground a map shows the terrain, water, roads, settlements, ruins and landmarks, each labelled with its
name. Zoomed out, the name of each region you have charted some of is lettered across it, on land and at sea.

Every kind of landmark has its own symbol. Where two would cover each other only the more important one is drawn; the
other appears once you zoom in. The legend switches them on and off in four groups: **buildings** (forts, monasteries,
lighthouses, roadside inns, mines, monuments), **shrines and curiosities**, **ruins and graves**, and **natural
dangers**.

Close in, at the scale of a town's streets, a map also marks the **services**: the places where a player can actually
get something done.

| Service    | What it marks                                                              |
| ---------- | -------------------------------------------------------------------------- |
| Merchant   | A shop with someone behind the counter: the general store, a baker, a miller |
| Market     | A town's market building                                                   |
| Inn        | An inn inside a settlement (roadside inns are already marked as landmarks) |
| Temple     | A temple and its priest                                                    |
| Guard      | The barracks, where the guard is when it is not on the street              |
| Ward stone | The ward stone raised at a home settlement                                 |

A few rules decide what appears:

- **Only on charted ground.** A shop one street past the edge of your charts stays hidden until you chart that street.
- **Only what someone runs.** A business appears once the town has someone who works there, so every marker is a
  place you can walk into and use. More trades will show up as more townsfolk take them on.
- **The world as it is now.** A map is not a snapshot of the day it was charted. If a building is knocked down or a
  ward stone is broken, it disappears from every map that covers it.
- **One symbol for a crowd.** Services of one kind that stand too close together share a symbol with their number on
  it. Selecting it lists them.
- **Opening hours.** Selecting a service shows its name, its settlement and its keeper's hours, and a service that is
  closed is drawn dimmed. Selecting it a second time sets off towards it. A shop is open while its keeper is at work,
  and a keeper may arrive or leave up to half an hour off the hours shown.

## Using the Map

The explored world map is the same map in the game (M) and in the web client, and it is worked the same way in
both: one action asks what is there, and a card says what can be done about it. Nothing needs a second mouse button,
so a phone works the map as well as a desk does.

### The Card

What a click or a tap opens. It names what is there - a town, a shop, an inn, one of your marks, one of your
Bestias or open ground - with its grid reference and how far it is from the Bestia you are sending, and offers
**Go here**, **Add to route** and, on open ground, **Mark here**.

A town's card also lists the kinds of service it has that you have charted, each with its own **Go** to the nearest
one - even at a zoom where none of them are drawn.

### Grid References

The world is cut into squares of 8 km, named like a chessboard: a letter for the column counted from the west,
a number for the row counted from the south. A 128 km world runs from **A1** in the south-west to **P16**.

Inside a square a place is given by equal halves of digits, east first and then north, and the more digits the
finer the cell:

| Reference       | Names a cell of |
| --------------- | --------------- |
| `H12`           | 8 km            |
| `H12 4 3`       | 1 km            |
| `H12 41 37`     | 100 m           |
| `H12 413 372`   | 10 m            |
| `H12 4130 3725` | 1 m             |

The first digit of each half is 0 to 7, since a square is 8 km across. `H12 4137` is the same as `H12 41 37`.

The map shows the reference under the pointer, and the card shows the reference of whatever it is about.
The search box takes a reference or the name of a place you have charted. For a GM, `/mm` takes one too -
`/mm H12 41 37`, or a settlement's name.

### Marks, Routes and Preferences

Your marks, your saved routes and how you like the map drawn - which kinds of service and landmark the legend hides,
and whether the grid is shown - are kept on the server, in your **notebook**, one for each master. The game and the
web client read and write the same notebook, so a route saved in one shows up in the other at once, without
reloading. A master keeps up to 200 marks and 32 routes.

Settings that belong to one device rather than to you - graphics, sound, the window - stay on that device.
