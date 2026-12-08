---
weight: 630
title: Money Supply
description: "How much gold exists in a Bestia world, where it comes from, and where the coin sits so that the total stays constant. Derives the coin supply from a target player population and the generator's own ore tonnage."
aliases:
  - /docs/server/money-supply/
  - /docs/server/settlements/money-supply/
---

{{< alert context="warning" text="Partly implemented. Running today: a configured supply (`economy.coin-supply`) with half of it in settlement treasuries, the world reserve as counterparty, minting out of the reserve, and the fee sinks. This page describes the design being built: the supply counted from the generated gold, the new gold layout, minting from the ground at a recovery rate, and the coin census. The numbers are derived rather than invented, and the derivation is the part worth reviewing." />}}

The [Economy Simulation](/docs/server/simulation/economy/) page states the rule: NPCs never conjure money. This page answers the
question that rule implies but does not settle — **how much money is there in the first place?**

Bestia's answer is unusually literal. The world generator already places gold deposits with real tonnages, and those
tonnages already reconcile with the ore voxels a player can actually break. So the money supply is not a tuning
constant somebody picked. It is **the amount of gold in the ground**, and this page derives it.

# Sizing the supply

A fixed money supply has to be sized against something, and the honest anchor is **how many players the world is
meant to hold**. Everything else follows from that.

Genesis — the 128 km world `zone-server` ships with — targets **300 concurrent players**. That sets a total supply of
**300,000,000 coins**. The calibration constant is:

```text
1,000,000 coins of supply per concurrent player
```

Working from a player count rather than toward one matters. Sizing the supply first and asking afterwards how many
players it supports is how a world ends up with either five players' worth of coin or a thousand times more than it
will ever need.

## Half in the ground, half in NPC hands

The supply is split in two equal halves the day a world is created:

- **The ground** holds half as gold ore. It becomes coin only when a player digs it up, smelts it and mints it.
- **The NPC side** holds the other half as coin: the world reserve and the settlement treasuries.

The ground is the half that is counted, not chosen. When a world is created, the server counts the gold the generator
actually placed and gives the NPC side exactly as much. The split is therefore always 50/50, and the total is
"about 300 M" on Genesis rather than a round number, because no generator hits a tonnage exactly.

So Genesis needs **150,000,000 coins of gold in the ground**: 500,000 coins of ground gold per player.

## What the generator fixes

Two numbers come out of `worldgen` and are not ours to choose:

{{< table >}}

| Quantity              | Value                | Source                                        |
| --------------------- | -------------------- | --------------------------------------------- |
| `GOLD_LODE` abundance | 0.49 t per 1,000 km² | `MinableOre` in `resource/Deposits.kt`        |
| Metal per ore voxel   | 1.1667 kg            | `GradeMix.meanYieldKg`, `resource/OreBody.kt` |

{{< /table >}}

That last figure is the important one: **857 ore voxels make a ton of metal**, and the generator enforces the
relationship to within 0.1% (`Invariants.kt`, the tonnage tolerance check). A deposit's stated tonnage and the number
of ore blocks a player can dig out of it are the same fact expressed twice.

## How the gold is laid out

A world's gold comes in three kinds of place, so there is always something worth searching for:

- **Three motherlodes.** Guaranteed on every world. They share three quarters of the lode gold, about 3 t each on
  Genesis. A motherlode is a mining site, worth a guild's attention.
- **Veins.** Six to ten smaller lodes share the last quarter. The smallest is about 0.2 t, some 170 voxels: an
  afternoon's work for whoever finds it first.
- **River gold.** Placer bars traced downstream of the lodes. They hold 45% on top of the lode total, shared out
  along the rivers.

The lode total is the abundance, but never less than **12.07 t**. That floor is what Genesis gets, because at
128 km the abundance alone asks for only 8 t. With river gold on top, Genesis holds **~17.5 t of gold, about
15,000 ore voxels**.

The floor binds below about 157 km. Above that, the abundance decides.

## The one free parameter

Fifteen thousand voxels have to mint a hundred and fifty million coins. That fixes everything else:

```text
1 gold ore voxel      ≈ 2 gold_ore items      (the mean of the three ore grades)
2 gold_ore + 1 coal  -> 1 gold_bar           (mirrors the existing IRON_INGOT recipe)
1 gold_bar            = 10,000 gold_coin     (at Minting Lv. 5; one way only)
1 gold ore voxel      = 10,000 coins
```

