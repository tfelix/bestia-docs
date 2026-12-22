---
weight: 100
title: Status Values
description: Overview of the status values and derived properties.
---

The **status value** (e.g. INT or STR) is the fundamental number from which all in-game calculations are performed. It is built from three underlying value types, with a fourth category of values derived on top of it:

- **Base Values (BV)**
- **Individual Values (IV)**
- **Effort Values (EV)**
- **Status Based Values (SBV)**

The status value is calculated from the **base value (BV)**, the **individual value (IV)** and the **effort value (EV)**, scaled by the bestia's level (see the formula below).
The base value is a specialized value that is static for every bestia.
The **IVs** are rolled evenly between 0 and 100 when a bestia is caught, or inherited when it hatches. The effort value is determined by the player and can be freely chosen when a level up happens.

**Status Based Values (SBV)** are values which are important for damage calculation but are just derived from status values.

# Status Values

The sophisticated status system describes the current state of a bestia (or simply any living entity) and does not strictly apply only to biological entities. The status system is important to calculate all battle related effects in the game.

All status values are calculated like this:

```kotlin
statusValue = (baseValue + individualValue) * level / 100 + effortValue
```

## Intelligence - INT

- Main influence value for magic domain related effects and power/damage of magic based attacks and skills.
- Increases the duration of magical effects from the player (buffs, skills, etc)
- Increases the total amount of available mana
- Helps to resist Stoning, Blind, Sick, Confused, Controlled and Silenced ([status effects](/docs/mechanics/combat/status-effects/#resist))

## Willpower - WIL

- Helps to resist Frozen, Stoning, Withered, Feared, Controlled and Silenced ([status effects](/docs/mechanics/combat/status-effects/#resist))
- Increases mana regeneration over time
- Increases the duration of magic effects from the player
- Reduces cast duration of spells, see [Cast Time](#cast-time)
- Slightly increases the stamina regeneration
- Slightly increases the total amount of stamina
- Slightly increases resistance against temperature
- Increases the flee rate (dodge chance) against physical attacks
- Increases [construction crafting success chance](/docs/mechanics/items-crafting/crafting/#construction-crafting-success-chance) by 1% every 10 WIL
- Increases [ore refinement success chance](/docs/mechanics/items-crafting/crafting/#ore-refinement-success-chance) by 1% every 10 WIL - holding a furnace at temperature for hours is a matter of patience

## Strength - STR

- Increases damage of physical attacks (and slightly the damage of ranged attacks)
- Increases carry capacity
- Increases the maximum HP amount slightly
- Increases the maximum stamina amount slightly
- Increases [ore refinement success chance](/docs/mechanics/items-crafting/crafting/#ore-refinement-success-chance) by 2% every 10 STR - working the bellows and turning a heavy charge is physical labour
- Helps to resist Stun, Bleeding, Slowed, Withered and Feared ([status effects](/docs/mechanics/combat/status-effects/#resist))

## Vitality - VIT

- Reduces the damage of physical attacks
- Increases the HP regeneration over time
- Increases the maximum amount of HP
- Increases the stamina regeneration
- Increases the maximum amount of stamina
- Increases resistance against temperature
- Helps to resist Stun, Frozen, Poison and Sick ([status effects](/docs/mechanics/combat/status-effects/#resist))

## Dexterity - DEX

- Increases the hit chance of physical based attacks
- Increases the probability of a critical hit
- Increases the damage of ranged attacks
- Increases upgrade chance of items and equipment by 1% every 10 DEX.
- Increases the chance to successfully cut a rune slot into an item by 1% every 10 DEX, see [Item Customization](/docs/mechanics/items-crafting/items/#item-customization).
- Increases [construction crafting success chance](/docs/mechanics/items-crafting/crafting/#construction-crafting-success-chance) by 2% every 10 DEX.
- Helps to resist Burning, Blind and Confused ([status effects](/docs/mechanics/combat/status-effects/#resist))

## Agility - AGI

- Increases the attack rate
- Increases the walking speed
- Increases the dodge chance (flee rate) for physical attacks (melee and ranged)
- Helps to resist Poison, Bleeding, Burning and Slowed ([status effects](/docs/mechanics/combat/status-effects/#resist))

# Status Based Values

These values are highly relevant for battle calculations. The values are derived from the status values.

## Health

HP is the life energy of a Bestia or entity. If the HP reaches 0, the Bestia is killed.

```text
HP = floor(((15 + (baseValueHP * 2 + ivHp) * level / 100 + level) * (1 + VIT * 0.01) + HPModSum) * HPModPerc)
```

### HP Recovery

HP regenerates automatically over time, ticking every 6 seconds. The regeneration rate is doubled while the Bestia is resting.

HP and mana do not regenerate in combat: from a hit dealt or taken until 10 seconds after the last one. The warrior skill Endure lifts that.

```text
BaseHPR = max(1, floor(MaxHP / 200))
HPR = BaseHPR + floor(VIT / 5)
FinalHPR = floor(HPR * (1 + HPRMod * 0.01))
```

`HPRMod` is a percentage bonus contributed by gear, buffs, and passive skills (e.g. an Increase HP Recovery skill).

## Mana

Mana is the energy needed to cast spells or abilities. The more mana the Bestia has, the more and bigger spells she can cast.

```text
MANA = floor(((25 + (baseValueMana * 2 + ivMana) * level / 100 + level) * (1 + INT * 0.01) + ManaModSum) * ManaModPerc)
```

### Mana Recovery

Mana regenerates automatically over time, ticking every 8 seconds. The regeneration rate is doubled while the Bestia is resting.

```text
BaseMPR = 1 + floor(MaxMana / 100) + floor(INT / 6)
MPR = floor(BaseMPR * (1 + MPRMod * 0.01))
```

`MPRMod` is a percentage bonus contributed by gear, buffs, and passive skills.

If INT is 120 or higher, an additional flat bonus is added:

```text
MPR = MPR + 4 + floor((INT - 120) / 2)
```

## Stamina - STA

Stamina is the third core value and measures how worn out a master or a Bestia is. Work, the weather and some skills
spend it. Rest brings back only a little of it; **food** is what keeps a body going.

{{< alert context="warning" text="The stamina formulas below are **temporary** and still subject to balancing. VIT is the main driver, with STR and WIL contributing slightly." />}}

```text
STA = floor(((20 + (baseValueSta * 2 + ivSta) * level / 100 + level) * (1 + VIT * 0.02) + floor(STR / 5) + floor(WIL / 5) + StaModSum) * StaModPerc)
```

These effects apply to masters and their own bestias; wild creatures are not worn down by stamina.

- From 30% stamina to 0% stamina the walkspeed linearly decreases by 50%. The speed follows stamina in steps of 5%.
- A stamina below 10% stops the mana and HP generation
- A stamina below 5% leads to a slow HP drop over time
  - 0.3% of max HP (at least 1 HP) every 30 seconds, which takes a body from full health to death in a little under 3 hours. It can kill.
- The chat tells the player once each time they (or one of their bestias) fall below 30%, 10% and 5%.
- Stamina comes back from food, and a little from rest, see below.

### Work

Every unit of work costs stamina: an item picked up, a tree felled, an item crafted, ore dug, a second of building.
An hour of steady work costs about 35 stamina, about one common meal.

Work also leaves the worker **Worn out** for 30 minutes after its last unit. While worn out, rest brings back no
stamina at all; only food does. So a worker who does not eat cannot work, rest a moment and work on.

### Stamina Recovery

Masters and their Bestias get stamina back by themselves **only while they rest**, ticking every 10 seconds:

- **Resting** is sitting or lying down (the `/sit` and `/lie` emotes), sleeping, or, for a Bestia under orders, idling
  at home with nothing to do. Walking ends it.
- Rest brings stamina back to **30%** of the maximum at most. Food fills it further.
- Rest gives half of the rate below.
- Rest gives nothing while the body is **Worn out**, or while the weather is too cold or too hot for it, see
  [Weather and Bestia](/docs/mechanics/bestias/weather-and-bestia/).

Wild creatures recover at the full rate, at any time.

```text
BaseSTR_rec = max(1, floor(MaxSta / 150))
STAR = BaseSTR_rec + floor(VIT / 6) + floor(WIL / 8)
FinalSTAR = floor(STAR * (1 + STARMod * 0.01))
```

`STARMod` is a percentage bonus contributed by gear, buffs, and passive skills. For a bestia, the weather it likes or
dislikes also adds to it, see [Weather and Bestia](/docs/mechanics/bestias/weather-and-bestia/#weather-likes-and-dislikes).

## Hit Rate - HIT

Calculates the chance of hitting an enemy.

```text
HIT = floor((175 + BaseLv + DEX + floor(WIL ÷ 3) + HitModSum) * HitModPerc)
```

The chance to land a hit is calculated as `(AttackerHit - DefenderFlee)%`. The chance can neither be higher than 100% nor lower than 5%.

## Flee Rate - FLEE

This is the dodge rate of physical attacks (magic attacks can not be dodged).

```text
FLEE = floor((100 + BaseLv + AGI + Floor(WIL ÷ 5) + FleeModSum) * FleeModPerc)
```

## Critical Hit - CRIT

The Critical Hit rating, which increases damage by (40 + CRIT)%. Offensive attacks do not take CRIT into account except for a few exceptions. Critical Hit also ignores Flee rate and both kinds of defense, [hard](/docs/server/gameplay/battle/#physical-attacks) and soft. Critical Hit Rate is doubled when wielding a Katar type weapon. Critical Hit rate is reduced based on the enemy's Critical Hit Shield.

```text
CRIT = WIL ÷ 3 + Bonus
```

- Critical damage always goes with the highest weapon level variance

## Soft Defense - SDEF

Soft defense, also known as "VIT" defense, reduces incoming physical damage directly, on top of the [hard defense](/docs/server/gameplay/battle/#physical-attacks) granted by armor and other equipment. It uses the player formula of Ragnarok Online (pre-renewal): half of VIT, plus a random part that is rolled for every hit.

```text
SoftDEF = floor(VIT / 2) + rnd(0 … floor(VIT × (VIT − 15) / 150))
```

Below 16 VIT there is no random part. At the same level, soft defense takes about 15% off a hit. The older formula `VIT + STR/5 + AGI/5 + BaseLv/4` took about half of it. With that formula, every point of VIT from gear brought a fighter closer to immunity.

## Soft Magic Defense - SMDEF

Soft magic defense, also known as "INT" magic defense, reduces incoming magic damage directly.

```text
SoftMDEF = (floor(INT + (VIT / 5) + (DEX / 5) + (BaseLv / 4)) + SoftMdefModAdditive) × SoftMdefMod%
```

## Attack Speed - ASPD

The attack speed describes how quickly basic attacks can be performed. It depends on the following criteria:

- The player's class.
- The player's weapon type.
- Increasing AGI to gain higher Attack Speed. (DEX provides negligible Attack Speed increases)
- Wearing a shield applies a flat Attack Speed penalty (the `ShieldPenalty` in the formula below) that depends on the specific shield.
- Some items, skills and equipments can either increase or decrease Attack Speed.

```text
StartASPD = 150
EquipASPD % = [ { 195 − BaseASPD } × EquipASPDMod ]
BaseASPD = [ 200 − { 200 − [StartASPD + ShieldPenalty + √(AGI × 10 + DEX × 0.2) ] } × { 1 − PotionASPDMod − SkillASPDMod } ]
FinalASPD = BaseASPD * EquipASPD%  + EquipASPDFixed
```

The hits per second are calculated like this:

```text
Hit/s = 1000 / ((200 - ASPD) * 10 + 70)
```

## Attack - ATK

This is derived from the player's Base Level, STR, DEX, and WIL. This is always considered as Neutral property.

```text
ATK = (BaseLevel ÷ 4) + STR + (STR ÷ 10)² + (DEX ÷ 5) + (WIL ÷ 3)
```

when using ranged weapons the formula becomes:

```text
ATK = (BaseLevel ÷ 4) + DEX + (DEX ÷ 10)² + (STR ÷ 5) + (WIL ÷ 3)
```

The squared term comes from Ragnarok Online. It lets attack grow faster than the flat soft defense at high levels.

{{< alert context="warning" text="Bestia has no stat cap, and Ragnarok Online's squared terms rely on its cap of 99. A build that stacks one attribute with gear grows very fast: a full set of top-rolled STR items at Lv 100 deals about ten times the damage of a master without gear. See [Forging](/docs/mechanics/items-crafting/crafting/#what-the-numbers-mean)." />}}

### Weapon Attack - WATK

This is derived from a player's equipped weapon and STR or DEX depending on your weapon type. Variance, StatBonus, and OverUpgradeBonus is not shown in the character window.

```text
WATK = (BaseWeaponDamage + Variance + StatBonus + RefinementBonus + OverUpgradeBonus) × SizePenalty
```

### Size

`SizePenalty` is Ragnarok Online's pre-renewal table: how well a weapon type fits the size of the body it hits. It
weighs the weapon's attack only, never the attributes behind it. Bare hands, and so every wild bestia's own attack,
hit every size alike, and spells ignore size.

| Weapon | Small | Medium | Big |
|---|---|---|---|
| Bare hands, wand, staff | 100 % | 100 % | 100 % |
| Dagger | 100 % | 75 % | 50 % |
| Fist weapon | 100 % | 100 % | 75 % |
| Whip | 75 % | 100 % | 50 % |
| Sword, instrument | 75 % | 100 % | 75 % |
| Greatsword, spear, polearm | 75 % | 75 % | 100 % |
| Axe, great axe | 50 % | 75 % | 100 % |
| Mace, hammer, tool | 75 % | 100 % | 100 % |
| Tome | 100 % | 100 % | 50 % |
| Bow, crossbow, sling, thrown | 100 % | 100 % | 75 % |

A master counts as medium. Every species names its size in the [Bestia Database](/docs/mechanics/bestias/bestia-database/).

## Magic Attack - MATK

This is derived from the player's Base Level, INT, and WIL. Just like ATK, this is always considered as Neutral property unless a spell defines otherwise.

```text
MATK = (BaseLevel ÷ 4) + INT + (INT ÷ 7)² + (WIL ÷ 5)
```

## Cast Time

Willpower shortens every cast bar, and gear and buffs (Suffragium, a cast-time stat) take their share off what is left.
A fifth of the cast always remains. The area attacks of wild bestias ignore Willpower, see
[Designing a Bestia](/docs/mechanics/bestias/bestia-design/#area-attacks-have-a-cast-bar).

```text
CastTime = BaseCastTime × (1 - WIL ÷ 150) × (1 - CastTimeReduction%)      at least BaseCastTime ÷ 5
```

**Whoever casts stands still.** The caster finishes the step it is on and cannot walk until the bar is full or broken off.
Only [Free Cast](/docs/mechanics/master/scholar-tree/#skill-free-cast) lets a Sage walk on.

**A hit breaks the cast off**, and so do a stun, a freeze, fear and silence. A cast that is broken off costs neither mana
nor cooldown. Interrupt resistance, a stat only Free Cast gives so far, is the chance to cast on through a hit. No hit
breaks off the cast of a boss.

# Effort Values

Upon level up of a Bestia or Master it gains **gain points** which the player is free to distribute into the **effort values**
of any of the status values. One point into the effort value will directly add 1 point to the respective Status Value.

Once spent, these points are fixed and cannot be re-distributed anymore (there might be quests or NPCs which
are able to reset these values a certain number of times).

The gain points for a level up is calculated like this:

```text
effGain = 5 + floor(reachedLevel / 2)
```

The amount of Gain Points the player needs to spend in order to raise an **effort value** is calculated like this:

```text
effGainNeeded = max(1, (nextEffValue / 3))
```

# Individual Values

The individual values **IVs** are rolled when a Bestia is caught, evenly between 0 and 100, so it is possible to find
better or worse Bestia. By [breeding Bestia](/docs/mechanics/bestias/bestia/#breeding) these IVs are subject to
manipulation by the player and it is possible to make stronger Bestia in a controlled way. A bestia master always has
IVs of 50 for every stat.

An IV adds `IV * level / 100` to one of the six status values, so a perfect IV is worth `+100` at Lv. 100 and nearly
nothing at Lv. 1. The HP, Mana and Stamina IVs enter the pool formulas above as `ivHp`, `ivMana` and `ivSta`.

# Base Values

Every Bestia has base values upon which the status values are calculated. With setting these values some baseline for status values can be controlled from the designer. Every status has its designated base value.

For other non-Bestia based entities like items or buildings etc. base values are usually generated via a ruleset and are assigned in a static manner.

# Status Effects

A status effect is a temporary condition on top of an entity's status values. Every effect, how it is resisted and
the rules they share are on the [Status Effects](/docs/mechanics/combat/status-effects/) page.

Each attribute helps to resist some effects, always together with a second attribute. No attribute alone makes an
entity immune: resist is capped at 80%.
