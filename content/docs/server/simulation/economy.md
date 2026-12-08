---
weight: 620
title: Economy Simulation
description: "Design document for the NPC side of the economy — the Treasury Director, town treasuries and prices, coin sinks, and the conservation invariant. Partly implemented in zone-server."
aliases:
  - /docs/server/economy/
  - /docs/server/settlements/economy/
---

{{< alert context="warning" text="Partly implemented. Running today: settlement ledgers, treasuries, stock and price movement, the world reserve as counterparty, and the coin sinks listed below as built. Designed on this page and being built: the daily treasury pass, town prices that follow the treasury, the coin census, and the new one-time sinks." />}}

Bestia's economy is [entirely player-driven](/docs/mechanics/towns-trade/economy-trade/): players find the gold, mint the coins and
set the prices. That works right up to the point where **NPCs** start handing out money — quest rewards, purchases,
world-event payouts — because an NPC that pays out gold it never earned is an inflation faucet with no bottom.

The **Treasury Director** is the server-side system that closes that hole. It owns the NPC side of the money supply,
and it exists to enforce one rule.

# The Conservation Invariant

> If an NPC pays out gold, some other NPC must have earned it first.

There is exactly **one** faucet in the world — a player turning gold dug from the ground into coins with the
[Minting](/docs/mechanics/master/scholar-tree/#skill-minting) skill — and everything else is a transfer or a sink. NPCs are not a
faucet. They hold a share of the money supply and move it around, and every coin an NPC pays out came out of an NPC
purse that already held it.

The NPC side has two kinds of purse: the **world reserve** and one **treasury per settlement**. How much they hold, and
why, is derived from the world's own gold deposits on the [Money Supply](/docs/server/simulation/money-supply/) page:
**the NPC side starts with as much coin as there is gold in the ground**, half of it in the reserve and half in the
towns.

{{< table >}}

| Direction  | Flow                                                                                                      |
| ---------- | --------------------------------------------------------------------------------------------------------- |
| **Into**   | Players selling resources, items and services to NPCs                                                     |
| **Into**   | Fees, services such as the [skill respec](/docs/mechanics/master/basics/#respec), blessings and donations |
| **Out of** | Rewards on NPC-issued commissions                                                                         |
| **Out of** | NPCs paying players for goods and labour                                                                  |

{{< /table >}}

Sinks return to the reserve rather than deleting money: the
[auction listing fees](/docs/mechanics/towns-trade/economy-trade/#how-auctions-work) and the commission
[posting fee](/docs/mechanics/world/questing/#funding-and-escrow) take coin **out of circulation** and put it back in the
world reserve, where it re-enters slowly through the settlements. So does the price of a
[skill respec](/docs/mechanics/master/basics/#respec), which rises with each respec of a master.

In the short run that is indistinguishable from burning — the coin is gone from player hands and stops pushing prices
up. Over a world's lifetime it is not. A burn makes the supply monotonically decreasing, and since minting is bounded by
the finite gold in the ground, a world that burns has an ending it was never designed to reach.

# Treasuries

A "treasury" is a purse of the NPC side, not a separate pot of magic money:

- **Settlement treasuries** pay for what a town buys from players, its quest rewards and deliveries, and its imports
  along the roads; see [Townsfolk & Settlement Simulation](/docs/server/simulation/settlement-simulation/#the-settlement-ledger).
  Each town has a **fair share** `R`, set at world creation from its population, tilted by wealth. Together the fair
  shares are half of the NPC side.
- The **world reserve** holds the other half at creation, and everything players pay in fees and services after that.
  It pays treasure caches, stronghold drops, courier pay and exports, and it refills towns that run short.

A treasury can run **low**, and when it does the world reacts honestly: a poor village genuinely cannot afford a big
bounty, and it pays little for what players sell it. This is a feature. It gives regional wealth a visible consequence,
and it means players who have been buying from a settlement have made it able to pay them later.

[World events](/docs/mechanics/world/world-events/#rewards) pay no coin, so they draw on no treasury, and no treasury
can be farmed by players who manufacture the emergency they then get paid to resolve.

# The Treasury Director

The Director is not a decision maker. It is three fixed rules, run once per game-day for the whole world. Each rule
moves coin between purses and never creates or destroys any.

## 1. The reserve refills and drains the towns

```text
gap = ΣR − ΣT                                   T: what the towns hold now
gap > 0:  reserve pays  min(reserve, gap × (1 − e^(−1/60)))
gap < 0:  towns return  −gap × (1 − e^(−1/30))
```

A refill is split between the towns by their fair share. A surplus is returned by every town giving up the same
fraction of what it holds, so no town is driven below nothing. A world whose players have drained the towns is
refilled over about two months, as far as the reserve can pay. A world whose players have spent heavily in the towns,
typically with freshly minted coin, hands the surplus back to the reserve over about a month.

## 2. The towns trade with each other

```text
r̄  = ΣT / ΣR                                    the world's ratio
T_i += (r̄ × R_i − T_i) × (1 − e^(−1/30))
```

Every town moves a thirtieth of the way toward the world's ratio each day. This stands in for the NPC long-distance
trade the map does not simulate. A game-day is eight real hours, so half a gap between two towns closes in about a
week of real time. Players who carry goods between towns do the same thing faster and get paid for it.

## 3. Prices follow the treasury

```text
r_i = T_i / R_i
m_i = clamp(r_i ^ 0.5, 0.7, 1.4)
```

A town's multiplier `m` works on top of the price its stock sets. Above `1.0` it raises **both** what the town charges
and what it pays. Below `1.0` it lowers **only what the town pays**: a poor town never sells cheaper than its shelves
say.

| Treasury against fair share | `r` | `m`  |
| --------------------------- | --- | ---- |
| Half                        | 0.5 | 0.71 |
| Exactly                     | 1.0 | 1.00 |
| Double                      | 2.0 | 1.41 |

A rich town charges more and pays more, so selling to it is attractive and coin flows out of it. A poor town pays
little for what players sell it, which protects the last of its coin, while players who buy there refill it at the
ordinary price. A round trip in one town loses at least the `24%` spread, and more in a poor town.

Between towns, a rich town is a market worth hauling to. Bought at an ordinary price and sold where `m` is `1.4`, a good
returns up to `10%` before the price impact of the load itself, on top of whatever the two towns' shelves differ by.
Every such haul moves coin out of the rich town, which is what rule 2 is after.

**The band shows local imbalance, not minting.** Minted coin that players spend in the towns lifts every `r` at once,
and rule 1 drains it into the reserve within weeks. So prices across the world stay near `1.0`, while a hamlet a
player has just sold a cartload to visibly pays less.

**A thin purse never softens a shortage.** A town whose fields burnt pays for its imports out of its treasury, so its
`r` falls. Its shelves still decide what it charges, so bread stays as dear as the shortage makes it; only what the
town pays for goods players bring in goes down.

**What one player can do.** An average Genesis town holds about 4.2 M coins. Selling it 3,500 coins of goods moves its
`r` by less than a tenth of a percent. A hamlet's treasury is a hundredth of a city's, so the same cartload is a shock
there and nothing in the city, which is the difference a trader is meant to notice.

**Prices for one master.** On top of the town's price, a shop asks each master their own: `PersonalPrices` takes the
master's honor standing with the town and then applies every `PriceAdjustment` bean in turn. The one adjustment today
is the sacred-bestia welcome (5% off what the master buys while they keep a tamed bestia of the town's sacred species
with them), within the same cap honor has. **Closed counters.** A counter is open only if every `ShopClosures` bean
agrees. During a town's [feast](/docs/mechanics/world/pantheon/#feasts) every counter but the temple's and the healer's
closes from 10:00 to 22:00, and the priest sells the feast goods at fixed prices instead.

## Settings

Every number above is a starting value for balancing, set in `application.yml` under `economy`:

| Setting                                     | Start     | Meaning                                                  |
| ------------------------------------------- | --------- | -------------------------------------------------------- |
| `reserve-share`                             | 0.5       | Share of the NPC side that starts in the reserve         |
| `treasuries.reserve-refill-tau-days`        | 60        | Game-days for the reserve to refill a drained world      |
| `treasuries.reserve-drain-tau-days`         | 30        | Game-days for a surplus to return to the reserve         |
| `treasuries.balance-tau-days`               | 30        | Game-days for towns to even out between each other       |
| `price-band.exponent`                       | 0.5       | How strongly prices follow `r`                           |
| `price-band.min` / `price-band.max`         | 0.7 / 1.4 | Limits of the price multiplier                           |
| `mint.recovery-base` / `recovery-per-level` | 0.5 / 0.1 | Minting recovery rate                                    |
| `shopkeeper-drop-share`                     | 0.0003    | Share of the treasury a killed shopkeeper drops          |
| `repair.price-factor`                       | 1.5       | A smith's repair price over the forge materials          |
| `census.interval-seconds`                   | 600       | How often the coin census counts                         |
| `census.drift-tolerance`                    | 0.0001    | Drift, as a share of all coin, logged as a warning above |

What is not negotiable is the invariant: NPC payouts must be backed by NPC coin, and minting must remain the only
faucet.

# Coin sinks

Every coin a player pays to the NPC side returns to it; see
[Nothing is burned](/docs/server/simulation/money-supply/#nothing-is-burned). A sink takes coin out of player hands,
which is what keeps prices from rising with every bar minted. Bestia's sinks share one rule: **a sink is a one-time
payment for something the player wants right now.** There is no rent, no daily upkeep and no fee that runs while the
player is away. A recurring charge is a tax on being busy elsewhere, and players forget it until it has cost them
something.

| Sink                                            | Goes to       | Status  |
| ----------------------------------------------- | ------------- | ------- |
| Auction listing fee                             | Reserve       | Built   |
| Commission posting fee                          | Reserve       | Built   |
| Postage and freight                             | Reserve       | Built   |
| Inn lodging (tending bestias)                   | Reserve       | Built   |
| Temple services: cleanse, guards, fortifying    | Reserve       | Built   |
| Shrine of Atonement                             | Reserve       | Built   |
| Stronghold planting, steps, steward             | Reserve       | Built   |
| Repair by an NPC blacksmith                     | Reserve       | Built   |
| Mint waste                                      | Reserve       | Planned |
| Paid blessings at a temple priest               | Reserve       | Planned |
| Town works, paid by donation                    | Town treasury | Being built |
| Skill respec at a town priest, dearer each time | Reserve       | Planned |

- **Paid blessings.** A temple priest's blessing stays free. Stronger, timed blessings cost coin; see
  [Paid Blessings](/docs/mechanics/society/factions/#paid-blessings).
- **Town works.** A town lists one-time projects with a coin goal, such as a better post office: faster parcels and
  cheaper freight. Players donate at the town sign, and the coin goes to that town's treasury. See
  [Town works](#town-works).
- **NPC repair.** A town blacksmith repairs gear for coin, at one and a half times what an iron ingot and a charcoal
  cost in that town, and never more than a repair kit there. It is for the master without Equipment Repair, and it
  stays dearer than doing it yourself; see [Blacksmith Repair](/docs/mechanics/items-crafting/items/#blacksmith-repair).
- **Respec.** A town priest resets a master's skill tree. Each respec costs more than the last; see
  [Respec](/docs/mechanics/master/basics/#respec).

## Town works

A **town work** is a one-time project of one town, with a coin goal. Players fund it together, and once the goal is
reached it is built for good.

**Which towns.** Every generated town with a treasury lists its works. A player town has no treasury, so it lists
none; it improves its buildings with materials, as before. A work only shows where it makes sense: the post office
upgrade needs a post office.

**Where players donate.** At the **town sign** in the town's centre. A player town grows around its
[city sign](/docs/mechanics/towns-trade/player-settlements/#the-city-sign), but a generated town had nothing like it. So every
generated town with a work gets a sign at boot, on the first free spot near its centre, outside every building. Like
the start-town boards it is never stored. A sign shows the works of its own town only, so a player funds a town by
going there.

**Where the coin goes.** To that town's treasury, not to the reserve:

1. The board takes the coin from the bag on the tick, then from the database, as every paid service does.
2. Once the database agrees, the coin is added to the town's treasury. If the town fell in between, it goes to the
   reserve instead.
3. A donation never takes more than the work still needs. The rest stays in the bag.

So a donation is a sink for players, but not for the NPC side. I23 holds: the coin moves from a player to a town. The
town gets richer, its `r` rises and its [prices](#3-prices-follow-the-treasury) follow a little. Rules 1 and 2 of the
daily pass then spread the surplus to the reserve and the other towns over the following weeks.

**Built until the town falls.** A finished work stays built until the town falls: every one of its buildings
destroyed, by players, by a world event or at the [end of the world](/docs/server/simulation/doomsday/). A fallen town loses its works and the donors' names. The coin it was
given stays in its treasury and leaves through the daily pass, like the rest of a fallen town's purse. A work that was
still being funded is lost the same way: donations are never paid back.

**Honor.** For every full `coins-per-honor` a master gave to one work, they earn the honor act **Donate to a town**:
`+1` global honor and `+5` with that town. The board keeps the book, so it needs no witness. A master earns this at
most `max-honor-per-work` times per work, so a rich master cannot buy unlimited honor.

**The plaque.** The `plaque-names` biggest donors of a work are named on it, with the coin they gave. While the work is
being funded, the town sign shows them as the leading donors. Once it is built, the same list is its plaque. Ties go to
whoever donated first. The town sign is the plaque: it already stands in the town and opens the work, so the names
need no prop of their own.

### The post office upgrade

The first work. A town's [post office](/docs/mechanics/towns-trade/postal/#office-levels) gets:

- **One office level more**, up to level 3. A generated town's office goes from level 2 to 3, so its coach leaves every
  2 h instead of every 3 h. A start town's office is already at level 3, so there only the freight changes.
- **Cheaper freight.** Parcels sent from this office cost `post-office.freight-factor` of the usual fee. A courier's
  60% share is of the lower fee.

### Settings

Set in `application.yml` under `economy.town-works`:

| Setting                         | Start   | Meaning                                                |
| ------------------------------- | ------- | ------------------------------------------------------ |
| `min-donation`                  | 100     | The smallest donation a board takes                    |
| `coins-per-honor`               | 10,000  | Coin given to one work per **Donate to a town** act    |
| `max-honor-per-work`            | 10      | The most of those acts one master earns per work       |
| `plaque-names`                  | 5       | Donors named on a work's plaque                        |
| `post-office.goal`              | 250,000 | Coin the post office upgrade needs                     |
| `post-office.level-bonus`       | 1       | Office levels the upgrade adds, up to level 3          |
| `post-office.freight-factor`    | 0.85    | Share of the usual freight fee a parcel from there pays |
| `town-level`                    | 100,000 | Coin a player village gives to become a Town           |
| `city-level`                    | 250,000 | Coin a player town gives to become a City              |

The post office goal is about a quarter of what the supply stretches to per player, so a work is a group effort: ten
masters giving 25,000 each. A player town's level costs about the same, so both kinds of town ask the same of their
people. A player town has no treasury, so its gold returns to the world reserve. Playtesting decides the real numbers.

# Prior art

Almost every decision on this page has been tried by somebody, and two of them have been tried and failed. This section
records which games we borrowed from, and — more usefully — which failure we are deliberately walking back toward.

{{< table "table-sm" >}}

| Game                   | Currency model                   | What the NPC is for                                   | Item sink            | What Bestia takes, or rejects                                   |
| ---------------------- | -------------------------------- | ----------------------------------------------------- | -------------------- | --------------------------------------------------------------- |
| **Ultima Online**      | Closed loop, fixed supply        | Buys and sells speculatively, prices from local data  | Weak at launch       | Takes the closed loop. Rejects unbounded resale of player goods |
| **Wurm Online**        | Closed loop, kingdom coffers     | Finite purse, refilled from the coffers, earning cap  | Decay                | Takes the whole architecture — this is our model                |
| **RuneScape / OSRS**   | Open, faucet and sink            | Fixed base stock, price moves with it, slow restock   | Alchemy, consumables | Takes base-stock pricing; keeps per-player stock in reserve     |
| **EVE Online**         | Open, heavy sinks                | Seeds goods players cannot supply yet, then withdraws | Ship loss            | Takes seeding as a retractable bootstrap and a price floor      |
| **Albion Online**      | Open                             | Posts buy orders that rise until filled               | Full loot            | Takes the rising buy order as a safer posture than sell stock   |
| **Star Wars Galaxies** | Open                             | Almost nothing; players make everything               | Irreversible decay   | Takes decay as the reason player crafting stays alive           |
| **Path of Exile**      | No currency; consumable reagents | None                                                  | Currency is the sink | Rejected — elegant, but it rules out shopkeeping entirely       |
| **New World**          | Open, aggressive sinks           | Ordinary vendors                                      | Repairs              | Cautionary only — its sinks outscaled its faucets               |

{{< /table >}}

## The design we are repeating, and why it failed

Ultima Online's first economy was, almost line for line, the one described on this page: NPC shops that adjusted price
and stock from local market data, bought speculatively from players, and differed between towns so that hauling paid.
[Raph Koster's retrospective](https://www.raphkoster.com/games/snippets/the-evolution-of-uos-economy/) records what
happened to it. Skills advanced by repetition, so crafters mass-produced goods they did not want in order to level,
dumped them on shops, and shop buy prices collapsed to nothing. The fix was to periodically wipe the shops' market data
— which is to say, to give up on the simulation.

**The lesson is not that the price model was wrong.** It was that a progression system elsewhere in the game fed the
economy an input it was never designed to absorb. Our defence is in three parts, and all three are already built:
prices move per unit rather than per transaction, so a large dump moves the price against itself; a warehouse ceiling
caps what a town can physically hold; and a town refuses rather than paying with coin it does not have. Wurm adds a
per-player payout cap. Bestia uses the town's price band instead: a town that is being sold to drains, and pays less
with every coin it loses, so the cap is a slope rather than a wall and needs no per-player bookkeeping.

The same retrospective records the other failure mode, and it is the one that actually threatens a closed supply. UO's
currency _was_ closed and held its value for three years. What eventually broke it was not inflation but **hoarding** —
gold flowed to a small number of players and stopped moving, and the game needed an in-fiction campaign to shake it
loose. A fixed supply does not fail because there is too much money. It fails because the money stops circulating.

## What we took from Wurm Online

[Wurm Online](https://www.wurmonline.com/2013/09/20/money-distribution/) is the only MMO to have shipped a genuinely
closed currency at scale, and the three-tier purse on the [Money Supply](/docs/server/simulation/money-supply/) page is its design.
Two details are what make it survivable rather than merely closed: an NPC trader holds a **finite purse that refills
over time**, and a player can only earn so much from one **per hour**. The first makes "the shop is out of coin" an
ordinary event instead of a crisis; the second is what stops the whole reserve draining into whoever grinds hardest.
Bestia keeps the first at town level, one purse per town, and gets the second from the price band.

## The smaller borrowings

- **RuneScape** prices from a base stock: each item has a quantity the shop wants to hold, the price moves with the
  distance from it, and stock drifts back one unit at a time. Worth knowing that OSRS eventually made shop stock
  **per player** to kill queue contention and bot camping. We do not need that, but it is the escape hatch if
  [D6](#dangers-to-watch) ever fires.
- **EVE Online** seeds market orders for goods no player can supply yet, then stops refreshing them and lets them
  expire. Seeding is a _bootstrap with an exit_, not a permanent fixture, and a seeded price is deliberately a floor.
  That is exactly the posture our starter consumables should take.
- **Albion Online**'s Black Market posts buy orders that climb until somebody fills them. An NPC expressing _demand_ is
  much safer than one holding stock: it cannot be flooded, and it cannot be bought out.
- **Star Wars Galaxies** made gear decay irreversibly, so crafters had permanent demand. No other game copied it, and
  no other game's crafting economy lasted as long. A player-driven economy needs an item sink at least as strong as its
  gold sink, or every crafted good is made exactly once.

## What we turned down

**Path of Exile** deleted currency altogether: its money is a consumable crafting reagent, so the sink and the use are
the same act and inflation cannot happen. It is the most elegant solution to the problem this page exists to solve, and
we are not taking it, because a world without coin has no shopkeepers, no treasuries and no reason for a town to be
rich. The whole texture we want — a merchant who runs out of money, a wealthy city that pays better — depends on money
being a thing you can run out of rather than a thing you spend on crafting.

Further resources to read:

- [Gold sink](https://en.wikipedia.org/wiki/Gold_sink) — the vocabulary, and a survey of what other games drain with
- [AGC: MMO economies](https://www.raphkoster.com/2006/09/07/agc-mmo-economies/) — why faucets outrun fixed drains
- [Market Interventions in a Large-Scale Virtual Economy](https://arxiv.org/abs/2210.07970) — measured effects of a
  transaction tax and an item sink in Old School RuneScape

# Dangers to watch

Every entry below is a way this design is known to fail, taken from a game it actually failed in. Each names the
symptom, the number that would show it, and the lever we would pull.

**The measurement is the deliverable, not the lever.** The Old School RuneScape study cited above found that a
transaction tax barely moved trade volume, an item sink inflated luxury prices without reducing volume, and the illicit
gold market shrugged off both. Interventions in virtual economies do not behave the way the design intuition says they
will. So every row here is instrumented before anything is tuned.

{{< table "table-sm" >}}

| #       | Danger                 | Symptom                                                            | What we measure                                       | Lever if it fires                                                                         |
| ------- | ---------------------- | ------------------------------------------------------------------ | ----------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| **D1**  | NPC resale collapse    | Shops fill with player junk; buy prices pinned at the floor        | NPC stock by source; share of stock at the floor      | Narrow the price band; per-source stock ceilings                                          |
| **D2**  | Reserve exhaustion     | Every shop permanently out of coin; nothing can be sold            | Reserve balance; days of cover at the current refill  | Lower `reserve-refill-tau-days`; more sinks; more gold per world                          |
| **D3**  | Hoarding               | Trade volume falls while the supply is unchanged                   | Gini of player-held gold; coin velocity               | One-time sinks players want: blessings, town works, services                              |
| **D4**  | Deflation              | Prices fall, players stop spending, newcomers cannot afford basics | Price level against supply; time to first purchase    | Supply scales with world size — an explicit dial                                          |
| **D5**  | Arbitrage printer      | A route or recipe returns more than it costs at the price bounds   | The boot check on crafting loops, extended to minting | Widen the spread; re-price; refuse the recipe at boot                                     |
| **D6**  | Bot farming            | Minting concentrated in few accounts; bots parked at deposits      | Coins minted per account; mining concentration        | Per-player mint cap; per-player shop stock as OSRS did                                    |
| **D7**  | Item saturation        | Crafted gear accumulates; player crafting stops paying             | Items per capita; decay rate against production       | Tune decay; weaken repair; loss on death                                                  |
| **D8**  | Elder monopoly         | A few veterans corner a good and set its price                     | Concentration of listings per item                    | Quality caps; push veterans toward differentiated goods                                   |
| **D9**  | Intervention backfires | A tax or sink produces the opposite of its intent                  | Everything above, recorded _before_ the change        | None — this is why the rest of the table exists                                           |
| **D10** | Terminal exhaustion    | The world is mined out; no new coin can ever enter                 | Unmined gold as a share of supply                     | Accepted — see [Money Supply](/docs/server/simulation/money-supply/#the-end-of-the-gold) |

{{< /table >}}

Two of these deserve more weight than the others. **D1** is the failure that actually killed a shipped game. **D2** is
new — it is created by closing the loop, and no game we borrowed from has it in this form, because none of them ration
NPC income against a world-level pool. **D10** was an unmade decision and is now made: a mined-out world is an
intended late state, and the sinks exist to make it arrive late.

# Observability

Because the whole economy hangs off one invariant, it has to be measurable at runtime. On the Zone World dashboard in
Grafana:

- `zone_economy_coin_held{holder}`: coin held by the reserve, by the settlement treasuries, and by players. The
  players' share is **counted** by the coin census: every `gold_coin` item in every container, auction bids and tills,
  commission escrow, and coin lying on the ground.
- `zone_economy_coin_drift`: the census against I23 — the NPC side at creation plus 10,000 coins per minted bar, minus
  everything counted. Anything but zero is a bug, and the census logs a warning above a small tolerance for coin that
  is in flight between the tick and the database.
- `zone_economy_gold_released`: coins' worth of gold that minting has taken out of the ground.
- `zone_economy_coins_total{flow, source}`: coin leaving the reserve and returning to it, by source.
- `zone_economy_settlements_disturbed`: towns whose stock or price is away from their reference.
- `zone_economy_shop_*`: merchant trades, coin and goods moved, and refusals by reason.

Still to add: the distribution of `r` over the towns, and the metric named against each entry in
[Dangers to watch](#dangers-to-watch).
