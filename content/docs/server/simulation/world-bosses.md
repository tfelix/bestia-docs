---
weight: 645
title: World Boss Agenda
description: "How the zone runs a world boss without a body: the stored state, the planner and its routines, raids on towns, the body near players, fights, the leash and healing."
---

{{< alert context="info" text="**Built.** The player-facing rules are on [World History](/docs/mechanics/world/world-history/#a-bosss-day). This page says how the zone runs them." />}}

A world boss exists as a stored state, not as a mob. A planner leads it through its day, and it gets a body only while
a player is near. The body is a copy of the state: what happens to it is written back.

```mermaid
graph LR
    File["world-boss-routines.yml"] --> Planner["BossPlanner<br/>every 10 s, one node"]
    Planner --> Bosses["WorldBosses<br/>memory + world_boss row"]
    Bosses --> Bodies["WorldBossBodies<br/>every 0.5 s, on the tick"]
    Bodies -- "health, fights" --> Bosses
    Bosses --> Raid["WorldBossRaidSystem<br/>wrecks houses"]
    Planner --> News["WorldBossNews<br/>rumours"]
```

# State

`WorldBossState` is immutable. It holds the activity, the way (`GroundRoute`), three Bestia seconds (`since`,
`arrives`, `until`), the health share with the second it was true, the next raid, and what stops it: a fight or its
defeat. **Position and healing follow from the time alone**, so nothing is written while a boss walks or rests.

`WorldBosses` keeps every state in memory and answers the tick from there. `change(id) { ... }` applies a change at once
and stores it in a database job. The job runs the same change again on the stored row, under the row's version, so two
nodes can change one boss. Every node reads the table again every 10 seconds, but never over a change it has not stored
yet. A row carries the world id and the pipeline version, and `WorldBossWipe` clears the table with the world.

The id of a boss in a lair is the feature id of its lair. A boss freed from a seal goes by a negative board id, see
`FreedWorldBosses`; the spot where the seal broke becomes its lair.

# Planner

`BossPlanner` runs off the tick, on the node that holds the `DIRECTING` lease. For each boss it takes the first of
these that fits:

1. A fight holds the agenda: wait until nobody renews the hold.
2. A raid is on: go on with it, or end it when the boss broke off or has less than 35 % health.
3. Its step still lasts, and the routine has nothing else for this hour: wait.
4. Under 35 % health: go home and stay until it is back at 90 %.
5. The next raid is due and a town is in reach: set out.
6. Do what the routine says for this hour.

Routines are content, in `world-boss-routines.yml`: the territory, the day as `{ from, does }` entries, and how often it
raids. `BossRoutines` refuses a day without `REST`, as the boss would never heal.

`BossTerritory` finds the spots and the ways. A patrol spot is a random place in the territory, or on the coast for the
Leviathan. A hunting ground is a wild den. Ways on the surface come from `GroundRoutes`, which the wandering folk use
too. For a lair in a cave, `CaveWays` follows the centre lines of the galleries to the entrance; only these points of a
way have a height.

# Raids

`BossRaids` picks the nearest town within `world-bosses.raid-reach-metres` that is no start town, lies in no sanctuary
and has not fallen. The boss walks from doorstep to doorstep and stays 15 Bestia minutes at each. In the last two of
them `WorldBossRaidSystem` brings the house down, seen or unseen, on the node the house stands on.

- `SettlementFateService.wreck` depletes the building with a date on which it stands again
  (`world-bosses.rebuilt-after-hours`). A settlement falls only when its buildings are gone for good, so a raid cannot
  make it fall.
- Other nodes do not see a wrecked house. So the state lists the houses of the raid, and the planner leaves them out.
- While somebody fights the boss, its agenda waits, and so does the house.

The planner reports to the `WorldBossNews` port. `WorldBossRumours` tells the towns `BOSS_MARCHES`, `BOSS_RAIDED` and
`BOSS_DRIVEN_OFF`.

# Body

`WorldBossBodies` gives a boss a body when a player is within 240 tiles of where its agenda has it, and takes it away
60 seconds after the last one left. The body is never saved. It has the health the state says and always the same
level, which is rolled from the boss's id.

- **Steering.** `WorldBossConduct` moves the body's home along the way, so the ordinary AI walks after it. It holds
  hunger and tiredness still, lets the boss lie down only when the agenda rests, and sets `HUNTS_PREY` on a hunt. Then
  `PerceptionSystem` also takes wild Bestias within 40 tiles as targets.
- **Fight.** A target that belongs to a player, or a player's damage while in combat, holds the agenda for 30 seconds,
  again and again. A held boss is never unloaded.
- **Healing.** `WithoutPassiveHealing` switches off the normal regeneration. The body takes over the health of the
  state while the boss rests and is not in combat.
- **Leash.** `LeashSystem` ends a fight more than 150 tiles from home. The creature is invulnerable, notices nobody and
  walks back, for at most a minute. Den bosses have the leash too, but no stored state: their wounds do not outlast an
  unload.
- **Death.** `WorldBossSlainSystem` sees it before `DeathSystem` does. When an account dealt damage, the boss is defeated
  and never planned again. Otherwise it is away for 90 minutes and comes back with 10 % health.

**Limit:** some galleries drop from one bed of rock to another in a step no creature can climb. The state walks on
there, but the body stands still. Once the two are 240 tiles apart the body goes and appears again farther along.

A boss's lair and territory, each with 150 m round it, share one [move group](/docs/server/architecture/cluster-path/),
so one node runs its whole day. Only a raid leads it onto the ground of another node. There the other node gives it a
body.
