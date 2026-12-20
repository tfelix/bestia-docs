---
title: Bestiarium Cards
weight: 1101
aliases: ["/docs/mechanics/ideas/bestiarium-cards/"]
description: The reviewed card lists of the First Hunt set. The rules cards for the species that have none, the rarity of every card, what a booster holds, and the six starter decks.
---

{{< alert context="info" text="**Approved and built.** The lists on this page are in `bestiarium/rules/first-hunt.json`, `items.yml` and `card_packs.yml`. The game reads those files; this page is the record of the review." />}}

This page belongs to [Bestiarium](/docs/mechanics/society/bestiarium/). It holds the card lists the in-game card game needs before it can be built:

1. [New species cards](#new-species-cards): 78 rules cards for species that have a card item but no rules card yet.
2. [Species with a rules card](#species-with-a-rules-card): the 37 species whose rules card already exists.
3. [Booster cards](#booster-cards): the rarity of the other 267 cards, which only come from boosters.
4. [Boosters](#boosters): what one booster holds, with the odds.
5. [Starter decks](#starter-decks): six fixed 60-card decks, one per element.
6. [Open points](#open-points).

## Rules these lists follow

- A deck has **at least 60 cards** and **at most 4 copies** of a card. Wellsprings have no copy limit.
- Every rules card is a card item. A master owns the copies of a card that sit in the bag or in a Card Album in the bag.
- There are four rarities: **Common**, **Uncommon**, **Rare** and **Ultra Rare**.
- A **species card** drops only from its mob, at 0.01 % per kill. It never comes from a booster. It is at least Rare: the card of a boss is Ultra Rare, every other species card is Rare.
- All other cards, the Wellsprings included, come only from boosters and starter decks.

## New species cards

Each card follows the balance rule of the set: about **2 points per mana, plus 1**. A point is one attack or one health. Flying and Venom cost 2 points, Unbreakable 3, Leech 1.5, most other keywords 1, and Rooted gives one point back. An effect when played or when the Bestia dies costs about what a spell with that effect costs. "Pts" counts attack, health and keywords only, without effects.

A mob element maps to a card element like this: Fire, Water, Earth, Wind and Holy stay. Poison, Ghost, Undead and Shadow become **Shadow**. Normal becomes **colorless** (any mana).

The rules text is written by the engine (`src/text.rs`), so it is exactly what the card will say.

| Card | Item | Name | Mob | Cost | Atk/HP | Rules text | Pts / budget | Rarity |
|---|---|---|---|---|---|---|---|---|
| 305 | 840 | Blob | Normal, Lv 2 | 1 any | 1/2 | — | 3 / 3 | Rare |
| 306 | 842 | Fieldrat | Normal, Lv 1 | 1 any | 2/1 | — | 3 / 3 | Rare |
| 307 | 844 | Moonhop | Normal, Lv 3 | 1 any | 1/1 | Skyguard. | 3 / 3 | Rare |
| 308 | 846 | Leafcrawler | Earth, Lv 1 | 1 earth | 1/1 | Played: Exhaust an enemy Bestia. | 2 / 3 | Rare |
| 309 | 848 | Pecklet | Fire, Lv 2 | 1 fire | 1/1 | Skyguard. | 3 / 3 | Rare |
| 310 | 852 | Snowpup | Water, Lv 8 | 1 water, 1 any | 2/2 | Skyguard. | 5 / 5 | Rare |
| 311 | 853 | Waddler | Water, Lv 10 | 1 water, 2 any | 2/4 | Watchful. | 7 / 7 | Rare |
| 312 | 854 | Stingtail | Poison, Lv 11 | 1 shadow, 1 any | 1/1 | Skyguard. Venom. | 5 / 5 | Rare |
| 313 | 855 | Monkling | Normal, Lv 7 | 2 any | 2/2 | Ambush. | 5 / 5 | Rare |
| 314 | 856 | Bogsnail | Poison, Lv 6 | 1 shadow, 1 any | 1/2 | Venom. | 5 / 5 | Rare |
| 315 | 858 | Puffcap | Poison, Lv 9 | 1 shadow | 1/2 | Died: 1 damage to the enemy master. | 3 / 3 | Rare |
| 316 | 860 | Lanternwisp | Ghost, Lv 13 | 1 shadow, 1 any | 1/2 | Flying. | 5 / 5 | Rare |
| 317 | 861 | Bristlehog | Earth, Lv 15 | 1 earth, 1 any | 2/3 | — | 5 / 5 | Rare |
| 318 | 862 | Smokit | Normal, Lv 17 | 2 any | 1/1 | Played: Draw a card. | 2 / 5 | Rare |
| 319 | 864 | Tallhorn | Normal, Lv 18 | 3 any | 3/3 | Pack. | 7 / 7 | Rare |
| 320 | 865 | Ashpelt Wolf | Normal, Lv 26 | 3 any | 3/2 | Pounce. Pack. | 7 / 7 | Rare |
| 321 | 867 | Honeymaw | Earth, Lv 31 | 1 earth, 3 any | 4/4 | Eager. | 9 / 9 | Rare |
| 322 | 868 | Crag Ram | Earth, Lv 28 | 1 earth, 2 any | 3/3 | Stride (earth). | 7 / 7 | Rare |
| 323 | 870 | Woolhorn Yak | Water, Lv 24 | 1 water, 3 any | 3/5 | Pack. | 9 / 9 | Rare |
| 324 | 871 | Snowcap | Water, Lv 30 | 1 water, 2 any | 2/4 | Skyguard. | 7 / 7 | Rare |
| 325 | 874 | War Wraith | Ghost, Lv 79 | 2 shadow, 3 any | 4/4 | Leech. Daunting 2. | 10.5 / 11 | Rare |
| 326 | 875 | Mudjaw | Water, Lv 35 | 1 water, 3 any | 4/4 | Ambush. | 9 / 9 | Rare |
| 327 | 876 | Bloatfrog | Poison, Lv 31 | 1 shadow, 2 any | 2/3 | Venom. | 7 / 7 | Rare |
| 328 | 877 | Drowned One | Undead, Lv 39 | 1 shadow, 2 any | 3/3 | Ambush. | 7 / 7 | Rare |
| 329 | 878 | Dune Scarab | Earth, Lv 23 | 1 earth, 1 any | 1/1 | Died: Draw a card. | 2 / 5 | Rare |
| 330 | 879 | Mummy | Undead, Lv 44 | 1 shadow, 3 any | 3/5 | Watchful. | 9 / 9 | Rare |
| 331 | 880 | Sidewinder | Poison, Lv 34 | 1 shadow, 2 any | 2/2 | Skyguard. Venom. | 7 / 7 | Rare |
| 332 | 881 | Cackler | Normal, Lv 19 | 2 any | 2/2 | Pounce. | 5 / 5 | Rare |
| 333 | 882 | Basker | Fire, Lv 27 | 1 fire, 1 any | 2/2 | 1 fire: Give this card +1/+0 this turn. | 4 / 5 | Rare |
| 334 | 883 | Boulderkin | Earth, Lv 48 | 2 earth, 3 any | 4/6 | Daunting 2. | 11 / 11 | Rare |
| 335 | 886 | Spoutle | Water, Lv 29 | 1 water, 2 any | 1/4 | Played: 1 damage to any target. | 5 / 7 | Rare |
| 336 | 890 | Snapvine | Earth, Lv 24 | 1 earth, 1 any | 3/3 | Rooted. | 5 / 5 | Rare |
| 337 | 892 | Kobold Scrapper | Normal, Lv 22 | 2 any | 2/2 | Pack. | 5 / 5 | Rare |
| 338 | 893 | Stormstrider | Wind, Lv 52 | 1 wind, 3 any | 4/3 | Pounce. Eager. | 9 / 9 | Rare |
| 339 | 894 | Weeping Willow | Earth, Lv 53 | 1 earth, 3 any | 4/6 | Rooted. | 9 / 9 | Rare |
| 340 | 895 | Needlewalker | Earth, Lv 55 | 1 earth, 2 any | 1/4 | Skyguard. Played: Gain 2 health. | 6 / 7 | Rare |
| 341 | 898 | Rimehulk Yeti | Water, Lv 57 | 2 water, 3 any | 5/5 | Skyguard. | 11 / 11 | Rare |
| 342 | 899 | Geyser Drake | Water, Lv 58 | 1 water, 3 any | 3/4 | Flying. | 9 / 9 | Rare |
| 343 | 900 | Merrow Raider | Water, Lv 59 | 1 water, 2 any | 3/3 | Stride (water). | 7 / 7 | Rare |
| 344 | 901 | Dustwraith | Ghost, Lv 61 | 1 shadow, 3 any | 3/4 | Veiled. Daunting 2. | 9 / 9 | Rare |
| 345 | 903 | Kelpie | Water, Lv 63 | 1 water, 3 any | 3/4 | Played: Exhaust an enemy Bestia. | 7 / 9 | Rare |
| 346 | 905 | Stormback Ape | Wind, Lv 66 | 1 wind, 3 any | 4/4 | Pack. | 9 / 9 | Rare |
| 347 | 907 | Banshee | Undead, Lv 68 | 1 shadow, 3 any | 2/2 | Flying. Played: 2 damage to any target. | 6 / 9 | Rare |
| 348 | 908 | Hydra | Poison, Lv 70 | 2 shadow, 3 any | 5/5 | 1 shadow: Regrow this card. | 10 / 11 | Rare |
| 349 | 911 | Dune Devourer | Earth, Lv 76 | 2 earth, 3 any | 5/5 | Ambush. | 11 / 11 | Rare |
| 350 | 912 | Canyon Wyvern | Wind, Lv 78 | 2 wind, 3 any | 4/4 | Flying. Skyguard. | 11 / 11 | Rare |
| 351 | 913 | Rift Crawler | Ghost, Lv 83 | 2 shadow, 3 any | 5/5 | Veiled. | 11 / 11 | Rare |
| 352 | 914 | Fallen Knight | Undead, Lv 85 | 2 shadow, 3 any | 3/4 | Watchful. Unbreakable. | 11 / 11 | Rare |
| 353 | 916 | Blob Queen | Normal, Lv 42 boss | 5 any | 4/6 | 2 any: Regrow this card. | 10 / 11 | Ultra Rare |
| 354 | 917 | Golden Scarab | Fire, Lv 48 boss | 2 fire, 2 any | 3/4 | Veiled. Died: Draw 2 cards. | 8 / 9 | Ultra Rare |
| 355 | 919 | Hive Queen | Wind, Lv 54 boss | 2 wind, 3 any | 2/5 | Flying. 1 wind, Exhaust: 1 damage to any target. | 9 / 11 | Ultra Rare |
| 356 | 920 | Orc Overlord | Earth, Lv 58 boss | 2 earth, 3 any | 4/4 | Pack. Played: Give a Bestia of yours +2/+2 this turn. | 9 / 11 | Ultra Rare |
| 357 | 921 | Lakesong Undine | Water, Lv 62 boss | 2 water, 3 any | 3/4 | 1 water, Exhaust: Dispel a spell on the chain. | 7 / 11 | Ultra Rare |
| 358 | 922 | Drowned Captain | Undead, Lv 64 boss | 2 shadow, 3 any | 4/4 | Pack. Played: The top 3 cards of the enemy deck go to the grave. | 9 / 11 | Ultra Rare |
| 359 | 923 | Ninefold Vixen | Fire, Lv 66 boss | 2 fire, 3 any | 3/3 | Eager. Played: 3 damage to any target. | 7 / 11 | Ultra Rare |
| 360 | 924 | Ancient Rootfather | Earth, Lv 68 boss | 3 earth, 4 any | 6/8 | Rooted. Played: Gain 3 health. | 13 / 15 | Ultra Rare |
| 361 | 925 | Lantern Mother | Ghost, Lv 70 boss | 2 shadow, 2 any | 2/4 | Flying. 1 shadow, Exhaust: 1 damage to any target. | 8 / 9 | Ultra Rare |
| 362 | 926 | Sand Pharaoh | Undead, Lv 72 boss | 2 shadow, 4 any | 5/6 | Died: 4 damage to the enemy master. | 11 / 13 | Ultra Rare |
| 363 | 927 | Rafflesia Queen | Poison, Lv 74 boss | 2 shadow, 3 any | 2/6 | Skyguard. Rooted. Venom. 1 shadow, Exhaust: 1 damage to any target. | 10 / 11 | Ultra Rare |
| 364 | 928 | Fumarole Dragon | Poison, Lv 78 boss | 2 shadow, 4 any | 4/5 | Flying. Venom. | 13 / 13 | Ultra Rare |
| 365 | 930 | Garm | Water, Lv 82 boss | 2 water, 4 any | 6/5 | Pounce. Pack. | 13 / 13 | Ultra Rare |
| 366 | 932 | Rimetusk Ancient | Water, Lv 86 boss | 2 water, 5 any | 7/7 | Overrun. | 15 / 15 | Ultra Rare |
| 367 | 935 | Jade Sky Serpent | Wind, Lv 95 boss | 3 wind, 4 any | 6/6 | Flying. Played: Foresee 3. | 14 / 15 | Ultra Rare |
| 368 | 936 | The Hollow King | Undead, Lv 100 boss | 3 shadow, 4 any | 6/6 | Leech. Daunting 2. | 14.5 / 15 | Ultra Rare |
| 369 | 938 | Ossuary Wyrm | Undead, Lv 108 boss | 2 shadow, 5 any | 6/6 | Flying. Immune to shadow. | 15 / 15 | Ultra Rare |
| 370 | 941 | Ember Sovereign | Fire, Lv 110 boss | 3 fire, 4 any | 7/6 | Immune to fire. Died: 3 damage to the enemy master. | 14 / 15 | Ultra Rare |
| 371 | 942 | Mire Mother | Poison, Lv 104 boss | 2 shadow, 5 any | 6/8 | Venom. Dawn: Pay 1 shadow, or: 2 damage to you. | 16 / 15 | Ultra Rare |
| 372 | 943 | Grinlantern | Fire, Lv 31 | 1 fire, 1 any | 1/2 | Died: 2 damage to the enemy master. | 3 / 5 | Rare |
| 373 | 944 | Giftbox Mimic | Water, Lv 40 | 1 water, 1 any | 2/2 | Ambush. | 5 / 5 | Rare |
| 374 | 946 | Not-a-Blob | Ghost, Lv 50 | 1 shadow, 1 any | 2/2 | Veiled. | 5 / 5 | Rare |
| 375 | 947 | Restless Levy | Undead, Lv 14 | 1 shadow, 1 any | 2/2 | 1 shadow: Regrow this card. | 4 / 5 | Rare |
| 376 | 948 | Grave Wisp | Ghost, Lv 31 | 1 shadow, 1 any | 1/1 | Flying. Leech. | 5.5 / 5 | Rare |
| 377 | 949 | Oathbound Revenant | Undead, Lv 52 | 1 shadow, 3 any | 3/4 | Skyguard. Watchful. | 9 / 9 | Rare |
| 378 | 1229 | Lurelight | Shadow, Lv 17 | 1 shadow, 1 any | 1/3 | Played: Exhaust an enemy Bestia. | 4 / 5 | Rare |
| 379 | 1230 | Sand Spiderling | Earth, Lv 12 | 1 earth, 1 any | 2/2 | Ambush. | 5 / 5 | Rare |
| 380 | 1231 | Bog Cobra | Poison, Lv 26 | 1 shadow, 2 any | 2/3 | Venom. | 7 / 7 | Rare |
| 381 | 1232 | Biteleaf | Earth, Lv 8 | 1 earth | 2/2 | Rooted. | 3 / 3 | Rare |
| 382 | 1233 | Triblob | Normal, Lv 18 | 3 any | 2/4 | Pack. | 7 / 7 | Rare |

## Species with a rules card

These species already have a rules card in First Hunt, found by name. Only their rarity is new.

| Card | Item | Name | Mob | Cost | Atk/HP | Rules text | Rarity |
|---|---|---|---|---|---|---|---|
| 7 | 884 | Cinderpup | Fire, Lv 32 | 1 fire | 1/1 | Eager. | Rare |
| 8 | 887 | Sulphur Imp | Fire, Lv 43 | 1 fire | 1/1 | Played: 1 damage to any target. | Rare |
| 9 | 910 | Salamander | Fire, Lv 73 | 1 fire, 1 any | 2/1 | Pounce. | Rare |
| 10 | 918 | Flamestripe | Fire, Lv 50 boss | 1 fire, 2 any | 3/2 | Eager. | Ultra Rare |
| 11 | 885 | Magmaslug | Fire, Lv 37 | 1 fire, 2 any | 2/4 | Died: 2 damage to the enemy master. | Rare |
| 12 | 937 | Ember Phoenix | Fire, Lv 105 boss | 2 fire, 3 any | 4/3 | Flying. Eager. | Ultra Rare |
| 13 | 934 | Magma Titan | Fire, Lv 94 boss | 2 fire, 4 any | 6/6 | Overrun. | Ultra Rare |
| 16 | 850 | Puddlehop | Water, Lv 3 | 1 water | 1/2 | — | Rare |
| 17 | 849 | Shellsnip | Water, Lv 4 | 1 water, 1 any | 1/4 | — | Rare |
| 18 | 851 | Splashfin | Water, Lv 1 | 1 water, 2 any | 1/1 | Played: Draw a card. | Rare |
| 19 | 873 | Jellyveil | Water, Lv 25 | 1 water, 2 any | 2/2 | Flying. | Rare |
| 20 | 872 | Tuskseal | Water, Lv 33 | 1 water, 3 any | 3/4 | — | Rare |
| 21 | 909 | Frost Wyvern | Water, Lv 72 | 2 water, 3 any | 4/4 | Flying. | Rare |
| 22 | 939 | Leviathan | Water, Lv 112 boss | 2 water, 5 any | 6/8 | Overrun. | Ultra Rare |
| 26 | 845 | Sproutling | Earth, Lv 4 | 1 earth | 1/1 | Died: Gain 1 health. | Rare |
| 27 | 859 | Pebblit | Earth, Lv 12 | 1 earth | 0/3 | Rooted. | Rare |
| 28 | 843 | Burrow Boar | Earth, Lv 5 | 1 earth, 1 any | 2/2 | — | Rare |
| 29 | 866 | Conehurler | Earth, Lv 22 | 1 earth, 1 any | 1/3 | Skyguard. | Rare |
| 30 | 897 | Vine Constrictor | Earth, Lv 56 | 1 earth, 2 any | 2/3 | Played: Exhaust an enemy Bestia. | Rare |
| 31 | 891 | Mossback Stag | Earth, Lv 38 | 1 earth, 2 any | 3/3 | — | Rare |
| 32 | 902 | Hill Ogre | Earth, Lv 62 | 1 earth, 3 any | 5/3 | Overrun. | Rare |
| 33 | 940 | Behemoth | Earth, Lv 120 boss | 2 earth, 5 any | 7/7 | Overrun. | Ultra Rare |
| 35 | 847 | Buzzlet | Wind, Lv 6 | 1 wind | 1/1 | Flying. | Rare |
| 36 | 889 | Scythid | Wind, Lv 36 | 1 wind, 1 any | 2/1 | Pounce. | Rare |
| 37 | 857 | Glimmerwing | Wind, Lv 8 | 1 wind, 1 any | 1/2 | Flying. | Rare |
| 38 | 863 | Hookbeak | Wind, Lv 20 | 1 wind, 2 any | 2/2 | Flying. | Rare |
| 39 | 869 | Harpy | Wind, Lv 41 | 1 wind, 2 any | 2/1 | Flying. Pounce. | Rare |
| 41 | 931 | Stormcaller Roc | Wind, Lv 84 boss | 2 wind, 4 any | 5/5 | Flying. | Ultra Rare |
| 44 | 945 | Bloomhare | Holy, Lv 20 | 1 holy | 1/1 | Played: Gain 2 health. | Rare |
| 46 | 904 | Moonmare | Holy, Lv 64 | 1 holy, 2 any | 2/3 | Pounce. Watchful. | Rare |
| 47 | 888 | Sunmane | Holy, Lv 42 | 1 holy, 3 any | 4/4 | Watchful. | Rare |
| 48 | 929 | Antlered Ancient | Holy, Lv 80 boss | 2 holy, 4 any | 5/6 | Watchful. Played: Gain 4 health. | Ultra Rare |
| 52 | 896 | Duskstalker | Shadow, Lv 55 | 1 shadow | 2/1 | — | Rare |
| 53 | 933 | Baphor | Shadow, Lv 88 boss | 1 shadow, 2 any | 4/3 | Played: 2 damage to you. | Ultra Rare |
| 54 | 915 | Fallen Seraph | Shadow, Lv 92 | 2 shadow, 3 any | 4/4 | Flying. | Rare |
| 55 | 841 | Deathbringer of Doom | Shadow, Lv 100 boss | 2 shadow, 5 any | 7/6 | Played: Destroy an enemy Bestia. | Ultra Rare |
| 116 | 906 | Brine Serpent | Water, Lv 67 | 1 water, 3 any | 4/4 | Stride (water). | Rare |

## Booster cards

Every First Hunt card that is not a species card comes only from boosters and starter decks. A script sets the rarity:

- Wellsprings are Common.
- Every other card gets a score: its mana cost, plus one per keyword, effect and ability, plus 2 for destroy, bury, banish or dispel, plus 2 for an X cost, plus 1 for Unbreakable or Daunting.
- Within each element (and within the colorless cards), the cards are sorted by score. The lowest 45 % are Common, the next 32 % Uncommon, the next 17 % Rare and the top 6 % Ultra Rare. So each element gets about the same share of each rarity.

Totals: 127 Common (6 of them Wellsprings), 84 Uncommon, 43 Rare, 13 Ultra Rare.

### Fire

| Card | Name | Kind | Cost | Atk/HP | Rules text | Rarity |
|---|---|---|---|---|---|---|
| 1 | Ember Vent | Wellspring | — | — | Exhaust: 1 fire mana. | Common |
| 14 | Cinder Bolt | Quick | 1 fire | — | 2 damage to any target. | Common |
| 74 | Ashling | Bestia | 1 fire | 2/1 | — | Common |
| 92 | Powder Imp | Bestia | 1 fire | 1/1 | Sacrifice: 2 damage to any target. | Common |
| 98 | Stray Spark | Quick | 1 fire | — | 1 damage to any target. Draw a card. | Common |
| 102 | Battle Fury | Quick | 1 fire | — | Give a Bestia +3/+0 this turn. | Common |
| 104 | Stoke | Ritual | 1 fire | — | Add 3 fire mana. | Common |
| 67 | Kindled Fury | Sigil | 1 fire, 1 any | — | Your Bestias have Eager. | Common |
| 71 | Emberspitter | Bestia | 1 fire, 1 any | 1/2 | Exhaust: 1 damage to any target. | Common |
| 75 | Coalback Beetle | Bestia | 1 fire, 1 any | 2/3 | — | Common |
| 76 | Blaze Hound | Bestia | 1 fire, 1 any | 3/1 | Eager. | Common |
| 77 | Lava Hopper | Bestia | 1 fire, 1 any | 2/2 | Stride (earth). | Common |
| 81 | Kiln Guardian | Bestia | 1 fire, 1 any | 1/5 | Rooted. | Common |
| 83 | Pyre Jackal | Bestia | 1 fire, 1 any | 2/1 | Pack. | Common |
| 93 | Fuse Beetle | Bestia | 1 fire, 1 any | 2/1 | Died: 2 damage to the enemy master. | Common |
| 99 | Flame Lash | Quick | 1 fire, 1 any | — | 3 damage to any target. | Common |
| 15 | Eruption | Ritual | 1 fire, 2 any | — | 5 damage to any target. | Common |
| 78 | Scorch Lizard | Bestia | 1 fire, 2 any | 3/3 | Immune to fire. | Common |
| 80 | Furnace Golem | Bestia | 1 fire, 3 any | 4/5 | — | Common |
| 100 | Rain of Cinders | Ritual | X, 1 fire | — | X damage to any target. | Uncommon |
| 91 | Bonfire Dancer | Bestia | 1 fire, 1 any | 1/2 | 1 fire: Give this card +1/+0 this turn. | Uncommon |
| 95 | Hearth Sprite | Bestia | 1 fire, 1 any | 1/2 | Exhaust: Add 1 fire mana. | Uncommon |
| 96 | Phoenix Chick | Bestia | 1 fire, 1 any | 1/1 | Flying. 1 fire: Regrow this card. | Uncommon |
| 79 | Emberwing Bat | Bestia | 1 fire, 2 any | 2/2 | Flying. Eager. | Uncommon |
| 82 | Flarecat | Bestia | 1 fire, 2 any | 3/2 | Pounce. Ambush. | Uncommon |
| 84 | Cinder Wolf | Bestia | 1 fire, 2 any | 3/2 | Eager. Pack. | Uncommon |
| 90 | Wildfire Spirit | Bestia | 1 fire, 2 any | 5/2 | Eager. Dawn: Pay 1 fire, or: 2 damage to you. | Uncommon |
| 94 | Flamecaller | Bestia | 1 fire, 2 any | 2/2 | Played: 2 damage to any target. | Uncommon |
| 105 | Searing Brand | Ritual | 1 fire, 2 any | — | 4 damage to a Bestia. 1 damage to you. | Uncommon |
| 106 | Stampede Fire | Sigil | 1 fire, 2 any | — | Your Bestias have Overrun. | Uncommon |
| 107 | Burning Ground | Sigil | 2 fire, 1 any | — | 1 fire, Exhaust: 1 damage to the enemy master. Dawn: Pay 1 any, or: Bury this card. | Uncommon |
| 103 | Melt Down | Ritual | 1 fire, 2 any | — | Destroy a Relic or Sigil. 2 damage to the enemy master. | Rare |
| 85 | Slag Brute | Bestia | 1 fire, 3 any | 5/3 | Daunting 2. | Rare |
| 86 | Molten Ram | Bestia | 1 fire, 3 any | 4/3 | Overrun. Eager. | Rare |
| 87 | Smoke Djinn | Bestia | 1 fire, 3 any | 3/3 | Flying. Veiled. | Rare |
| 88 | Volcano Drake | Bestia | 2 fire, 3 any | 5/4 | Flying. | Rare |
| 101 | Meteor Shower | Ritual | 2 fire, 3 any | — | 4 damage to an enemy Bestia. 4 damage to the enemy master. | Rare |
| 97 | Obsidian Colossus | Bestia | 2 fire, 4 any | 5/6 | Unbreakable. | Ultra Rare |
| 89 | Inferno Wurm | Bestia | 2 fire, 5 any | 8/6 | Overrun. | Ultra Rare |

### Water

| Card | Name | Kind | Cost | Atk/HP | Rules text | Rarity |
|---|---|---|---|---|---|---|
| 2 | Tide Pool | Wellspring | — | — | Exhaust: 1 water mana. | Common |
| 25 | Frost Grip | Quick | 1 water | — | Exhaust a Bestia. | Common |
| 108 | Minnow Swarm | Bestia | 1 water | 1/1 | Pack. | Common |
| 109 | Mud Skipper | Bestia | 1 water | 1/1 | Stride (water). | Common |
| 132 | Omen of Tides | Ritual | 1 water | — | Foresee 3. | Common |
| 137 | Numbing Cold | Quick | 1 water | — | Give a Bestia -3/+0 this turn. | Common |
| 72 | Springkeeper | Bestia | 1 water, 1 any | 1/3 | 1 water, Exhaust: Exhaust a Bestia. | Common |
| 110 | Tide Crab | Bestia | 1 water, 1 any | 2/3 | — | Common |
| 111 | Mist Sprite | Bestia | 1 water, 1 any | 1/1 | Flying. Veiled. | Common |
| 112 | Pearl Diver | Bestia | 1 water, 1 any | 1/2 | Played: Foresee 2. | Common |
| 113 | River Otter | Bestia | 1 water, 1 any | 2/2 | Ambush. | Common |
| 120 | Drowned Sailor | Bestia | 1 water, 1 any | 2/1 | Died: The top 2 cards of the enemy deck go to the grave. | Common |
| 134 | Wearing Tide | Ritual | 1 water, 1 any | — | The top 4 cards of a master's deck go to the grave. | Common |
| 24 | Tide Reading | Ritual | 1 water, 2 any | — | Draw 2 cards. | Common |
| 114 | Reef Eel | Bestia | 1 water, 2 any | 3/2 | Stride (water). | Common |
| 119 | Kelp Lurker | Bestia | 1 water, 2 any | 2/4 | Immune to fire. | Common |
| 125 | Thawing Giant | Bestia | 1 water, 2 any | 5/5 | Dawn: Pay 1 water, or: Bury this card. | Common |
| 117 | Glacier Tortoise | Bestia | 1 water, 3 any | 2/7 | — | Common |
| 131 | Deep Insight | Ritual | X, 1 water | — | Draw X cards. | Uncommon |
| 23 | Still Water | Quick | 2 water | — | Dispel a spell on the chain. | Uncommon |
| 124 | Spring Nymph | Bestia | 1 water, 1 any | 1/2 | Exhaust: Add 1 water mana. | Uncommon |
| 133 | Ponder the Deep | Quick | 1 water, 1 any | — | Draw a card. Foresee 2. | Uncommon |
| 135 | Undertow | Quick | 1 water, 1 any | — | Exhaust a Bestia. Draw a card. | Uncommon |
| 139 | Mind Fog | Sigil | 1 water, 1 any | — | 1 any, Exhaust: The top 1 card of the enemy deck go to the grave. | Uncommon |
| 65 | Tidewatch | Sigil | 1 water, 2 any | — | 1 water, 1 any, Exhaust: Draw a card. | Uncommon |
| 115 | Coral Sentinel | Bestia | 1 water, 2 any | 1/6 | Skyguard. Rooted. | Uncommon |
| 118 | Fog Stalker | Bestia | 1 water, 2 any | 3/2 | Ambush. Veiled. | Uncommon |
| 122 | Whirlpool Spirit | Bestia | 1 water, 2 any | 2/3 | Exhaust: The top 1 card of a master's deck go to the grave. | Uncommon |
| 138 | Rising Tide | Sigil | 1 water, 2 any | — | Your Bestias have Stride (water). | Uncommon |
| 121 | Archive Octopus | Bestia | 1 water, 3 any | 2/4 | Played: Draw a card. | Uncommon |
| 123 | Tidecaller | Bestia | 1 water, 2 any | 1/3 | 1 any, Exhaust: Foresee 1. | Rare |
| 128 | Mirror Carp | Bestia | 1 water, 2 any | 2/2 | Warded. Played: Exhaust an enemy Bestia. | Rare |
| 130 | Counterwave | Quick | 1 water, 2 any | — | Dispel a spell on the chain. Draw a card. | Rare |
| 129 | Silt Elemental | Bestia | 1 water, 3 any | 3/5 | 1 water, 1 any: Regrow this card. | Rare |
| 140 | Winter's Hold | Sigil | 2 water, 2 any | — | Enemy Bestias get -1/+0. Dawn: Pay 1 water, or: Bury this card. | Rare |
| 127 | Storm Whale | Bestia | 2 water, 4 any | 6/7 | — | Rare |
| 136 | Pulled Under | Ritual | 2 water, 2 any | — | Bury a Bestia. | Ultra Rare |
| 126 | Abyssal Kraken | Bestia | 2 water, 5 any | 7/8 | Daunting 2. | Ultra Rare |

### Earth

| Card | Name | Kind | Cost | Atk/HP | Rules text | Rarity |
|---|---|---|---|---|---|---|
| 3 | Old Grove | Wellspring | — | — | Exhaust: 1 earth mana. | Common |
| 34 | Rootsurge | Quick | 1 earth | — | Give a Bestia +3/+3 this turn. | Common |
| 60 | Turning Season | Ritual | 1 earth | — | Shuffle your grave into your deck. Draw a card. | Common |
| 141 | Acorn Scout | Bestia | 1 earth | 1/2 | — | Common |
| 142 | Thornling | Bestia | 1 earth | 1/1 | Venom. | Common |
| 165 | Second Skin | Quick | 1 earth | — | Regrow a Bestia. | Common |
| 169 | Snare Roots | Quick | 1 earth | — | Exhaust an enemy Bestia. | Common |
| 66 | Deep Roots | Sigil | 1 earth, 1 any | — | Your Bestias get +0/+1. | Common |
| 143 | Moss Toad | Bestia | 1 earth, 1 any | 1/3 | Exhaust: Add 1 earth mana. | Common |
| 144 | Root Weaver | Bestia | 1 earth, 1 any | 2/2 | Skyguard. | Common |
| 147 | Timber Wolf | Bestia | 1 earth, 1 any | 2/2 | Pack. | Common |
| 153 | Burrowing Mole | Bestia | 1 earth, 1 any | 2/1 | Stride (earth). | Common |
| 157 | Seedbearer | Bestia | 1 earth, 1 any | 1/2 | Died: Draw a card. | Common |
| 166 | Overgrowth Surge | Quick | 1 earth, 1 any | — | Give a Bestia +4/+4 this turn. | Common |
| 167 | Wild Harvest | Ritual | 1 earth, 1 any | — | Add 3 earth mana. | Common |
| 172 | Tangled Canopy | Sigil | 1 earth, 1 any | — | Your Bestias have Skyguard. | Common |
| 173 | Pack Instinct | Sigil | 1 earth, 1 any | — | Your Bestias have Pack. | Common |
| 146 | Bramble Boar | Bestia | 1 earth, 2 any | 3/3 | Overrun. | Common |
| 164 | Sapling Shepherd | Bestia | 1 earth, 1 any | 1/3 | 1 earth, Exhaust: Give a Bestia +1/+1 this turn. | Uncommon |
| 174 | Fertile Soil | Sigil | 1 earth, 1 any | — | Exhaust: Add 1 earth mana. | Uncommon |
| 145 | Web Spinner | Bestia | 1 earth, 2 any | 1/4 | Skyguard. Venom. | Uncommon |
| 151 | Grove Troll | Bestia | 1 earth, 2 any | 3/2 | 1 earth: Regrow this card. | Uncommon |
| 154 | Canopy Prowler | Bestia | 1 earth, 2 any | 3/2 | Ambush. | Uncommon |
| 155 | Ironbark Guardian | Bestia | 1 earth, 2 any | 1/6 | Rooted. | Uncommon |
| 156 | Lichen Elk | Bestia | 1 earth, 2 any | 2/3 | Warded. | Uncommon |
| 161 | Hungering Hydra | Bestia | 1 earth, 2 any | 4/5 | Overrun. Dawn: Pay 1 earth, or: 2 damage to you. | Uncommon |
| 170 | Mauling | Ritual | 1 earth, 2 any | — | 4 damage to an enemy Bestia. | Uncommon |
| 148 | Alpha Wolf | Bestia | 1 earth, 3 any | 4/4 | Pack. | Uncommon |
| 149 | Stonehide Rhino | Bestia | 1 earth, 3 any | 4/4 | Overrun. | Uncommon |
| 152 | Cave Bear | Bestia | 1 earth, 3 any | 5/4 | — | Uncommon |
| 168 | Avalanche | Ritual | X, 1 earth, 1 any | — | X damage to an enemy Bestia. | Rare |
| 160 | Sporeback | Bestia | 1 earth, 3 any | 3/4 | Died: Gain 3 health. | Rare |
| 163 | Herd Leader | Bestia | 1 earth, 3 any | 3/3 | Played: Give a Bestia of yours +2/+2 this turn. | Rare |
| 171 | Thick Hides | Sigil | 2 earth, 2 any | — | Your Bestias get +1/+1. | Rare |
| 150 | Elder Treant | Bestia | 1 earth, 4 any | 4/7 | Skyguard. | Rare |
| 158 | Quake Mammoth | Bestia | 2 earth, 4 any | 7/6 | Overrun. | Rare |
| 162 | Granite Golem | Bestia | 1 earth, 4 any | 3/6 | Unbreakable. | Ultra Rare |
| 159 | World Serpent | Bestia | 2 earth, 6 any | 8/9 | Daunting 2. | Ultra Rare |

### Wind

| Card | Name | Kind | Cost | Atk/HP | Rules text | Rarity |
|---|---|---|---|---|---|---|
| 4 | Gale Ridge | Wellspring | — | — | Exhaust: 1 wind mana. | Common |
| 42 | Sudden Gust | Quick | 1 wind | — | Exhaust a Bestia. | Common |
| 43 | Tailwind | Quick | 1 wind | — | Give a Bestia +2/+0 this turn. Draw a card. | Common |
| 175 | Dust Mote | Bestia | 1 wind | 1/1 | Ambush. | Common |
| 202 | Scattering Gale | Ritual | X, 1 wind | — | The top X cards of a master's deck go to the grave. | Common |
| 203 | Read the Winds | Ritual | 1 wind | — | Foresee 4. | Common |
| 176 | Kite Lizard | Bestia | 1 wind, 1 any | 2/1 | Flying. | Common |
| 177 | Sparrow Flock | Bestia | 1 wind, 1 any | 1/2 | Flying. Pack. | Common |
| 178 | Cliff Goat | Bestia | 1 wind, 1 any | 2/3 | — | Common |
| 179 | Gale Fox | Bestia | 1 wind, 1 any | 2/2 | Eager. | Common |
| 187 | Echo Bat | Bestia | 1 wind, 1 any | 1/1 | Flying. Played: Foresee 1. | Common |
| 188 | Weather Seer | Bestia | 1 wind, 1 any | 1/2 | Exhaust: Foresee 1. | Common |
| 195 | Dune Runner | Bestia | 1 wind, 1 any | 2/1 | Stride (wind). | Common |
| 201 | Thunderclap | Quick | 1 wind, 1 any | — | 2 damage to any target. Foresee 1. | Common |
| 209 | Sky Lanterns | Sigil | 1 wind, 1 any | — | 1 any, Exhaust: Foresee 2. | Common |
| 182 | Thunder Ram | Bestia | 1 wind, 2 any | 3/3 | Pounce. | Common |
| 208 | Eye of the Storm | Sigil | 1 wind, 2 any | — | Your Bestias have Warded. | Common |
| 68 | High Winds | Sigil | 2 wind, 2 any | — | Your Bestias have Flying. | Common |
| 180 | Cloud Ray | Bestia | 1 wind, 3 any | 3/4 | Flying. | Common |
| 197 | Aether Moth | Bestia | 1 wind, 1 any | 0/2 | Flying. Exhaust: Add 1 wind mana. | Uncommon |
| 181 | Zephyr Hawk | Bestia | 1 wind, 2 any | 3/1 | Flying. Pounce. | Uncommon |
| 185 | Wind Dancer | Bestia | 1 wind, 2 any | 2/2 | Flying. Veiled. | Uncommon |
| 186 | Squall Owl | Bestia | 1 wind, 2 any | 2/2 | Flying. Ambush. | Uncommon |
| 189 | Stormcrow | Bestia | 1 wind, 2 any | 2/1 | Flying. Died: Draw a card. | Uncommon |
| 190 | Spark Mantis | Bestia | 1 wind, 2 any | 2/3 | Pounce. Ambush. | Uncommon |
| 192 | Nimbus Guardian | Bestia | 1 wind, 2 any | 1/5 | Flying. Rooted. | Uncommon |
| 193 | Windrider Nomad | Bestia | 1 wind, 2 any | 2/3 | Skyguard. Watchful. | Uncommon |
| 194 | Jetstream Swift | Bestia | 1 wind, 2 any | 3/1 | Flying. Eager. | Uncommon |
| 40 | Storm Heron | Bestia | 1 wind, 3 any | 3/3 | Flying. Watchful. | Uncommon |
| 191 | Peak Griffin | Bestia | 1 wind, 3 any | 4/3 | Flying. Watchful. | Uncommon |
| 196 | Hurricane Elemental | Bestia | 1 wind, 3 any | 5/5 | Flying. Dawn: Pay 1 wind, or: Bury this card. | Uncommon |
| 199 | Mistral Stag | Bestia | 1 wind, 3 any | 4/4 | Warded. | Uncommon |
| 204 | Whirlwind | Ritual | 1 wind, 2 any | — | Destroy a Relic or Sigil. Draw a card. | Rare |
| 205 | Swept Away | Quick | 1 wind, 2 any | — | Dispel a spell on the chain. | Rare |
| 206 | Storm Front | Ritual | 1 wind, 3 any | — | 2 damage to the enemy master. Draw 2 cards. | Rare |
| 198 | Thunderbird | Bestia | 2 wind, 3 any | 5/4 | Flying. Eager. | Rare |
| 200 | Sandstorm Djinn | Bestia | 1 wind, 4 any | 4/5 | Flying. Immune to earth. | Rare |
| 183 | Sky Whale | Bestia | 2 wind, 4 any | 5/7 | Flying. | Rare |
| 207 | Cyclone | Ritual | 2 wind, 2 any | — | Banish a Bestia. | Ultra Rare |
| 184 | Tempest Dragon | Bestia | 2 wind, 5 any | 7/6 | Flying. Overrun. | Ultra Rare |

### Holy

| Card | Name | Kind | Cost | Atk/HP | Rules text | Rarity |
|---|---|---|---|---|---|---|
| 5 | Sun Shrine | Wellspring | — | — | Exhaust: 1 holy mana. | Common |
| 50 | Shielding Light | Quick | 1 holy | — | Give a Bestia +0/+4 this turn. | Common |
| 210 | Candle Mouse | Bestia | 1 holy | 1/1 | Warded. | Common |
| 225 | Pilgrim | Bestia | 1 holy | 1/1 | Played: Gain 2 health. | Common |
| 239 | Stand Firm | Quick | 1 holy | — | Give a Bestia of yours +0/+2 this turn. Draw a card. | Common |
| 241 | Blinding Light | Quick | 1 holy | — | Exhaust an enemy Bestia. | Common |
| 45 | Silver Hart | Bestia | 1 holy, 1 any | 2/2 | Watchful. | Common |
| 49 | Morning Prayer | Ritual | 1 holy, 1 any | — | Gain 5 health. | Common |
| 51 | Sunlance | Quick | 1 holy, 1 any | — | 3 damage to a Bestia. | Common |
| 69 | Sacred Ground | Sigil | 1 holy, 1 any | — | Your Bestias have Watchful. | Common |
| 73 | Shrine Tender | Bestia | 1 holy, 1 any | 1/2 | Exhaust: Gain 1 health. | Common |
| 211 | Dawn Lark | Bestia | 1 holy, 1 any | 1/1 | Flying. Leech. | Common |
| 212 | Chapel Hound | Bestia | 1 holy, 1 any | 2/2 | Pack. | Common |
| 213 | Lantern Bearer | Bestia | 1 holy, 1 any | 1/3 | Immune to shadow. | Common |
| 214 | Oathbound Squire | Bestia | 1 holy, 1 any | 2/2 | Pounce. | Common |
| 224 | Reliquary Guard | Bestia | 1 holy, 1 any | 1/4 | Rooted. | Common |
| 242 | Aura of Mercy | Sigil | 1 holy, 1 any | — | Your Bestias have Leech. | Common |
| 215 | White Stag | Bestia | 1 holy, 2 any | 3/3 | Warded. | Common |
| 216 | Temple Lion | Bestia | 1 holy, 2 any | 3/3 | Watchful. | Common |
| 218 | Shield Maiden | Bestia | 1 holy, 2 any | 2/4 | Watchful. | Common |
| 236 | Rite of Renewal | Ritual | X, 1 holy | — | Gain X health. Draw a card. | Uncommon |
| 226 | Halo Wisp | Bestia | 1 holy, 1 any | 1/1 | Exhaust: Add 1 holy mana. | Uncommon |
| 230 | Martyr | Bestia | 1 holy, 1 any | 2/1 | Sacrifice: Gain 4 health. | Uncommon |
| 235 | Guardian's Vow | Quick | 1 holy, 1 any | — | Give a Bestia +1/+3 this turn. Gain 2 health. | Uncommon |
| 244 | Tithe | Sigil | 1 holy, 1 any | — | 1 holy, 1 any, Exhaust: Draw a card. Dawn: Pay 1 any, or: Bury this card. | Uncommon |
| 217 | Radiant Pegasus | Bestia | 1 holy, 2 any | 2/3 | Flying. Watchful. | Uncommon |
| 219 | Sun Priest | Bestia | 1 holy, 2 any | 1/3 | Exhaust: Gain 2 health. | Uncommon |
| 221 | Stone Saint | Bestia | 1 holy, 2 any | 0/6 | Rooted. Unbreakable. | Uncommon |
| 231 | Guardian Spirit | Bestia | 1 holy, 2 any | 2/2 | Ambush. Played: Regrow a Bestia of yours. | Uncommon |
| 238 | Judgment Ray | Ritual | 1 holy, 2 any | — | 5 damage to a Bestia. | Uncommon |
| 240 | Dawn Chorus | Ritual | 1 holy, 2 any | — | Gain 3 health. Draw 2 cards. | Uncommon |
| 220 | Mercy Angel | Bestia | 1 holy, 3 any | 3/4 | Flying. Leech. | Uncommon |
| 243 | Light Eternal | Sigil | 2 holy, 2 any | — | Your Bestias have Immune to shadow. | Uncommon |
| 237 | Cleansing Light | Ritual | 1 holy, 1 any | — | Destroy a Relic or Sigil. Gain 3 health. | Rare |
| 222 | Blessed Unicorn | Bestia | 1 holy, 3 any | 3/4 | Immune to shadow. Played: Gain 3 health. | Rare |
| 223 | Dawnblade Knight | Bestia | 1 holy, 3 any | 4/3 | Pounce. Watchful. | Rare |
| 233 | Choir of Three | Bestia | 1 holy, 3 any | 3/3 | Watchful. Pack. | Rare |
| 234 | Final Rest | Ritual | 2 holy, 2 any | — | Banish a Bestia. | Rare |
| 229 | Eternal Sentinel | Bestia | 1 holy, 4 any | 4/5 | Unbreakable. | Rare |
| 232 | Sunscale Wyrm | Bestia | 2 holy, 3 any | 5/5 | Leech. | Rare |
| 227 | Archon of Dawn | Bestia | 2 holy, 4 any | 5/5 | Flying. Watchful. | Ultra Rare |
| 228 | Seraph of Judgment | Bestia | 2 holy, 6 any | 4/5 | Flying. Played: Banish an enemy Bestia. | Ultra Rare |

### Shadow

| Card | Name | Kind | Cost | Atk/HP | Rules text | Rarity |
|---|---|---|---|---|---|---|
| 6 | Dusk Hollow | Wellspring | — | — | Exhaust: 1 shadow mana. | Common |
| 58 | Wither | Quick | 1 shadow | — | Give a Bestia -2/-2 this turn. | Common |
| 59 | Dark Bargain | Ritual | 1 shadow | — | Draw 2 cards. 2 damage to you. | Common |
| 245 | Grave Rat | Bestia | 1 shadow | 1/1 | Died: The top 1 card of the enemy deck go to the grave. | Common |
| 246 | Bog Viper | Bestia | 1 shadow | 1/1 | Venom. | Common |
| 247 | Bloodfly | Bestia | 1 shadow | 1/1 | Leech. | Common |
| 257 | Cultist | Bestia | 1 shadow | 1/1 | 1 shadow, Sacrifice: Draw a card. | Common |
| 276 | Play Dead | Quick | 1 shadow | — | Regrow a Bestia of yours. | Common |
| 277 | Dark Offering | Ritual | 1 shadow | — | Add 3 shadow mana. | Common |
| 57 | Blood Tithe | Ritual | 1 shadow, 1 any | — | 2 damage to the enemy master. Gain 2 health. | Common |
| 248 | Crypt Spider | Bestia | 1 shadow, 1 any | 1/3 | Skyguard. Venom. | Common |
| 249 | Ghoul | Bestia | 1 shadow, 1 any | 2/2 | 1 shadow: Regrow this card. | Common |
| 250 | Night Bat | Bestia | 1 shadow, 1 any | 2/1 | Flying. | Common |
| 254 | Bone Hound | Bestia | 1 shadow, 1 any | 2/2 | Pack. | Common |
| 264 | Skeleton Guard | Bestia | 1 shadow, 1 any | 1/2 | 1 any: Regrow this card. | Common |
| 268 | Bloodbound Brute | Bestia | 1 shadow, 1 any | 4/3 | Dawn: Pay 1 shadow, or: 1 damage to you. | Common |
| 251 | Vampire Thrall | Bestia | 1 shadow, 2 any | 3/2 | Leech. | Common |
| 253 | Marsh Lurker | Bestia | 1 shadow, 2 any | 3/2 | Stride (shadow). | Common |
| 255 | Plague Bearer | Bestia | 1 shadow, 2 any | 2/3 | Venom. | Common |
| 265 | Mind Leech | Bestia | 1 shadow, 2 any | 2/2 | Played: The top 3 cards of the enemy deck go to the grave. | Common |
| 272 | Siphon | Ritual | X, 1 shadow | — | X damage to the enemy master. Gain X health. | Uncommon |
| 269 | Dark Acolyte | Bestia | 1 shadow, 1 any | 1/2 | Exhaust: Add 1 shadow mana. | Uncommon |
| 275 | Sapping Curse | Quick | 1 shadow, 1 any | — | Give a Bestia -4/+0 this turn. Draw a card. | Uncommon |
| 280 | Open Graves | Sigil | 1 shadow, 1 any | — | 1 shadow, Exhaust: Regrow a Bestia of yours. | Uncommon |
| 56 | Snuff Out | Quick | 2 shadow, 1 any | — | Destroy a Bestia. | Uncommon |
| 252 | Shade | Bestia | 1 shadow, 2 any | 2/2 | Veiled. Daunting 2. | Uncommon |
| 256 | Carrion Crow | Bestia | 1 shadow, 2 any | 2/2 | Flying. Died: 1 damage to the enemy master. | Uncommon |
| 267 | Tomb Sentinel | Bestia | 1 shadow, 2 any | 2/5 | Rooted. | Uncommon |
| 274 | Mind Rot | Ritual | 1 shadow, 2 any | — | The top 3 cards of the enemy deck go to the grave. 2 damage to the enemy master. | Uncommon |
| 279 | Fearful Night | Sigil | 1 shadow, 2 any | — | Your Bestias have Daunting 2. | Uncommon |
| 70 | Creeping Dread | Sigil | 2 shadow, 2 any | — | Enemy Bestias get -1/-1. | Uncommon |
| 262 | Wight | Bestia | 1 shadow, 3 any | 4/4 | Immune to holy. | Uncommon |
| 278 | Tainted Fangs | Sigil | 2 shadow, 2 any | — | Your Bestias have Venom. | Uncommon |
| 266 | Assassin Moth | Bestia | 1 shadow, 2 any | 1/1 | Flying. Ambush. Venom. | Rare |
| 273 | Unmake | Ritual | 1 shadow, 2 any | — | Bury a Bestia. | Rare |
| 261 | Nightmare | Bestia | 1 shadow, 3 any | 4/3 | Eager. Daunting 2. | Rare |
| 270 | Deathless Knight | Bestia | 2 shadow, 2 any | 4/3 | Unbreakable. | Rare |
| 271 | Whisper Wraith | Bestia | 1 shadow, 3 any | 3/4 | Leech. Veiled. | Rare |
| 258 | Soul Collector | Bestia | 1 shadow, 4 any | 3/4 | Played: Bury an enemy Bestia. | Rare |
| 259 | Pit Demon | Bestia | 2 shadow, 3 any | 6/6 | Flying. Dawn: Pay 1 shadow, or: 3 damage to you. | Rare |
| 260 | Lord of Dusk | Bestia | 2 shadow, 4 any | 5/5 | Flying. Leech. | Ultra Rare |
| 263 | Abyss Horror | Bestia | 2 shadow, 5 any | 8/7 | Daunting 3. | Ultra Rare |

### Colorless

| Card | Name | Kind | Cost | Atk/HP | Rules text | Rarity |
|---|---|---|---|---|---|---|
| 62 | Whetstone | Relic | 1 any | — | 1 any, Exhaust: Give a Bestia +2/+0 this turn. | Common |
| 281 | Clockwork Scout | Bestia | 1 any | 1/1 | — | Common |
| 282 | Straw Dummy | Bestia | 1 any | 0/4 | Rooted. | Common |
| 283 | Tin Soldier | Bestia | 1 any | 1/1 | Pack. | Common |
| 294 | Wayfinder's Compass | Relic | 1 any | — | 1 any, Exhaust: Foresee 1. | Common |
| 298 | Blasting Charge | Relic | 1 any | — | 1 any, Sacrifice: 2 damage to any target. | Common |
| 301 | Old Map | Ritual | 1 any | — | Draw a card. Foresee 2. | Common |
| 61 | Hunter's Horn | Relic | 2 any | — | Your Bestias get +1/+0. | Common |
| 284 | Scrap Crawler | Bestia | 2 any | 2/1 | 2 any: Regrow this card. | Common |
| 297 | Bulwark Standard | Relic | 2 any | — | Your Bestias get +0/+1. | Common |
| 285 | Stone Sentry | Bestia | 3 any | 2/5 | Rooted. | Common |
| 286 | Wandering Trader | Bestia | 3 any | 2/2 | Played: Draw a card. | Common |
| 287 | Sky Skiff | Bestia | 3 any | 2/2 | Flying. | Common |
| 304 | Rockfall | Ritual | X, 1 any | — | X damage to a Bestia. | Uncommon |
| 293 | Mana Prism | Relic | 2 any | — | Exhaust: Add 1 plain mana. | Uncommon |
| 295 | Millwheel | Relic | 2 any | — | 2 any, Exhaust: The top 2 cards of a master's deck go to the grave. | Uncommon |
| 296 | Healing Font | Relic | 2 any | — | 1 any, Exhaust: Gain 1 health. | Uncommon |
| 299 | Scroll Case | Relic | 2 any | — | 2 any, Sacrifice: Draw 2 cards. | Uncommon |
| 303 | Patch Up | Quick | 2 any | — | Regrow a Bestia. Draw a card. | Uncommon |
| 63 | Ember Idol | Relic | 3 any | — | 2 any, Exhaust: 1 damage to any target. | Uncommon |
| 302 | Crossbow Volley | Ritual | 3 any | — | 3 damage to any target. | Uncommon |
| 288 | Iron Golem | Bestia | 4 any | 4/4 | — | Uncommon |
| 64 | Shatter | Quick | 2 any | — | Destroy a Relic or Sigil. | Rare |
| 300 | Hungry Engine | Relic | 3 any | — | Exhaust: Draw a card. Dawn: Pay 1 any, or: 2 damage to you. | Rare |
| 289 | Mirror Golem | Bestia | 4 any | 3/4 | Veiled. | Rare |
| 290 | War Machine | Bestia | 5 any | 5/5 | Overrun. | Rare |
| 292 | Ancient Colossus | Bestia | 7 any | 8/8 | Dawn: Pay 2 any, or: Bury this card. | Rare |
| 291 | Siege Tower | Bestia | 6 any | 4/9 | Skyguard. Rooted. | Ultra Rare |

## Boosters

A **First Hunt Booster** holds 15 cards:

| Slot | Cards | Drawn from |
|---|---|---|
| Wellspring | 1 | the 6 Wellsprings |
| Common | 10 | the 121 Common cards that are not Wellsprings |
| Uncommon | 3 | the 84 Uncommon cards |
| Rare | 1 | a Rare card (43); in 1 of 8 boosters an Ultra Rare card (13) instead |

Each card of a slot is equally likely, and a booster can hold the same card twice. The odds for one booster:

| Rarity | Chance to get one given card |
|---|---|
| Common | 8 % |
| Uncommon | 3.5 % |
| Rare | 2 % |
| Ultra Rare | 0.96 % |
| Wellspring | 17 % |

The odds go into the booster's item text, so players can see them before they buy.

## Starter decks

The one starter deck item becomes six, one per element. Each is a fixed, legal 60-card deck:

- 24 Wellsprings of its element.
- 18 different Common or Uncommon cards, two copies each (36 cards). Twelve are Bestias, spread over the costs 1 to 4, and six are spells, Relics or Sigils. Cards cost at most 5 and none has an X cost.
- No species card and no Rare card.

Opening a starter deck gives the 60 cards and saves them as a deck with the name of the starter.

### Fire starter

| Copies | Card | Name | Kind | Cost | Atk/HP | Rarity |
|---|---|---|---|---|---|---|
| 24 | 1 | Ember Vent | Wellspring | — | — | Common |
| 2 | 14 | Cinder Bolt | Quick | 1 fire | — | Common |
| 2 | 74 | Ashling | Bestia | 1 fire | 2/1 | Common |
| 2 | 92 | Powder Imp | Bestia | 1 fire | 1/1 | Common |
| 2 | 98 | Stray Spark | Quick | 1 fire | — | Common |
| 2 | 102 | Battle Fury | Quick | 1 fire | — | Common |
| 2 | 104 | Stoke | Ritual | 1 fire | — | Common |
| 2 | 67 | Kindled Fury | Sigil | 1 fire, 1 any | — | Common |
| 2 | 71 | Emberspitter | Bestia | 1 fire, 1 any | 1/2 | Common |
| 2 | 75 | Coalback Beetle | Bestia | 1 fire, 1 any | 2/3 | Common |
| 2 | 76 | Blaze Hound | Bestia | 1 fire, 1 any | 3/1 | Common |
| 2 | 77 | Lava Hopper | Bestia | 1 fire, 1 any | 2/2 | Common |
| 2 | 81 | Kiln Guardian | Bestia | 1 fire, 1 any | 1/5 | Common |
| 2 | 83 | Pyre Jackal | Bestia | 1 fire, 1 any | 2/1 | Common |
| 2 | 99 | Flame Lash | Quick | 1 fire, 1 any | — | Common |
| 2 | 78 | Scorch Lizard | Bestia | 1 fire, 2 any | 3/3 | Common |
| 2 | 79 | Emberwing Bat | Bestia | 1 fire, 2 any | 2/2 | Uncommon |
| 2 | 82 | Flarecat | Bestia | 1 fire, 2 any | 3/2 | Uncommon |
| 2 | 80 | Furnace Golem | Bestia | 1 fire, 3 any | 4/5 | Common |

### Water starter

| Copies | Card | Name | Kind | Cost | Atk/HP | Rarity |
|---|---|---|---|---|---|---|
| 24 | 2 | Tide Pool | Wellspring | — | — | Common |
| 2 | 25 | Frost Grip | Quick | 1 water | — | Common |
| 2 | 108 | Minnow Swarm | Bestia | 1 water | 1/1 | Common |
| 2 | 109 | Mud Skipper | Bestia | 1 water | 1/1 | Common |
| 2 | 132 | Omen of Tides | Ritual | 1 water | — | Common |
| 2 | 137 | Numbing Cold | Quick | 1 water | — | Common |
| 2 | 72 | Springkeeper | Bestia | 1 water, 1 any | 1/3 | Common |
| 2 | 110 | Tide Crab | Bestia | 1 water, 1 any | 2/3 | Common |
| 2 | 111 | Mist Sprite | Bestia | 1 water, 1 any | 1/1 | Common |
| 2 | 112 | Pearl Diver | Bestia | 1 water, 1 any | 1/2 | Common |
| 2 | 113 | River Otter | Bestia | 1 water, 1 any | 2/2 | Common |
| 2 | 133 | Ponder the Deep | Quick | 1 water, 1 any | — | Uncommon |
| 2 | 134 | Wearing Tide | Ritual | 1 water, 1 any | — | Common |
| 2 | 24 | Tide Reading | Ritual | 1 water, 2 any | — | Common |
| 2 | 114 | Reef Eel | Bestia | 1 water, 2 any | 3/2 | Common |
| 2 | 119 | Kelp Lurker | Bestia | 1 water, 2 any | 2/4 | Common |
| 2 | 125 | Thawing Giant | Bestia | 1 water, 2 any | 5/5 | Common |
| 2 | 117 | Glacier Tortoise | Bestia | 1 water, 3 any | 2/7 | Common |
| 2 | 121 | Archive Octopus | Bestia | 1 water, 3 any | 2/4 | Uncommon |

### Earth starter

| Copies | Card | Name | Kind | Cost | Atk/HP | Rarity |
|---|---|---|---|---|---|---|
| 24 | 3 | Old Grove | Wellspring | — | — | Common |
| 2 | 34 | Rootsurge | Quick | 1 earth | — | Common |
| 2 | 60 | Turning Season | Ritual | 1 earth | — | Common |
| 2 | 141 | Acorn Scout | Bestia | 1 earth | 1/2 | Common |
| 2 | 142 | Thornling | Bestia | 1 earth | 1/1 | Common |
| 2 | 165 | Second Skin | Quick | 1 earth | — | Common |
| 2 | 169 | Snare Roots | Quick | 1 earth | — | Common |
| 2 | 66 | Deep Roots | Sigil | 1 earth, 1 any | — | Common |
| 2 | 143 | Moss Toad | Bestia | 1 earth, 1 any | 1/3 | Common |
| 2 | 144 | Root Weaver | Bestia | 1 earth, 1 any | 2/2 | Common |
| 2 | 147 | Timber Wolf | Bestia | 1 earth, 1 any | 2/2 | Common |
| 2 | 153 | Burrowing Mole | Bestia | 1 earth, 1 any | 2/1 | Common |
| 2 | 157 | Seedbearer | Bestia | 1 earth, 1 any | 1/2 | Common |
| 2 | 166 | Overgrowth Surge | Quick | 1 earth, 1 any | — | Common |
| 2 | 145 | Web Spinner | Bestia | 1 earth, 2 any | 1/4 | Uncommon |
| 2 | 146 | Bramble Boar | Bestia | 1 earth, 2 any | 3/3 | Common |
| 2 | 151 | Grove Troll | Bestia | 1 earth, 2 any | 3/2 | Uncommon |
| 2 | 148 | Alpha Wolf | Bestia | 1 earth, 3 any | 4/4 | Uncommon |
| 2 | 149 | Stonehide Rhino | Bestia | 1 earth, 3 any | 4/4 | Uncommon |

### Wind starter

| Copies | Card | Name | Kind | Cost | Atk/HP | Rarity |
|---|---|---|---|---|---|---|
| 24 | 4 | Gale Ridge | Wellspring | — | — | Common |
| 2 | 42 | Sudden Gust | Quick | 1 wind | — | Common |
| 2 | 43 | Tailwind | Quick | 1 wind | — | Common |
| 2 | 175 | Dust Mote | Bestia | 1 wind | 1/1 | Common |
| 2 | 203 | Read the Winds | Ritual | 1 wind | — | Common |
| 2 | 176 | Kite Lizard | Bestia | 1 wind, 1 any | 2/1 | Common |
| 2 | 177 | Sparrow Flock | Bestia | 1 wind, 1 any | 1/2 | Common |
| 2 | 178 | Cliff Goat | Bestia | 1 wind, 1 any | 2/3 | Common |
| 2 | 179 | Gale Fox | Bestia | 1 wind, 1 any | 2/2 | Common |
| 2 | 187 | Echo Bat | Bestia | 1 wind, 1 any | 1/1 | Common |
| 2 | 188 | Weather Seer | Bestia | 1 wind, 1 any | 1/2 | Common |
| 2 | 201 | Thunderclap | Quick | 1 wind, 1 any | — | Common |
| 2 | 209 | Sky Lanterns | Sigil | 1 wind, 1 any | — | Common |
| 2 | 181 | Zephyr Hawk | Bestia | 1 wind, 2 any | 3/1 | Uncommon |
| 2 | 182 | Thunder Ram | Bestia | 1 wind, 2 any | 3/3 | Common |
| 2 | 185 | Wind Dancer | Bestia | 1 wind, 2 any | 2/2 | Uncommon |
| 2 | 208 | Eye of the Storm | Sigil | 1 wind, 2 any | — | Common |
| 2 | 40 | Storm Heron | Bestia | 1 wind, 3 any | 3/3 | Uncommon |
| 2 | 180 | Cloud Ray | Bestia | 1 wind, 3 any | 3/4 | Common |

### Holy starter

| Copies | Card | Name | Kind | Cost | Atk/HP | Rarity |
|---|---|---|---|---|---|---|
| 24 | 5 | Sun Shrine | Wellspring | — | — | Common |
| 2 | 50 | Shielding Light | Quick | 1 holy | — | Common |
| 2 | 210 | Candle Mouse | Bestia | 1 holy | 1/1 | Common |
| 2 | 225 | Pilgrim | Bestia | 1 holy | 1/1 | Common |
| 2 | 239 | Stand Firm | Quick | 1 holy | — | Common |
| 2 | 241 | Blinding Light | Quick | 1 holy | — | Common |
| 2 | 45 | Silver Hart | Bestia | 1 holy, 1 any | 2/2 | Common |
| 2 | 49 | Morning Prayer | Ritual | 1 holy, 1 any | — | Common |
| 2 | 51 | Sunlance | Quick | 1 holy, 1 any | — | Common |
| 2 | 69 | Sacred Ground | Sigil | 1 holy, 1 any | — | Common |
| 2 | 73 | Shrine Tender | Bestia | 1 holy, 1 any | 1/2 | Common |
| 2 | 211 | Dawn Lark | Bestia | 1 holy, 1 any | 1/1 | Common |
| 2 | 212 | Chapel Hound | Bestia | 1 holy, 1 any | 2/2 | Common |
| 2 | 213 | Lantern Bearer | Bestia | 1 holy, 1 any | 1/3 | Common |
| 2 | 214 | Oathbound Squire | Bestia | 1 holy, 1 any | 2/2 | Common |
| 2 | 215 | White Stag | Bestia | 1 holy, 2 any | 3/3 | Common |
| 2 | 216 | Temple Lion | Bestia | 1 holy, 2 any | 3/3 | Common |
| 2 | 218 | Shield Maiden | Bestia | 1 holy, 2 any | 2/4 | Common |
| 2 | 220 | Mercy Angel | Bestia | 1 holy, 3 any | 3/4 | Uncommon |

### Shadow starter

| Copies | Card | Name | Kind | Cost | Atk/HP | Rarity |
|---|---|---|---|---|---|---|
| 24 | 6 | Dusk Hollow | Wellspring | — | — | Common |
| 2 | 58 | Wither | Quick | 1 shadow | — | Common |
| 2 | 59 | Dark Bargain | Ritual | 1 shadow | — | Common |
| 2 | 245 | Grave Rat | Bestia | 1 shadow | 1/1 | Common |
| 2 | 246 | Bog Viper | Bestia | 1 shadow | 1/1 | Common |
| 2 | 247 | Bloodfly | Bestia | 1 shadow | 1/1 | Common |
| 2 | 257 | Cultist | Bestia | 1 shadow | 1/1 | Common |
| 2 | 276 | Play Dead | Quick | 1 shadow | — | Common |
| 2 | 277 | Dark Offering | Ritual | 1 shadow | — | Common |
| 2 | 57 | Blood Tithe | Ritual | 1 shadow, 1 any | — | Common |
| 2 | 248 | Crypt Spider | Bestia | 1 shadow, 1 any | 1/3 | Common |
| 2 | 249 | Ghoul | Bestia | 1 shadow, 1 any | 2/2 | Common |
| 2 | 250 | Night Bat | Bestia | 1 shadow, 1 any | 2/1 | Common |
| 2 | 254 | Bone Hound | Bestia | 1 shadow, 1 any | 2/2 | Common |
| 2 | 275 | Sapping Curse | Quick | 1 shadow, 1 any | — | Uncommon |
| 2 | 251 | Vampire Thrall | Bestia | 1 shadow, 2 any | 3/2 | Common |
| 2 | 253 | Marsh Lurker | Bestia | 1 shadow, 2 any | 3/2 | Common |
| 2 | 255 | Plague Bearer | Bestia | 1 shadow, 2 any | 2/3 | Common |
| 2 | 262 | Wight | Bestia | 1 shadow, 3 any | 4/4 | Uncommon |

## Open points

- **Brineserpent** matches the existing rules card "Brine Serpent" (116), but only once the underscore is ignored. The page counts it as matched, so there are 73 new cards, not 74.
- **Hydra** has a rules card with a similar name, "Hungering Hydra" (161, Earth). The mob is Poison, so the page gives Hydra a new Shadow card and leaves Hungering Hydra as a booster card.
- **Holy gets no new card.** All five Holy species already had a rules card.
- **Mire Mother** is over budget by one point. Its upkeep gives points back, as the README allows.
- **Old species cards do not follow the mob level.** For example, Cinderpup is a level 32 mob and costs 1 mana, while Fieldrat is level 1 and also costs 1. The new cards follow the mob level loosely: low levels cost 1 to 2, bosses 4 to 7.
- **Starter decks have a low curve.** They hold no card above 4 mana. That makes them fast and simple, which suits new players, but they lose to built decks.
