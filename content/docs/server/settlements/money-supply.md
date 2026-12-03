---
weight: 630
title: Money Supply
aliases: ["/docs/server/settlements/money-supply/"]
description: "How much gold exists in a Bestia world, where it comes from, and the three-tier purse that keeps the total constant. Derives the coin supply from a target player population and the generator's own ore tonnage."
---

{{< alert context="warning" text="Partly implemented. Running today: the configured supply (`economy.coin-supply`, half of it in settlement treasuries at world creation), the world reserve, settlement income drawn from the reserve, minting out of the reserve, and auction listing fees paid back into it. Not built yet: the NPC float, the Minting skill's recovery rate, and the other sinks (repairs, upkeep). The commission posting fee is being built on the `quest` branches. The numbers are derived rather than invented, and the derivation is the part worth reviewing." />}}

The [Economy Simulation](/docs/server/settlements/economy/) page states the rule: NPCs never conjure money. This page answers the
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

# The three-tier purse

Gold is not a single global number. It sits in three places, and it only ever moves between them.

```mermaid
graph TD
    Reserve["World reserve<br/>(un-minted gold + everything recovered)"]
    Settlement["Settlement treasury<br/>(SettlementLedger.treasury)"]
    Float["NPC float<br/>(one merchant's working purse)"]
    Player["Player wallets<br/>(gold_coin items)"]

    Reserve -->|"daily, by population key"| Settlement
    Settlement -->|"hourly"| Float
    Float -->|"hourly"| Settlement
    Float -->|"sells goods"| Player
    Player -->|"buys goods"| Float
    Player -->|"fees, upkeep, repairs"| Reserve
    Reserve -->|"mining and minting"| Player
```

- **The world reserve** holds gold that has not been minted yet, plus everything the world has taken back. It is the
  counterparty that makes the loop closed rather than notional.
- **Settlement treasuries** drift back toward what a town of that size ought to hold. The reserve pays every coin of
  that drift, and takes back every coin a town loses by it. A town can never gain more than the reserve still holds,
  so an empty reserve leaves a drained town drained.
- **The NPC float** is what one merchant carries. It is refilled from the town's treasury and returned to it, so a
  shopkeeper can genuinely run out of coin on a busy afternoon while the town behind them is still solvent.

**Big settlements get more.** The daily distribution is weighted by population rather than split evenly, because a city
of twenty thousand does more trade in a day than a hamlet of forty does in a season.

## Nothing is burned

This is a change from the earlier design, and it is the point of the whole structure. Auction listing fees, the
commission posting fee, repair costs, the gold on a merchant who is killed — **all of it returns to the world reserve**.
Nothing is deleted from the world.

The effect is the same as burning in the short run: the coin leaves circulation and stops pushing prices up. The
difference is that it comes back, slowly, through the settlements, which means a busy economy is also a liquid one. A
burn would make the supply monotonically decreasing, and a world whose money supply only ever shrinks has a very
specific ending.

## Minting yield is a recovery rate, not a bonus

The [Minting](/docs/mechanics/master/scholar-tree/#skill-minting) skill sets how much of a bar's gold becomes coin: `60%` at Lv. 1
and `100%` at Lv. 5. A multiplier on the coins a bar produces **would create gold out of nothing** and break the
invariant this page exists to state.

So it is not a multiplier. A bar contains a fixed amount of gold, and minting recovers a _share_ of it: an unskilled
master wastes most of the bar, and Minting Lv. 5 wastes almost none. The waste goes back to the world reserve rather
than vanishing. The skill therefore makes a player better at extracting value from gold they already hold, which is
what the skill is _for_, without letting them print.

Today the mint recipe needs Minting Lv. 1 and a Mint, but the recovery rate is not built yet. Every mint turns one `gold_bar` into
exactly 10,000 coins, and it never fails. A
failed mint would spend the bar outside the reserve. When the reserve cannot cover the coins, the craft is refused
before the bar is spent.

# Invariants

These continue the numbering used by the [settlement simulation](/docs/server/settlements/settlement-simulation/).

- **I23 — Conservation.** The world reserve, every settlement treasury, every NPC float and every `gold_coin` item held
  by a player sum to a constant, and that constant is the configured supply. A drift is a bug, not a balance issue.
- **I24 — Minting is one way.** No path converts a `gold_coin` back into a `gold_bar`. A coin is money for good.
- **I25 — Surpluses go home.** A settlement treasury takes any amount of coin, but what it holds above its target
  drains back to the reserve over about ten game-days rather than accumulating where it landed. A shop never refuses
  to sell because its town is rich.
- **I26 — A float is bounded.** Killing a merchant yields pocket change, never a payday, because a float is a working
  purse and not a bank.

## Two places the arithmetic can quietly leak

Both are in code that already runs, and both are easy to get wrong while changing something else.

- **Long catch-ups discard time.** A settlement left alone for a year is simulated as thirty days, deliberately. With a
  reserve as counterparty, the discarded interval must not silently create or destroy gold — the reserve has to be
  reconciled against what was actually simulated, not against what was skipped. _Handled:_ the reserve is charged with
  the treasury change of the simulated days only.
- **Ledger rows delete themselves.** A settlement's row disappears once it has decayed back to its reference, which is
  what keeps the table small. That stays correct only if the same reversion that erases the row has already made the
  reserve whole. _Still open:_ a row is dropped while its treasury is within 5% of the reference, and the next
  catch-up starts again from the exact reference without charging the reserve. Up to 5% of one treasury appears or
  disappears each time this happens.

# The end of the gold

A finite supply mined out of finite deposits has a terminal state. Once the last gold voxel in the world is broken, no
new coin can ever enter, and the economy becomes purely redistributive. At Genesis scale that is thirty thousand
voxels, and three hundred players will get there.

**This is an open question and the honest thing to do is say so.** The candidates, none yet chosen:

- **Recycling.** Gold recovered from destroyed items returns to the reserve, so the supply is finite but circulates
  indefinitely. Closest to the rest of the design, since nothing is burned already. Not the
  [item recycling](/docs/mechanics/items-crafting/natural-resources/#item-recycling) players do: that never gives
  gold bars back and leaves the reserve alone.
- **Slow replenishment.** Deposits refill far below the rate they are worked. Preserves scarcity, weakens the fiction.
- **New ground.** The world grows, and new territory arrives with its own deposits.
- **Accept it.** Exhaustion is an intended late-game condition, and a world where gold cannot be made any more is a
  world where gold is genuinely precious.

The choice has to be made before mining ships, because it is the one decision that becomes permanent in the data.

# Prior art

The three-tier purse is taken almost directly from **Wurm Online**, which is the one MMO to have shipped a genuinely
closed currency at scale. Gold flows from players into kingdom coffers through purchases and settlement upkeep, and the
coffers periodically [distribute money to NPC traders](https://www.wurmonline.com/2013/09/20/money-distribution/),
which is the only route back to players. A Wurm trader has a finite purse that refills over time, and there is a hard
cap on how much a single player can earn from one per hour. Both mechanisms are here: the float is the purse, and the
payout cap is what stops a closed loop being drained by whoever grinds hardest.

A fuller comparison against Ultima Online, RuneScape, EVE, Albion and Star Wars Galaxies — and the failure modes each
of them found — lives on the [Economy Simulation](/docs/server/settlements/economy/#prior-art) page.