15,000 × 10,000 = 150,000,000. The chain is a recipe rather than a special case precisely so that it is inspectable by
the same boot checks as every other recipe. `MintChainValidator` refuses to boot when the grade yields, the ore per
bar, the coin per bar and `economy.coins-per-ore-voxel` stop agreeing.

## What that gives at each world size

{{< table "table-sm" >}}

| World             | Area          | Gold in ground | Ground value | Coin supply | Players  |
| ----------------- | ------------- | -------------- | ------------ | ----------- | -------- |
| 128 km (Genesis)  | 16,384 km²    | ~17.5 t        | ~150 M       | ~300 M      | **~300** |
| 512 km (target)   | 262,144 km²   | ~186 t         | ~1.60 G      | ~3.19 G     | ~3,190   |
| 1024 km (ceiling) | 1,048,576 km² | ~745 t         | ~6.39 G      | ~12.8 G     | ~12,770  |

{{< /table >}}

**Small worlds are over-provisioned, and deliberately so.** Below about 157 km the lode floor hands a world more gold
than its area asks for. Any function that derives a world size from a player count has to model that floor rather
than assume gold scales linearly with area.

At 300 players holding around 100,000 coins each, players circulate about 30 M, a tenth of the supply, with some
120 M still in the ground. That headroom is the room the world has to grow into.

## Sizing the next world from a player count

The relation runs backwards too, which is how a later world gets its dimensions: a target population fixes a coin
supply, half of it fixes a tonnage, and that fixes an area. `WorldSizing` searches the forward model rather than
inverting it, because the lode floor makes the gold total **flat across every world below about 157 km**. An
algebraic inverse would answer confidently in exactly the range where the true answer is "gold is not what decides
this".

{{< table "table-sm" >}}

| Target players | Gold in ground | Suggested world  |
| -------------- | -------------- | ---------------- |
| 300            | 17.5 t         | any up to 157 km |
| 1,000          | 58 t           | 287 km           |
| 1,600          | 93 t           | 363 km           |
| 5,000          | 292 t          | 641 km           |
| 10,000         | 583 t          | 907 km           |

{{< /table >}}

# Where the coin sits

Coin sits in three places, and gold ore in a fourth. It only ever moves between them.

```mermaid
graph TD
    Ground["Gold in the ground<br/>(ore voxels, ore, bars)"]
    Reserve["World reserve<br/>(WorldTreasury.reserve)"]
    Settlement["Settlement treasuries<br/>(one per town)"]
    Player["Player coin<br/>(gold_coin items, bids, escrow)"]

    Ground -->|"minting: the coin"| Player
    Ground -->|"minting: the waste"| Reserve
    Reserve <-->|"daily treasury pass"| Settlement
    Settlement <-->|"daily, town to town"| Settlement
    Settlement -->|"buys goods, pays rewards"| Player
    Player -->|"buys goods, donates"| Settlement
    Player -->|"fees, services, blessings"| Reserve
    Reserve -->|"treasure, stronghold drops, courier pay"| Player
```

- **The world reserve** holds the NPC coin that no town holds: half of the NPC side at world creation, plus every fee
  players pay and the waste of every mint. It is the counterparty that makes the loop closed rather than notional,
  and it is the buffer that refills towns players have drained.
