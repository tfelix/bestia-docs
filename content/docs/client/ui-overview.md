---
weight: 600
title: UI Overview
description: A map of the in-game UI screens and HUD widgets under Game/UI.
---

All in-game screens live under `src/Game/UI/`. The hotbar/shortcut system has its own dedicated
page — see [Shortcuts System](/docs/client/ui-shortcuts) — and so do the new-player hints, see
[Tutorial Hints](/docs/client/tutorial-hints). Everything else is summarized here.

| Screen               | Key file(s)                                                          | Purpose                                                                                                                                                                                                                                                                                                                           |
| -------------------- | -------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Chat                 | `Chat/chat.gd`                                                       | Chat log + input. Mode switching via `/s`, `/p`, `/g` prefixes or a dropdown; command history (Up/Down); local-only `/clear`. Sends via `ConnectionManager.send_chat(text, mode)`. Party lines are green and tagged `[Party]`, guild lines violet and tagged `[Guild]`.                                                           |
| Party                | `Party/party.gd`, `Party/party_member_row.gd`                        | The party window (Alt+P). Rows built in code: online light, owner star, name, level, the master's HP and mana bars, and an indented row for the bestia the member plays. The owner gets the EXP mode, inviting by name and a kick cross per row. Seeded from `PartyInfoSMSG`, then kept live from Health/Mana entity updates.     |
| Guild                | `Guild/guild.gd`, `guild_member_row.gd`, `guild_rank_row.gd`         | The guild window (Alt+G), only enabled while in a guild. Tabs Overview (EXP, skill points, emblem, message of the day), Members (live area and vitals from each `GuildMemberBeacon`, last area and "seen" for offline members, the expelled), Ranks, Skills and Log; every control shows only what the player's own rank allows. Also asks the Founder's Seal's name (`ask_to_found`), confirms a disband by the typed guild name, and writes the message of the day into the chat after every loading screen.                   |
| Bestia Compendium    | `Compendium/compendium.gd`, `compendium_row.gd`, `ModelView/`        | The compendium window (Alt+B). Every listed species by number from `BestiaDB`; `CompendiumSMSG` says which are seen and caught. Unseen entries show a silhouette and "???". The detail shows the portrait, a turning 3D model, the drops with their chances (from `BestiaDB`) and "Show on map", which sets the map's habitat overlay.                                            |
| Quest Log            | `Quest/`                                                             | The quest log (Alt+Q). Seeded from `QuestLogSMSG`, then kept live from `QuestUpdatedSMSG`. A list grouped into Accepted and Posted by you, with level badges coloured against the master's level; the detail shows the text, the steps of a staged quest (done ones ticked, the next one marked), a bar per objective ("you carry 12"), reward, time left, status, the seen species that drop the item, Abandon (`AbandonQuestCMSG`) and Track. Raises a notice when a quest's status changes. Being built on `quest/06`. |
| Quest Tracker        | `Quest/`                                                             | HUD list on the right, below the minimap: up to 5 tracked quests, one line per objective, updated from `Inventory.inventory_updated`. The tracked set is kept in a `user://` config file. Being built on `quest/06`.                                                                                                                  |
| Quest Decide Dialog  | `Quest/quest_decide_dialog.gd`                                       | Asks for the pick at a decide step of a quest (`DecideQuestCMSG`). A pick is final, so it is not a click in the log. Opens when the master reaches the step and from "Decide ..." on the step in the log; "Not now" puts it off. Closes by itself when the quest no longer waits.                                                     |
| Readable Sheet       | `Readable/readable_sheet.gd`                                         | A sheet of paper for what the master reads in the world (`ReadableSMSG`): grave stones, signposts, milestones. A text gets the sheet when its key has a `_HEADER` row; the chat keeps every line.                                                                                                                                     |
| Blackboard           | `Blackboard/`                                                        | One [city blackboard](/docs/mechanics/towns-trade/blackboard/), opened by clicking it (`BlackboardSMSG`). Tabs Open quests (global list, search by item name, sort by pay or level, Sign, Hand in), Post a quest (item, amount, coins each, 1/3/7 days, fee and total preview) and My postings (Withdraw). Actions go out as `InteractEntityCMSG` with `ScriptArgs`. Closes past 10 m. Being built on `quest/03..05`. |
| Shop                 | `Shop/shop.gd`, `Shop/shop_basket.gd`                                | One merchant's counter, opened by talking to them on shift. A basket of wares to buy (steppers) and goods to sell from the docked inventory; the footer shows buy and sell totals, the balance paid or received, and gold and load before and after. The basket is quoted by the server as it changes (`ShopQuoteCMSG`); *Confirm trade* sends it as one `ShopTradeCMSG`. |
| Invitations          | `Invitation/invitation_tray.gd`, `invitation_prompt.gd`              | Non-modal Yes/No prompts at the top of the screen for party and guild invitations, one per kind, with a bar running down to when the server stops waiting. Letting one run out sends nothing.                                                                                                                                     |
| Inventory            | `Inventory/inventory.gd`, `InventoryItem/`, `DropAmountDialog/`      | Live per-entity item list built from `InventoryComponentSMSG`, split into usable/equip/etc tabs, with a name search and a sort menu (name, amount, weight; shop value while a shop is open). Supports drag-to-equip and drag-to-ground-drop (amount-confirm dialog for stacks > 1).                                                                                                                                              |
| Equipment            | `Equipment/equipment.gd`, `EquipSlot/`                               | One `EquipSlot` per `EquipmentSlot.Slot`. Greys out slots the viewed entity's species doesn't have (Master = all slots, Bestia = `BestiaDB.get_equip_slots`, see [Entity Sync](/docs/client/entity-sync)). Equip/unequip round-trips through `ConnectionManager`.                                                                 |
| HUD (Master Profile) | `MasterProfile/master_profile.gd`, `ProfileBar/`, `ProfilePortrait/` | Top HUD: name, level, position, HP/mana/stamina/exp bars, carry weight. Also hosts the toggle buttons for Inventory/Skills/Equipment/Status/Party/Guild — polls `Input.is_action_just_pressed` rather than `_unhandled_input`, since sibling `Window`s can steal input focus.                                                     |
| Skills               | `Skills/skills.gd`, `master_skill_tree.gd`, `skill_tile.gd`          | One tab per skill tree, each drawn as a grid of `SkillTile`s laid out from the prerequisites in `AttackDB`, with a detail pane for the picked skill: what it does, needs and leads to. Points are queued (the tile turns green) and **Apply** sends them in one `InvestSkillPointCMSG`, in order; **Reset** drops them. A bestia's own skills show the same way, with nothing to spend. |
| Status Points        | `StatusPoints/status_points.gd`, `StatusRow/`, `status_attribute.gd` | Same buffered confirm/cancel pattern as Skills, for base attributes (STR/AGI/VIT/INT/DEX/WIL). Values are pushed proactively by dirtyable server components — no explicit refresh request needed.                                                                                                                                 |
| Buff List            | `BuffList/buff_list.gd`, `BuffIcon/`                                 | Top-right HUD row of buff/debuff icons for the owned Master only, rebuilt from `BuffListSMSG`.                                                                                                                                                                                                                                    |
| Context Menu         | `ContextMenu/context_menu.gd`                                        | Right-click `PopupMenu`, rebuilt per target: **Exchange items** on one of the player's own other bodies, **Trade with …** on another master, **Talk to …** on a creature (plus **Attack** on a townsperson, since a click only talks), and **Repair** on a built structure or usable prop. |
| Ground Drop Zone     | `GroundDropZone/ground_drop_zone.gd`                                 | Full-screen fallback drag-drop target: anything dropped off a real slot lands "on the ground" (`ConnectionManager.drop_item`).                                                                                                                                                                                                    |
| Widget Window        | `WidgetWindow/widget_window.gd`                                      | Generic draggable/closable chrome (`content: PackedScene`) used to host Inventory, Skills, Equipment, Status Points, Party and Guild as independent floating panels. Auto-sizes to its content and clamps its position to the viewport.                                                                                           |
| Options (ESC menu)   | `Options/options.gd`                                                 | Despite the name, this is the in-game **ESC/pause menu**, not a settings screen — Continue / Master Select / Disconnect / Exit, all funneled through a cancellable, server-confirmed logout countdown (see [Scenes & Menus](/docs/client/scenes-and-menus)).                                                                      |
| `ui.gd` (root)       | `Game/UI/ui.gd`                                                      | Wires the `WidgetWindow`s together at runtime (their content only exists after `_ready()`), toggles their visibility from `MasterProfile`'s buttons, and connects Inventory ↔ Equipment for drag-to-equip and worn-item filtering.                                                                                                |

