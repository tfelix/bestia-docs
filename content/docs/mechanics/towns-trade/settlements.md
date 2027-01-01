---
weight: 650
title: Settlements & Townsfolk
description: "How Bestia's towns and villages are inhabited — occupations, daily schedules, shops with real stock, and an economy a player can genuinely damage and watch recover."
---

Every settlement in **Bestia** is generated with a full anatomy: streets, districts, walls, gates,
and a roster of trades that follows from its size and its surroundings. A port grows fishmongers and
a shipwright; a mining town grows three smiths and no baker; a crossroads village grows more inns
than its population implies. This page is about the people who fill it in — what they do all day,
where the goods in their shops actually come from, and what happens when a player sets fire to the
field those goods grow in.

<figure class="figure d-block my-4">
  <a href="/images/artwork/town-market.jpg"><img class="figure-img img-fluid rounded" src="/images/artwork/town-market.jpg" alt="Concept art: a market street at dusk" loading="lazy"></a>
  <figcaption class="figure-caption">A market street at dusk</figcaption>
</figure>

Players can found towns of their own. Those are covered under [Player Settlements](/docs/mechanics/towns-trade/player-settlements/).

{{< alert context="warning" text="This page is a design document. Settlements are generated today, but nothing lives in them yet — see the server-side [Townsfolk & Settlement Simulation](/docs/server/simulation/settlement-simulation/) page for the implementation plan and its current state." />}}

{{< alert context="info" text="**Conventions used on this page.** Times of day and durations refer to **in-game** [Bestia time](/docs/mechanics/world/environment/#in-game-time), where one day lasts eight real hours. Prices are in whole **gold**, as everywhere else." />}}

# A Day in a Village

Townsfolk are not scenery on a loop. Each one is a person with a home, a trade, a place of work and
a set of appetites, deciding for itself what is most worth doing right now.

A baker's ordinary day:

{{< table >}}

| Time          | What they do                                                                     |
| ------------- | -------------------------------------------------------------------------------- |
| 05:00         | Comes out of the house, walks to the bakery, opens up                            |
| 05:00 – 15:00 | Bakes, draws flour from the mill's stores, keeps the counter stocked             |
| ~12:00        | Gets hungry enough to stop, walks to whichever stall they always buy lunch from  |
| 15:00         | Knocks off                                                                       |
| 20:00 – 22:00 | If they are the sociable sort, spends the evening at the inn                     |
| 22:00         | Goes home and sleeps                                                             |

{{< /table >}}

The **hours** are part of the trade — a baker opens at five because that is what a baker does, and
because a player who learns it can rely on it. Everything else is a decision made fresh:

- **Whether** they go to work at all. Hungry, frightened or hurt beats the shift, with no special
  case written for it.
- **When** they eat. Hunger builds through the morning; at some point it simply outweighs work, and
  they down tools. There is no lunch bell.
- **Whether** they go to the inn. Some people do most nights, some almost never, and it is the same
  street with a different crowd in it each evening.
- **What they do when it goes wrong.** If the mill has no flour, the baker draws nothing, bakes
  nothing, and spends the shift standing about looking cross. Nobody wrote that; it is what is left
  when the plan fails.

Every trade has its own shape of day. Farmers leave at dawn and come back at dusk. Guards keep the
one genuine night watch. Children loiter near home; priests keep the temple; beggars work the market
and sleep on the temple steps.

# The Trades

A settlement's roster is not authored town by town. Each trade has a historical service ratio — one
general store per two hundred residents, one temple per eight hundred — plus a population floor and
a list of things the place must have. A tannery needs running water; a smith needs iron; a vintner
needs a climate that ripens fruit and enough wealth to want the wine.

These are the *people*; the generator thinks in establishments, so a temple in the roster becomes a
priest and a barracks becomes guards.

{{< table "table-sm" >}}

