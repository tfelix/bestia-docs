---
weight: 350
title: Tutorial Hints
description: How the client teaches new players with short hints that point at the right button at the right moment.
aliases:
  - /docs/client/tutorial-hints/
---

New players learn the game through **tutorial hints**. A hint appears at the moment a mechanic first matters. It
points at the button the player needs, and it goes away once the player has done what it asks. There is no
tutorial island and no wall of text at the start.

## Goals

Several mechanics trap new players unless someone tells them:

- A torch must be put into the [light slot](/docs/mechanics/items-crafting/equipment-design/#light-source-light_source)
  once. After that it lights by itself in the dark.
- Status and skill points stay unspent after a level up.
- Chat, emotes and `/sit` stay locked until Basic Skill Lv 2 (see the [Novice tree](/docs/mechanics/master/novice-tree/)).
- The Novice tree closes for good after the first point spent in another tree.

The hints explain these at the right time and leave experienced players alone.

## Rules

These rules come from how other online games teach. Good examples are the FFXIV "Active Help" icons, the WoW help
tips with an arrow on a button, and the single flashing arrow on Old School RuneScape's tutorial island.

- **One hint at a time.** Hints wait in a queue.
- **Never in the middle of a fight.** A hint waits 6 s after the last blow. Only hints about surviving the fight
  itself (low health, death, the first enemy) show at once.
- **Never over a dialog** or the loading screen.
- **Short.** One to three sentences in simple English. Every key is shown as it is bound, e.g. `[Alt+T]`.
- **Done is done.** A hint closes when the player does what it asks. A hint the player closes with `×` never comes
  back.
- **Not part of the game UI.** Hints look like parchment, so nobody mistakes them for a window to work in.

## How a Hint Looks

| Part | What it is |
|---|---|
| Hint card | A parchment card on the right side of the screen, with an icon, a title, the text, and `Got it` / `×`. A hint with several steps shows "1 / 2". |
| Pulse ring | A gold ring around the button the hint is about. Rings grow out of it and fade. It takes no clicks, so the button still works. |
| Callout | A short gold label with an arrow next to the button, e.g. "Character [Alt+T]". It sits below the button, or above it when there is no room. |

Some hints have **steps**. The night hint first rings the Character button. Once the character window is open, it
moves on by itself and rings the light slot inside it.

## Who Sees Hints

Progress is kept on the player's computer, per account and per master. A new master is a new character, so it can
see the hints again, but the game does not force them on an experienced player:

- **Master creation.** The name step has a checkbox. On the account's first master it reads "New to Bestia? Show
  tutorial hints" and is on. On later masters it reads "Show the tutorial hints again" and is off.
- **Masters without a choice.** For example, a master created on another computer. Before its first hint, the card
  asks once: "Show hints / No thanks".
- **Settings.** In the game, the *Tutorial* tab switches hints on or off. It can also show all hints again.

## Hint Catalog

⚡ marks a hint that shows even during a fight.

### First Minutes

| Hint | When | Points at | Says | Closes when |
|---|---|---|---|---|
| Your Vitals | first spawn | health, mana, stamina bars | what the three bars are | Got it |
| Walking | after the vitals hint | – | click to walk, right mouse to turn, scroll to zoom | the master walked a few metres |
| A Creature! ⚡ | a hostile creature is selected, or attacks | Character button | click to attack; sword and bow are in the bag | the master lands a hit |
| Arrows | a bow or crossbow is put on | Character, then the quiver | arrows come from the quiver | Got it |
| Loot | a creature the master hit dies | – | click the loot; only the killer may take it for 6 s | first pickup |
| Your Bag | first item gained | bag button | open the bag; double-click to use | the bag opens |
| Low Health ⚡ | health below 40 % | shortcut bar | drag a potion to the bar and press its key | a potion is drunk |
| Townsfolk | a townsperson is selected | – | click to talk, right-click for more; they pass on [rumours](/docs/server/npcs/dialog/#recent-events-the-rumour-ledger) | first conversation |
| Buffs | first buff | the buff icon | hover for details; right-click to end a buff early | Got it |
| Debuffs | first debuff | the debuff icon | a debuff cannot be ended by hand, but some items and skills cure it | Got it |

### First Hour

| Hint | When | Points at | Says | Closes when |
|---|---|---|---|---|
| Night Is Coming | dusk, and no light is worn | Character, then the light slot | put a torch in the light slot; it lights by itself | a light is put on |
| Out of Torches | the last torch burnt out, none left | – | craft one by hand in Handiwork: 1 stick + 1 resin, no workbench needed | a torch is made |
| Level Up! | first level up | Character, then Skills | spend status points (Confirm) and the skill point (Apply); Basic Skill ranks 1 to 5 | Got it |
| You Can Chat | Basic Skill reaches Lv 2 | chat input | Enter to talk, `/w Name text` to whisper, `/p` for the party, `/sit` to rest | first message sent |
| Not Yet | chat or emote refused | Skills button | chat and emotes need Basic Skill Lv 2 | Basic Skill Lv 2 |
| You Are Tired | [stamina](/docs/mechanics/combat/statusvalues/#stamina---sta) below 30 % | stamina bar | eat, or rest with `/sit` | Got it |
| Heavy Bag | carrying over 80 % of the [weight limit](/docs/mechanics/items-crafting/items/#weight-limit) | weight label | sell, store or drop things | Got it |
| You Died ⚡ | first death | Respawn button | the [death penalty](/docs/mechanics/bestias/bestia/#death-penalty), the save point, inns | respawn |
| Harsh Weather | outside -6 to 34 °C | weather widget | stamina, then health drains; seek shelter or a campfire | Got it |
| Your Map | after 10 minutes | minimap, then the open map | the map shows only charted land; [chart new land](/docs/mechanics/world/world-exploration/#cartography) at a theodolite; a chart is an item | Got it |

### First Days

| Hint | When | Points at | Says | Closes when |
|---|---|---|---|---|
| New Skill Trees | Basic Skill reaches Lv 5 | Skills button | the first point outside Novice closes Novice for good | Got it |
| Your Profession | first skill outside Novice | – | the profession decides which weapons and armor you can use | Got it |
| Resources | first log, resin, stone or ore | – | resources feed crafting; open Handiwork | crafting opens |
| Crafting | crafting window opens | Discover button | discover recipes; most need a [station](/docs/mechanics/items-crafting/crafting-stations/) built from a kit | Got it |
| Shopping | first shop | – | fill the basket, pay once; merchants keep working hours | Got it |
| Quests | first tracked quest | quest tracker | the quest log key | Got it |
| Fishing | a fishing rod is put on | – | click water, click the bobber when it dips | first cast |
| Compendium | 5 species seen | Compendium button | it lists every species seen and caught | the compendium opens |
| A Letter | first letter | Social button | pick Letters there, or press its key | letters open |
| An Invitation | first invitation | invitation tray | accept or decline; a party shares the fight and loot | Got it |
| Catching Bestias | Trapping learned | – | craft a bestia trap; weaken the bestia first | Got it |
| Your First Bestia | first owned bestia | bestia list | it fights beside you; the flag gives orders | orders open |
| Auction House | first auction house | – | browsing is free; listing and buying need Basic Skill Lv 3 | Got it |

## Not Covered Yet

- **Leaving the charted land.** The client only knows which map tiles it got, not which 64 m cells a chart covers. So
  the cartography explanation is the second step of the map hint, not a hint on leaving the chart.
- **A hint journal.** Closed hints cannot be read again yet; "Show all hints again" in the settings is the way back.

## Client Implementation

`TutorialCoach` in `Game/UI/Tutorial/` queues and shows the hints. The UI registers the controls hints may point
at, and trigger nodes beside the coach decide when a hint is wanted and when it is done. Hints are `TutorialHint`
resources, and their texts are in `Localization/tutorial.csv`. Progress and choices are in `user://tutorial.json`.
