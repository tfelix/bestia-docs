---
weight: 220
title: Craftsman Tree
description: "Blacksmith, Artificer and Alchemist: the skills that discover, produce, refine and enchant items."
---

The workbenches, forges and cauldrons of the tradesfolk turn raw ambition into things a player can actually use. Every blade, trinket and bottled miracle a master ever relies on started out as somebody's Craftsman skill paying off.

Crafting always runs in two phases: a Craftsman first **discovers a blueprint** by experimenting with raw materials, then **produces** that item from it as often as they like. The skills below govern how reliably a Craftsman discovers, produces and refines within their trade — see [Item Crafting](/docs/mechanics/items-crafting/crafting/#item-crafting) for the full system.

{{< alert context="info" text="A skill that works at a station unlocks the kit for that station at Lv. 1. The kit is crafted in Handiwork and placed from the bag, see [Crafting Stations](/docs/mechanics/items-crafting/crafting-stations/#kits-place-stations)." />}}

```mermaid
graph TD
    Carpentry["Carpentry (1-10)"]
    UpgradeEquipment["Upgrade Equipment (1)"]
    MasterCraftsman["Master Craftsman (1-5)"]
    ItemCustomization["Item Customization (1-10)"]
    Gate["5+ pts in Craftsman Tree"]
    Blacksmith["Blacksmith"]
    Artificer["Artificer"]
    Alchemist["Alchemist"]

    Carpentry -->|Lv.3| MasterCraftsman
    Carpentry -->|Lv.3| ItemCustomization
    Carpentry -.-> Gate
    MasterCraftsman -.-> Gate
    ItemCustomization -.-> Gate
    UpgradeEquipment -.-> Gate
    Gate -.->|unlocks| Blacksmith
    Gate -.->|unlocks| Artificer
    Gate -.->|unlocks| Alchemist
```

<br>
{{< skill name="Carpentry" maxLevel="10"
    type="Active" manaCost="20" cooldown="0s" range="2" target="Workbench"
    description="Turns raw timber and honest labor into the workbenches, furniture and structures every settlement needs to stand on its own." >}}

Lv. 1 allows you to build a {{< item "workbench_kit" "workbench" >}}, which you can use for crafting. The time it needs to craft an item depends on the item level you want to craft.

Carpentry also makes the kits for the buildings in the wild: the Observation Outpost, the {{< item "mining_shaft_kit" "Mining Shaft" >}} and the
Lumberjack Cabin. To build one, the master needs level 1 of the skill that uses it.

For [player settlements](/docs/mechanics/towns-trade/player-settlements/) it makes the post office kit (Lv. 3) and the
auction house kit (Lv. 5).

| Lv. | Success Chance | Max Item Level |
| --- | -------------- | -------------- |
| 1   | +5%            | 10             |
| 2   | +10%           | 20             |
| 3   | +15%           | 30             |
| 4   | +20%           | 40             |
| 5   | +25%           | 50             |
| 6   | +30%           | 60             |
| 7   | +35%           | 70             |
| 8   | +40%           | 80             |
| 9   | +45%           | 90             |
| 10  | +50%           | 100+           |

This bonus is added on top of the item-level base chance and the crafter's DEX/WIL — see
[Construction Crafting Success Chance](/docs/mechanics/items-crafting/crafting/#construction-crafting-success-chance) for the full formula.

{{< /skill >}}

{{< skill name="Master Craftsman" maxLevel="5" requires="Carpentry Lv. 3"
    type="Passive"
    description="A lifetime of calluses paid off - tools answer faster and structures rise quicker under this Craftsman's hand, and the Bestia working alongside them keep pace." >}}

| Lv. | Construction Time Reduction | Success Chance |
| --- | --------------------------- | -------------- |
| 1   | 10%                         | +2%            |
| 2   | 20%                         | +4%            |
| 3   | 30%                         | +6%            |
| 4   | 40%                         | +8%            |
| 5   | 50%                         | +10%           |

This bonus is added on top of the item-level base chance and the crafter's DEX/WIL — see
[Construction Crafting Success Chance](/docs/mechanics/items-crafting/crafting/#construction-crafting-success-chance) for the full formula.

{{< /skill >}}

{{< skill name="Upgrade Equipment" maxLevel="1"
    type="Active" manaCost="18" cooldown="0s"
    description="Time spent far from settlements teaches a Craftsman to adapt and improvise, reworking weapons and armor in the field to better suit their needs." >}}

Allows you to perform upgrades of armor and weapons. There is a chance this fails and potentially destroys your equipment.

See [Weapon Refinement](/docs/mechanics/items-crafting/items/#weapon-refinement) and [Armor Refinement](/docs/mechanics/items-crafting/items/#armor-refinement) for the upgrade chances and effects.

{{< /skill >}}

{{< skill name="Item Customization" maxLevel="10" requires="Carpentry Lv. 3"
    type="Active" manaCost="23" cooldown="0s"
    description="A meticulous rework that opens sockets in an item's frame, so that an Artificer's essence gems can be set into it later." >}}

Requires an {{< item "engraving_set" >}} which will be consumed in the process. You can choose how many slots you want to put into an item. But every slot makes it harder to succeed. Every extra slot above 1 reduces the success chance by 40%.

The Success Chance below is added on top of a **base chance that drops as the item's own level rises**. See [Item Customization](/docs/mechanics/items-crafting/items/#item-customization) for the full formula and worked examples.

| Lv. | Success Chance | Destroy Chance On Failure | Max Slots |
| --- | -------------- | ------------------------- | --------- |
| 1   | +10%           | 30%                       | 1         |
| 2   | +20%           | 28%                       | 1         |
| 3   | +30%           | 26%                       | 1         |
| 4   | +40%           | 24%                       | 2         |
| 5   | +50%           | 22%                       | 2         |
| 6   | +60%           | 20%                       | 2         |
| 7   | +70%           | 18%                       | 3         |
| 8   | +80%           | 16%                       | 3         |
| 9   | +90%           | 14%                       | 3         |
| 10  | +100%          | 12%                       | 3         |

{{< /skill >}}

# Blacksmith

Steel remembers who beat it into shape. Blacksmiths turn raw ore into the finest weaponry and armor, which protects its wearer even in the midst of the harshest environments and hottest battles.

{{< alert context="info" text="This tree is enabled as soon as you have 5 Lv. or more into [craftsman tree](/docs/mechanics/master/craftsman-tree/)" />}}

The Blacksmith has two routes. The **Forger** smelts ore and forges weapons and armor. The **Refiner** repairs and upgrades what already exists.

```mermaid
graph TD
    ItemCustomization[/"Item Customization (Craftsman Tree)"/]
    UpgradeEquipment[/"Upgrade Equipment (Craftsman Tree)"/]
    OreRefinement["Ore Refinement (1-3)"]
    ForgeWeapon["Forge Weapon (1-10)"]
    ForgeArmor["Forge Armor (1-10)"]
    EquipmentRepair["Equipment Repair (1-5)"]
    WeaponryResearch["Weaponry Research (1-5)"]
    MasterSmith["Master Smith (1-5)"]

    ItemCustomization -->|Lv.5| ForgeWeapon
    ItemCustomization -->|Lv.5| ForgeArmor
    OreRefinement -->|Lv.1| ForgeWeapon
    OreRefinement -->|Lv.1| ForgeArmor
    UpgradeEquipment -->|Lv.1| WeaponryResearch
    OreRefinement -->|Lv.3| EquipmentRepair
    EquipmentRepair -->|Lv.3| WeaponryResearch
    ForgeWeapon -->|Lv.8| MasterSmith
    ForgeArmor -->|Lv.8| MasterSmith
```

<br>
{{< skill name="Ore Refinement" maxLevel="3"
    type="Active" manaCost="18" castTime="10s" cooldown="0s"
    description="Feeds raw ore to the roar of the furnace, coaxing out the pure ingots every weapon and suit of armor is ultimately built from." >}}

Lv. 1 allows you to place a {{< item "furnace_kit" "Furnace" >}}. Every batch burns fuel:
{{< item "coal" >}}. A failed smelt loses both the ore and the fuel.

| Lv. | Ore Refinement Success |
| --- | ---------------------- |
| 1   | +30%                   |
| 2   | +60%                   |
| 3   | +90%                   |

There is **no ore level cap** - the bonus is added on top of an ore-level base chance that starts at `30%` for
{{< item "tin_ore" "Tin" >}} and {{< item "copper_ore" "Copper" >}} and keeps falling by 1%
per ore level above 10, plus the smith's STR and WIL. Even a maxed smith loses roughly every second batch of
{{< item "adamantium_ore" >}}. See
[Ore Refinement Success Chance](/docs/mechanics/items-crafting/crafting/#ore-refinement-success-chance) for the full formula and
[Refining](/docs/mechanics/items-crafting/natural-resources/#refining) for the level of every ore.

{{< /skill >}}

{{< skill name="Forge Weapon" maxLevel="10" requires="Ore Refinement Lv. 1 and Item Customization Lv. 5"
    type="Active" manaCost="23" castTime="10s" cooldown="0s" range="2" target="Forge"
    description="Discovers and forges weapon blueprints from smelted ingots - the Blacksmith's bread and butter. Higher skill levels reliably reach higher-level weapons; blueprints far above your skill can still be attempted, just at a steeply falling chance." >}}

Lv. 1 allows you to place a Forge.

| Lv. | Success Chance | Reliable Item Level |
| --- | -------------- | ------------------- |
| 1   | +5%            | 10                  |
| 2   | +10%           | 20                  |
| 3   | +15%           | 30                  |
| 4   | +20%           | 40                  |
| 5   | +25%           | 50                  |
| 6   | +30%           | 60                  |
| 7   | +35%           | 70                  |
| 8   | +40%           | 80                  |
| 9   | +45%           | 90                  |
| 10  | +50%           | 100+                |

There is **no hard cap**. A blueprint above the reliable item level can still be attempted - every item level above it
costs another `5%` success chance. A Lv. 5 smith reaching for a level 80 weapon is working at a deep penalty, not
against a locked door. See [Item Crafting](/docs/mechanics/items-crafting/crafting/#item-crafting) for the full roll.

The reliable item level also caps the random stats a forged copy can roll, see [The Cap](/docs/mechanics/items-crafting/crafting/#the-cap).

{{< /skill >}}

{{< skill name="Forge Armor" maxLevel="10" requires="Ore Refinement Lv. 1 and Item Customization Lv. 5"
    type="Active" manaCost="23" castTime="10s" cooldown="0s" range="2" target="Forge"
    description="The counterpart to Forge Weapon: discovers and forges armor blueprints - plate, mail and shields - from smelted ingots. Higher skill levels reliably reach higher-level armor; blueprints far above your skill can still be attempted, just at a steeply falling chance." >}}

Lv. 1 allows you to place a Forge.

| Lv. | Success Chance | Reliable Item Level |
| --- | -------------- | ------------------- |
| 1   | +5%            | 10                  |
| 2   | +10%           | 20                  |
| 3   | +15%           | 30                  |
| 4   | +20%           | 40                  |
| 5   | +25%           | 50                  |
| 6   | +30%           | 60                  |
| 7   | +35%           | 70                  |
| 8   | +40%           | 80                  |
| 9   | +45%           | 90                  |
| 10  | +50%           | 100+                |

Same rule as [Forge Weapon](#skill-forge-weapon): no hard cap, but every item level above the reliable one costs another
`5%` success chance. Alchemy also brews the cures for body effects, such as an Antidote against
[Poison](/docs/mechanics/combat/status-effects/#all-status-effects). Status Recovery only clears the mind. The reliable item level caps random stats the same way.

{{< /skill >}}

{{< skill name="Weaponry Research" maxLevel="5" requires="Equipment Repair Lv. 3 and Upgrade Equipment Lv. 1"
    type="Passive"
    description="Deeper knowledge of weapons and armor that raises the odds of successfully [refining](/docs/mechanics/items-crafting/items/#weapon-refinement) either one further after forging. If an upgrade fails the equipment can be destroyed." >}}

| Lv. | Upgrade Success | Forging Success |
| --- | --------------- | --------------- |
| 1   | +8%             | +2%             |
| 2   | +16%            | +4%             |
| 3   | +24%            | +6%             |
| 4   | +32%            | +8%             |
| 5   | +40%            | +10%            |

{{< /skill >}}

{{< skill name="Equipment Repair" maxLevel="5" requires="Ore Refinement Lv. 3"
    type="Active" manaCost="33" castTime="3s" cooldown="0s" range="2" target="Forge"
    description="Hammers dents from armor and sets a fresh edge to broken blades, coaxing worn-out equipment back into fighting shape." >}}

Restores the [durability](/docs/mechanics/items-crafting/items/#damaging-of-items) of weapons, armor and tools alike, broken
ones too. Those are the only things in the world that wear out and can be repaired. A [light source](/docs/mechanics/world/environment/#light-sources) burns
down as well, but burnt time is gone: no repair gives it back.

| Lv. | Max Item Level |
| --- | -------------- |
| 1   | 20             |
| 2   | 40             |
| 3   | 60             |
| 4   | 80             |
| 5   | 100+           |

At Lv. 2 the blacksmith can also make [repair kits](/docs/mechanics/items-crafting/items/#repair-kits) at the forge.
A kit repairs one item anywhere, at any item level.

{{< /skill >}}

{{< skill name="Master Smith" maxLevel="5" requires="Forge Weapon Lv. 8 and Forge Armor Lv. 8"
    type="Passive"
    description="The capstone of the forge. Makes a Blacksmith's hands steady enough to trust with the rarest ore." >}}

| Lv. | Forging Chance | Upgrade Chance |
| --- | -------------- | -------------- |
| 1   | +5%            | +5%            |
| 2   | +10%           | +10%           |
| 3   | +15%           | +15%           |
| 4   | +20%           | +20%           |
| 5   | +25%           | +25%           |

{{< /skill >}}

# Artificer

Where Blacksmiths hammer steel, Artificers coax it into remembering spells. This path inscribes magic onto items, binds it to triggers, and crystallizes raw mana into shards other professions can build on.

{{< alert context="info" text="This tree is enabled as soon as you have 5 Lv. or more into [craftsman tree](/docs/mechanics/master/craftsman-tree/)" />}}

```mermaid
graph TD
    ItemCustomization[/"Item Customization (Craftsman Tree)"/]
    ManaHarvester["Mana Harvester (1-10)"]
    ManaflowExpert["Manaflow Expert (1-5)"]
    RunicEtching["Runic Etching (1-10)"]
    MagicArtisan["Magic Artisan (1-10)"]

    ManaHarvester -->|Lv.3| ManaflowExpert
    ItemCustomization -->|Lv.3| RunicEtching
    RunicEtching -->|Lv.5| MagicArtisan
    ManaflowExpert -->|Lv.3| MagicArtisan
```

<br>
{{< skill name="Mana Harvester" maxLevel="10"
    type="Active" manaCost="19" castTime="10s" cooldown="30s" range="2" target="Ground"
    description="Build and run Mana Harvesters, which grow mana crystals out of mana dust and the mana in the air around them. The richer the land in [mana](/docs/mechanics/world/environment/#mana-concentration), the faster they grow, and every crystal takes its mana out of the land." >}}

The cast opens the crafting window on the {{< item "mana_harvester_kit" >}}: 4 Copper Ingots, 2 Glass and 2 Mana
Crystals. The kit goes down anywhere, in the wild as well as in a town. Click the finished harvester to open its
window. Only you can open it, but anyone can knock it down.

**Load it with dust.** A harvester holds up to 20 {{< item "mana_essence" >}}, {{< item "pure_mana_essence" >}} or
{{< item "mana_concentrate" >}}, one kind at a time, and each crystal uses one. It keeps growing while you are away or
logged out. Its tray holds 20 crystals, and a full tray stops it until you take some out. The
[Companion App](/docs/mechanics/companion-app/) shows how far each of your harvesters has got.

**The mana sets the time.** Only the mana in the air decides how long one crystal takes, and there is no cap:

| Mana density | Where                | One crystal   |
| ------------ | -------------------- | ------------- |
| 0.10         | most new land        | about 8 h     |
| 0.30         |                      | about 1 h     |
| 0.65         | the best start land  | about 15 min  |
| 1.0          | a full field         | about 7 min   |
| 3.0          | close to a Wound     | about 1 min   |

That is `10 s + 400 s / density^1.86`, and the skill cuts it further, see the table below. Below a density of 0.02
there is nothing to draw, and the harvester stands still.

**The skill sets the crystal.** Every crystal starts as a {{< item "mana_crystal" >}} and climbs the ladder one step at
a time: {{< item "blue_mana_crystal" >}}, {{< item "yellow_mana_crystal" >}}, {{< item "red_mana_crystal" >}},
{{< item "blackstar_crystal" >}}, {{< item "crystal_of_eternity" >}}. Each step succeeds with

```text
15% + 2.5% per skill level + 25% x density (up to 1.0)
    + 5% for Pure Mana Essence, + 10% for Mana Concentrate
```

and it never climbs past the highest crystal your level allows. A harvester at level 10 on a full field (density 1.0
or more) also has a 0.15% chance per crystal of a {{< item "primordial_riftborn_crystal" >}}, the rarest crystal there
is. Nothing else grows one.

For example, at level 10 on a full field with Mana Essence each step succeeds 65% of the time: 65% of the crystals are
Blue or better, 42% Yellow or better, 27% Red or better, 18% Blackstar or better and 12% Crystals of Eternity.

**It drains the land.** Each crystal takes its mana out of the land around the harvester: a Mana Crystal the least,
every tier above twice as much. One harvester running all day on rich land lowers its surroundings by about a tenth,
and several in one valley drain it clearly. That is one of the ways players hold back
[rifts](/docs/mechanics/world/world-events/#rifts). A harvester that is knocked down shatters the crystals in its tray
and the one growing, and their mana goes back into the land where it stood. The dust is lost.

| Lv. | Time Reduction | Second Crystal | Highest Crystal         | Harvesters |
| --- | -------------- | -------------- | ----------------------- | ---------- |
| 1   | 5%             | 3%             | Blue                    | 1          |
| 2   | 10%            | 6%             | Blue                    | 1          |
| 3   | 15%            | 9%             | Yellow                  | 1          |
| 4   | 20%            | 12%            | Yellow                  | 2          |
| 5   | 25%            | 15%            | Red                     | 2          |
| 6   | 30%            | 18%            | Red                     | 2          |
| 7   | 35%            | 21%            | Blackstar               | 3          |
| 8   | 40%            | 24%            | Blackstar               | 3          |
| 9   | 45%            | 27%            | Crystal of Eternity     | 3          |
| 10  | 50%            | 30%            | Crystal of Eternity     | 4          |

**Second Crystal** is the chance that a crystal comes out twice. **Harvesters** is how many you may run at once; one
still being built counts.

{{< /skill >}}

{{< skill name="Manaflow Expert" maxLevel="5" requires="Mana Harvester Lv. 3"
    type="Active" manaCost="22" castTime="10s" cooldown="0s" range="2" target="Gem Cut Station"
    description="Shapes mana crystals into the parts magic is built from: trap cores for the stronger Bestia traps, Altar Foci for the Magic Artisan, and the runes Teleport and Warp Portal burn." >}}
The shaping is done at a Gem Cut Station, the same one a Miner's
[Gem Cutting](/docs/mechanics/master/survival-tree/#skill-gem-cutting) uses. The cast opens its recipes there. No part is
known from the start: every one is [discovered](/docs/mechanics/items-crafting/crafting/#discovery-learning-a-blueprint) from the crystals and
metals it is made of.

A rank shapes crystals up to one tier above it. The parts of a higher crystal stay out of the list until the rank is
reached.

| Lv. | Success Chance | Highest Crystal                                                         |
| --- | -------------- | ----------------------------------------------------------------------- |
| 1   | +4%            | {{< item "blue_mana_crystal" >}}                                        |
| 2   | +8%            | {{< item "yellow_mana_crystal" >}}                                      |
| 3   | +12%           | {{< item "red_mana_crystal" >}}                                         |
| 4   | +16%           | {{< item "blackstar_crystal" >}}                                        |
| 5   | +20%           | {{< item "crystal_of_eternity" >}}, {{< item "primordial_riftborn_crystal" >}} |

| Part                                 | Ingredients                                                                  | Lv. | Base Chance |
| ------------------------------------ | ---------------------------------------------------------------------------- | --- | ----------- |
| {{< item "blue_trap_core" >}}        | 1 × {{< item "blue_mana_crystal" >}}, 1 × {{< item "copper_ingot" >}}        | 1   | 85%         |
| {{< item "red_trap_core" >}}         | 1 × {{< item "red_mana_crystal" >}}, 2 × {{< item "copper_ingot" >}}         | 3   | 65%         |
| {{< item "blackstar_trap_core" >}}   | 1 × {{< item "blackstar_crystal" >}}, 3 × {{< item "copper_ingot" >}}        | 4   | 50%         |
| {{< item "blue_altar_focus" >}}      | 2 × {{< item "blue_mana_crystal" >}}, 1 × {{< item "glass" >}}               | 1   | 80%         |
| {{< item "yellow_altar_focus" >}}    | 2 × {{< item "yellow_mana_crystal" >}}, 1 × {{< item "silver_ingot" >}}      | 2   | 70%         |
| {{< item "red_altar_focus" >}}       | 2 × {{< item "red_mana_crystal" >}}, 1 × {{< item "gold_bar" >}}             | 3   | 60%         |
| {{< item "blackstar_altar_focus" >}} | 2 × {{< item "blackstar_crystal" >}}, 1 × {{< item "mithril_ingot" >}}       | 4   | 50%         |
| {{< item "eternity_altar_focus" >}}  | 1 × {{< item "crystal_of_eternity" >}}, 1 × {{< item "mithril_ingot" >}}     | 5   | 40%         |
| {{< item "riftborn_altar_focus" >}}  | 1 × {{< item "primordial_riftborn_crystal" >}}, 1 × {{< item "crystal_of_eternity" >}} | 5 | 30% |
| 2 × {{< item "teleport_rune" >}}     | 1 × {{< item "cut_stone" >}}, 1 × {{< item "blue_mana_crystal" >}}           | 1   | 85%         |
| {{< item "portal_rune" >}}           | 2 × {{< item "cut_stone" >}}, 1 × {{< item "yellow_mana_crystal" >}}         | 2   | 70%         |

The trap cores go into the [stronger traps](/docs/mechanics/master/survival-tree/#skill-trapping), and the Altar Foci into
the [Magic Artisan](#skill-magic-artisan)'s bindings.

{{< /skill >}}


{{< skill name="Runic Etching" maxLevel="10" requires="Item Customization Lv. 3"
    type="Active" manaCost="25" castTime="10s" cooldown="0s" range="2" target="Carving Table"
    description="Binds the essence of a Bestia into a cut gem. The Essence Gem carries the power of the Bestia and fits a socket of its slot group. Converting a Bestia destroys it." >}}

Level 1 allows you to place a Carving Table. The etching uses up a cut gem and a Bestia that its owner
[locked into the table](/docs/mechanics/items-crafting/essences/#locking-a-bestia-into-the-table), yours or another
master's. The Bestia must have reached the level of the gem's tier, see
[Gem Tiers](/docs/mechanics/items-crafting/essences/#gem-tiers). A failed etching shatters the gem, and the Bestia stays.
The cast only places the table or opens its recipes. The etching itself takes the
[craft duration](/docs/mechanics/items-crafting/crafting/#craft-duration) of the Bestia's level and runs on its own.
The Essence Gem goes to the Bestia's owner by post.

| Lv. | Success Chance | Reliable Bestia Level |
| --- | -------------- | --------------------- |
| 1   | +5%            | 10                    |
| 2   | +10%           | 20                    |
| 3   | +15%           | 30                    |
| 4   | +20%           | 40                    |
| 5   | +25%           | 50                    |
| 6   | +30%           | 60                    |
| 7   | +35%           | 70                    |
| 8   | +40%           | 80                    |
| 9   | +45%           | 90                    |
| 10  | +50%           | 100+                  |

Same rule as [Forge Weapon](#skill-forge-weapon): no hard cap, but every Bestia level above the reliable one costs another
`5%` success chance.

{{< /skill >}}

{{< skill name="Magic Artisan" maxLevel="10" requires="Runic Etching Lv. 5 and Manaflow Expert Lv. 3"
    type="Active" manaCost="38" castTime="10s" cooldown="0s" range="2" target="Enchantment Altar"
    description="Binds a permanent enchantment into an item at an Enchantment Altar: one to an item, beyond what an essence can hold, and no Dispel breaks it." >}}

Level 1 gives the {{< item "enchantment_altar_kit" >}}. A binding puts one **permanent enchantment** into an item. No
Dispel breaks it, and an item holds only one. Binding a new one into an enchanted item replaces the old one, but only on
success.

1. **Learn the binding.** At the Altar, mix a mana crystal, an Altar Focus of the same tier and the enchantment's signature
   material, and [discover](/docs/mechanics/items-crafting/crafting/#discovery-learning-a-blueprint) it like any recipe.
   Every enchantment is learned once for each crystal tier.
2. **Bind it.** Click the Altar, pick a known binding and an item from your own bag. Worn gear has to come off first.
3. **It runs on its own.** The item and the ingredients lie on the Altar for `0.6 · L²` seconds, where L is the item's
   level: 25 minutes at Lv 50 and 100 minutes at Lv 100. You may leave. The Altar binds one item at a time.
4. **The outcome comes by post.** On success the item comes back enchanted. On failure the ingredients are gone, and the
   item breaks at the destroy chance below. If it survives, it comes back unchanged and keeps its old enchantment.

An Altar knocked down sends the item and the ingredients back by post, unbound.

| Lv. | Enchantment Chance | Destroy Chance on Failed Bind |
| --- | ------------------ | ----------------------------- |
| 1   | +4%                | 40%                           |
| 2   | +8%                | 37%                           |
| 3   | +12%               | 34%                           |
| 4   | +16%               | 31%                           |
| 5   | +20%               | 28%                           |
| 6   | +24%               | 25%                           |
| 7   | +28%               | 22%                           |
| 8   | +32%               | 19%                           |
| 9   | +36%               | 16%                           |
| 10  | +40%               | 13%                           |

The crystal sets the tier: how strong the enchantment is, the lowest item level it goes into, the rank it needs, and the
base chance before the table above. Points work like an essence's: each enchantment says what one point buys.

| Tier      | Crystal and Focus                                                                          | Points | Item Level | Magic Artisan | Base Chance |
| --------- | ------------------------------------------------------------------------------------------ | -----: | ---------: | ------------: | ----------: |
| Blue      | {{< item "blue_mana_crystal" >}}, {{< item "blue_altar_focus" >}}                          |      3 |  any level |         Lv. 1 |         60% |
| Yellow    | {{< item "yellow_mana_crystal" >}}, {{< item "yellow_altar_focus" >}}                      |      5 |      Lv. 1 |         Lv. 3 |         50% |
| Red       | {{< item "red_mana_crystal" >}}, {{< item "red_altar_focus" >}}                            |      8 |     Lv. 21 |         Lv. 5 |         40% |
| Blackstar | {{< item "blackstar_crystal" >}}, {{< item "blackstar_altar_focus" >}}                     |     11 |     Lv. 41 |         Lv. 7 |         30% |
| Eternity  | {{< item "crystal_of_eternity" >}}, {{< item "eternity_altar_focus" >}}                    |     15 |     Lv. 61 |         Lv. 9 |         20% |
| Riftborn  | {{< item "primordial_riftborn_crystal" >}}, {{< item "riftborn_altar_focus" >}}            |  fixed |     Lv. 81 |        Lv. 10 |         15% |

| Enchantment       | Goes Into                | Signature                         | Per Point                                                     | At Red (8)   |
| ----------------- | ------------------------ | --------------------------------- | ------------------------------------------------------------- | ------------ |
| Fire Brand        | Weapon                   | {{< item "ember_core" >}}         | strikes as Fire, `+2%` damage                                 | `+16%`       |
| Water Brand       | Weapon                   | {{< item "frost_crystal" >}}      | strikes as Water, `+2%` damage                                | `+16%`       |
| Wind Brand        | Weapon                   | {{< item "storm_feather" >}}      | strikes as Wind, `+2%` damage                                 | `+16%`       |
| Earth Brand       | Weapon                   | {{< item "earth_crystal" >}}      | strikes as Earth, `+2%` damage                                | `+16%`       |
| Manathirst        | Weapon                   | {{< item "mana_herb" >}}          | `0.4%` of the damage dealt comes back as mana                 | `3.2%`       |
| Spellsurge        | Staff, wand or tome      | {{< item "mana_ink" >}}           | `+1.5%` magic attack                                          | `+12%`       |
| Everlasting       | Any gear                 | {{< item "steel_ingot" >}}        | `-4%` wear; never wears at Eternity                           | `-32%`       |
| Rejuvenation      | Body armour              | {{< item "herbal_extract" >}}     | `0.5%` of max HP every 10 s, in a fight too                   | `4%`         |
| Thornward         | Body armour              | {{< item "thornvine" >}}          | `1%` of a melee blow goes back to the attacker                | `8%`         |
| Spell Parry       | Shield                   | {{< item "silver_ingot" >}}       | `0.5%` chance to cancel a spell aimed at you alone            | `4%`         |
| Packmule's Mantle | Garment                  | {{< item "fine_leather" >}}       | `+2%` carry capacity                                          | `+16%`       |
| Light Tread       | Footgear                 | {{< item "feather" >}}            | `-3%` stamina the road and the weather drain                  | `-24%`       |
| Mana Thrift       | Headgear                 | {{< item "pure_mana_essence" >}}  | `-1%` mana cost of every skill                                | `-8%`        |
| Pack Bond         | Accessory                | {{< item "sharp_fang" >}}         | your own Bestias within 15 m deal `+1%` damage                | `+8%`        |
| Luminance         | Accessory                | {{< item "glowcap" >}}            | a steady light of `1 m`, night and day, seen by everyone      | `8 m`        |
| Bountiful         | Felling axe, spade, rod  | {{< item "resin" >}}              | `1%` chance of twice the logs, the catch or the dug-up goods  | `8%`         |

Three **Riftborn** enchantments have fixed effects and are bound with a Primordial Riftborn Crystal only:

| Enchantment      | Goes Into   | Signature                      | Effect                                                                                 |
| ---------------- | ----------- | ------------------------------ | -------------------------------------------------------------------------------------- |
| Riftstep         | Footgear    | {{< item "tempest_ray" >}}     | A dodged blow blinks you 4 tiles away from the attacker, once a minute.                |
| Rift Siphon      | Weapon      | {{< item "shadow_shard" >}}    | Each kill draws `5%` of your max mana out of the land around you, which then holds less. |
| Primordial Aegis | Body armour | {{< item "star_core" >}}       | A killing blow leaves you at 1 HP instead, once every 5 minutes.                       |

A weapon enchantment works only in the weapon hand. An Endow on a branded weapon overrides the brand's element while it
lasts. Mana Thrift adds to a Pharaoh's Crown essence; Primordial Aegis and Unbreakable do not add up, the shorter
cooldown counts.

{{< /skill >}}


# Alchemist

Equal parts kitchen and laboratory. Alchemists turn raw ingredients - mundane or mana-soaked - into tonics and reagents nobody else can make. Some carry the first bandages they ever learned to wrap as a Novice all the way into a healer's toolkit.

<figure class="figure d-block my-4">
  <a href="/images/artwork/alchemist-camp.jpg"><img class="figure-img img-fluid rounded" src="/images/artwork/alchemist-camp.jpg" alt="Concept art: an alchemist's camp at night" loading="lazy"></a>
  <figcaption class="figure-caption">An alchemist's camp at night</figcaption>
</figure>

{{< alert context="info" text="This tree is enabled as soon as you have 5 Lv. or more into [craftsman tree](/docs/mechanics/master/craftsman-tree/)" />}}

The Alchemist has two routes. The **Brewer** gathers herbs, brews potions and cures and throws them to whoever needs them. The **Transmuter** turns ordinary matter into rare resources.

```mermaid
graph TD
    Herbalism["Herbalism (1-5)"]
    Alchemy["Alchemy (1-10)"]
    Transmutation["Transmutation (1-10)"]
    AlchemyMastery["Alchemy Mastery (1-5)"]
    PotionPitcher["Potion Pitcher (1-5)"]

    Herbalism -->|Lv.2| Alchemy
    Alchemy -->|Lv.5| Transmutation
    Alchemy -->|Lv.5| AlchemyMastery
    Alchemy -->|Lv.3| PotionPitcher
```

<br>
{{< skill name="Herbalism" maxLevel="5"
    type="Passive"
    description="Teaches which roots, herbs and mana-touched growth are worth the harvest, and how to keep them potent until they reach the cauldron." >}}

| Lv. | Max Herb Level |
| --- | -------------- |
| 1   | 20             |
| 2   | 40             |
| 3   | 60             |
| 4   | 80             |
| 5   | 100+           |

The herb level is the herb's [item level](/docs/mechanics/items-crafting/items/#item-level). A herb above your max level cannot be
gathered. Without Herbalism the max level is 10, so only the wild herb can be picked. See
[Herbs](/docs/mechanics/items-crafting/natural-resources/#herbs) for where each herb grows.

The skill is the master's. A bestia picks herbs with its master's Herbalism level.

{{< /skill >}}

{{< skill name="Alchemy" maxLevel="10" requires="Herbalism Lv. 2"
    type="Active" manaCost="24" castTime="10s" cooldown="0s" range="2" target="Alchemy Laboratory"
    description="The core craft of the Alchemist: brewing reagents down into potions, tonics and other consumables. Builds directly on what Herbalism teaches about picking the right ingredient." >}}

Lv. 1 allows you to place an Alchemy Laboratory from an {{< item "alchemy_laboratory_kit" >}}. Higher levels let you reliably discover and craft stronger potions
and elixirs. The laboratory brews the {{< item "small_health_potion" >}} and {{< item "small_mana_potion" >}} (Lv. 1)
and the {{< item "health_potion" >}} and {{< item "mana_potion" >}} (Lv. 3) from herbs and an {{< item "empty_bottle" >}},
and everything in the [brewing tables](#alchemy-recipes) below.

| Lv. | Success Chance | Reliable Item Level |
| --- | -------------- | ------------------- |
| 1   | +5%            | 10                  |
| 2   | +10%           | 20                  |
| 3   | +15%           | 30                  |
| 4   | +20%           | 40                  |
| 5   | +25%           | 50                  |
| 6   | +30%           | 60                  |
| 7   | +35%           | 70                  |
| 8   | +40%           | 80                  |
| 9   | +45%           | 90                  |
| 10  | +50%           | 100+                |

Same rule as [Forge Weapon](#skill-forge-weapon): no hard cap, but every item level above the reliable one costs another
`5%` success chance. Alchemy also brews the cures for body effects, such as an Antidote against
[Poison](/docs/mechanics/combat/status-effects/#all-status-effects). Status Recovery only clears the mind. The cast only places the laboratory or opens its recipes.

A brew is quicker than forging: `4 + 0.3 × item level` seconds, about 35 s at item level 100.

{{< /skill >}}

### Alchemy recipes

Every brew is [discovered](/docs/mechanics/items-crafting/crafting/), not given: each ingredient has a place in the
crafting feature space. Its rank is the item level divided by ten, rounded up. Its base chance is the forging curve,
`90% − 1.5% × (item level − 10)`, which goes below zero above item level 70: only Alchemy, Alchemy Mastery, DEX and
WIL lift it. Stronger brews need a {{< item "crystal_vial" >}} instead of a bottle.

#### Reagents

| Item Lv. | Alchemy Lv. | Makes | From | Effect |
| -------- | ----------- | ----- | ---- | ------ |
| 10 | 1 | 2× {{< item "alchemical_salt" >}} | 2× {{< item "salt" >}}, 1× {{< item "charcoal" >}} | Reagent |
| 12 | 2 | {{< item "fish_oil" >}} | 3× {{< item "raw_fish" >}} or 2× {{< item "mudgill_loach" >}}, 1× {{< item "empty_bottle" >}}; or 2× {{< item "stormscale_herring" >}} and 2 bottles for 2 | Reagent; also 2× {{< item "lamp_oil" >}} at a workbench |
| 15 | 2 | {{< item "herbal_extract" >}} | 3× {{< item "medicinal_herb" >}}, 1× {{< item "alchemical_salt" >}}, 1× {{< item "empty_bottle" >}} | Reagent |
| 20 | 2 | {{< item "puffer_toxin" >}} | 1× {{< item "thornback_puffer" >}}, 1× {{< item "alchemical_salt" >}}, 1× {{< item "empty_bottle" >}} | Reagent; 1 toxin and 2 bottles make 3× {{< item "basic_poison" >}} (Alchemy 1) |
| 25 | 3 | {{< item "catalyst" >}} | 2× {{< item "alchemical_salt" >}}, 2× {{< item "mana_dust" >}}, 1× {{< item "spore_dust" >}} | Reagent |
| 25 | 3 | 3× {{< item "smelting_flux" >}} | 2× {{< item "alchemical_salt" >}}, 2× {{< item "bone_shard" >}} | Reagent |
| 30 | 3 | {{< item "blasting_charge" >}} | 2× {{< item "charcoal" >}}, 2× {{< item "alchemical_salt" >}}, 1× {{< item "lamp_oil" >}} | Blasting |
| 35 | 4 | {{< item "mana_tincture" >}} | 2× {{< item "mana_herb" >}}, 1× {{< item "mana_essence" >}}, 1× {{< item "empty_bottle" >}} | Reagent |
| 45 | 5 | 2× {{< item "crystal_vial" >}} | 3× {{< item "glass" >}}, 1× {{< item "aetherite_shard" >}} | Reagent |
| 60 | 6 | {{< item "alkahest" >}} | 1× {{< item "quicksilver" >}}, 2× {{< item "alchemical_salt" >}}, 1× {{< item "catalyst" >}}, 1× {{< item "crystal_vial" >}} | Reagent |
| 95 | 10 | {{< item "quintessence" >}} | 1× {{< item "blackstar_crystal" >}}, 1× {{< item "star_core" >}}, 1× {{< item "alkahest" >}}, 1× {{< item "crystal_vial" >}} | Reagent |

#### Health and mana potions

The potion ladder. The Slim Supreme potions are the light ones to carry: the same heal for a fifth of the weight.

| Tier | Health | Mana | Item Lv. | Weight |
| ---- | ------ | ---- | -------- | ------ |
| Small | {{< item "small_health_potion" >}} 45 HP | {{< item "small_mana_potion" >}} 45 | 3 | 0.25 |
| Standard | {{< item "health_potion" >}} 170 HP | {{< item "mana_potion" >}} 170 | 30 | 0.4 |
| Greater | {{< item "greater_health_potion" >}} 300 HP | {{< item "greater_mana_potion" >}} 300 | 50 | 0.45 |
| Superior | {{< item "superior_health_potion" >}} 480 HP | {{< item "superior_mana_potion" >}} 480 | 75 | 0.5 |
| Supreme | {{< item "supreme_health_potion" >}} 650 HP | {{< item "supreme_mana_potion" >}} 650 | 95 | 0.55 |
| Slim Supreme | {{< item "slim_supreme_health_potion" >}} 650 HP | {{< item "slim_supreme_mana_potion" >}} 650 | 100 | 0.12 |

| Item Lv. | Alchemy Lv. | Makes | From | Effect |
| -------- | ----------- | ----- | ---- | ------ |
| 10 | 1 | {{< item "medicine" >}} | 2× {{< item "medicinal_herb" >}}, 1× {{< item "honeycomb" >}}, 1× {{< item "empty_bottle" >}} | 70 HP, 30 stamina |
| 20 | 2 | {{< item "vigor_draught" >}} | 2× {{< item "thornvine" >}}, 2× {{< item "apple" >}}, 1× {{< item "empty_bottle" >}} | Restores 120 stamina. Throwable |
| 40 | 4 | {{< item "regeneration_draught" >}} | 2× {{< item "herbal_extract" >}}, 1× {{< item "jelly" >}}, 1× {{< item "fish_oil" >}}, 1× {{< item "empty_bottle" >}} | Restores 100 HP, then Regeneration, 3% max HP every 2 s for 10 s. Throwable |
| 50 | 5 | {{< item "greater_health_potion" >}} | 3× {{< item "herbal_extract" >}}, 1× {{< item "glowcap" >}}, 1× {{< item "crystal_vial" >}} | Restores 300 HP. Throwable |
| 50 | 5 | {{< item "greater_mana_potion" >}} | 2× {{< item "mana_tincture" >}}, 2× {{< item "mana_herb" >}}, 1× {{< item "crystal_vial" >}} | Restores 300 mana. Throwable |
| 60 | 6 | {{< item "endurance_tonic" >}} | 3× {{< item "thornvine" >}}, 1× {{< item "frost_herb" >}}, 1× {{< item "herbal_extract" >}}, 1× {{< item "crystal_vial" >}} | Restores 100 HP and 300 stamina. Throwable |
| 65 | 7 | {{< item "rejuvenation_potion" >}} | 2× {{< item "herbal_extract" >}}, 2× {{< item "mana_tincture" >}}, 1× {{< item "coral" >}}, 1× {{< item "crystal_vial" >}} | Restores 300 HP and 300 mana. Throwable |
| 75 | 8 | {{< item "superior_health_potion" >}} | 4× {{< item "herbal_extract" >}}, 2× {{< item "frost_herb" >}}, 1× {{< item "crystal_vial" >}} | Restores 480 HP. Throwable |
| 75 | 8 | {{< item "superior_mana_potion" >}} | 3× {{< item "mana_tincture" >}}, 1× {{< item "red_mana_crystal" >}}, 1× {{< item "crystal_vial" >}} | Restores 480 mana. Throwable |
| 95 | 10 | {{< item "supreme_health_potion" >}} | 4× {{< item "herbal_extract" >}}, 2× {{< item "sun_herb" >}}, 1× {{< item "quintessence" >}}, 1× {{< item "crystal_vial" >}} | Restores 650 HP. Throwable |
| 95 | 10 | {{< item "supreme_mana_potion" >}} | 3× {{< item "mana_tincture" >}}, 1× {{< item "star_core" >}}, 1× {{< item "quintessence" >}}, 1× {{< item "crystal_vial" >}} | Restores 650 mana. Throwable |
| 100 | 10 | 2× {{< item "slim_supreme_health_potion" >}} | 2× {{< item "supreme_health_potion" >}}, 1× {{< item "alkahest" >}} | Restores 650 HP. Throwable |
| 100 | 10 | 2× {{< item "slim_supreme_mana_potion" >}} | 2× {{< item "supreme_mana_potion" >}}, 1× {{< item "alkahest" >}} | Restores 650 mana. Throwable |
| 105 | 10 | {{< item "elixir_of_life" >}} | 2× {{< item "ghost_herb" >}}, 2× {{< item "sun_herb" >}}, 1× {{< item "quintessence" >}}, 1× {{< item "abyssal_lanternfish" >}}, 1× {{< item "crystal_vial" >}} | Cures Poison and Bleeding, restores 700 HP, 400 mana and 200 stamina. Throwable |

#### Cures and draughts

| Item Lv. | Alchemy Lv. | Makes | From | Effect |
| -------- | ----------- | ----- | ---- | ------ |
| 12 | 2 | {{< item "antidote" >}} | 1× {{< item "medicinal_herb" >}}, 1× {{< item "venom_sac" >}}, 1× {{< item "empty_bottle" >}} | Cures Poison, restores 30 HP. Throwable |
| 22 | 3 | {{< item "warming_draught" >}} | 1× {{< item "warm_stone" >}}, 1× {{< item "herbal_extract" >}}, 1× {{< item "empty_bottle" >}} | Warmed: the cold bites later |
| 25 | 3 | {{< item "burn_salve" >}} | 1× {{< item "herbal_extract" >}}, 2× {{< item "resin" >}}, 1× {{< item "fish_oil" >}} | Cures Burning, restores 60 HP. Throwable |
| 35 | 4 | {{< item "swiftness_potion" >}} | 3× {{< item "feather" >}}, 1× {{< item "mana_tincture" >}}, 1× {{< item "empty_bottle" >}} | Swiftness Lv. 2: move speed +20% |
| 40 | 4 | {{< item "clarity_draught" >}} | 1× {{< item "mana_herb" >}}, 1× {{< item "holy_water" >}}, 1× {{< item "spore_dust" >}}, 1× {{< item "empty_bottle" >}} | Cures Blind and Confusion. Throwable |
| 55 | 6 | {{< item "thawing_tonic" >}} | 1× {{< item "ember_core" >}}, 1× {{< item "emberfin_koi" >}}, 1× {{< item "herbal_extract" >}}, 1× {{< item "crystal_vial" >}} | Cures Frozen and Slowed, then Warmed: the cold bites later. Throwable |
| 60 | 6 | {{< item "cooling_draught" >}} | 1× {{< item "frost_herb" >}}, 1× {{< item "frostjaw_char" >}}, 1× {{< item "alchemical_salt" >}}, 1× {{< item "crystal_vial" >}} | Cooled: the heat bites later |
| 65 | 7 | {{< item "stone_softener" >}} | 1× {{< item "quicksilver" >}}, 2× {{< item "holy_water" >}}, 1× {{< item "crystal_vial" >}} | Cures Stoning and Stone. Throwable |
| 70 | 7 | {{< item "barrier_potion" >}} | 1× {{< item "earth_crystal" >}}, 1× {{< item "golden_carapace" >}}, 1× {{< item "alkahest" >}}, 1× {{< item "crystal_vial" >}} | Barrier Lv. 5: soaks the next blows |
| 90 | 9 | {{< item "panacea" >}} | 1× {{< item "sun_herb" >}}, 1× {{< item "alkahest" >}}, 1× {{< item "holy_water" >}}, 1× {{< item "voidgill_angler" >}}, 1× {{< item "sea_pearl" >}}, 1× {{< item "crystal_vial" >}} | Cures Poison, Bleeding, Burning, Sickness, Blind, Confusion, Stoning, Frozen, Slowed, Cripple, Weakened, Withered, Silence, Mana Seal and Corrosion. Throwable |

#### Elixirs

Each attribute has its own elixir, so the six stack with each other. A greater elixir replaces a plain one of the same
attribute, and a plain one leaves a greater one in place. They last 10 minutes.

| Item Lv. | Alchemy Lv. | Makes | From | Effect |
| -------- | ----------- | ----- | ---- | ------ |
| 45 | 5 | {{< item "elixir_of_might" >}} | 2× {{< item "horn" >}}, 1× {{< item "herbal_extract" >}}, 1× {{< item "crystal_vial" >}} | STR +5 for 10 min |
| 46 | 5 | {{< item "elixir_of_fortitude" >}} | 2× {{< item "reptile_scale" >}}, 1× {{< item "herbal_extract" >}}, 1× {{< item "crystal_vial" >}} | VIT +5 for 10 min |
| 47 | 5 | {{< item "elixir_of_grace" >}} | 3× {{< item "feather" >}}, 1× {{< item "glowcap" >}}, 1× {{< item "crystal_vial" >}} | AGI +5 for 10 min |
| 48 | 5 | {{< item "elixir_of_precision" >}} | 1× {{< item "lens" >}}, 2× {{< item "thornvine" >}}, 1× {{< item "crystal_vial" >}} | DEX +5 for 10 min |
| 50 | 5 | {{< item "elixir_of_insight" >}} | 1× {{< item "mana_ink" >}}, 1× {{< item "mana_tincture" >}}, 1× {{< item "crystal_vial" >}} | INT +5 for 10 min |
| 52 | 6 | {{< item "elixir_of_resolve" >}} | 1× {{< item "cut_amethyst" >}}, 1× {{< item "holy_water" >}}, 1× {{< item "crystal_vial" >}} | WIL +5 for 10 min |
| 88 | 9 | {{< item "greater_elixir_of_precision" >}} | 2× {{< item "storm_feather" >}}, 1× {{< item "cut_opal" >}}, 1× {{< item "alkahest" >}}, 1× {{< item "crystal_vial" >}} | DEX +10 for 10 min |
| 90 | 9 | {{< item "greater_elixir_of_might" >}} | 1× {{< item "wyrm_bone" >}}, 1× {{< item "dragon_scale" >}}, 1× {{< item "alkahest" >}}, 1× {{< item "crystal_vial" >}} | STR +10 for 10 min |
| 92 | 10 | {{< item "greater_elixir_of_grace" >}} | 1× {{< item "moonscale" >}}, 1× {{< item "tempest_ray" >}}, 1× {{< item "shadow_shard" >}}, 1× {{< item "alkahest" >}}, 1× {{< item "crystal_vial" >}} | AGI +10 for 10 min |
| 95 | 10 | {{< item "greater_elixir_of_insight" >}} | 1× {{< item "star_core" >}}, 1× {{< item "quintessence" >}}, 1× {{< item "crystal_vial" >}} | INT +10 for 10 min |
| 98 | 10 | {{< item "greater_elixir_of_fortitude" >}} | 1× {{< item "deepmaw" >}}, 2× {{< item "golden_carapace" >}}, 1× {{< item "alkahest" >}}, 1× {{< item "crystal_vial" >}} | VIT +10 for 10 min |
| 100 | 10 | {{< item "greater_elixir_of_resolve" >}} | 2× {{< item "ghost_herb" >}}, 2× {{< item "holy_water" >}}, 1× {{< item "quintessence" >}}, 1× {{< item "crystal_vial" >}} | WIL +10 for 10 min |
| 115 | 10 | {{< item "philosophers_draught" >}} | 1× {{< item "philosophers_stone" >}}, 1× {{< item "quintessence" >}}, 1× {{< item "abyssal_lanternfish" >}}, 1× {{< item "crystal_vial" >}} | Every attribute +15 for 10 min |

{{< skill name="Transmutation" maxLevel="10" requires="Alchemy Lv. 5"
    type="Active" manaCost="34" castTime="10s" cooldown="0s" range="2" target="Transmutation Workbench"
    description="The Alchemist's capstone. Where Alchemy brews what nature already provides, Transmutation reshapes mundane matter itself into the rare magically-infused resources needed for strong artifact creation and weapon refinements." >}}

Lv. 1 allows you to place a Transmutation Workbench from a {{< item "transmutation_workbench_kit" >}}. Higher levels unlock transmuting higher-grade infused resources:
{{< item "pure_mana_essence" >}} (Lv. 1), {{< item "mana_concentrate" >}} (Lv. 3), and from blue crystals the
{{< item "yellow_mana_crystal" >}} (Lv. 5) and the {{< item "red_mana_crystal" >}} (Lv. 7). Past those:

| Item Lv. | Transmutation Lv. | Makes | From |
| -------- | ----------------- | ----- | ---- |
| 60 | 6 | {{< item "quicksilver" >}} | 1× {{< item "silver_ingot" >}}, 1× {{< item "mana_concentrate" >}} |
| 75 | 8 | 2× {{< item "arcane_flux" >}} | 2× {{< item "smelting_flux" >}}, 1× {{< item "pure_mana_essence" >}}, 1× {{< item "quicksilver" >}} |
| 110 | 10 | {{< item "philosophers_stone" >}} | 2× {{< item "red_mana_crystal" >}}, 1× {{< item "quintessence" >}}, 1× {{< item "cut_diamond" >}} |

The {{< item "smelting_flux" >}} an Alchemist brews and the {{< item "arcane_flux" >}} transmuted from it go into the
furnace with the ore: a fluxed smelt has a base chance 25% higher than the plain one. Smelting flux works for iron,
silver and gold, arcane flux for palladium, mithril and adamantium. Every master knows the fluxed smelts; only the
fluxes need an Alchemist.

| Lv. | Success Chance | Reliable Item Level |
| --- | -------------- | ------------------- |
| 1   | +5%            | 10                  |
| 2   | +10%           | 20                  |
| 3   | +15%           | 30                  |
| 4   | +20%           | 40                  |
| 5   | +25%           | 50                  |
| 6   | +30%           | 60                  |
| 7   | +35%           | 70                  |
| 8   | +40%           | 80                  |
| 9   | +45%           | 90                  |
| 10  | +50%           | 100+                |

Same rule as [Alchemy](#skill-alchemy): no hard cap, but every item level above the reliable one costs another `5%`
success chance. A transmutation takes `4 + 0.3 × item level` seconds, as a brew does.

{{< /skill >}}

{{< skill name="Alchemy Mastery" maxLevel="5" requires="Alchemy Lv. 5"
    type="Passive"
    description="A deeper feel for the cauldron - reagents stretch further and brews take hold more reliably under this Alchemist's hand." >}}

| Lv. | Success Chance | Brewing Time |
| --- | -------------- | ------------ |
| 1   | +5%            | −10%         |
| 2   | +10%           | −20%         |
| 3   | +15%           | −30%         |
| 4   | +20%           | −40%         |
| 5   | +25%           | −50%         |

Both apply to Alchemy only, not to Transmutation. On a brew the time cut replaces
[Master Craftsman](#skill-master-craftsman)'s: the two do not stack.

{{< /skill >}}

{{< skill name="Potion Pitcher" maxLevel="5" requires="Alchemy Lv. 3"
    type="Active" manaCost="1" castTime="Instant" cooldown="1s" range="7" target="Ally"
    description="Why walk over with a potion when you can throw it?" >}}

Throws a potion from the bag onto an ally up to `7` tiles away. It works as if the ally had drunk it, and the
Alchemist's hand makes it work better: the potion restores more health, mana and stamina.

Pick the potion first, then the ally. An ally is anyone on the players' side: the Alchemist, other players and every
player's Bestias, never a wild monster. The potion leaves the bag only when the throw lands and restores something, so
a mana potion thrown at a body without mana stays in the bag.

Only the drinkable restoratives and the cures count as potions. Food, the bandage, the novice kit, the buff draughts
and the elixirs do not. A thrown cure cures whole whatever the level; only the health, mana and stamina scale.

| Potion                             | Restores          |
| ---------------------------------- | ----------------- |
| {{< item "small_health_potion" >}} | 45 HP             |
| {{< item "small_mana_potion" >}}   | 45 mana           |
| {{< item "health_potion" >}}       | 170 HP            |
| {{< item "mana_potion" >}}         | 170 mana          |
| {{< item "medicine" >}}            | 70 HP, 30 stamina |
| The rest of the [potion ladder](#health-and-mana-potions) | 300 to 650 HP or mana |
| The [cures](#cures-and-draughts) | their ailments |

| Lv. | Potion Effect | {{< item "small_health_potion" >}} |
| --- | ------------- | ---------------------------------- |
| 1   | +10%          | 49 HP                              |
| 2   | +20%          | 54 HP                              |
| 3   | +30%          | 58 HP                              |
| 4   | +40%          | 63 HP                              |
| 5   | +50%          | 67 HP                              |

Fractions are dropped. A heal from a thrown potion counts as a heal, so sickness halves it and it closes a bleeding
wound, the same as a drunk one.

{{< /skill >}}