| Sector       | Trades                                                                                      |
| ------------ | ------------------------------------------------------------------------------------------- |
| **Farming**  | Farmer, labourer                                                                            |
| **Craft**    | Baker, miller, butcher, brewer, vintner, blacksmith, armourer, carpenter, mason, potter, charcoal burner, tanner, dyer, weaver, tailor, jeweller, bookbinder, alchemist, shipwright |
| **Trade**    | General store, market trader, fishmonger, banker                                            |
| **Service**  | Innkeeper, stablehand, healer, apothecary                                                   |
| **Admin**    | Scribe, postmaster                                                                          |
| **Clergy**   | Priest                                                                                      |
| **Military** | Guard                                                                                       |

{{< /table >}}

A hamlet of forty gets an inn and little else — everyone else farms or labours. A village of four
hundred supports a baker, a smith, a weaver and a general store. Only a city carries a bookbinder,
and only a wealthy one carries a jeweller.

# Shops and Stock

**What a shop has on the shelf is real.** It was produced by somebody, out of materials somebody
else produced, and when it is gone it is gone until more is made.

That has a few consequences worth knowing before you plan a shopping trip:

- **Shops run out.** A village bakery bakes a day's bread, and a player who wants forty loaves is
  going to have to wait or walk to the next town.
- **Locals eat first.** A settlement holds back what its own people need. What is on offer to you is
  the surplus above that, which is why a town in trouble stops selling food before it starts
  starving.
- **Prices move with stock.** A glut is cheap and a shortage is dear, within limits — no good ever
  costs less than half or more than four times what it is worth. Prices are a signal, not a lottery.
- **Every shop buys lower than it sells.** You cannot make money selling a loaf back to the baker
  you bought it from, at any price, at any time.
- **A shop can refuse you.** A town with no room in its warehouses and no coin left in its treasury
  will not take your two hundredth crate of apples. It says so rather than quietly offering you a
  terrible price.
- **You buy from a person, not a town.** The blacksmith sells iron and the apothecary sells
  medicine; neither sells bread. What a settlement offers you is the sum of the people working in
  it, so a hamlet with one general store is a very different shopping trip from a city.
- **A merchant can run out of coin while the town has plenty.** Each one carries a working purse,
  topped up from the town's treasury through the day. Sell a smith a cartload of ore and you may
  empty them by lunchtime; the baker across the square will still pay you normally.
- **The staples are always there.** Health and mana potions, and the handful of other things a new
  player cannot set out without, are stocked by every general store and healer in the world and
  never run dry. Everything above that floor is somebody's actual production.
- **Nobody will take an endless supply of the same thing.** Sell a merchant more of a good than they
  can shift and the price they offer falls, and keeps falling, until they stop buying it from you
  today. This is not a punishment; it is what a real trader does with the fortieth identical dagger.

Prices are **local**. You can see what things cost in the settlement you are standing in and nowhere
else. Knowing that grain is cheap in the west and dear in the east is knowledge you earn by
travelling, and it is the whole basis of playing a merchant.

## Trading at the counter

**A shop keeps its keeper's hours.** Talk to a merchant during their shift and their shop opens straight
away. Off shift they will chat, and tell you when they open, but they will not trade.

**One trade, both ways.** You fill a basket from both sides: the merchant's wares, and the goods you
want to sell from your bag. The shop shows what you buy, what you sell, and the balance: what you pay,
or what you receive. Only that balance changes hands, so selling pays for buying. A merchant who is out
of coin can still take your grain in part payment for flour.

**The price you are shown is the most you pay.** Every unit is priced against a town with one more or
one fewer of it, so a basket is quoted as you fill it. If prices move against you before you confirm,
the trade is refused and you see the new total. A basket you could not carry is refused too; nothing is
left at your feet.

## Hauling goods for profit

Buying low in one town and selling high in another is intended, profitable, and self-limiting. Each
load you move narrows the gap you were exploiting, and settlements connected by road quietly close
the rest of it themselves over a few days — a well-connected town recovers from a shortage in about
two days, an isolated one takes ten.

So the trade route that pays is the one nobody else is running, into somewhere the roads do not
reach. That is a real thing to go and find, rather than a spreadsheet to solve.

# The Inn

Every settlement has at least one inn. Talk to the innkeeper while the inn is open. A
[player town](/docs/mechanics/towns-trade/player-settlements/) can build an inn of its own with an Inn Kit; it is always
open. The inn offers two services.

