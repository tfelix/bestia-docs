---
title: Attack Database
aliases: ["/docs/mechanics/combat/attack-list/"]
weight: 9000
description: Those who master the tools of survival will thrive in a dangerous world. A list of all attacks and Master skills.
---

Here find an overview of the available attacks Bestias can learn. A Bestia will only learn a certain subset of those attacks. Finding out which Bestia will learn which attack is part of the fun for the players to explore.

It also holds every skill of the [Master skill trees](/docs/mechanics/master/), with the text the game shows. Pick _Masters only_ to see just those, and search for a tree such as "Priest" to narrow them down.

The list also holds the skills of the [Orders](/docs/mechanics/society/factions/): [Banished from the Citadel](#banished-from-the-citadel), the rite to leave an Order, and the [rank skills](/docs/mechanics/society/factions/#order-rank). They are marked _Masters only_. Search for "Order rank" to see the rank skills.

For a better overview the attack list is on a sperate page. If you are interested in general information checkout the dedicated section about [attacks and skill](/docs/mechanics/bestias/bestia/#attacks).

{{< alert context="info" text="The list here might not be always up to date. Add a missing attack to `data/attacks.yaml`: this page and the [Bestia Blueprint Calculator](/docs/mechanics/bestias/bestia-design/#bestia-blueprint-calculator) both read that file. Master skills and the icons come from the game: do not edit `data/master_skills.yaml` or `static/attacks/game/` by hand." />}}

# Attack Database

A bestia attack's text gives its numbers at skill level 1, the level a bestia casts at, in a short form:

- _130% ATK_ is a physical hit, reduced by DEF.
- _Magic ×1_ deals (BaseLv / 4 + INT + MATK) × 1. On a single target MDEF reduces it; on an area it does not.
- A _patch hit_ deals BaseLv / 8 + INT / 2 + MATK / 4 to every foe in the patch. MDEF does not reduce it.
- _Heal ×1_ restores (BaseLv + INT) / 8 × 12 HP.

{{< attacklist >}}

# Contributing

If you want to generate attack icons try to mimic the current style. Please use the following prompt for [ChatGPT](https://chatgpt.com/):

> Can you generate a 128x128 pixel icon to be used in a game. It is a MMORPG and the art style should be clean and pixel art like, primary with a bright, easy to recognize color scheme.
> The icon should fit nicely in this 128x128 space, so don't leave whitespace at the corners. The perspective is directly looking on to it. It should be a flat 2D icon. Leave the background white.
> The icon is an illustration of an attack skill. No text! But as inspiration for you the description of the attack reads:
>
> [NAME OF THE ATTACK]
>
> [DESCRIPTION OF THE ATTACK]
>
> Only the icon, dont write text.

{{< alert context="info" text="The AI will most likely not stick to the 128x128px limitation. But this is okay as long as the resulting icon is square we can manually resize it. A higher resolution might not be that bad in the end." />}}
