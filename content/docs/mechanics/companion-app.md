---
weight: 1400
title: Companion App
description: "How a logged-off Master keeps up their correspondence, runs their trade and walks the world in spirit — through a companion app."
---

You close the client and the world carries on. Eggs hatch, crafts finish, auctions close, shops restock,
and your Order's Covenant runs its week down. None of it waits for you, and none of it is visible unless
you are sitting in front of the game.

The **companion app** is a thin link back into a world you are currently absent from. It is not a second
way to play **Bestia**. It is a way to stay in correspondence with the place while you are somewhere else.

{{< alert context="warning" text="This page is a design document, and version 1 builds only part of it: signing in, your Masters and Bestia and their bags, the [Charthouse](#the-charthouse) map, live events and notifications, [standing orders](#standing-orders) for your Bestia, party and guild [chat](#keeping-in-touch), and each Master's guild. The rest waits for the game systems it needs. How it runs is on the [API Server](/docs/server/services/api-server/) page." />}}

{{< alert context="info" text="**Conventions used on this page.** Unless stated otherwise, every duration is **real time**, and every amount is in whole **gold**, as on the [Economy & Trade](/docs/mechanics/towns-trade/economy-trade/) page." />}}

# Five Rules That Keep It Honest

The app can act on the world, not merely watch it. That is a dangerous power to hand a phone, because the
game's principles rule out the obvious version of it — no [global price board](/docs/mechanics/towns-trade/settlements/#shops-and-stock),
no [global quest finder](/docs/mechanics/world/questing/#discovery), no magical interfaces.

Five rules make the difference. Every feature below obeys all five.

{{< table >}}

| Rule                                     | What it means                                                                                                                                              |
| ---------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Instructions, not actions**            | You never do anything yourself. You write an instruction, it goes by road as a [dispatch](/docs/mechanics/towns-trade/postal/#dispatches), it is carried out on arrival, and the answer comes back the same way. Orders to your own Bestia are the exception: see [Standing Orders](#standing-orders) |
| **Reports, not omniscience**             | Every figure in the app carries a source and an age — _"grain at 11 gold in Ashfen, reported six hours ago"_                                               |
| **Instructions fail, they do not adapt** | An order carries limits. If the price moved, it buys nothing and says so. Acting on stale news costs you, exactly as it should                             |
| **Standing is earned in person**         | You may only write to brokers, postboxes and trade posts you have already stood in front of                                                                |
| **The dispatch never beats the body**    | Every instruction is slower than doing the thing yourself, costs a fee, and can fail outright. [Ranging](#ranging) is the one deliberate exception         |

{{< /table >}}

The last rule is the load-bearing one. A player who is logged in wins every race against a player with a
phone, at every task, always. The app is how you avoid losing ground while you are away — never how you get
ahead of the people who are actually there.

One feature breaks that rule on purpose. [Ranging](#ranging) really is the better way to chart, to sense
and to move mana and just to explore the Bestia world while connected to the real world, and it is allowed
to be because it asks for something a keyboard cannot give: you have to get up and walk. What that costs the
people who cannot is set out under [Limits](#limits).

Two useful things fall out of the first two rules:

**Information becomes a trade good.** The app only knows what a courier told it. A player who travels knows
more, and can sell what they know, by pigeon and at once. That is a profession the app creates rather than one
it deletes.

**Nothing teleports.** Your trade post's [owner fees](/docs/mechanics/towns-trade/economy-trade/#building-an-auction-house)
still have to be collected in person, so the app dispatches a carrier to fetch them — and a carrier can be
robbed. The rule survives intact, and somebody gets paid for the errand.

# What Arrives

The ledger's plain reading surface. Everything on it has an age.

{{< table >}}

| What you see                              | Why it matters while you are away                                     |
| ----------------------------------------- | --------------------------------------------------------------------- |
| Post waiting, and parcels still in flight | Every parcel has a latest arrival time, so you can watch one coming   |
| Auction listings and when they expire     | A 1, 2 or 5 day listing that finds no buyer is posted back to you     |
| Owner fees piling up in your trade post   | An unattended marketplace does not bank its own profits               |
| The craft queue                           | `1.2 * itemLevel²` seconds — over three hours for a Legendary piece   |
| Breeding Farm and Incubator timers        | `25 * (lv1 * lv2)^1.3` seconds to breed, then up to two days to hatch |
| Mana Harvester progress                   | Crystals grow out of ambient mana whether anybody is watching or not  |

{{< /table >}}

Each of those sends a notification when it finishes. It is worth saying plainly that the app's most valuable
feature is probably telling you an egg you started before breakfast is ready.

# Keeping in Touch

The one thing the app carries at no delay is **words**.

Your party, your guild and anybody who whispers you reach you on the phone exactly as they reach you in the
client. The bond is thin, but it is thin enough to carry writing, and writing is all this costs — no goods,
no gold, no position. None of it is an instruction to the world, so none of it travels at courier pace, and
none of it hands an absent player anything a present one does not already have.

- **Party and guild.** Read and written from the app. The `/p` and `/g` your guildmates are typing at a
  keyboard arrive on the phone, and what you write back lands in their chat log. A Master's page shows its guild
  too: the emblem, the message of the day, and every member, online or where and when they left.
- **Whispers**, both directions, to anybody in the game or with the app open. Tap a whisper to answer it.
- **Letters**, read and written, by [pigeon](/docs/mechanics/towns-trade/postal/#letters). Unlike a whisper, a letter waits for
  a player who is offline.
- **Parcels**, watched on their way. To take or send one, the app needs one of your Bestias standing at a
  [post office](/docs/mechanics/towns-trade/postal/#post-offices). Pick it as the one who acts: it takes parcel goods
  into its own bag, and sends goods and [gold](/docs/mechanics/towns-trade/postal/#gold-by-pigeon) from it. Your master
  is not there, so its bag does not count.
- **Local say**, does not work via the app as the master is gone.

The skill gates hold. Chat and whispers still want
[Basic Skill Lv. 2](/docs/mechanics/master/novice-tree/#skill-basic-skill) and parties still want Lv. 5, on a phone
exactly as at a desk. An app does not teach you to speak.

What it cannot do is put you in the fight. You can be told a raid is going badly; you cannot help with it.
Hearing about it and being asked to come are two different things, and the second one is [a muster](#musters).

# Ranging

The body stays put. Something else goes for a walk.

A Master who is logged off is in the other dimension, and a Master in the other dimension is not lying
idle — they are simply not _here_. The spirit still drifts along the mana bond, and where it drifts it can
look, listen, and touch mana.

**Ranging** is the app turning your real walking into that drift. Your phone moves, your spirit moves. When
you log back in, your Master is standing exactly where you left them, because the body never went anywhere.

## Anchoring and Scale

The app does not map the Earth onto the world. It maps **movement**.

- When you log off, the app **anchors** to where you are — both in the real world and in Bestia.
- Every metre you walk from there moves your spirit **three metres** in Bestia. It is the same `3×` the
  world already uses to run [Bestia time](/docs/mechanics/world/environment/#in-game-time) faster than real time.
  A step here is three strides there.
- When you log in, the anchor is thrown away. The next session starts wherever your Master actually is.

The world is 128 km across, so **roughly 43 km of real walking crosses all of it** — a few weeks of ordinary
commuting rather than an expedition.

Two consequences matter more than the arithmetic.

**The app never sends you anywhere real.** Only displacement counts, so no place in Bestia corresponds to
any particular street, building or address. The app can ask you to walk _some_ distance in _some_ direction.
It can never ask you to go to a place.

**Where you live does not matter.** There are no fixed points of interest to be near or far from. A player
in a city and a player in a village who walk the same distance range the same distance.

## What a Spirit Can Do

A spirit can carry mana. It cannot carry matter. That one line decides the whole feature.

{{< table >}}

| While ranging you can                                                                  | Using                                                                                                       |
| -------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Chart unexplored ground                                                                | [Cartography](/docs/mechanics/master/survival-tree/#skill-cartography) at your own theodolite, as below                   |
| Sense deposits nearby                                                                  | [Resource Sense](/docs/mechanics/master/survival-tree/#skill-resource-sense), whose 1–5 km reach is 0.3–1.7 km of walking |
| Feel a rift or a doomsday brewing                                                      | [Observation](/docs/mechanics/master/scholar-tree/#skill-observation)                                                    |
| Raise, lower or steady [mana density](/docs/mechanics/world/environment/#mana-concentration) | Your Order's rites, and mana carried as mana                                                                |
| Scout a site worth caching goods at                                                    | Your eyes — a courier does the carrying afterwards                                                          |

{{< /table >}}

{{< table >}}

| While ranging you cannot               | Because                                                |
| -------------------------------------- | ------------------------------------------------------ |
| Move your Master                       | Logging in returns you to your logout position, always |
| Fight, catch, craft or perform rituals | All of those need hands                                |
| Pick up or carry one physical object   | A spirit carries mana, not matter                      |

{{< /table >}}

Ranging is reconnaissance and mana work. It is never transport, and never a shortcut across the map.

## Charting from the App

A [survey](/docs/mechanics/world/world-exploration/#cartography) is played at a theodolite you placed in the world,
and the app can play it there. It lists your theodolites, and for an idle one you pick the survey size and play the
same needle game as in the game. The size limits and the difficulty are the same.

The try spends one {{< item "chart_blank" >}} and one Ink from your master's bag, as in the game. It costs no mana, because the
master may not be in the world at all. A won game starts the 10 minutes of work, which still needs you or one of
your bestias standing at the theodolite. The chart is collected in the game.

A chart drawn this way is the same as one charted at a keyboard, and shows on the same
[map](/docs/mechanics/world/world-exploration/#explored-world-map).

## Mana Work

This is where ranging stops being a pleasant side activity and starts mattering to the world.

[Mana density](/docs/mechanics/world/environment/#mana-concentration) drives rift events, mana storms, and what
spawns where. The three Orders disagree about it completely: Chaos wants it raised, Eternity wants it walked
back down, the Circle wants it held inside a band. A ranging spirit carrying the right mana nudges it,
slightly, along the ground it covers.

Slightly is the point. One member's walk to work moves nothing worth measuring. Ten members covering their
ordinary week move a region — and a rival Order ranges the same region back the other way.

A [Covenant](/docs/mechanics/society/factions/#the-covenant) counts [deeds](/docs/mechanics/society/factions/#deeds),
and ranging is not one of them yet. If it becomes one, it should count like the Circle's Temper: most where a rival
Order is walking too.

And it gives the Orders something they badly need — a way for the two thirds of the membership who are at
work to still be doing their Order's work.

**It is not free.** Ranging into heavy mana draws on the sleeping body's
[stamina](/docs/mechanics/combat/statusvalues/#stamina---sta). The drain stops at a floor and can never kill you;
an app must not starve somebody who forgot to close it. But you can log in tired, and a Master under a third
of their stamina walks slower and recovers worse.

{{< alert context="warning" text="Not yet decided. I am not so sure about the stamina drain." />}}

## Keeping It a Walk

Displacement counts only inside a band of human walking speeds, reached by any means. A car or a train contributes nothing.
That single rule does three jobs. It keeps ranging a walking mechanic rather than a driving one. It removes
any reason to range while doing something that needs your attention.

# Standing Orders

Your Master is doing nothing while you are away. Your Bestia need not be.

The [postal system](/docs/mechanics/towns-trade/postal/#carrying-the-mail) already lets players send their Bestia to
carry the mail instead of leaving it to the coach, and a Bestia already earns
[experience for ordinary work](/docs/mechanics/bestias/bestia/#environment-interaction) — `3` per km travelled, and
for what it gathers at half the rate of fighting, while its master plays. Standing Orders are how
you set that going from the app:

- **Run a route.** Assign an idle Bestia to a postal run, and it earns the courier's cut that would
  otherwise return to the world reserve.
- **Work a deposit.** Send a Bestia to gather from a resource node you have already charted.
- **Change order of your Bestia.** You can send them to different locations or switch their orders e.g. stop working in the mine and deliver goods instead.
- **Breed.** Pair two Bestia in a [Breeding Farm](/docs/mechanics/bestias/bestia/#breeding), feed it a Nesting
  Bundle, and move the egg to an Incubator when it is laid.

This is deliberately the slow, safe half of the game. None of it makes you stronger in a fight. It makes you
better supplied, which is what the [crafting economy](/docs/mechanics/overview/#advanced-crafting-system)
actually runs on.

**An order to your own Bestia arrives at once.** It is the one instruction that does not travel at courier pace:
the mana bond already carries your words to your party without delay, and an order to a creature bound to you is
words too. What is slow is the doing. A Bestia works as well without its Master as with it: the limits are materials,
regrowth, craft times and its own stamina, not your absence.

Version 1 builds the first of these orders: a Bestia's **stance** (hold, patrol, forage or defend) and its
**aggression**, the same standing order the game itself offers.

Version 2 builds **sending a Bestia somewhere**. On the app's map you pick a Bestia, tap the stops it should
pass, and send it; it walks there on its own, however far, while you are away. A way you send Bestia along
often can be kept as a **route** by name - "Ironhill → Ashford" unless you call it something else - and sent
again, either way, with one tap. The map shows each Bestia's way ahead in its colour, the same as in the game.
A Bestia learns the roads as it goes: it walks to a fallen bridge nobody of yours has seen, and only then
goes round, and what it saw is known to all your Bestia. If it finds no way on, the app tells you where it
stopped. See [Long-Distance Travel](/docs/server/npcs/long-distance-travel/). Postal runs, deposits and breeding
wait for the systems they belong to.

A later version replaces the stance with full [Bestia AI](/docs/mechanics/bestias/bestia-ai/): a job such as
guard, gather, craft or mine, the places it needs, how careful the Bestia is and how it looks after itself. The app is
where you set them while you are away, and its Workshop lets a Bestia craft from a station's queue.

It is not free of risk either. A Bestia on the road can be killed, and its bag drops where it fell, as after
[any defeat](/docs/mechanics/bestias/bestia/#the-bestias-bag). Mail is the exception: the post's [seal](/docs/mechanics/towns-trade/postal/#the-seal) sends a sack on, unless somebody
breaks it in time.

# The Broker's Wire

The most useful thing an absent player can do for the people who are present is **put paid work on the
boards**.

Every commission is [funded into escrow before anybody sees it](/docs/mechanics/world/questing/#funding-and-escrow),
so a commission posted from a phone is real, paid work waiting for whoever is online to pick it up. Your
gathering backlog gets done while you are at your desk job, and somebody who is logged in gets a job that
was worth doing.

- **Post** commissions, as if you stood at the board of your [home town](/docs/mechanics/towns-trade/postal/).
  The pot and the fee come from your master's bag, like the postage of a letter sent from the app. A Transport
  packs its goods from the bag at that board, where a courier picks the crate up.
- **Work through a bestia.** A bestia you walked to a board posts and signs there in its own name, and
  [works the job](/docs/mechanics/world/questing/#bestias-at-work). A job it carries offers **Plan route**, which
  opens the map with that bestia picked and the way to the destination begun.
- **Read** the board list. All [boards share one list](/docs/mechanics/towns-trade/blackboard/#one-network), so the
  app shows what any board would show you, and nothing more.
- **Sign** a contract from your home town or through a bestia at a board, **withdraw** your own postings, and
  **abandon** what you signed.

{{< alert context="info" text="**Being built** on the bestia-behemoth branch `commission/10`." />}}

That last one deserves a warning rather than a footnote. Signing an assigned contract still posts
[collateral](/docs/mechanics/world/questing/#collateral) the moment you put your name to it. Sign something you
cannot get to, and the deadline runs out while you sleep: you lose the stake, you lose honor, and the
brokers talk. The app hands you rope. What you do with it is your business.

# Trading by Dispatch

Prices in **Bestia** are [local by design](/docs/mechanics/towns-trade/settlements/#shops-and-stock). You see what things
cost where you are standing and nowhere else, because knowing that grain is cheap in the west is knowledge
you earn by travelling — and that is the whole basis of playing a merchant. A phone that showed every price
at once would delete the profession in an afternoon.

So the app does not show you prices. It shows you **reports**, and it lets you act on them the way a merchant
abroad always has: through an agent. Write to a player you trust in Ashfen, and your pigeon reaches them at once.
Or send a [dispatch](/docs/mechanics/towns-trade/postal/#dispatches) to a broker there, and it goes by road.

- **Limit orders.** _Buy forty sacks of grain at Ashfen, no more than 12 gold the sack._ The dispatch travels,
  the order is filled at whatever the price turns out to be, and anything above your limit is simply not
  bought. You find out afterwards.
- **Relisting.** Items an auction house [posted back to you](/docs/mechanics/towns-trade/economy-trade/#how-auctions-work)
  wait in your mailbox and can be collected at any post office. Putting them up again costs a fresh listing fee.
- **Collection.** Send a carrier to empty your trade post's till and send the coin on to you as a
  [post note](/docs/mechanics/towns-trade/postal/#gold-by-pigeon), for the usual note fee.

Trading on news six hours old is a real disadvantage, and it is meant to be. A merchant standing in the
market beats you every time. What you get in exchange is that your capital is not idle for the fourteen
hours a day you are not playing.

# The Covenant Watch

An Order's [Covenant](/docs/mechanics/society/factions/#the-covenant) is checked every
[week](/docs/mechanics/society/factions/#covenant-week) of 7 real days, and its quota is public, shown to everyone as
a progress bar. The world's own fate is one public gauge, showing where the world stands against its predicted hour.
Both come from the [Factions](/docs/mechanics/society/factions/) page. The watch is where they live.

- Your Order's Covenant bar for the week now running: its deeds so far against its quota, and the days left.
- How it did last week (missed, met or exceeded), which Order led, and whom the Circle opposes this week after
  [The Reading](/docs/mechanics/society/factions/#the-reading).
- The world gauge `T` — how far this world has run against its predetermined life span. It is the single
  number all three Orders are ultimately scored on.
- The current [Doomsday](/docs/mechanics/world/doomsday/) stage, from Omens through to Cataclysm. A doomsday takes
  six months to a year to unfold, which is a pace a phone suits far better than a play session does.
- Regional influence — but only for regions where your Order keeps a temple, or where you have charted the
  ground yourself.

Your own deeds of the week are shown beside the bar. [Ranging](#ranging) does not count for it yet, see
[Mana Work](#mana-work).

Reading the world gauge accurately is [a Circle speciality](/docs/mechanics/society/factions/#the-order-of-the-circle),
so the instrument that does it is Circle-made. The other two Orders can buy one, and the Circle decides what
it costs them.

## Musters

[World events](/docs/mechanics/world/questing/#world-events) are rare, emergent and over quickly. They need bodies
at short notice, and most of an Order is at work.

A **muster** is a call an Order puts out to its members' ledgers: _a rift has opened at Ashfen, and we are
going._ It carries the place, the reason, and how long the caller thinks they can hold. Logging in and
travelling there is still entirely on you, and most of the time you will not make it. Sometimes you will,
and that is the point.

This is the feature that most directly answers _keep players connected_. Everything else in the app tells
you what already happened. A muster tells you something is happening now, and asks.

# The Charthouse

The charthouse is your map and your charts, in your pocket:

- Your own charted ground, the same [map](/docs/mechanics/world/world-exploration/#explored-world-map) as in the game.
- Somewhere to plan a route, mark what you want to look at next, and start a survey at one of your
  theodolites, [from the app](#charting-from-the-app). The stops of a route have to lie on ground your charts show.
- Your charts in the bag. Open one to join it with another chart, or to copy it onto empty paper if your master
  knows [Copy Chart](/docs/mechanics/master/survival-tree/#skill-copy-chart). Both follow the
  [rules of the game](/docs/mechanics/world/world-exploration/#merging-and-copying-charts), but there is no cast,
  because your master may not be in the world. Charts are items, and the post moves them, so a chart is traded in
  the world; the app only arranges it.

# The Compendium

The app carries your [Bestia Compendium](/docs/mechanics/bestias/bestia/#bestia-compendium): every species number, with the ones
you have seen filled in, a search, and a filter for seen and caught species. From a seen species, the map shows
where it lives on the ground you have charted.

It stays within the rules above. The book holds only what you learned in the world yourself, and the habitat on the
map is limited to your own charts.

# What the App Cannot Do

A short list, and a firm one.

- **No fighting.** No combat of any kind, at any range.
- **No moving.** Your Master is exactly where you logged out, and will be there when you get back.
  [Ranging](#ranging) moves your spirit; it never moves your body.
- **No travelling.** Nothing in the app shortens a journey. Couriers travel; you do not.
- **No hands.** No crafting at a bench, no rituals, no catching, no building. You can queue work at a station
  for a Bestia to do, paid from a chest next to the station, but the Bestia does the work at its own pace, not you.
- **No searching the world.** No global price board, no global quest finder, no lookup of any kind that a
  person standing in the world could not perform themselves.

The rule underneath all of them: **the app never grants a power that exists only because you own a phone.**

# Limits

Honest about where this stands:

- **Most of it waits for the game.** Version 1 is a web app (`companion-app/`) on the
  [API Server](/docs/server/services/api-server/): sign-in, Masters, Bestia, bags, the map, live events, stance orders,
  party, guild and whisper chat, each Master's guild, and the Bestia Compendium.
  Most of what the rest of this page reads — post, auctions, quests, guilds, covenants, the whole economy — is
  designed but not implemented in the game.
- **Notifications have a budget, and a small one.** Version 1 wakes you for three things only: your home town
  falling, a Bestia killed while you are away, and a construction finished. Each can be turned off, quiet hours
  are your own, and no account gets more than six an hour. [Bestia AI](/docs/mechanics/bestias/bestia-ai/#in-the-companion-app)
  add four more: a Bestia fell, stopped working, is under attack, or a station finished its queue.
- **Ranging needs a native app.** A web app cannot follow a phone's position with the screen off, so ranging
  comes with a native shell around the same app, not before it.
- **Ranging asks for something not everyone can give.** Making the walk genuinely the best way to chart,
  sense and move mana is a deliberate choice, and it costs players who cannot walk far, or at all. Two
  things soften it and neither removes it: displacement counts by any means inside the same speed band, so
  a wheelchair counts exactly as a pair of legs; and everything ranging achieves stays achievable in the
  world on your own two feet, only slower. That is a real trade, and it belongs in writing rather than in
  the small print.
- **The charting timer is unresolved.** The minigame puts a time limit on reaching each point. On a phone
  that limit has to run in Bestia time, or come off altogether, because nothing in this game may ask
  somebody to hurry across a road.
- **The ledger's reach is unspecified.** How far the bond stretches, whether a finer ledger reaches further,
  and what a Master with no ledger at all can still see are all open.