Not in the table yet, each a folder under `src/Game/UI/`: `Map` (the world map, see
[World Exploration](/docs/mechanics/world/world-exploration/)), `Auction`, `Mail`, `Trade`, `Stall`, `Crafting`,
`Breeding`, `BestiaOrders` (the orders of [Bestia AI](/docs/mechanics/bestias/bestia-ai/)), `BestiaParty`, `Dialog`
and `Conversation`, `Emotes`, `Weather`, `Clock`, `Death`, `Survey`, `Sense`, `Settlement`, `Location`,
`ObtainedItems` and `BlindVignette`.

# Related VFX

A few small, self-contained effects under `src/Game/VFX/`, driven directly by server messages rather than gameplay code:

- **`HealthBar/health_bar.gd`** — a billboarded `Sprite3D` progress bar above an entity;
  `update_health(HealthComponentSMSG)` shows it and restarts a fade-out timer after a few seconds
  of no further damage.
- **`CastBar/cast_bar.gd`** — shown while an entity channels a skill. `CastingComponentSMSG`
  carries total/remaining seconds; between server re-syncs the bar ticks down locally for
  smoothness. `Removed = true` on the same message type hides it (a normal cast completion looks
  identical to a cancelled one at this layer).
- **`AOECastIndicator/aoe_cast_indicator.gd`** — a rotating ground decal resized to an attack's
  `aoe_radius` while in skill-targeting mode (see [Interaction](/docs/client/interaction)).
- **`EntitySnapIndicator/`** — a scene-only marker shown over whichever entity a skill-target snap
  has currently picked.

# The shop and the docked inventory

Opening a shop also opens the inventory and places the two windows side by side. While the shop is
open the inventory shows the merchant's price for one on every item they buy and fades the rest, and
items already in the sell basket are not drawn. The gestures are the same on both sides:

| Gesture            | In the inventory                         | On a shop row          |
| ------------------ | ---------------------------------------- | ---------------------- |
| Double-click       | Sell the whole pile                      | Add one                |
| Shift-click        | Ask how many to sell                     | Ask how many           |
| Drag onto the shop | Sell one, or ask how many for a stack    | -                      |
| `+` / `-`          | -                                        | One more or fewer; ten with Shift |

The footer blocks *Confirm trade* with a reason when the trade would be refused: prices still being
quoted, not enough gold, too heavy, or the town refusing a line.

# The WidgetWindow pattern

Inventory, Equipment, Skills, Status Points, Party and Guild are all plain scenes wrapped in the same
`WidgetWindow` chrome rather than being bespoke floating panels each — one drag/close/resize
implementation serves all six, and `Game/UI/ui.gd` just plugs a different `content` scene into
each instance. If you're adding a new floating panel, follow this shape instead of building window
chrome from scratch.