**Make this my save point.** The inn becomes your save point, free of charge. A defeated Master gets up there, see the
[Death Penalty](/docs/mechanics/bestias/bestia/#where-you-get-up). One save point at a time: the new inn replaces the
old one. If the inn is torn down, the nearest start town becomes your save point again.

**Tend my Bestias.** The inn restores every Bestia you have out in the world, wherever it is:

- A Bestia that stands gets full HP and mana where it is.
- A Bestia that fell gets up at the inn's door with full HP and mana.
- Bestias in [storage](/docs/mechanics/bestias/bestia-storage/) are not tended. They rest there anyway.

The innkeeper names the price before you pay. It depends on each Bestia's level `L` and on how much it lacks:

```text
missing = (missing HP share + missing mana share) / 2
heal    = ceil(2 × L × missing)
revive  = 5 × L + 2 × L          (a fallen Bestia: up and fully healed)
```

{{< table "table-sm" >}}

| Bestia                  | Price    |
| ----------------------- | -------- |
| Lv. 10, half drained    | `10`     |
| Lv. 10, fallen          | `70`     |
| Lv. 50, a quarter drained | `25`   |
| Lv. 50, fallen          | `350`    |
| Lv. 99, fallen          | `693`    |

{{< /table >}}

A Bestia that lacks nothing costs nothing. Tending is cheaper than potions for a deep wound, but you have to walk to an
inn. The fee goes to the world reserve.

<figure class="figure d-block my-4">
  <a href="/images/artwork/inn.jpg"><img class="figure-img img-fluid rounded" src="/images/artwork/inn.jpg" alt="Concept art: an evening at the inn" loading="lazy"></a>
  <figcaption class="figure-caption">An evening at the inn</figcaption>
</figure>

# What You Can Break

The goods in a shop are grown, dug and cut somewhere specific, and that somewhere is a real place on
the map that you can walk to and damage.

{{< table >}}

| What you do                        | What happens                                                                    | How it recovers                        |
| ---------------------------------- | ------------------------------------------------------------------------------- | -------------------------------------- |
| Burn the fields in a town's catchment | Grain output falls; flour follows; bread gets scarce and dear                 | Rain, then regrowth                    |
| Fell the woods around it           | Timber and charcoal dry up; the smiths lose their fuel                          | Regrows from the trees left standing, over three weeks or more |
| Dig out the iron near a town      | Its smelter slows, then stops; ingots and nails are carted in and cost more     | Never: a mined-out deposit stays empty |
| Burn down the mill                 | Grain no longer becomes flour at all, however much grain there is               | The town rebuilds it — when it can pay |
| Kill the baker                     | The bakery shuts                                                                | An apprentice takes over in a few days |

{{< /table >}}

The chain matters more than any single link. Burning the fields does not just make grain expensive;
it makes flour expensive, and then bread, and then the baker has nothing to do all day. You can see
the failure travel.

**Almost none of it is permanent.** Scorched ground heals when it rains, and nobody can stop it raining.
Woods regrow from the trees left standing, but a wood cut down to the last tree stays gone (see
[Felling Trees](/docs/mechanics/items-crafting/natural-resources/#felling-trees)). Ore never comes back: every deposit holds a fixed amount, and a town whose iron is dug out
buys its ingots in for good. A destroyed building is rebuilt out of the settlement's own treasury, which means a
rich city puts its mill back up in a day and a poor hamlet takes a season — and a hamlet whose
treasury you keep draining stays a ruin for as long as you keep at it.

**A town under sustained attack gets wretched, not dead.** There is a floor: even a perfect siege
leaves people alive, hungry, and working at a fraction of their usual pace. Prices climb, workshops
idle, the streets get thin. When you stop, it comes back.

# What Keeps a Town Alive

Three things do most of the work, and all three are visible in play rather than hidden in a formula:

**Slack.** A settlement in good health runs its trades at about four-fifths of what it could manage.
A bad harvest is absorbed by working harder, not by starving — which is why one bad season is a
hard year rather than a collapse.

**The roads.** Shortages pull goods in from neighbours, along the road network, paid for out of the
town's treasury. A town on a cobbled road barely notices a bad month. A village at the end of a trail
feels everything. This is also why cutting a road hurts a settlement that never saw the attack.

**Money that comes back.** A settlement's coin drifts back toward what a place its size and wealth
ought to hold. Sell it a mountain of loot and it will pay well for the first load and poorly for the
next, and be ready for you again in a week or two. It is not a bottomless purse and it is not a
purse you can permanently empty.

{{< alert context="info" text="Where a settlement's coin comes from in the first place, and why NPCs can never conjure it, is covered under [Currency](/docs/mechanics/towns-trade/economy-trade/#currency) and the [World Treasury Director](/docs/server/simulation/economy/)." />}}

# Town Works

A town can ask its visitors for help with a bigger project: a **town work**. Each work has a coin goal, and players
fund it together by donating at the **town sign** in the town's centre. Click the sign to see the town's works, their
goals, how much is given and the leading donors.

- **Give any amount** from 100 gold up to what the work still needs. A donation is final.
- **The coin goes to that town's treasury.** The town gets a little richer, so it pays a little more for what you sell
  it, and charges a little more too.
- **A finished work stays built** until the town falls, when all its buildings are destroyed.
- **Donors earn honor** with the town and in the world: one honor act for every 10,000 gold given to one work, up to
  10 per work. See [Positive Honor](/docs/mechanics/society/pvp/#positive-honor).
- **The five biggest donors** are named on the work's plaque, on the town sign.

| Work                 | Goal    | What it does                                                                                            |
| -------------------- | ------- | ------------------------------------------------------------------------------------------------------- |
| Post office upgrade  | 250,000 | One [office level](/docs/mechanics/towns-trade/postal/#office-levels) more, and 15% cheaper freight from there |

A [player town](/docs/mechanics/towns-trade/player-settlements/) has no treasury. Its sign lists one work of its own:
the gold toward its [next level](/docs/mechanics/towns-trade/player-settlements/#town-levels). That gold returns to the
world reserve. How the coin moves behind the scenes is on the
[economy](/docs/server/simulation/economy/#town-works) page.

# The Roads Between Them

How good a road is depends on how much trade runs along it, and you can tell the three kinds apart
both underfoot and on the map:

- **Trails** lead out to villages and hamlets. A strip of beaten earth a stride or two wide that
  wanders about and, on its quietest stretches, nearly disappears into the grass. Dotted on the map.
- **Dirt roads** join towns. Wider and rutted, with water standing in the ruts in wet country and
  grass growing down the middle where few carts pass. Dashed on the map.
- **Cobbled roads** carry the busiest trade between cities. Paved, a steady width and nearly
  straight, with a strip of beaten earth along each side. A double line on the map.

None of them runs dead straight: they swing round whatever was in the way when they were first
walked. And a road does not stop at the edge of town. It carries on as the high street to the
market, and the town grew up along it.

# Inside the Buildings

Every house, shop, inn and temple in a town is a real building you can walk into. You go in through its door, and
its walls stop you, a thrown stone and a spell alike. Step under its roof and the roof opens, with the storeys
above you, so you see the room you are standing in. Click the stairs to go up, and click them again to come back down.

The people who live there sleep in their own beds upstairs. The baker works the counter inside the bakery, the
smith the bench inside the smithy, and you trade with them there. At night a town's houses fill up and its streets
empty; walk into a house and you find its people asleep.

The roof keeps the weather off you as well, so a building is shelter from rain, snow and a storm.

# Limits

Honest about what this does not do, at least at first:

- **Townsfolk cannot be killed inside a ward field.** The ward stone of a home village protects its
  townsfolk like it protects players, see [Protected Zones](/docs/mechanics/society/pvp/#protected-zones).
  Everywhere else they flee a fight, and they can die in one. That costs
  [honor](/docs/mechanics/society/pvp/#negative-honor), heavily.
- **A town's buildings come down whole.** You cannot break one wall of a house to get in; a building is destroyed
  all at once, and rebuilt the same way.
- **Doors do not close.** A doorway is an open gap. Doors you can shut and lock are still to come.
