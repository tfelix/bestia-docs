---
title: Master Basics
weight: 200
description: "The Bestia Master: origin, skill progression, professions, mana circles and an overview of the five skill trees."
---

The small intro game tells players how they became a Bestia Master: They came into direct contact with an ephemeral mana crystal that changed their nature through magic and connected them to the mana flows of the universe. They are therefore receptive to the influence of mana and are able to communicate with the beings that emerge from this mythical energy: **the Bestia**.

The attachment to mana also explains why Bestia masters were able to survive the destruction of their world relatively unscathed and to pass on to the next incarnation of the world.

# Master Skills

The bestia master can learn a set of skills. These skills are freely chosen by the player and determine the job or profession of the master.

Some of these account skills can be used by every Bestia in possession of the master, or at least have a passive effect on them. Others can only be used actively by the master itself.

{{< alert context="info" text="Don't confuse this skill system with the regular attacks a Bestia is learning by item usage or just by level up. Those are simply called attacks." />}}

- The possible rank counts of a skill should be: **1, 3, 5 and 10**
- Every profession offers **two routes**, two different ways to play it. A Priest can hunt Demons and the Undead or be
  the full support of a party; a Hunter can be an archer or a tracker. A route is a chain of dependent skills that a
  player buys as a unit, and its capstone is part of it.
- A **fighting profession** (the Warrior sub-trees, Priest and Sage) holds about **55-60 ranks**: two routes of about
  **25** each, plus a few shared skills.
- A **job profession** (crafting, gathering and trade) holds about **30-40 ranks**: two routes of about **15-20** each.
- A **base tree** holds **10-25 ranks**. It teaches the basics and gates its sub-trees.
- The Wizard is the widest sub-tree because it repeats the same skills once per element. That is width, not depth: a
  Wizard picks the elements they want and ignores the rest.
- There should be some kind of three tiers inside a route to lead from low and basic skills to the much more powerful
  ones.

{{< alert context="warning" text="Most important: **No hardcoded skill effects!**" />}}

Especially crafting skills should be, when possible, require some sort of minigame or meaningful player interaction. Their outcome should also be dependent on the status values of a player, on the skill level but also on environmental aspects. An example teleport could go as follows:

> After the master Saferu has selected a few of his and friendly Bestia he prepares to teleport to a fairly distant location. While he is very skilled and has a maxed teleport skill, on the target location there is a manastorm causing some interference. Upon teleportation the group is set of course and spawns almost a kilometer off from their target in a very hostile environment.

Ultimately, it remains important to leave the outcome of skills open in some way. However, the result should remain understandable and influenceable by the player.

# Skill Progression

Every master starts out limited to the **Novice** skill tree - a small set of basics that teaches the player how to get around and how to deal with others. Once **5 skill points are invested into Basic Skill** all remaining skill trees unlock and the master can start to specialize.

The Novice tree then closes behind the player: as soon as the first skill point is spent outside of it, no further novice skills can be learned. Everything learned up to that point is kept. It depends on the player how much of the Novice tree he wants to finish before branching out.

On each level up the master gains 1 skillpoint to put into the skills rank. This is permanent and means a player can spend about 100 points for improving the ranks of his skills.

{{< alert context="info" text="The max level is not capped, so in principle more points can be earned - but progression gets continuously harder, so it is safe to assume every player has about 100 points." />}}

Of the about 100 points, 5 go into Basic Skill and 5 into each base tree a master uses, to open its sub-trees. That
leaves about **85 points** for professions. Some builds that fit:

| Build                                               | Points       |
| --------------------------------------------------- | ------------ |
| A job and a fighting profession                     | 35 + 50      |
| A job and one route of two fighting professions     | 35 + 25 + 25 |
| A full fighting profession and one route of another | 55 + 25      |

A master who spreads over three sub-trees still has only two professions, see below: the third one gives its skills
but not its equipment.

## Respec

A master can forget every skill and get all the points back. Every town has a temple, and any town priest performs
this **rite of forgetting**. Ask the priest *"Can you help me forget what I have learned?"*. The priest names the points
you get back and the price, and the rite happens when you agree.

- **All or nothing.** Every level of every skill in the five trees goes back to 0, Basic Skill and the Novice tree
  included. The master starts over from the first step, so the Novice tree is open again.
