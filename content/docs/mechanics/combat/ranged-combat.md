---
weight: 120
title: Ranged Combat
description: Bows, the quiver and how arrows are spent.
---

A ranged weapon turns the basic attack into a shot. Each shot spends one piece of ammunition from the quiver. The
ammunition adds its own attack and decides the element of the shot.

# Ranged Weapons

A ranged weapon goes in the weapon slot. It names two things:

- **Its range**, in tiles. The player walks only this close to the target before shooting.
- **The kind of ammunition it fires**, such as arrows. A bow never shoots anything else, even when the quiver holds it.

Bows and crossbows are two-handed. While one is worn, nothing can be worn in the shield slot. Putting one on takes off
what the shield slot holds, and putting something in the shield slot takes the bow or crossbow off.

# The Quiver

The quiver is a list of up to five ammunition items, in the order they are shot. It does not hold the ammunition
itself: it points at the ammunition in the bag.

- **The ammunition stays in the bag.** It still counts towards the weight limit. It can be traded, stored and dropped
  like any other item.
- **The first entry that fits is shot.** An entry is skipped when its ammunition does not fit the weapon, or when the
  bag holds none of it.
- **An empty entry stays.** When an entry runs out, it is kept and drawn dimmed. Buying or crafting more of that
  ammunition fills it again without a click.

In the character window (Alt+T) the quiver is the row of five slots below the gear. Drop ammunition from the bag into a slot,
or double click it in the bag while the character window is open. Drag an entry to another slot to change the order.
Double click an entry to take it out.

Every master and every player Bestia has a quiver of its own.

# Throwing

Throwing knives, darts, javelins, flasks and the like are ammunition too: they go in the quiver like arrows. An
empty right hand throws them, so no weapon is needed and every master may throw. A shield or a tome may stay in the
left hand.

- **Thrown ammunition and a weapon exclude each other.** Putting something to throw in the quiver takes the weapon out
  of the hand, and putting a weapon on takes the thrown ammunition out of the quiver. Both stay in the bag.
- **A throw reaches as far as the piece thrown:** 8 tiles for a throwing knife up to 13 for the Philosopher's Orb,
  about as far as a sling. Vulture's Eye adds to it.
- **Each throw spends one piece,** with its own attack, element and effect, so a Fire Flask strikes as Fire. The
  Philosopher's Orb is the one that comes back: it wears a point per throw instead, and breaks at zero.
- **One craft makes ten pieces,** which costs more per piece than arrows.

# Shooting

Each shot takes one piece of ammunition out of the bag. Nothing is spent while the target is out of range, so stepping
away from a shooter does not waste their arrows.

When the quiver has nothing left that fits the weapon, the attack stops and the player is told. A bow is not swung as a
club.

## Damage

A shot uses the ranged formula on [Status Values](/docs/mechanics/combat/statusvalues/#attack---atk): DEX takes the place
STR has for a melee attack. On top of the weapon attack it adds the attack of the ammunition. Armor counts more against
a shot than against a swing, see [Soft Defense](/docs/mechanics/combat/statusvalues/#soft-defense---sdef).

The shot has the element of its ammunition. A regular arrow is Neutral.

## Special Ammunition

Ammunition can carry an effect of its own: it can change the damage roll, or act on a hit. Hunters make the special
arrows with [Arrow Crafting](/docs/mechanics/master/warrior-tree/#skill-arrow-crafting), twenty at a time from twenty
regular arrows and one material. The skill's level decides which they can make.

| Arrow | Element | Attack | Effect | Material | Arrow Crafting |
|---|---|---|---|---|---|
| Arrow | Neutral | 3 | - | 2 Reed Stalks, 1 Feather | 1 |
| Steel Arrow | Neutral | 7 | - | Steel Ingot | 2 |
| Sharp Arrow | Neutral | 3 | +20 % critical chance | Sharp Fang | 2 |
| Fire Arrow | Fire | 3 | - | Ember Core | 3 |
| Crystal Arrow | Water | 3 | - | Frost Crystal | 3 |
| Wind Arrow | Wind | 3 | - | Storm Feather | 3 |
| Stone Arrow | Earth | 3 | - | Earth Crystal | 3 |
| Silver Arrow | Holy | 3 | - | Silver Ingot | 4 |
| Shadow Arrow | Shadow | 3 | - | Shadow Shard | 4 |
| Poison Arrow | Poison | 3 | 20 % chance to poison | Venom Sac | 4 |
| Stun Arrow | Neutral | 3 | 10 % chance to stun | Lodestone | 5 |

The chance to poison or stun is rolled against the target's resistance like any other
[status effect](/docs/mechanics/combat/status-effects/#resist). An element can heal what it cannot hurt: a poison or
shadow arrow restores an undead target instead, see the [element table](/docs/server/gameplay/battle/#element-heals).
Boulderkin and Crag Rams drop the Earth Crystal. The [Item Database](/docs/mechanics/items-crafting/item-database/?category=ammo) lists
every kind of ammunition.

# Bestias With Bows

A player Bestia with a weapon slot can wear a ranged weapon. While its quiver has ammunition for it, the Bestia keeps its
distance and shoots instead of using its own default attack. When the quiver runs dry, it closes in and fights with its
own attack again. The owner is not told.

Wild Bestias never wear gear. A species whose default attack is ranged shoots without ammunition.

# Novice Bow

Every new master starts with a {{< item "novice_bow" >}} and 100 arrows in the bag. The novice knife stays in hand, and the quiver
already points at the arrows, so putting the bow on is all it takes to shoot.

| Item       | Type   | ATK | Range    | Notes                    |
| ---------- | ------ | --- | -------- | ------------------------ |
| {{< item "novice_bow" >}} | Weapon | 7   | 12 tiles | Two-handed, every master |
| {{< item "arrow" >}} | Ammo   | 3   | -        | Neutral, weighs 0.01 kg  |

# Hunting Bow

The Novice Bow stops working once a master puts a point into any tree but Novice. A Hunter shoots the
[bow skills](/docs/mechanics/master/warrior-tree/#hunter) with the {{< item "hunting_bow" >}}. For now only a game master can hand it
out.

| Item        | Type   | ATK | Range    | Notes                         |
| ----------- | ------ | --- | -------- | ----------------------------- |
| {{< item "hunting_bow" >}} | Weapon | 22  | 12 tiles | Two-handed, from Lv. 10       |
