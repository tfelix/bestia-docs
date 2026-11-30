---
weight: 610
title: Fishing
description: Casting a line, striking in time, what bites where, bait, helpers, sealed bottles and sunken strongboxes.
---

Every master can fish. All it takes is a fishing rod in hand and some water within reach. It is meant as something
to do while waiting: never needed, always worth it. Everything a line brings up is used somewhere. The fish go into
[meals](/docs/mechanics/items-crafting/cooking/) and [brews](/docs/mechanics/master/craftsman-tree/#alchemy-recipes),
and the junk is salvaged.

The rod decides which catches are possible at all. The
[Fishing](/docs/mechanics/master/survival-tree/#skill-fishing) skill decides how likely the better ones are. The water,
the land around it, the weather and the hour decide which fish are there.

# Casting and Striking

1. **Cast.** With a rod in hand, click on water up to `8 m` away. The master casts instead of walking there, and a
   bobber lands on the water. Each cast costs the rod `1` durability, and one bait from the quiver if there is any.
2. **Wait.** After a random `3 - 15 s`, something bites and the bobber plunges under the surface.
3. **Strike.** Click the bobber within `1.5 s` of the bite. In time, the catch lands in the bag. Too late, it gets
   away.

Only water too deep to wade holds fish. A strike before the bite only pulls the line in empty. Walking, attacking,
using a skill, crafting or putting the rod away reels the line in, and the cast is lost.

A catch gives the master gathering experience for `12 s` of work, drawn from its effort bank like any other
[gathering](/docs/mechanics/bestias/bestia/#environment-interaction). Junk counts too.

The wait gets shorter with the [Faster Bite](/docs/mechanics/items-crafting/essences/) essence, with bait and with a
helper bestia. The cuts add up, but the wait is never cut by more than `75 %`.

{{< alert context="info" text="Fishing is a timing game, and a careful bot can play a timing game. The server logs strikes that are faster or more regular than a human can manage, so they can be looked into. It does not punish them on its own: a quick human should never lose a catch to a false alarm." />}}

# What Bites

A bite is drawn from the catch table in four steps:

1. **The spot filters.** A catch only bites in its own waters, off its own ground, in its own weather or hour. The
   water is the one under the bobber. The ground is the one the master stands on, so a lake in the tundra counts as
   tundra.
2. **The rod filters.** Entries above the rod's _max catch level_ never bite.
3. **Weather, hour, bait, helper and skill weight.** A catch that likes rain bites more often in rain. Bait and a
   helper make the catches they favour likelier. Entries up to the master's _catch level cap_ keep their weight;
   above the cap, the weight halves for every 5 levels over.
4. **One draw** by weight picks the catch.

```kotlin
weight = baseWeight * weatherBoost * nightBoost * baitAndHelper * 0.5.pow(max(0, level - cap) / 5.0)
```

The cap is `10` without the Fishing skill and `20` per rank with it. A catch ten levels over the cap bites at a
quarter of its usual weight. Forty levels over is `1/256` of it, which is as good as never.

## The Waters

There are four kinds of water: the **sea**, **lakes**, **rivers** and **ponds**. Fresh water and the sea hold
different fish. A few fish also need a certain country around the water, a weather or the night.

## Catch Table

Every catch is also in the [Item Database](/docs/mechanics/items-crafting/item-database/?category=fishing). Tags are
what bait and helpers favour.

| Catch                              | Catch Lv. | Weight | Where and when                                                   | Tag      | Used for                                        |
| ---------------------------------- | --------- | ------ | ---------------------------------------------------------------- | -------- | ----------------------------------------------- |
| {{< item "old_boot" >}}            | 1         | 40     | Any water                                                        | Junk     | Salvaged into leather                           |
| {{< item "driftwood" >}}           | 3         | 40     | Any water                                                        | Junk     | Salvaged into charcoal                          |
| {{< item "tangled_net" >}}         | 6         | 40     | Any water                                                        | Junk     | Salvaged into rope                              |
| {{< item "raw_fish" >}}            | 1         | 100    | Any water                                                        | Shoal    | Garlic Fish, fish oil                           |
| {{< item "glimmerfin_minnow" >}}   | 3         | 100    | Rivers, ponds, lakes; by day only                                | Shoal    | Glimmerfin Fritters, minnow bait                |
| {{< item "mudgill_loach" >}}       | 6         | 80     | Ponds, lakes, rivers                                             | Bottom   | Fish oil, chum balls                            |
| {{< item "perch" >}}               | 8         | 100    | Lakes, ponds, rivers                                             | Shoal    | Smoked Perch                                    |
| {{< item "tidecrawler_prawn" >}}   | 12        | 100    | The sea                                                          | Bottom   | Crab-Claw Broth, chum balls                     |
| {{< item "bream" >}}               | 15        | 100    | Lakes, ponds                                                     | Bottom   | Bream Rice Bowl                                 |
| {{< item "sealed_bottle" >}}       | 18        | 4      | The sea, rivers                                                  | Treasure | Opened: a treasure map, see below               |
| {{< item "thornback_puffer" >}}    | 20        | 80     | The sea                                                          |          | Puffer toxin, for poison                        |
| {{< item "pike" >}}                | 24        | 100    | Lakes, rivers                                                    | Predator | Peppered Pike                                   |
| {{< item "stormscale_herring" >}}  | 28        | 80     | The sea; ×3 in rain, heavy rain and thunderstorms                | Shoal    | Blubber Stew, fish oil                          |
| {{< item "sea_pearl" >}}           | 30        | 4      | The sea                                                          | Treasure | Panacea                                         |
| {{< item "eel" >}}                 | 32        | 100    | Rivers, ponds, lakes; ×2 at night                                | Bottom   | Date-Stuffed Eel                                |
| {{< item "frostjaw_char" >}}       | 36        | 120    | Lakes and rivers in tundra, taiga, alpine, ice and cold desert; ×3 in snow and blizzards | Predator | Veil-Jelly Aspic, Cooling Draught |
| {{< item "rough_emerald" >}}       | 40        | 4      | Any water                                                        | Treasure | Gem cutting                                     |
| {{< item "salmon" >}}              | 42        | 100    | Rivers                                                           | Predator | Smoked Salmon Plate                             |
| {{< item "coral" >}}               | 45        | 4      | The sea                                                          | Treasure | Gear                                            |
| {{< item "mirelurk_catfish" >}}    | 46        | 120    | Water in swamps and bogs; ×2 at night                            | Bottom   | Croc-Tail Gumbo                                 |
| {{< item "emberfin_koi" >}}        | 52        | 120    | Water in volcanic fields and geothermal basins                   |          | Lava-Jelly Flambé, Thawing Tonic                |
| {{< item "sturgeon" >}}            | 55        | 100    | Lakes, rivers                                                    | Bottom   | Queen's Honey Glaze                             |
| {{< item "inkhorn_squid" >}}       | 60        | 100    | The sea; ×2 at night                                             | Glow     | Inkhorn Calamari, ink                           |
| {{< item "rough_ruby" >}}          | 60        | 4      | Any water                                                        | Treasure | Gem cutting                                     |
| {{< item "swordfish" >}}           | 68        | 100    | The sea                                                          | Predator | Swordfish Steak                                 |
| {{< item "tempest_ray" >}}         | 74        | 150    | The sea; only in a thunderstorm                                  |          | Stormgrilled Ray Wing, Greater Elixir of Grace  |
| {{< item "moonscale" >}}           | 82        | 100    | The sea, lakes; only at night                                    | Glow     | Serpent Sushi, Greater Elixir of Grace          |
| {{< item "voidgill_angler" >}}     | 92        | 150    | Any water on corrupted ground                                    | Glow     | Panacea                                         |
| {{< item "deepmaw" >}}             | 98        | 100    | The sea                                                          | Predator | Lotus Leviathan Broth                           |
| {{< item "abyssal_lanternfish" >}} | 115       | 100    | The sea; only at night                                           | Glow     | Elixir of Life, Philosopher's Draught           |

A fish's catch level is its item level. Treasure has a catch level of its own, because a pearl is no harder to hook
than a fish, only rarer.

# Bait

Bait goes in the [quiver](/docs/mechanics/combat/ranged-combat/), beside any arrows. A rod takes the first bait in the
quiver that the bag still holds, and puts one on the hook with every cast. A bow never shoots bait, and a rod never
uses arrows. Fishing without bait works as before.

| Bait                          | How to get it                                                   | Effect                                     |
| ----------------------------- | --------------------------------------------------------------- | ------------------------------------------ |
| {{< item "earthworm" >}}      | Forage patches in temperate forest, rainforest, grassland and riparian land | Bottom fish ×3                 |
| {{< item "minnow_bait" >}}    | 2 glimmerfin minnows make 5, at a workbench (Fishing 1)         | Predators ×3                               |
| {{< item "chum_ball" >}}      | 2 mudgill loaches, 1 tidecrawler prawn and 1 fish oil make 5, at a workbench (Fishing 2) | Shoal fish ×2, the wait 25 % shorter |
| {{< item "glowgrub_lure" >}}  | 1 glowcap and 1 fish oil make 3, at an alchemy laboratory (Fishing 3) | Glowing fish ×3, the wait 10 % shorter |

# Helper Bestias

A master's own summoned bestia of the **aquatic** kind, such as a Splashfin, helps when it stands alive within
`15 m` of the angler. The bite comes `20 %` sooner, and it spots what glints on the bottom: treasure bites twice as
often. A bestia that is not the master's own, or that stands too far off, does nothing.

# Sealed Bottles

A {{< item "sealed_bottle" >}} can be kept sealed and sold to collectors, or opened. Opening it always gives back the
{{< item "empty_bottle" >}}, which the alchemist needs. The rolled paper inside is, `70 %` of the time, a
{{< item "treasure_map" >}} to the nearest treasure cache still buried within `3 km`. Its circle is `60 m` across
the middle, and it costs no blank vellum. If no cache lies that near, or in the other `30 %`, the bottle holds a sea
keepsake instead: a {{< item "sea_pearl" >}} (`60 %`) or a piece of {{< item "coral" >}}.

# Sunken Strongboxes

Once in ten thousand good strikes (`0.01 %`), the line brings up a {{< item "barnacled_strongbox" >}} instead of
anything on the table. Bait, a helper or the rod do not change this chance.

The box holds one piece of gear, and it is chosen and rolled **the moment the box comes up**:

- Its level lies between the bottom of the wild bestias' level band at the water and 20 levels above the top of that
  band.
- It is never above item level `80`, so a box never holds a legendary piece. On corrupted ground, whose band starts
  above 80, the box holds gear of level 60 to 80.
- Bound gear, novice gear and tools are never in a box. The random stats are rolled as for any gear of that level.

The gear is sealed inside the box. A box can be traded, stored or sold, and whoever opens it gets exactly what it was
fished up with.

# Fishing Rods

A rod is a one-handed [tool](/docs/mechanics/items-crafting/items/#weapon-type), so every master may hold one whatever
their professions.

| Rod                       | Item Lv. | Max Catch Lv. | Durability | How to get it                                                  |
| ------------------------- | -------- | ------------- | ---------- | -------------------------------------------------------------- |
| {{< item "willow_rod" >}} | 1        | 25            | 60         | Starter blueprint: 2 sticks and 1 resin, by hand               |
| {{< item "bamboo_rod" >}} | 20       | 50            | 120        | Discovered blueprint at a workbench, or bought from a merchant |
| {{< item "ash_rod" >}}    | 40       | 75            | 180        | Discovered blueprint at a workbench, or bought from a merchant |
| {{< item "steel_rod" >}}  | 60       | 120           | 260        | Discovered blueprint at a forge only                           |

The willow rod is made from what lies on the ground, like the
[first tools](/docs/mechanics/items-crafting/crafting/#starter-blueprints). A master's first rod therefore never waits
on a shop or on a find.

The bamboo and ash rods are also meant for merchants. Shops only stock
[commodities](/docs/mechanics/towns-trade/economy-trade/) today, and a tool is not one yet, so until it is, both
come from a discovered blueprint only.

The rod limits the catch and the skill shapes the odds below that limit. Neither alone is enough: a steel rod in
untrained hands hooks mostly boots and perch, and a master at rank 5 with a willow rod never sees a fish above level 25.

# Not Yet

- How rich a water is in fish, so that one fished out bites less.
- Bestias that fish on their own as a job, or a bite that turns out to be a hostile water bestia.
