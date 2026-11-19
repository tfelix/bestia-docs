---
title: Bestia Database
aliases: ["/docs/mechanics/bestias/bestia-database/"]
weight: 9050
description: Every bestia species of the world, from the field rat at the edge of town to the Behemoth.
---

Every species of the game, as `data/bestias.yaml` holds it. The same file is the source of zone-server's mob YAMLs:
`tools/bestia_export.py` runs the [Bestia Blueprint Calculator](/docs/mechanics/bestias/bestia-design/#bestia-blueprint-calculator)
on each row, so health, attributes, EXP and the learnset follow the method on [Designing a Bestia](/docs/mechanics/bestias/bestia-design/).

- **Level bands:** low level is up to Lv 15, mid level up to Lv 55, high level above, by the middle of the level range.
  The Lv column is that range: each wild bestia is rolled somewhere inside it. Bosses spawn alone in rare
  boss dens at one fixed level. [World bosses](/docs/mechanics/world/world-history/#world-bosses) (ids 101 to 105) live only where a
  world's history put them. Event bestia (ids 106 and up) only appear at events.
- **Count:** there are exactly 100 regular species. Most have ids 1 to 100. Ids 2 to 4 are an event boss, the GM
  bestia and the townsfolk, so the last regular species have ids 110 and up. A new species replaces an old one.
- **Battlefield species** rise only on old [battlefields](/docs/mechanics/world/world-history/#the-restless-dead)
  at night.
- **Utility skills:** what a caught bestia does for its master outside a fight. They take the place of an attack in its
  learnset; the rest of the learnset comes from its role and element, see the [Attack Database](/docs/mechanics/combat/attack-database/).
- **Loot:** the chance to drop on a kill.

{{< bestialist >}}