- **Settlement treasuries** hold the other half, split by a fair share: population, tilted by wealth. A town's
  treasury is what its shops pay players with, and what its prices follow. The
  [daily treasury pass](/docs/server/simulation/economy/#the-treasury-director) moves coin between the towns and
  the reserve.
- **Player coin** is every `gold_coin` a player holds, wherever it is: in a bag, a chest, a parcel, an auction bid or a
  commission's escrow.

There is no per-merchant purse. A shopkeeper pays out of the town's treasury, and a town that is out of coin refuses to
buy. When a shopkeeper is killed, the town loses a little: `0.03%` of its treasury, times a random 50% to 100%, drops
where they fell. On Genesis that is about 600 to 1,300 coins. The shopkeeper is back three game-days later, and the
killer loses honor.

## Nothing is burned

Auction listing fees, the commission posting fee, services, blessings, the waste of a mint — **all of it returns to the
world reserve**. Nothing is deleted from the world.

The effect is the same as burning in the short run: the coin leaves circulation and stops pushing prices up. The
difference is that it comes back, slowly, through the settlements, which means a busy economy is also a liquid one. A
burn would make the supply monotonically decreasing, and a world whose money supply only ever shrinks has a very
specific ending.

## Minting does not draw on the reserve

The gold in a bar is already part of the supply: it was put into the ground when the world was created. Minting only
changes its form, from ore to coin. So a mint takes nothing from the reserve, and the reserve running empty never stops
a mint.

## Minting yield is a recovery rate, not a bonus

The [Minting](/docs/mechanics/master/scholar-tree/#skill-minting) skill sets how much of a bar's gold becomes coin:

```text
coins = 10,000 × (0.5 + 0.1 × level)        Lv. 1 = 6,000   Lv. 5 = 10,000
waste = 10,000 − coins                      goes to the world reserve
```

A multiplier on the coins a bar produces **would create gold out of nothing** and break the invariant this page exists
to state. So it is not a multiplier. A bar holds 10,000 coins of gold, and minting recovers a _share_ of it. The waste
is not lost: it goes to the world reserve, and from there into the towns. The skill makes a player better at extracting
value from gold they already hold, which is what the skill is _for_, without letting them print.

A mint never fails. A failed mint would spend the bar without accounting for its gold.

# Invariants

These continue the numbering used by the [settlement simulation](/docs/server/simulation/settlement-simulation/).

- **I23 — Conservation.** The world reserve, every settlement treasury and every coin held by a player sum to the NPC
  side at world creation plus 10,000 coins for every bar ever minted. The server counts every term and reports the
  difference; a drift is a bug, not a balance issue.
- **I24 — Minting is one way.** No path converts a `gold_coin` back into a `gold_bar`. A coin is money for good.
- **I25 — Coin spreads out.** A town that holds more than its fair share passes the surplus to poorer towns and back
  to the reserve over a few weeks. A town takes any amount of coin, and a shop never refuses to sell because its town
  is rich.
- **I26 — A shopkeeper is not a bank.** Killing one yields a small share of the town's treasury, never a payday.

## Places the arithmetic can quietly leak

- **Long catch-ups discard time.** A settlement left alone for a year is simulated as thirty days, deliberately. The
  daily treasury pass catches up the same way, and every one of its steps conserves coin exactly, so the skipped time
  creates or destroys nothing.
- **Ledger rows delete themselves.** A settlement's stock and price row disappears once it has decayed back to its
  reference, which keeps the table small. The treasury is not in that row: every town keeps its own treasury row for
  the life of the world, so dropping a ledger row cannot move coin.
- **Coin that is not an item.** Auction bids, an auction house's till and commission escrow are numbers in their own
  tables, and coin on the ground is an entity. The coin census counts all of them, so a leak shows up as drift instead
  of hiding in "whatever the rest of the supply is".

# The end of the gold

A finite supply mined out of finite deposits has a terminal state. Once the last gold voxel in the world is broken, no
new coin can ever enter, and the economy becomes purely redistributive. At Genesis scale that is fifteen thousand
voxels, and three hundred players will get there.

**This is accepted.** A mined-out world is an intended late state, and a world where gold cannot be made any more is a
world where gold is genuinely precious. Nothing refills the deposits, and the world does not grow new ground.

What the design does is make that state arrive late:

- **Sinks slow the faucet down.** Coin that players pay in fees and services goes to the reserve and comes back
  through the towns, so a busy economy needs less new coin than a static one.
- **Small veins are worth finding.** Most of the gold is in three motherlodes, but the veins and the river gold spread
  the last of it over the map, so the final tons are a search rather than a queue.

How fast a world gets there is a question for playtesting, and the dial is the sinks, not the deposits. The
[gold released](/docs/server/simulation/economy/#observability) by minting is measured from day one.

The same rule holds for every ore, not only gold: a deposit dug out is gone for good, see
[Iron dug out](/docs/server/simulation/settlement-simulation/#iron-dug-out).

# Prior art

The closed loop is taken almost directly from **Wurm Online**, which is the one MMO to have shipped a genuinely closed
currency at scale. Gold flows from players into kingdom coffers through purchases and settlement upkeep, and the
coffers periodically [distribute money to NPC traders](https://www.wurmonline.com/2013/09/20/money-distribution/),
which is the only route back to players. Wurm adds a purse per trader and a cap on what one player can earn from a
trader per hour. Bestia leaves both out: the town treasury is the purse, and the town's prices fall as it drains, so
a player who grinds one town dry is paid less and less for it.

A fuller comparison against Ultima Online, RuneScape, EVE, Albion and Star Wars Galaxies — and the failure modes each
of them found — lives on the [Economy Simulation](/docs/server/simulation/economy/#prior-art) page.
