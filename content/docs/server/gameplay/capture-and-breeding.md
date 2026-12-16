---
weight: 428
title: Capture & Breeding
description: How the zone springs a Magic Bestia Trap and adopts the catch, and how Breeding Farms and Incubators turn a pair of bestias into an egg and the egg into a new bestia.
---

The rules (trap tiers, catch chances, timers, individual values) are on the design page
[Bestia](/docs/mechanics/bestias/bestia/). The code lives in `servers/zone-server/.../capture/` and `breeding/`.

# Capture

A master catches a wild bestia with a **Magic Bestia Trap**, an item.

1. **Setting the trap.** Using the item runs a `TrapScript` (one subclass per `TrapTier`: Bestia, Super, Mega and
   Master Trap). It sets a `BestiaTrap` entity on a tile within reach. Only a master can set one, because a catch is
   owned by a master. Any refusal returns false, which keeps the trap in the bag (see
   [Items & Inventory](/docs/server/gameplay/items-and-inventory/#using-an-item)).
2. **Springing.** `BestiaTrapSystem` springs a trap on the first wild bestia standing on its tile, in the actions phase
   after movement, so a creature is caught on the tick it steps in. The trap remembers who the catch goes to, because
   its owner may have logged out by then.
3. **The roll.** `CaptureChanceCalculator`: the tier's base chance against a level 1 to 20 bestia (60, 100, 140, 180
   points), minus 40 points per level band above, plus additive bonuses for a good setup, clamped to 0 to 95 %. Against a boss
   the result is multiplied by 0.03. A bestia that breaks free is `TRAP_WARY` for a while, and no trap
   springs on it until that runs out.
4. **Adoption.** `BestiaAdoptionService` writes the caught bestia to its new master off the tick, records it in the
   compendium, puts it back into the world as the master's own and tells the master (`BestiaCaptureSMSG`).

# Breeding

Breeding needs two player structures: a **Breeding Farm**, where a pair produces an egg, and an **Incubator**, where
the egg hatches. Both keep their state on the tick as immutable values (`BreedingFarm`, `Incubator`) replaced on every
change, with a database row behind each.

## The farm

`BreedingFarmService` is what the owner does, always from next to the farm: send a pair (`StartBreedingCMSG`), let it
go (`ReleaseBreedingPairCMSG`), take the egg (`TakeEggCMSG`). Everything that happens on its own is
`BreedingFarmSystem`'s. A farm goes through `FarmPhase`:

| Phase       | What happens                                                                 |
| ----------- | ---------------------------------------------------------------------------- |
| `IDLE`      | No pair                                                                      |
| `GATHERING` | The pair walks to the farm (as a [journey](/docs/server/npcs/long-distance-travel/)) |
| `BREEDING`  | The timer runs; a parent that leaves fails the clutch                         |
| `LAYING`    | The timer ended; the egg is being rolled off the tick                         |
| `EGG_READY` | The egg waits to be taken; no new clutch starts until it is                   |

While a pair breeds, `BreedingLeash` keeps each parent at the farm. It is a work assignment like a station worker's
(see [Crafting](/docs/server/gameplay/crafting/#stations-and-their-queues)): the AI brings the parent back inside the
fence after a fight or after the owner drove it, and its anchor keeps the farm's ground loaded while the owner is
away. The season at the farm (`SeasonAtFarm`, mirrored south of the equator) and the owner's two breeder skills
(`BreederSkills`) feed the timers (`BreedingTimes`).

## The egg

When the timer ends, `EggLaying` rolls the clutch off the tick, because it reads both parents' rows, and writes the
egg: an `ItemInstance` that is in no container yet, and a `BestiaEgg` row keyed by it. The result is handed back to the
tick through `WorldView.post`.

`ClutchRoll` decides what the egg hatches into: species, sex, individual values (three of them take the better
parent's value, four with Bloodline Study level 4), and the father's attacks that landed, each with the level the
offspring learns it at. The egg is an item from then on: it can be carried, traded and stored like any other
instance. `InspectEggCMSG` shows what is known about it.

## The incubator

`IncubatorService` puts an egg into an incubator or takes it out, again only by the owner and from next to it.
`IncubatorSystem` hatches an egg that has warmed long enough. `Hatching` turns it into a level 1 bestia of its owner
in one transaction: the egg is gone exactly when the bestia exists, so a master with no free active or storage slot
keeps the egg.
