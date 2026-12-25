---
weight: 425
title: Crafting, Work EXP & Fishing
description: How the zone loads recipes, resolves a craft on the tick, runs station queues worked by bestias, lets masters discover blueprints, recycles and repairs, pays EXP for work, and runs fishing.
---

The rules a player sees are on the design pages [Crafting](/docs/mechanics/items-crafting/crafting/),
[Crafting Stations](/docs/mechanics/items-crafting/crafting-stations/), [Crafting Chains](/docs/mechanics/items-crafting/crafting-chains/)
and [Fishing](/docs/mechanics/items-crafting/fishing/). The code lives in `servers/zone-server/.../crafting/`,
`workexp/` and `fishing/`.

# Recipes

A recipe is configuration, not a database row. Three files in `src/main/resources/` hold them:

| File                  | What it holds                                                    | Written by                    |
| --------------------- | ---------------------------------------------------------------- | ----------------------------- |
| `recipes.yml`         | Hand-written recipes: materials, tools, food, potions             | By hand                       |
| `gear_recipes.yml`    | One recipe for every piece of equipment in `items.yml`           | `./gradlew :zone-server:genGearRecipes`    |
| `enchant_recipes.yml` | One Enchantment Altar binding per enchantment and crystal tier   | `./gradlew :zone-server:genEnchantRecipes` |

Do not edit the generated files; change the generator or `items.yml` and run the task again. `./gradlew craftGraph`
writes the recipe tables for the docs' [generated crafting chains](/docs/mechanics/items-crafting/crafting-chains-generated/).

`RecipeImporterBootRunner` loads them into `RecipeRegistry` at boot, before the tick starts; the registry is never
written again, so the tick reads it without locks. A recipe's `effect` says what happens after the roll succeeds:
produce an item, or change an instance (cut a socket, etch, bind an enchantment). One type covers both halves of the
Craftsman tree, so who may craft, where, at what cost and against what chance is decided in one place.

New recipe ids take the next free id. They are stored in the database (known recipes, station queues, etching jobs),
so a renumber needs a dev database prune.

# One craft

`CraftingService` is everything a craft is: what a crafter can make here, starting one, and resolving it.

- **Who crafts.** Every Craftsman and Blacksmith skill is a master skill, so skill levels and known blueprints always
  come from the master. Whoever does the work brings their own hands: their DEX and WIL, their bag and their
  container. A bestia crafts with its master's knowledge but never out of its master's bag (`Crafters`).
- **The countdown.** Starting a craft puts a component on the crafter. `CraftingSystem` counts it down and resolves the
  craft on the tick it elapses, right after `CastingSystem` and in the same shape: removing the component tells the
  client the bar is done, and an interrupt (a move, a hit) removes it too.
- **Resolving.** On the tick, the service checks and changes the live `Inventory`, then hands the durable write to
  `AsyncJobExecutor` keyed by the master (see [Items & Inventory](/docs/server/gameplay/items-and-inventory/)).
- **The chance.** `CraftBonusService` turns invested skill levels (`MASTER_CRAFTSMAN`, `WEAPONRY_RESEARCH`,
  `MASTER_SMITH`) into a success bonus. They are not passive skill scripts, because they change no status value.

# Stations and their queues

A crafting station is a player-built structure. Its owner fills a queue (`StationQueueService`): standing next to it,
or from afar, paying from the chest beside it. Queuing pays the ingredients for the whole amount into the station at
once, so nothing runs short halfway and the worker needs none of it in their own bag.

Whoever works a station carries a `WorkAssignment` component that names it, and `StationWorkSystem` goes over the
entities with that component. So a station nobody works costs no tick time, however many there are. The worker is one of
the owner's bestias, which keeps working while the master is logged out, or the owner while they play. Items are made
one at a time, and each rolls on its own. A queue that cannot go on pauses and says why (`StationPause`), and resumes
by itself when the cause is gone.

