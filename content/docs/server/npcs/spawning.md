---
weight: 515
title: Spawning & World Bosses
description: Where wild creatures come from - dens, ambient sites and night haunts, how they sleep while no one is near, their levels, what a kill pays - and the world bosses in their lairs and seals.
---

Wild creatures come from three sources: **dens** the generator placed, **ambient sites** computed around each player,
and **haunts** at history sites. All of them follow one rule: almost the whole world is asleep, and only the ground
around players holds creatures. The code lives in `servers/zone-server/.../spawn/` and `worldboss/`. The species
themselves are on [Bestia Database](/docs/mechanics/bestias/bestia-database/).

# Dens

Worldgen's spawner stage places `BESTIA_SPAWN` markers: some thirty thousand on a 128 km world. `WildSpawnerService`
turns each into a `Spawner` component and picks its species. A den is a pure function of the world seed, so it is
never stored; it is raised again from the markers whenever its ground is loaded (`WildDens`, a `CellLoader`).

**Dormancy is the design.** A pack of ten per den would be a third of a million entities that no one can see. So a den
does nothing until a player is inside its `activationRange`. `SpawnerSystem` finds the few awake dens through a cell
index (`SpawnerCellIndex`) instead of sweeping every den each tick, keeps their packs topped up, and lets the rest sleep.

**Restarts.** A creature carries a `DenMember` naming its den by a durable `DenIdentity`. After a restart the dens are
rebuilt empty and the creatures are loaded from the database separately; `DenPackRestoreService` hands each creature
back to its den. Without it, the dens would spawn full packs on top and the population would grow with every restart.

`MobEntityPersister` saves only a mob's changing state; its stats are derived again from the species on load.

# Ambient sites

`AmbientSpawnerSystem` keeps the country around each player populated without any marker. A site is computed from a
lattice cell and the world seed (`AmbientSite`), so the same creature stands on the same tile after a reboot. It uses
the same three phases as `SpawnerSystem` (find the nearby sites, decide which are stocked, add and remove the
difference) with a delay, so pacing along a boundary does not churn creatures. Ambient creatures are never saved: about a
hundred and forty per player would not be worth a database row each. The budget is global, under
`ambient-spawn:` in `application.yml`; it grows with the number of player groups, so a full server leaves nobody in
empty country.

`TownClearance` keeps creatures out of towns. The ring is measured from the outermost building, not from the town
centre, because towns are not round and differ in size by a factor of ten.

# Haunts and history sites

`SiteSpecies` picks the species for a den at a history site: the candidate nearest the level of the closest ordinary
den, so a guard or a haunt is as strong as the country around it. `BattlefieldHaunts` places one night-only den per
battlefield, where the dead rise. Where the land is corrupted to at least half (`SpawnCorruption`), wild creatures are
born corrupted; the doomsday sits above it (see [Doomsday](/docs/server/simulation/doomsday/)).

# Levels

`LevelRoll` gives each wild creature a level uniformly over its species' range, so a pack is not a set of clones.
`MobLevelScaling` scales its health, mana, attributes and EXP from the species' reference level (the middle of its
range) to the rolled level. Attack power and attack speed are not scaled: the first is already a multiplier, the
second a trait of the species. The level bands of the den field are tuned in `application.yml`; they are runtime
settings, so a change needs only a restart, not a new world.

# A kill

`DeathSystem` handles a creature's death. What it pays out:

- **EXP.** `ExperienceGainCalculator` portions the EXP among the attackers; `KillExpSplitter` hands each portion on.
  Outside a party, or with each-take, the attacker keeps it. With even share it gets the party bonus and is split
  among the members near the kill (see [Party, Guild & Chat](/docs/server/gameplay/party-guild-chat/#sharing-exp-and-loot)).
  Levies such as the guild tax take their cut.
- **Loot.** `MobLootSpawner` rolls the drop table, and `KillLootClaims` and `LootTurns` decide who may pick it up first
  (see [Items & Inventory](/docs/server/gameplay/items-and-inventory/#loot-on-the-ground)).
- A player bestia that dies drops its bag (`BestiaBagDropSystem`).

# World bosses

The history gives every world its bosses. Each boss species wakes at most once per world (`WorldBossMonsters`), so a
living boss is known by its species alone. A world boss has no den: it is a stored state that a planner leads through
its day, and it has a body only near players (see [World Boss Agenda](/docs/server/simulation/world-bosses/)). It
begins in one of two places:

- **A lair.** `WorldBossLairService` finds the lairs in the world's `LAIR` markers, and each boss wakes in its own.
- **A seal.** Some bosses are bound in a seal crystal (`WorldBossSealService`). When the crystal breaks,
  `WorldBossSealSystem` wakes the boss where it stood, and that spot becomes its lair. The crystal is a terminal prop,
  so it stays broken. Waking makes the whole world feel a tremor with a direction (`WorldTremors`, `TremorLines`).

Killed or caught by players, a boss is gone for the rest of the world (`WorldBossDefeats`). After any other death, a
fall or the cold, it comes back.

What happens to a boss in play (slain, caught, freed, sealed again) is written into the history by `WorldBossFates`,
and the living chronicle closes or reopens its story from that. Knowledge matters: a master who knows a boss's bane hits
it harder (`BossBanes`, copied onto the master by `KnownBanesSystem`), and one who knows the rite it was sealed with
holds a cracking seal far longer (see [World Events](/docs/server/simulation/world-events/)).

A new world has new lairs and all its bosses alive (`WorldBossWipe`).
