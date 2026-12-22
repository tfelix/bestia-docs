---
weight: 310
title: Designing a Bestia
katex: true
aliases: ["/docs/mechanics/bestia-blueprint/"]
description: "A step-by-step method that turns a level into the attributes, HP, attacks, EXP and loot of a new bestia. Every number is measured against a master of the same level."
---

{{< alert context="warning" text="This page is a design method. The formulas it measures with are the server's. The mob YAML fields it fills (kind, element, size, learnset, armor types and the compendium text) come with the `bestia/species-data-model` branch of bestia-behemoth, see [Server support](#server-support)." />}}

A new bestia needs about twenty numbers: six attributes, HP, mana, EXP, an attack list and drop chances. Picked by
hand, they drift apart. A bestia ends up too strong for its level, or worth too little EXP for the trouble.

This page gives one method for all of them. The idea is simple: **a Lv 10 bestia is measured against a Lv 10
master.** The method fits the bestia to a target fight, then pays for the fight it produces with EXP and loot. Each
step is a formula, so it can be run by hand or by the [Bestia Blueprint Calculator](#bestia-blueprint-calculator) at the end of this page.

The tables on this page are read from `data/bestia_blueprint.yaml`. Change a number there and this page follows.

```mermaid
flowchart LR
  A[Level and tier] --> B[Reference master]
  B --> C[Attributes from a role]
  C --> D[Attacks]
  D --> E[Fit damage and HP]
  E --> F[Threat]
  F --> G[EXP and loot]
  G --> H[Compendium entry]
  H --> I[Equipment]
  I --> J[Essence]
```

# 1. Level and tier

**Pick the level from where the bestia should live.** The world generator places dens in four level bands, and a
species only fills dens close to its own level. A den spans its centre ±4 levels. A boss den spans its country's
range plus up to 20 levels, so a boss fits from about Lv 42 in the wilds up to Lv 120 in deep corruption.

**Then give it a level range**, `levelRange: [min, max]` in `data/bestias.yaml`. Every wild individual is rolled
somewhere inside it, so a pack is not a row of clones: a Lv 2 critter might range over 1 to 4, a Lv 54 bestia over 50
to 58. Keep the spread small at the bottom, where a level is a large share of a bestia, and let it widen higher up. A
boss or event bestia has `min == max`. The numbers of every step below are fitted for the **middle of the range**,
`(min + max) / 2` rounded down, which is also the level a den's band is matched against. That level is the one the
calculator asks for.

The server scales one individual to the level it rolled: its HP, mana, attributes and EXP are multiplied by
`(level + 10) / (middle + 10)`. A 1 to 3 critter rolled at Lv 3 has about 8 % more of each than the authored numbers,
and one rolled at Lv 1 has 8 % less. A Lv 54 bestia rolled at Lv 58 has about 6 % more. Attack power and attack speed
are not scaled, and an individual knows the learnset up to the level it rolled. The offset 10 is `mob-level.scaling-offset`
in the server's `application.yml`.

{{< blueprint-table name="spawn" >}}

**Then pick a tier.** A tier says how many players the bestia is built for. It scales the targets of
[step 3](#3-the-target-fight), so a higher tier is a longer and harder fight, not a different formula.

{{< blueprint-table name="tiers" >}}

- **Critter**: wildlife that fights back weakly. It is a lesson for new players, not a threat, so it can be attacked
  like any other bestia: it is not `non-combatant` in the mob YAML.
- **Normal**: the bestia a player fights alone. Everything else is defined relative to it.
- **Elite**: a pack leader or a rare spawn. About 30 swings, 10 to 15 for each player. A player alone loses to it.
- **Boss**: built for a group. About 500 swings, 100 for each of five players: a fight of about two minutes, like an
  MVP in Ragnarok Online. It sets `boss: true` in the mob YAML.

# 2. The reference master

Every check on this page is a fight against a **reference master of the same level**. It is built from the real
server rules, so it changes when they do:

- **Attribute points:** 84 at creation, plus `5 + floor(level / 2)` for every level reached.
- **Spending:** each point goes into the attribute that lags furthest behind. The cost of a point rises with the
  value, `max(1, next / 3)`, the same as for a player. At Lv 1 this gives the even 9/9/9/9/9/9 spread of a new master.
- **Gear:** the novice knife (weapon ATK 10) and the starter kit (hard DEF 5), the same pair `BlobBalanceTest` uses.
  The method assumes +1 weapon ATK and +0.375 hard DEF per level on top. Hard DEF is a percentage cut, so a Lv 90
  master takes 38 % less damage. That is between a caster (about 27 %) and a melee in full armour (about 50 %).
- **Random stats on the gear:** an average-roll kit of the master's level, about one attribute point per level, spread
  like the master's own points. See [What the Numbers Mean](/docs/mechanics/items-crafting/crafting/#what-the-numbers-mean).
- **HP and attack speed:** the master's own formulas, see [Status Values](/docs/mechanics/combat/statusvalues/#health).

| Level | Attributes (STR/VIT/INT/AGI/DEX/WIL) |  HP | ATK | Soft DEF | FLEE | Weapon ATK | Hard DEF | Seconds per swing |
| ----: | :----------------------------------- | --: | --: | -------: | ---: | ---------: | -------: | ----------------: |
|     1 | 9/9/9/9/9/9                          |  18 |  13 |        4 |  111 |         10 |        5 |              1.34 |
|    10 | 15/15/14/14/14/14                    |  37 |  24 |        7 |  126 |         19 |        8 |              1.30 |
|    50 | 40/39/39/39/39/39                    | 145 |  88 |   19 + 6 |  196 |         59 |       23 |              1.13 |
|   100 | 73/73/73/73/73/72                    | 337 | 185 |  36 + 28 |  287 |        109 |       42 |              0.89 |

Soft DEF is the fixed part, plus the most the roll on each hit can add.

An even spread is a choice. A real player specialises and hits harder. But an even master is the fair middle: a
specialised player finds a normal bestia easy, and a crafter finds it hard.

# 3. The target fight

The method needs one definition of a fair fight. It uses the pace of Ragnarok Online's classic era: a same-level
monster takes a few swings to kill and hurts enough that two at once are a real risk.

| Measure                                             | Minimum | Target | Maximum |
| :-------------------------------------------------- | ------: | -----: | ------: |
| Swings the master needs to kill it, misses included |       5 |      6 |       8 |
| Share of the master's HP it takes in that fight     |    30 % |   45 % |    60 % |

At the target, a player can take two fights before resting. The two numbers become two targets for the bestia:

- **Defence:** HP so the master needs `6 × tier defence` swings.
- **Offence:** damage per second so that a normal fight costs 45 % of the master's HP. That is
  `0.45 × masterHP / (6 × masterSwingSeconds) × tier offence`.

Damage per second counts **everything the bestia does**: default attacks, spells, damage over time, buffs and the time
it spends casting. A bestia that casts a strong spell does not get a free default attack on top of it.

# 4. Attributes from a role

**The budget.** A bestia gets a share of the master's attribute total:

<!-- prettier-ignore -->
{{< katex >}}
$$budget = \sum attributes_{master} \cdot tier_{budget}$$
{{< /katex >}}

**The role** splits the budget by weight, and decides which attacks the species learns.

{{< blueprint-table name="roles" >}}

**The default attack is then fitted.** STR and DEX are raised or lowered together until the default attack deals
its **default share** of the offence target. The other four attributes keep the role's split, so a caster keeps its INT.

Fitting is needed because defence is subtracted, not divided. Near the target's soft DEF a single point of STR can
add 25 % to the damage of a swing. A budget split alone would land anywhere between harmless and deadly.

At low levels the fit can end near STR 1, and the default attack does little damage. That is fine: the attacks carry
the damage instead.

# 5. Attacks

## The learnset

A species learns **about 20 skills from Lv 1 to 100**, 15 of them by Lv 70, as [Bestias](/docs/mechanics/bestias/bestia/#attacks)
asks. Each of the 20 slots has a fixed learn level, and the role fills each slot with an **archetype**. The slot
then takes an attack of that archetype from the [Attack Database](/docs/mechanics/combat/attack-database/):

| Slot        |   1 |   2 |   3 |   4 |   5 |   6 |   7 |   8 |   9 |  10 |
| :---------- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| Learn level |   1 |   6 |  11 |  16 |  21 |  26 |  31 |  36 |  41 |  46 |
| **Slot**    |  11 |  12 |  13 |  14 |  15 |  16 |  17 |  18 |  19 |  20 |
| Learn level |  51 |  56 |  61 |  66 |  70 |  76 |  82 |  88 |  94 | 100 |

{{< blueprint-table name="archetypes" >}}

- **Skill level:** an attack is locked at the level it was learned with, `1 + floor(learnLevel / 10)`, up to 10.
  This is the bestia side of the rule that a master levels a spell but a bestia does not.
- **Which attack:** the strongest one the slot's level can already learn. An attack that deals damage must have the
  species element or NORMAL, and one of the species element comes first. A species has exactly one element. Each
  attack is used once.
- **Only listed attacks:** a slot the Attack Database has no attack for stays empty. To fill it, add an attack to the
  Attack Database; the calculator reads it live.

### Utility skills and the size of a learnset

A bestia is also caught for what it does outside a fight. **Utility** skills on the Attack Database gather items, keep
a master warm, read tracks or just make a noise. No role picks them. A species takes one or two in place of attack
slots, at the slot's learn level, chosen to fit what it is: a yak sheds wool, a fox sniffs trails.

So 20 is the usual size of a learnset, not a fixed one. A species may drop a slot or add one, so learnsets run from
about 18 to 22 skills. A utility skill is never one of the active attacks and the fit below ignores it.

### What an attack does beyond its damage

An attack on the [Attack Database](/docs/mechanics/combat/attack-database) is its archetype's damage formula plus a **mechanics**
block for what makes it more than a number:

- **Blows**: several hits per cast, each with the full coefficient. A row with more blows sets a lower coefficient.
- **Movement**: a dash or a leap brings the caster to its target first, and a knockback pushes the target away.
- **Riders**: [status effects](/docs/mechanics/combat/status-effects) a hit may leave, each with its own chance. An area
  rolls them on every tick, so its chances are small.
- **Areas and channels**: an area may drift, give mana, keep a status on whoever stands in it or heal friends. A
  channelled spell keeps acting after its cast while the caster holds still.
- **Special cases** run their own script: Turn Undead, Control Undead, Dispel, the strips, Ultima, Ultima Fist
  and Detect.

Some rules keep attacks comparable:

- **Melee has no cast time.** A strike or power strike lands at once; only its cooldown limits it.
- **Spells have an element.** A Normal species casts in its magic element, which follows where it lives (cold and
  water: Water, hot and dry: Fire, high and open: Wind, anything else: Earth) unless the species names one.
- **Effects cost mana.** An attack's mana is its old cost times one plus the sum of these premiums:

  | Effect | Premium |
  |---|---|
  | A status rider under 20 % | +10 % |
  | A status rider of 20 to 50 % | +20 % |
  | A status rider over 50 % | +35 % |
  | The rider is a stun, freeze, stone or fear | that premium ×1.5 |
  | Dash, leap or knockback | +15 % |
  | Ignores defence | +25 % |
  | Chains to more targets | +40 % |
  | Lifesteal | +30 % |
  | Uses up an item | −20 % |

- **Hard crowd control comes later.** An attack that may stun, freeze, petrify or frighten is learned 5 levels later.
- **Bosses shrug off crowd control.** A boss is immune to stun, freeze, stone, fear, confusion and control unless its
  row says otherwise (`statusImmunities` in `data/bestias.yaml`).
- **Weight.** Every species has a body weight from its size (small 15 kg, medium 60 kg, big 250 kg, double for a
  boss) unless its row names one. A body slam hits harder from a heavier body.

## The active attacks

A wild bestia does not use all it knows. Its AI profile lists **a few active attacks**: the newest ones it
knows, one per archetype. The tier sets how many. Between them it uses its **default attack**, melee or ranged as the
role says. These are the attacks the fit and the fight below use.

In a fight it uses the active attack it **needs most**:

1. A heal, but only below 50 % HP.
2. A buff it does not have.
3. A debuff its target does not have. A dispel is only used on a target that has a buff.
4. Otherwise its hardest-hitting attack.

It passes over those that are cooling down, out of range or too expensive for its mana. A heal or a buff goes on the
bestia itself, so its target may be out of range. At least 2 s lie between two attacks, so a boss does not open with all
four at once.

### Area attacks have a cast bar

A wild bestia casts its area attacks over the row's cast time, and the ground they will hit is marked in red. The mark
lies on the tile its target stood on when the cast began, so whoever steps out in time is not hit. Every other attack
lands at once, and so does an area that heals or strengthens its own side.

- **The time is fixed.** WIL does not shorten it as it does for a master, so one attack always leaves the same time to
  step out.
- **It stands still.** While the bar runs it neither walks nor attacks.
- **A hit breaks it off**, like a master's cast. The cooldown and the mana are only spent when the attack lands.
- **A boss casts on.** No hit breaks off its cast or its channelled spell. What is left is to leave the mark in time, or
  a skill made for it, such as [Suppress Magic](/docs/mechanics/master/warrior-tree/#skill-suppress-magic).
- **A pause follows.** For 4 s after the cast time it starts no other area attack, whether the cast landed or not, and
  fights with its other attacks.
- **An area around the caster** is only started when the target stands inside it.

The simulated fight below does not know about broken casts or steps to the side, so a bestia that relies on area
attacks deals less in the game than its numbers say.

### The default attack

The default attack is never in the AI profile. The mob YAML sets it with `default-attack`: `MELEE`, `RANGED` (six
tiles) or `BOTH`. It needs no skill. A bestia also falls back to it when it cannot use an attack skill.

How often it attacks is the species' **ASPD**, `aspd` in the mob YAML, 80 if it is not set. AGI and DEX shorten the
time between attacks, as they do for a master. At 80 a slow critter like the blob attacks every 2.3 s, close to
Ragnarok Online's Poring. An unarmed master has 130 and swings every 1.3 s; a quick hunter can be set closer to that.

## The AI profile

Behaviour lives in AI profiles, `servers/zone-server/src/main/resources/ai/*.yml`. Most species share one of a handful:

- `passive_wanderer`: fights back when hit.
- `passiv_day_active`: passive by day, holds a grudge.
- `aggressive_melee`: attacks on sight.

The calculator offers this list from `data/bestia_blueprint.yaml`. It changes rarely, so it is kept by hand: a new
profile in bestia-behemoth gets a line there in the same change. A species that needs its own behaviour, such as a
pack hunter or a boss with phases, picks **custom** and describes the behaviour in words. The blueprint then asks
for a new profile named after the species, written while the mob is implemented, starting from the closest existing
one. Once a custom profile proves useful for more than one species, it joins the list.

## Attack power

Skill scripts scale with the attacker's level and skill level. Firebolt deals `(lv/4 + INT) · skillLv`, and the
skill level itself grows with the learn level. So spell damage grows with roughly the square of the level, while the
master's HP grows about linearly. No attribute can hold that back.

So the attacks get one shared **attack power** coefficient. It is solved so that the whole rotation meets the offence
target. The blueprint gives it per attack, and the script of a new attack uses it like this:

| Kind     | Damage of one use                                                     | Defence           |
| :------- | :-------------------------------------------------------------------- | :---------------- |
| physical | `2 · ATK · coef`, then like the default attack (ranged uses RATK)     | hard and soft DEF |
| magic    | `((lv/4 + INT) · skillLv + MATK) · coef − SoftMDEF`, never misses     | soft MDEF         |
| dot      | `(lv/8 + INT/2 + MATK/4) · skillLv · coef` per tick, 8 ticks of 1.2 s | none              |
| heal     | `(lv + INT)/8 · (4 + 8 · skillLv) · coef` on itself                   | —                 |

The magic row is Firebolt with the coefficient over the whole attack side. On Firebolt's MATK term alone, a high-INT
caster could not be tuned down.

# 6. HP, mana and the balance check

**HP is solved last.** It is set so the master needs the target number of swings. The fight includes the bestia's
heals and debuffs, so a bestia that heals itself gets less raw HP for the same fight length.

**Mana** uses the documented formula from [Status Values](/docs/mechanics/combat/statusvalues/#mana), with the role's base
value and a wild IV of 50. Mana regenerates every 8 s. A caster that runs dry falls back to its default attack, and the
fight shows that.

**The fight is simulated** in steps of 50 ms, with expected values instead of dice: every swing deals its average
damage times its hit chance. The bestia heals below 50 % HP, keeps its buff and debuff up, and otherwise casts the
hardest-hitting attack that is ready. The server chooses the same way, see [The active attacks](#the-active-attacks),
with two differences: it leaves 2 s between two attacks, and it compares them by their damage before the target's
defence and element. Hit chance, crits, attack speed and defence are the server's formulas, see
[Battle System](/docs/server/gameplay/battle/).

**Threat** compares the result with a normal bestia of the same level, the way the D&D 5e monster rules average a
defensive and an offensive rating:

<!-- prettier-ignore -->
{{< katex >}}
$$threat = \sqrt{\frac{swings}{6} \cdot \frac{dps}{dps_{normal}}}$$
{{< /katex >}}

A normal bestia that hits its targets has a threat of 1. An elite is near 2.5, a boss near 13. A bestia that was given
more HP or a stronger spell than the fit asked for shows it here, and is paid for in EXP.

# 7. Element, size and defences

**Element level** follows the level: 1 up to Lv 25, 2 up to Lv 50, 3 up to Lv 75 and 4 above. A boss gets one more,
up to 4. The element decides what the bestia takes from every attack element. The table is the server's
`ElementModifier`, which follows Ragnarok Online. An EARTH 1 bestia takes 150 % from fire and 50 % from wind.

The element changes the fight. A GHOST bestia takes 25 % from the master's NORMAL swings, and soft DEF is subtracted
after that. Only a few points get through, so the fit gives it about a tenth of the HP of a NORMAL one. A player
without an elemental weapon still needs the same six swings, but a player with one wins much faster.

**Size** is SMALL, MEDIUM or BIG. A weapon's attack is weighed against it with Ragnarok Online's size table (see
[Status Values](/docs/mechanics/combat/statusvalues/#size)): a dagger loses half on a big body, a great axe half on a
small one. A bestia's own attack and every spell hit all sizes alike, so size changes how players arm themselves
against a species, not how hard it hits back.

**Defences beyond attributes:**

- **Hard DEF and MDEF** grow with the species' level as its natural armour, by kind, in percent per ten levels: beast
  1 / 0, bird, aquatic, plant and humanoid 1 / 1, reptile and insect 2 / 0, formless 0 / 2, elemental 1 / 3, undead
  2 / 1, demon 2 / 2, dragon 3 / 2. A boss is half again as hard, and nothing passes 60 %. The calculator weighs the
  master's blows against it (`naturalArmor` in `bestia_blueprint.yaml`).
- **Status immunities** (`status-immunities` in the mob YAML): a boss should resist Stun, Freeze and Petrify, or a
  group can lock it down for the whole fight.

## Movement speed

**Every species has its own walk speed**, `moveSpeed` in `data/bestias.yaml`, in metres a second. It is measured
against a master, who walks 4.0 without buffs. A tamed bestia walks at the speed of its species too, so a slow one
falls behind its master on the road and catches up at the next stop.

| Speed | Of a master | For                                                                                        |
| ----: | ----------: | :----------------------------------------------------------------------------------------- |
|   1.0 |        25 % | Rooted: it barely creeps                                                                   |
|   2.0 |        50 % | Crawlers, snails, walking trees, fish and seals on land                                    |
|   2.8 |        70 % | Hoppers, waddling and clumsy bodies, small starter critters                                |
|   3.4 |        85 % | Brisk starter species, and heavy or shambling bodies later on                              |
|   4.0 |       100 % | The usual speed past the starter country, and every person                                 |
|   4.6 |       115 % | Pack hunters, runners and swift fliers                                                     |
|   5.2 |       130 % | What the description calls fast: great cats, horses, wyverns                               |
|   6.0 |       150 % | A legend of speed, such as the Stormstrider                                                |

1. **Level first.** A species of the starter country, with the middle of its range at Lv 9 or below, never gets more
   than 3.4. A new master has to be able to run down everything it meets.
2. **Then the description.** Past the starter country most species walk about as fast as a master. The body and what the
   text says about it move a species a step up or down.
3. **Nothing as fast as its hunter can be caught while it walks away.** From 4.0 on a master has to wait until the
   species stops, or trap, shoot or slow it.

# 8. Rewards: EXP and loot

## EXP

The base comes from [Bestias](/docs/mechanics/bestias/bestia/#killing-enemies) and is scaled by the threat:

<!-- prettier-ignore -->
{{< katex >}}
$$exp = (4 \cdot lv + 5) \cdot threat \cdot group \cdot loot_{factor}$$
{{< /katex >}}

This is the `experience` value of the mob YAML. The kill-time bonuses from [Bestias](/docs/mechanics/bestias/bestia/#killing-enemies)
(+200 % for a boss, +10 % per element level) come on top when the kill happens. They are not part of the YAML value.

**The group factor pays for a long fight, and rewards it.** Threat grows with the square root of the swings. On its
own, a boss that takes 85 times the swings would give only 13 times the EXP. So for an elite or a boss, the group
factor makes a kill at the tier's targets pay more EXP per swing than a normal bestia of the same element, kill-time
bonuses included. How much more is the tier's **EXP per swing** from [step 1](#1-level-and-tier): 1.75 for an elite
and 2.5 for a boss, so hunting them is worth the trouble.

<!-- prettier-ignore -->
{{< katex >}}
$$group = perSwing \cdot \frac{defence}{\sqrt{defence \cdot offence}} \cdot \frac{1 + bonus_{element}}{1 + bonus_{tier} + bonus_{element}}$$
{{< /katex >}}

Defence and offence are the tier's too. The bonuses add up rather than multiply, which is why the element bonus
appears at all. The factor is about 3.4 for an elite and 5.4 to 6.7 for a boss. It is 1 for a critter and a normal
bestia.

**Worth in normal kills** compares one kill, bonuses included, with a normal bestia of the same level and element. At
its targets an elite is worth about 9 kills for 5 times the swings, and a boss about 210 kills for 85 times the swings.

## Loot

Loot is a second reward, so it is paid for like the first one. A kill has a **loot budget** in coins, worth about its
EXP:

<!-- prettier-ignore -->
{{< katex >}}
$$budget_{loot} = 1\ coin \cdot (4 \cdot lv + 5) \cdot threat \cdot group$$
{{< /katex >}}

A Lv 1 kill is worth about one loaf of bread (9 coins).

A drop is an item from the [Item Database](/docs/mechanics/items-crafting/item-database/) and a chance in percent. The item brings its
reference value, so nobody prices a drop by hand. The mob YAML stores the chance in basis points (60 % is 6000). The
expected value of a drop table is `Σ chance × value`, and the **loot score** is that value divided by the budget: 1
means the bestia drops what it should.

The chance also says what kind of item fits:

{{< blueprint-table name="loot" >}}

**Surplus loot is paid for.** A designer decides how, with one slider:

- **Less EXP:** `exp × 1 / (1 + 0.5 · surplus)`, never below half.
- **Tougher:** HP up by `15 % · surplus`, at most 30 %.

A score of 2 (twice the budget) costs a third of the EXP, or adds 15 % HP. A bestia that drops almost nothing gives up
to 10 % more EXP.

Three rules come before the numbers:

- **Loot must make sense.** A wolf drops fur and fangs, not iron ore, see [Resources](/docs/mechanics/items-crafting/natural-resources/).
- **Rare drops are rare.** A very rare drop with a huge value hides inside an average. Check the single item too: one
  drop worth more than 100 times the loot budget is a jackpot, and players will farm that bestia and nothing else.
- **Loot is money.** Players sell loot to NPCs, and NPC purses are finite, see [Money Supply](/docs/server/simulation/money-supply/).
  Monster loot is still an unbounded faucet of items, so the budget stays modest.

# 9. The compendium entry

<figure class="figure d-block my-4">
  <a href="/images/artwork/compendium.jpg"><img class="figure-img img-fluid rounded" src="/images/artwork/compendium.jpg" alt="Concept art: pages from a bestia compendium" loading="lazy"></a>
  <figcaption class="figure-caption">Pages from a bestia compendium</figcaption>
</figure>

Every bestia gets an entry in the [Bestia Compendium](/docs/mechanics/bestias/bestia/#bestia-compendium), the in-game book of known
species. The [Sense](/docs/mechanics/master/scholar-tree/#skill-sense) skill already reveals status values, element, HP and mana.
The compendium is where a player keeps what they have learned.

| Field       | Content                                                                        |
| :---------- | :----------------------------------------------------------------------------- |
| Name        | `Burrow Boar`                                                                  |
| Kind        | What the species is, from the list below. Two bestias only breed within a kind |
| Description | 1 to 3 sentences, at most 300 characters                                       |
| Habitat     | [Biomes](/docs/server/world/world-generation/#biomes) and a temperature range        |
| Activity    | Day, night or any                                                              |
| Temperament | What its AI profile does: passive, fights back, attacks on sight               |

{{< blueprint-table name="kinds" >}}

**The description is flavour that helps.** It says what the bestia looks like and how it behaves, and gives one hint
a player can use: a weakness, where it lives or what it drops. It contains no numbers, because numbers change and
flavour text does not get updated.

> _Burrow Boars root up whole fields overnight and sleep through the day in their burrows. Tanners prize their thick
> hides. They hate the wind, and a gust will send one bolting._

## Where the text lives

Players read the text in their own language, so it is translated in the client, not on the server. It is still
written next to the stats it describes, so it cannot drift away from them:

1. The mob YAML holds the English `name` and `description`.
2. `./gradlew :zone-server:syncBestiaDb` copies them into `clients/godot/src/Localization/bestias.csv`, under
   `BESTIA_<ID>` and `BESTIA_<ID>_DESC`. It also writes the keys and the kind into the species' `BestiaResource`.
   A kind's display name is the row `BESTIA_KIND_<KIND>`.
3. Translators fill the other language columns of `bestias.csv`. The sync only ever writes the `en` column.
4. `checkBestiaDb` runs in `./gradlew check` and fails when the CSV or a `BestiaResource` no longer matches the YAML.

This is the same workflow `skills.yml` descriptions use. The server reads none of the text.

# 10. Equipment

A tamed bestia wears equipment like its master, but only what its body allows. Two lists in the mob YAML say what
that is:

- **`equip-slots`**: which of the master's nine slots the species has. A blob has no head, so it has no head slots.
- **`armor-types`**: which [armor types](/docs/mechanics/items-crafting/items/#armor-type) it can wear. A blob keeps a cloth cape
  on, but plate slides off it.

The server refuses anything else. Weapons and accessories have no armor type, so for them only the slot counts. None
of this changes the numbers above. A wild bestia wears nothing, so the method measures it without gear.

The kind is the starting point. The calculator fills both lists from this table, and a species can differ from it: a
ghost is UNDEAD, but wears nothing.

{{< blueprint-table name="equipment" >}}

# 11. Essence

Every species gives one [essence](/docs/mechanics/items-crafting/essences/) when it is etched into a gem. The row in
`data/bestias.yaml` names it:

```yaml
essence: {group: weapon, effect: bane, target: BEAST}
```

- **`group`** is the slot group the essence fits. Start from the role: a brute fits a weapon, a tank an armor or a
  shield, a skirmisher footgear or a garment, a caster headgear, a support or balanced species an accessory.
- **`effect`** comes from that group's list in [Effects](/docs/mechanics/items-crafting/essences/#effects).
- **`target`** says what the effect works on, where it needs one: a kind, an element, a status or an attack.
- **`drawback`** is optional and gives the essence one and a half times its points.

Pick what fits the creature, not what is strongest. A turtle coats armor, a mole digs faster, a wolf makes wounds
bleed. A boss gets a hand-made essence instead, see [Boss Essences](/docs/mechanics/items-crafting/essences/#boss-essences).

# 12. Jobs

A tamed bestia takes [orders](/docs/mechanics/bestias/bestia-ai/) while its master is away. The row in
`data/bestias.yaml` lists the jobs its body allows, and the server refuses any other:

```yaml
jobs: [GUARD, GATHER, MINE, TRANSPORT, FOLLOW, REST]
```

Every species can follow and rest. Go by the body, not the kind: a raccoon's paws craft, a snake carries nothing. A
species without the key can only follow and rest.

{{< blueprint-table name="jobs" >}}

# Worked example: a Lv 2 Burrow Boar

A starter-ring bestia that a new player should be able to fight alone. Lv 2, normal tier, brute, EARTH 1.

| Step       | Result                                                                                                  |
| :--------- | :------------------------------------------------------------------------------------------------------ |
| Master     | Lv 2: STR 10, VIT 10, rest 9; 20 HP; 1.34 s per swing                                                   |
| Targets    | 6 swings; 1.12 damage per second, so a fight of about 8 s costs 9 of the master's 20 HP                 |
| Attributes | STR 3, VIT 9, INT 2, AGI 6, DEX 1, WIL 3                                                                |
| Attacks    | default melee attack every 2.34 s (ASPD 80), plus Tackle (learned at Lv 1), attack power 0.98           |
| HP, mana   | 181 HP, 29 mana                                                                                         |
| Fight      | 6.0 swings, 33 % of the master's HP; 0.41 damage per second from melee, 0.62 from Tackle; threat 0.96   |
| Loot       | {{< item "raw_hide" >}} 60 % (6 coins), {{< item "raw_meat" >}} 30 % (4 coins), {{< item "medicinal_herb" >}} 2 % (5 coins): 4.9 coins against 12    |
| EXP        | `(4 · 2 + 5) · 0.96 · 1.06` = **13**, and 14 at kill time with the element bonus                        |
| Speed      | 3.4 m/s, the fastest a starter species gets                                                             |
| Equipment  | BEAST preset: upper head, armor, garment and both accessories; any armor type                           |

If the boar also dropped a Rough Gemstone (400 coins) 5 % of the time, the loot score would rise to 2.0. With the
slider on _less EXP_ the boar gives 8 EXP. With the slider on _tougher_ it gives 12 EXP and gets 208 HP.

**The blob, measured.** `mob/blob.yml` (Lv 3, 10 HP, STR 2) dies to less than half a swing from a Lv 3
master. Its threat sits at the floor of 0.25, and the method gives it **5 EXP**, the value its YAML already has. By
this method the blob is a critter, which is what it is meant to be.

# Server support

The `bestia/species-data-model` branch of bestia-behemoth gives the mob YAML what this method fills in:

- **`kind`**, from the list in [the compendium entry](#9-the-compendium-entry). Required.
- **`element`** with its level (`EARTH`, `EARTH_2`) and **`size`**. Every hit on a mob is weighed against its
  element.
- **`learnset`**, a list of `{ skill, level }` by `skills.yml` identifier. A bestia, wild or owned, knows each attack
  once it reaches the level.
- **`default-attack`**: `MELEE`, `RANGED` or `BOTH`, and **`aspd`**, how fast it is. The AI profile lists attack
  skills only.
- **`move-speed`**, how fast it walks in metres a second, see [Movement speed](#movement-speed). Required.
- **`name` and `description`**, the English source of the text, see
  [Where the text lives](#where-the-text-lives).
- **`armor-types`** next to the older `equip-slots`, see [step 10](#10-equipment). Armor in `items.yml` has an
  `armor-type`.

The mob YAML has `level-min` and `level-max`, both required, in place of a single level. The same branch makes a wild mob fight at its own level instead of Lv 1, gives it its authored mana, so casting can
run it dry, and switches the server's EXP curve to the one in [Bestias](/docs/mechanics/bestias/bestia/#experience).

The compendium shows a species' temperament under its size and weight, read off its AI profile: _attacks on sight_
(the profile lists `KillEnemy`), _fights back_ (only `KillAttacker`) or _never fights_. It adds the activity, _active
by day_ or _active at night_, only for a species whose profile keeps hours (`activity_cycle`). The game client greys
out armor a bestia cannot wear: its equipment slots refuse the drop, a double click does not try, and the bag dims
the piece and says why. The server still refuses it on its own.

Still open:

- **Mob HP stays a number in the YAML** rather than the HP formula. That is on purpose: this method solves HP to the
  fight it wants.
- **No species keeps hours yet.** Every profile a mob uses is cathemeral, so the compendium shows no activity
  anywhere until profiles get a `diurnal` or `nocturnal` cycle.
- **The web client does not show temperament.** Its compendium has size and weight, but not this.

# Prior art

- **D&D 5e**, _Dungeon Master's Guide_, "Creating a Monster": a monster gets a defensive and an offensive challenge
  rating from tables by level, and the two are averaged. The threat above is the same move. See also
  [Designing Monsters](https://www.a5e.tools/node/995).
- **Pokémon** base stats: a species has a fixed stat total split by its battle role, and the split stays while the
  total grows. Bestia's base values already copy this, see [Base stats](https://bulbapedia.bulbagarden.net/wiki/Base_stat).
- **Time to kill** as the one number that sets a game's pace, from the
  [Warhammer Online design diaries](https://gamebanshee.com/kpuw4) and Sara Jensen Schubert's
  [GDC 2011 talk on RPG math](https://www.engadget.com/2011-10-12-gdc-austin-2011-kingsisles-sara-jensen-schubert-talks-rpg-math.html).
- **Ragnarok Online**: fixed EXP per monster, drop chances in basis points, and the element and size tables the server
  already uses, see [iRO Wiki: EXP](https://irowiki.org/classic/EXP).

# Bestia Blueprint Calculator

{{< include "/docs/mechanics/bestias/bestia-blueprint" >}}
