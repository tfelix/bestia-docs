---
weight: 418
title: Items & Inventory
description: How the zone stores items in containers, when an item gets its own instance, how the live bag and the database stay in step, equipment and professions, using items, and loot on the ground.
---

The item code lives in `servers/zone-server/.../item/`. Items are defined in `items.yml`; the design rules are on
[Items](/docs/mechanics/items-crafting/items/) and [Equipment Design](/docs/mechanics/items-crafting/equipment-design/).
Random stats and enchantments have their own pages: [Item Stats](/docs/server/gameplay/item-stats/) and
[Item Enchantments](/docs/server/gameplay/item-enchantments/).

# Containers hold everything

An `ItemContainer` is the single place items are held. Masters, player bestias, NPCs, chests, storage, guild storage
(`GuildStorage`, one per guild, outliving every world) and mail all own one. A container is a list of
`ContainerSlot`s, and all stacking and merging logic lives in the container, in one place.

Ground items are the one exception: they are ECS entities in the world, not slots in a container (see
[Loot](#loot-on-the-ground)).

## Plain piles and instances

- A **plain** item (a pile of apples) is a slot with a template id and an amount. It has no row of its own.
- An **instance** (`ItemInstance`) is one physical item with state of its own: an upgrade level, who crafted it, its
  wear, its sockets, its rolled stats and enchantments. It never stacks. It is **owner-agnostic**: it keeps its
  identity while it moves between a master's bag, a bestia's bag, the ground and the mail, so nothing is lost in
  transit.

`InventoryService` decides which of the two a new item becomes. Nothing else touches `ContainerSlot` or `ItemInstance`
directly.

## Worn gear stays in the bag

Equipment is held in the same container, its slot marked `equippedIn`. Every removal path refuses a worn slot, so
nothing can be dropped, traded or eaten while it is worn.

# The live bag and the database

The tick cannot wait for a transaction, so an item exists twice:

- The **live bag** is the `Inventory` component on the entity. It is the authority inside the tick.
- The **database** catches up off the tick, on `AsyncJobExecutor` jobs keyed by the master (see
  [Persistence](/docs/server/architecture/persistence/)).

Three entry points keep the two in step:

- **`ObtainItemIntent`.** Anything that gives an entity an item (a handler, a chat command, a script, a pickup)
  attaches an intent to it. `ObtainItemIntentSystem` resolves it on the next tick: checks room, changes the live
  bag, and hands the durable write to `InventoryService`. The intent is a sealed class with `LootItemIntent`,
  `CreateItemIntent` and `CreateItemsIntent`; the system queries each subtype on its own, because the ECS keys
  components by their concrete type.
- **`ItemHandover`.** Moves goods between two holders the caller already checked (ownership, reach, room): bags,
  chests, guild storage, a trade. The goods leave the giver's live bag on the tick, so nothing else can reach them
  any more; the durable move follows as one transaction on the master's job key (a guild storage on its own key).
  Only a failed transaction gives the goods back. At no point do both bags hold them.
- **Consuming.** Crafting, eating and using an item take from the live bag first and from the database afterwards,
  in the same order.

`CarryCapacity` tracks the carried weight against a limit from strength, vitality and level
(`WeightLimitCalculator`), on a scale of 100 per kilogram.

# Equipment

`EquipmentSlot` is Ragnarok Online's classic set without the lower head slot. Its declaration order is a contract:
the bit mask derived from it is stored on each bestia species and exported to the client, so slots may only be
appended.

`EquipmentService` answers "may this be equipped". Structural rules (item and slot) are checked once; the rules about
the wearer (minimum level, novice-only gear) are in `checkStillWearable`, because they can stop holding for gear
already worn. `EquipmentRevalidationService` takes such gear off. On a denial the handler re-sends the authoritative
`Equipment` component, so a client that moved the item optimistically snaps back.

A master's **profession** decides which weapon types and armour weights they may use. The professions are the two
sub-trees of the master skill tree with the most points (`ProfessionResolver`).

`EquipmentWear` wears the weapon in hand down in a fight. At zero durability it falls out of the hand and cannot be
equipped until it is repaired (see [Crafting](/docs/server/gameplay/crafting/)). Light sources burn down in
`LightSourceSystem`.

# Using an item

`UseItemHandler` runs the item's `ItemScript` (`item/script/`), one class per usable item: potions, food and drink, elixirs,
bandages, salves. Other `ItemScript`s live with their feature (fishing, mining, repair kits, bundles). A script returns whether the use happened, and only then is one item consumed, so a script that
finds no target leaves the item in the bag. Scripts run inside the handler's world scope on the tick.

Meals are eaten over a channel on the cast bar (`EatingService`); the meal stays in the bag until the channel is
through, so an interrupted meal costs nothing.

# Loot on the ground

When a mob dies, `MobLootSpawner` rolls its species' drop table (imported at boot from the mob YML) and puts what
drops on the ground with `LootItemEntitySpawner`. Gear with random stats rolls them here, capped at the mob's level;
the roll lies with the item and becomes the copy whoever picks it up gets.

A ground item is an entity with a `GroundItemStack` (what, how many, which instance) and a visual that only tells the
client which mesh to show.

- **Protection.** `LootProtection` holds a list of `LootClaim`s: only these accounts may pick the drop up, for so
  many seconds. Kill loot belongs to the killer's side for `world.loot-protection-seconds` (6 s) and cannot be
  damaged meanwhile; a party's take-turns claim or a hand-over follows. When the last claim runs out, anyone may take
  it. Claims are not persisted, so a restart frees a drop early. Everyone nearby is told the holders.
- **Decay.** What a player drops disappears after `world.ground-item-despawn-after` (7 days, real time), the loot of a
  killed wild creature after `world.kill-loot-despawn-after` (2 days). Unique items stay. The deadline is persisted
  with the item, so a restart does not reset it.
- **Damage.** Area effects can damage and destroy ground items (`GroundItemDamage`); a destroyed stack of mana crystals
  releases its mana where it lay.
- **Pickup rules.** A feature above the item tier can veto a pickup through `GroundPickupRule`, as the post does for a
  fallen mail sack.

A bestia that falls under a Keepsake Ward drops its whole bag as one warded bundle (`item/keepsake/`).