- **Every point comes back.** The master gets exactly the points that were invested. Status points are not touched.
- **Not part of it:** Order skills (they come from the Order), guild skills (the guild learns them), essence tricks and
  bestia skills.
- **The price rises with each respec** and never goes down. It is paid in coins from the bag and goes back to the world
  reserve, see [Economy](/docs/server/settlements/economy/). The prices are in the server config
  (`economy.respec.prices`), and the last one repeats:

| Respec     | Price        |
| ---------- | ------------ |
| 1st        | 1,000 coins  |
| 2nd        | 5,000 coins  |
| 3rd        | 10,000 coins |
| 4th        | 25,000 coins |
| 5th and on | 50,000 coins |

{{< alert context="info" text="The count belongs to the master and stays when the world ends. A respec is meant to fix a build, not to switch it for each task." />}}

### What Stays After a Respec

One rule decides it: **what a skill made stays, but doing it again needs the skill again.**

| What                                                                 | After a respec                                                                                 |
| -------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| [Professions](#professions) and the gear they allow                  | Follow the points at once. Gear the master may no longer use goes back to the bag              |
| A second weapon in the left hand                                     | Goes back to the bag without [Dual Wield](/docs/mechanics/master/warrior-tree/#skill-dual-wield) |
| Passive skills                                                       | Stop at once, for the master and its bestias. A bag over its new carry limit is overweight     |
| Buffs, songs, wards and areas already cast                           | Run out as usual, at the level they were cast at                                               |
| Crafted items, known recipes, charts, spell scrolls                  | Stay. Crafting a recipe again needs its skill level again                                      |
| Placed structures: stations, the Mint, shafts, harvesters, outposts  | Stay. A station whose owner lacks the skill pauses its queue until the skill is back           |
| Warp marks, spell bindings, trade links, stall listings, a town      | Stay. A new one follows the new level                                                          |
| Running jobs: etching, binding, breeding, incubating                 | Finish with the chance they started with                                                       |
| Hotbar entries                                                       | Stay, greyed out, until the skill is learned again                                             |

# Skill Experience

A master does not have to fight to level. A successful craft, a structure built, a chart drawn or a resource gathered pays experience for the time it took, on the same curve that fighting levels on, at no more than `75 %` of a fighter's pace (`50 %` for gathering); the formulas, the effort bank and a table per level are under [Work Experience](/docs/mechanics/bestias/bestia/#work-experience). Not every skill is meant to pay, because what pays is a work product that took time, never a cast that can simply be repeated:

| Skills                                                                                                           | Experience                                      |
| :--------------------------------------------------------------------------------------------------------------- | :---------------------------------------------- |
| Everything that crafts: Cooking, Carpentry, Ore Refinement, Forge Weapon and Armor, Alchemy, Equipment Repair, … | Pays on success, by the time the craft took     |
| Building a structure at a construction site                                                                     | Pays for each second of work on the site        |
| Cartography                                                                                                      | Pays for the chart once it is collected         |
| Gathering: Mining, Lumberjack, Herbalism, Fishing and picking up what lies about                                 | Pays per unit gathered, at the gathering pace   |
| Healing, curing and buffing (Heal, First Aid, Blessing, …)                                                       | Never on their own. A party shares the kill     |
| Attacks and debuffs                                                                                              | Never. Kills pay                                |
| Self-only buffs, Hide, Cloak, Sprint, Teleport and the other movement skills                                     | Never. No work product, and too cheap to repeat |
| Senses and detection such as Sense, Magic Sense, Ruwach and Observation                                          | Never                                           |
| Passive skills                                                                                                   | Never. They are not cast                        |

# Professions

Skill points spent in a sub-tree (Blacksmith, Sage, Wizard, ...) do more than unlock its skills. They also make the
master a member of that **profession**, and the profession decides which weapons and armor the master can use.

- A sub-tree counts as a profession from its **first skill point**. One point in Knight is enough to pick up a sword.
- A master has **at most two professions**: the two sub-trees with the most points. A master with 8 points in Sage, 8
  in Knight and 2 in Forester is a **Sage / Knight**.
- The master may use every weapon type that one of the two professions allows, and the heavier of their two armor
  types.
- Points in a base tree (Novice, Craftsman, Survival, Scholar, Warrior) belong to no profession.
- Holding a weapon in each hand needs the Assassin skill [Dual Wield](/docs/mechanics/master/warrior-tree/#skill-dual-wield). No profession allows it on
  its own.

{{< alert context="info" text="A sub-tree only opens after 5 points in its parent tree, so the first levels after the Novice tree pass without a profession. The novice equipment carries a master through them." />}}

## Changing Professions

The two professions follow the skill points. A third sub-tree replaces one of the current two only when it has **more**
points than it. On a tie the master keeps the profession they already have, so two equal sub-trees never decide the
gear by chance.

When a profession is lost, everything it allowed and nothing else allows goes back to the bag. Nothing is destroyed,
and the master can wear it again as soon as the profession comes back.

## Base Equipment

Every master can use these, with or without a profession:

- Cloth armor
- Slings
- Tools: pickaxe, hatchet, shovel, fishing rod
- The novice equipment below

## Novice Equipment

Every new master starts with a novice set. It is weak, but it ignores professions: every master can use it at any
level. A Novice can try out each way of fighting before spending a point outside the Novice tree, and a master who
just left it is never unarmed while their first profession opens.

| Item                         | Weapon or armor type | Slot                   |
| ---------------------------- | -------------------- | ---------------------- |
| {{< item "novice_knife" >}}  | Dagger               | Weapon, one-handed     |
| {{< item "novice_sword" >}}  | Sword                | Weapon, one-handed     |
| {{< item "novice_bow" >}}    | Bow                  | Weapon, two-handed     |
| {{< item "novice_rod" >}}    | Wand                 | Weapon, one-handed     |
| {{< item "novice_shield" >}} | Light shield         | Shield                 |
| {{< item "novice_helmet" >}} | -                    | Head                   |
| {{< item "novice_shirt" >}}  | Cloth                | Armor                  |
| {{< item "novice_boots" >}}  | Light                | Footgear               |

The [Novice Bow](/docs/mechanics/combat/ranged-combat/#novice-bow) comes with 100 arrows. The novice health and mana potions
are not equipment and stay for Novices only.

## Equipment per Profession

Armor is limited by its heaviest type. A master who may wear Medium armor may also wear Light and Cloth. Shields carry
an armor type as well and follow the same rule, see [Armor Type](/docs/mechanics/items-crafting/items/#armor-type). The weapon types
are listed in [Weapon Type](/docs/mechanics/items-crafting/items/#weapon-type).

| Profession                                                      | Tree      | Armor  | Weapon Types                                                   |
| --------------------------------------------------------------- | --------- | ------ | -------------------------------------------------------------- |
| [Blacksmith](/docs/mechanics/master/craftsman-tree/#blacksmith) | Craftsman | Medium | Mace, Hammer, Axe, Greataxe                                    |
| [Alchemist](/docs/mechanics/master/craftsman-tree/#alchemist)   | Craftsman | Light  | Dagger, Mace                                                    |
| [Artificer](/docs/mechanics/master/craftsman-tree/#artificer)   | Craftsman | Medium | Dagger, Wand, Staff, Crossbow                                  |
| [Forester](/docs/mechanics/master/survival-tree/#forester)      | Survival  | Medium | Axe, Greataxe, Spear, Bow                                      |
| [Prospector](/docs/mechanics/master/survival-tree/#prospector)  | Survival  | Medium | Sword, Spear, Crossbow                                         |
| [Miner](/docs/mechanics/master/survival-tree/#miner)            | Survival  | Medium | Mace, Hammer, Greataxe                                         |
| [Trader](/docs/mechanics/master/scholar-tree/#trader)           | Scholar   | Light  | Sword, Crossbow                                                |
| [Sage](/docs/mechanics/master/scholar-tree/#sage)               | Scholar   | Cloth  | Wand, Staff, Tome                                              |
| [Priest](/docs/mechanics/master/scholar-tree/#priest)           | Scholar   | Medium | Mace, Staff, Tome                                              |
| [Wizard](/docs/mechanics/master/warrior-tree/#wizard)           | Warrior   | Cloth  | Wand, Staff, Tome                                              |
| [Assassin](/docs/mechanics/master/warrior-tree/#assassin)       | Warrior   | Light  | Dagger, Fist, Sword                                             |
| [Knight](/docs/mechanics/master/warrior-tree/#knight)           | Warrior   | Heavy  | Sword, Greatsword, Axe, Greataxe, Mace, Hammer, Spear, Polearm |
| [Brawler](/docs/mechanics/master/warrior-tree/#brawler)         | Warrior   | Light  | Fist, Staff                                                    |
| [Hunter](/docs/mechanics/master/warrior-tree/#hunter)           | Warrior   | Light  | Spear, Bow, Crossbow                                            |
| [Bard](/docs/mechanics/master/warrior-tree/#bard)               | Warrior   | Light  | Whip, Bow, Instrument                                          |

Heavy armor comes from the Knight alone, so a master who wants plate gives one of their two professions to it. Every
fighting profession owns at least one weapon type few others share - the Knight's greatsword and polearm, the
Assassin's fist weapons, the Bard's whip and instrument, the casters' tome - while every crafting and
gathering profession can still defend itself.

Bestias are not affected by professions. A bestia wears what its species allows, see
[Designing a Bestia](/docs/mechanics/bestias/bestia-design/#10-equipment).

# Mana Circles

Almost every master skill that can fail rolls against a success chance: forging a blade, cutting a rune slot, binding an
enchantment, transmuting matter, inscribing a spell. Skill rank, status values and equipment all feed that roll, and a
lone master eventually hits the ceiling of what those three can buy.

A **Mana Circle** is how a group pushes past it. It is a prop placed from a {{< item "mana_circle_kit" >}} - a ring of
{{< item "mana_concentrate" >}} laid into the ground with a focus stone in
its middle - where a group holds a **ritual**. The master who owns the skill leads it. Up to five helpers join,
whatever their profession, and each player sends one helper: their master or one of their Bestias. After 30 seconds of
channeling, the leader's next skill takes a charge. [How a Ritual Runs](/docs/mechanics/combat/spell-potency/#how-a-ritual-runs)
has the steps, the costs and the rest every helper pays.

For a skill that rolls a success chance, the charge adds:

```text
Circle Bonus = 5 × Participants × ManaFactor   [Participants ≤ 6, leader included]
```

`ManaFactor` comes from the local [mana density](/docs/mechanics/world/environment/#mana-concentration): `0.5` in a
drained region, `1.0` in an ordinary one, `1.5` where mana runs thick. A full circle of six in a mana-rich place is
therefore worth `+45%` on the roll - as much as most governing skills grant at max rank - while the same six people
standing on drained ground get `+15%` and would have been better off scouting a different site first.

The same ritual also raises the Potency of a spell and makes damage and healing a little stronger, see
[Spell Potency and Rituals](/docs/mechanics/combat/spell-potency/#rituals). Standing in a circle is a real cost, not a
favor that takes a second: every helper pays a quarter of their maximum mana and rests for 5 minutes afterwards.

{{< alert context="info" text="This is the intended answer to \"my crafting rolls have plateaued\": find other players, not better gear. It is also why the highest-level artifacts are expected to be group work - see the [Encourage Social Interaction](/docs/mechanics/overview/#encourage-social-interaction) principle." />}}

# Skill Trees

The skills are organized in five trees, and each tree in sub-trees. Every tree has a page of its own. After a level up one skill point can be spend to increase a single level of a skill.

{{< alert context="info" text="Each tree and sub-tree page is illustrated with a dependency diagram. A slanted node is a skill borrowed from another tree, every other node is a skill of the tree itself, and a node with no incoming arrow is an entry skill with no prerequisite. Solid arrows are labeled with the required level in the source skill. Dashed arrows lead to the tree-mastery gate that unlocks a sub-tree once 5+ points are invested in its parent tree." />}}

- [Novice Tree](/docs/mechanics/master/novice-tree/): The few basic skills every master starts with, and the gate to all other trees.
- [Craftsman Tree](/docs/mechanics/master/craftsman-tree/): Blacksmith, Artificer and Alchemist: the skills that discover, produce, refine and enchant items.
- [Survival Tree](/docs/mechanics/master/survival-tree/): Forester, Prospector and Miner: living off the land, charting the unknown and digging for what it hides.
- [Scholar Tree](/docs/mechanics/master/scholar-tree/): Priest, Trader and Sage: keeping a party alive, running trade and chasing magic to its source.
- [Warrior Tree](/docs/mechanics/master/warrior-tree/): Wizard, Brawler, Hunter, Assassin, Knight and Bard: the fighting professions.