`MasterWorkplaces` gives a master the component: at the station they queued at last, and once a second it looks for the
next one that waits for them. How far the item in progress is (`StationWork`) is kept by station and not on the
worker. An item can take hours, and must outlast a change of worker or a logout.

`StationWorkers` ties a bestia to its station: the station becomes its home, it strays no further than a short work
radius, so its own AI walks it back after a fight or a meal, and its anchor keeps the ground loaded while the master
is away. A **mining shaft** binds its bestia with the same component: `ShaftWorkSystem` digs the ore below the shaft into its bag,
as deep and as fast as the master's Mining allows.

# Discovery, recycling and repair

- **Discovery.** A master who does not know a blueprint can try a mix of materials (`DiscoverRecipeCMSG`).
  `DiscoveryService` places the mix in a feature space of crafting axes (`CraftVector`, `MaterialAxes`) and compares
  it with the skill's unknown blueprints. The materials are always spent. The answer says how close the mix came: in
  reach (learned), just out of the skill's reach, or which axes it is furthest off on. Known recipes are stored per
  master (`KnownRecipe`).
- **Recycling.** `ItemRecycling` breaks gear back down into the inputs of the recipe that makes it, at that recipe's
  station. Gear that no recipe makes gives the base stuff of its material.
- **Repair.** Worn gear is mended with repair kits (`item/repair/`). Structures are repaired inside a player town or on
  other ground that allows it, such as a Stronghold's: the repairer pays a share of the structure's kit into it and
  works on it like a construction site (`crafting/repair/RepairService`).

# Work EXP

Crafting, building, charting and gathering pay EXP too (`workexp/`). `WorkExpService` pays it only while the master
behind the worker plays; a bestia working for an absent master earns nothing.

- **The pace.** An action of `effort` seconds pays `pace × effort / levelSeconds` of a level
  (`WorkExpCalculator`), so the share a single action pays falls as levels rise. Gathering has its own, lower pace and
  a fixed effort per unit; one catch counts as 12 s.
- **The bank.** Every payout draws on the master's one effort bank (up to an hour, refilled at one second per second,
  online or off), whoever worked and whatever the work was. A master and its bestias working at once still earn no
  faster than the bank refills.
- **Who is paid.** `WorkKind` says it: crafting, construction and surveying pay the master; gathering pays the worker,
  so a gathering bestia levels itself.
- **Levies.** `ExpPayout` credits work EXP like a kill's share: the master's levies, the guild tax among them, take
  their cut first.
- **Travel.** `TravelExpSystem` pays walking by the kilometre (`Odometer`), the same at every level. A jump too fast
  between two readings was a teleport and pays nothing.

The numbers are under `work-exp:` in `application.yml`.

# Fishing

`fishing.yml` is the catch catalogue, read by `FishingCatalogue`; its item names are resolved after the item import,
so a typo fails the boot instead of the first cast.

1. **Cast.** `CastLineCMSG` → `FishingService` puts a `Fishing` component on the angler. It cancels any cast or attack
   and wears the rod.
2. **Wait and bite.** `FishingSystem` waits the line out to its bite and lets the bite pass if the angler is too slow.
   It runs last in its phase, so a cast, craft, respawn or teleport on the same tick reels the line in.
3. **Strike.** `StrikeLineCMSG` during the bite lands the catch.

What bites comes from `CatchTable`: the spot (`FishingSpot`: the water under the bobber, the biome the angler stands
on, corruption) and the rod filter; weather, hour, bait and helpers weight the entries; the master's catch level cap
weights again; one draw picks. `GeneratedFishingGround` reads the spot from the generated world, the weather and the
clock. Some catches are items with scripts of their own, such as a sealed bottle or a sunken strongbox.

`StrikeTimingCheck` logs a master whose strikes come faster or more evenly than a human's. It never takes a catch
away: a fast human must not lose one to a false alarm.
