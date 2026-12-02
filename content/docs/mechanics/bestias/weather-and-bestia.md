---
weight: 308
title: Weather and Bestia
aliases: ["/docs/mechanics/bestias/weather-and-bestia/"]
description: How temperature and weather wear a bestia down through its stamina, and how picking the right bestia for the trip is the answer.
---

# Overview

The weather reaches a bestia through its [stamina](/docs/mechanics/combat/statusvalues/#stamina---sta). There is no extra bar
for body heat or wetness. Two rules make up the whole system:

1. **Every species has its own comfort window.** Outside of it the bestia loses stamina, and once stamina is gone it
   loses HP.
2. **Some species like or dislike some weather.** This only changes how fast it regains stamina while it rests. It
   never deals damage.

The goal is that the player picks the bestia that fits the trip. A snow bestia is at home on the ice sheet, a fire
bestia suffers there. The weather is a reason to go out with the right team, not a tax on every walk.

{{< alert context="info" text="Not built yet: the compendium does not show the comfort window and the likes." />}}

# Comfort Window

## Species Window

Each species has a window in °C in which it feels fine. The window is set per species in its mob file, as
`comfort-min` and `comfort-max`. It is measured on a reference world: the window keeps the species comfortable about
95% of the year at the places where its dens are. A Snowcap feels fine on the ice sheet, a Magma Titan in a volcanic
field.

Desert and fire species love the heat. Their window reaches up to the hottest air they could spawn in, so they never
overheat. In exchange they feel the cold sooner: about one day in ten at home is too cold for them, and more of the
nights.

The comfort window is not the spawn window. The spawner uses `temperature-min` and `temperature-max`, which describe
the **mean** temperature of a whole year. The comfort window is checked against the air **right now**, with its cold
nights, hot afternoons and storms, so it has to be wider.

A species without a comfort window, for example a boss, uses the window of a Bestia Master.

A **Bestia Master** always has the window **-6 °C to 34 °C**. It is wide on purpose. The gentle country, where new
players start, is outside this window for only about 5% of the year: a few winter nights that teach the mechanic in a
safe place. Deserts, high mountains and the ice are outside of it most of the time and need preparation.

## Widening the Window

These sources widen the window. They add up.

- **Stats.** `VIT` and `WIL` widen both ends by `sqrt(VIT / 2 * WIL / 4) / 2` degrees. This holds for masters and
  bestia. With `VIT` and `WIL` at 10 this is about 2 °C, at 100 about 18 °C.
- **Skills.** [Weather Resistance](/docs/mechanics/master/survival-tree/#skill-weather-resistance) widens both ends by
  3 °C per level. It also counts for the bestia of the master who learned it.
- **Status effects.** `Warmed` (from the bestia skill Warm Fur) lowers the cold end by 15 °C. `Cooled` (from Cooling
  Mist) raises the hot end by 15 °C. Each one helps on one side only. See [status effects](/docs/mechanics/combat/status-effects/).
- **Base Camp.** A [Base Camp](/docs/mechanics/master/survival-tree/#skill-base-camp) widens both ends by 5 °C. From
  Lv. 2 on it keeps the weather out completely.
- **Shelter.** A roof does not widen the window, it makes the air under it milder. A
  [mana storm](/docs/mechanics/world/doomsday/#mana-storms) ignores shelter.

```text
low  = windowLow  - statTolerance - skillTolerance - camp - warmed
high = windowHigh + statTolerance + skillTolerance + camp + cooled
```

{{< alert context="warning" text="Balancing is open. Stats have no cap, so very high VIT and WIL keep widening the window. At 100 each they add about 18 °C, which does not make the ice sheet safe for a master on its own." />}}

## Outside the Window

Every 5 seconds the server checks each entity. For every degree outside the window it loses `0.6` stamina, at least
`1`. When stamina is at `0`, the same cost hits HP at half the amount. An entity can die of exposure. Wild mobs can too.

Example: a Snowcap whose window ends at 5 °C stands in a 20 °C meadow. It is 15 °C outside its window. It loses `9` stamina every 5 seconds, `108` per
minute.

Before that, low stamina already slows the bestia down. The [stamina rules](/docs/mechanics/combat/statusvalues/#stamina---sta)
apply to masters and bestia alike: below 30% the walk speed drops, below 10% HP and mana stop regenerating. An
exhausted bestia falls behind its master, so the player sees the problem before it becomes dangerous.

# Weather Likes and Dislikes

Some species like some weather kinds and dislike others. This only changes its
[stamina recovery](/docs/mechanics/combat/statusvalues/#stamina-recovery), and that only happens while the bestia
rests. It is added to `STARMod`:

| Situation                                | `STARMod` |
| ---------------------------------------- | --------- |
| Liked weather, inside the comfort window | `+50`     |
| Disliked weather                         | `-50`     |

- A liked weather only helps inside the comfort window. A fire bestia in the snow does not recover faster because it
  happens to like clear skies.
- Under a roof the weather does not count, neither liked nor disliked. A mana storm ignores the roof here too.
- Masters have no likes or dislikes, and neither do wild bestia.

There are no defaults. Each species that has likes or dislikes names them in its mob file:

```yaml
weather:
  likes: [RAIN, HEAVY_RAIN, FOG]
  dislikes: [SANDSTORM]
```

A species should only get likes that fit its nature. Most species have none. The ones that have them follow a few
patterns:

| Species                         | Likes                     | Dislikes                    |
| ------------------------------- | ------------------------- | --------------------------- |
| Fire, for example Salamander    | clear sky                 | rain, storms, snow          |
| Desert, for example Sidewinder  | clear sky, sandstorm      | rain                        |
| Frogs, snails and water spirits | rain, some also fog       |                             |
| Snow, for example Snowcap       | snow, some also blizzards | Snowcap: rain               |
| Storm, for example Stormstrider | thunderstorm              |                             |
| Insects that fly in the sun     | clear sky                 | rain                        |
| Wisps and the drowned           | fog                       |                             |
| Rift Crawler                    | mana storm                |                             |

The full list is the `weather` key in `data/bestias.yaml`.

# Picking the Team

The answer to harsh weather is the team. A player who crosses a cold pass takes the bestia that bear the cold, gives the
others Warm Fur or a camp, or leaves them in the [storage](/docs/mechanics/bestias/bestia-storage/) at home. A stored
bestia is not in the world, so the weather cannot reach it.

# What the Player Sees

- **Icons in the buff bar.** _Freezing_ or _Overheating_ while outside the window, _In its Element_ in liked weather,
  _Uneasy_ in disliked weather. They have no duration and go away when the situation ends.
- **The stamina bar** of the bestia, which already exists.
- **The [compendium](/docs/mechanics/bestia-compendium/)** shows the comfort window and the likes and dislikes once
  the species has been seen.

# Later

These ideas build on the system above, but are not part of it yet:

- **A bestia shares its warmth.** A bestia with Warm Fur or a big coat keeps its master warm while close by.
- **Wild mobs look for comfort.** Today the spawner keeps dens inside the window, but no AI moves a mob out of the cold.
  The same window can drive that.
