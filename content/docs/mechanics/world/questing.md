---
weight: 1400
title: Questing
description: "Bestia's player-driven questing: commissions posted at the city blackboards, the fee schedule, signing and hand-in, and rare faction-contested world events like mana rifts."
---

Questing in **Bestia** is primarily **player-driven**. Players post rewards for tasks they need done — gathering
resources, transporting goods from A to B, hunting a troublesome Bestia — and other players pick those tasks up.
Alongside those, NPCs hand out work of their own, and very rarely the world itself intervenes when the simulation
produces a genuine emergency such as a [mana rift](/docs/mechanics/world/world-events/#rifts) tearing open next to
a settlement.

Whether a quest is written by a player, offered by an NPC or born from the world, it is always the same underlying
thing: a **contract**. Nothing marks your objective on the map and nothing teleports you to it. A quest is an agreement
in the world, and you complete it by acting in the world. Your [quest log](/docs/mechanics/towns-trade/blackboard/#the-quest-log)
only remembers what you agreed to. This keeps questing aligned with the
[consistent fantasy simulation](/docs/mechanics/overview/#consistent-fantasy-simulation) principle.

{{< alert context="info" text="**Partly built.** Gather commissions at the [city blackboard](/docs/mechanics/towns-trade/blackboard/), the quest log and the tracker are built. Transport, Bounty and Bodyguard commissions, collateral and experience from commissions are being built on the bestia-behemoth branches `commission/01..17`. NPC commissions are not built. Each section below says what is built. The server side is on the [Questing](/docs/server/quests/quest-system/) server page." />}}

# Player Commissions

The vast majority of quests are **commissions** written by players. A player posts one at a
[city blackboard](/docs/mechanics/towns-trade/blackboard/), and other players sign it and do the work. Its life looks
like this:

```mermaid
graph LR
    A[Open] -->|"the work is done"| B[Completed]
    A -->|"deadline passes"| C[Expired]
    A -->|"issuer withdraws"| D[Closing]
    D -->|"the work is done"| B
    D -->|"1 h notice is over"| E[Withdrawn]
```

## Funding and Escrow

The issuer pays **everything up front**, at the moment of posting:

- the **pot**: everything the commission can pay out, and
- the **posting fee**: a share of the pot that depends on how long the commission stays on the boards.

The board holds the pot until it is paid out or sent back. This single rule is the backbone of trust in the system:
**every commission a player sees on a board is already paid for.**

| Duration | Posting fee     |
| -------- | --------------- |
| 1 day    | `3%` of the pot |
| 3 days   | `5%` of the pot |
| 7 days   | `8%` of the pot |

The fee is paid in gold and rounded up to the next whole gold, like every fee on the
[economy page](/docs/mechanics/towns-trade/economy-trade/). It goes to the
[world reserve](/docs/server/simulation/money-supply/#nothing-is-burned), the same as
[auction listing fees](/docs/mechanics/towns-trade/economy-trade/#how-auctions-work). **The fee is never refunded**: not
when the issuer withdraws, not when the commission expires, and not when nobody delivers. The board did its work by
showing the commission.

A longer commission pays a higher fee because it holds its place on every board for longer. The fee is small for a
serious order, but papering the boards with dozens of trivial ones has a running cost.

{{< alert context="warning" text="The three durations and their fees are **server settings and first drafts for balancing**." />}}

The issuer chooses the pay freely. **Players pay in gold only.** Items as a reward come only from quests the world
makes, see [NPC Commissions](#npc-commissions). A server-wide bound on rewards is not built.

## Commission Types

Every objective is verifiable from **physical world state**, never from self-reporting.

| Type          | The work                                                                                     | How it runs | Status        |
| ------------- | -------------------------------------------------------------------------------------------- | ----------- | ------------- |
| **Gather**    | Hand in _N_ units of one item at any blackboard. Any copy of the item counts.                | Open        | Built         |
| **Transport** | Carry a sealed crate of goods from one board to the board or post office of another town.    | Assigned    | Being built   |
| **Bounty**    | Kill a world boss, _N_ bestias of a species in an area, or a marked outlaw.                  | Either      | Being built   |
| **Bodyguard** | Keep the issuer alive on their own trip to another town.                                     | Assigned    | Being built   |

Escorting an NPC is not built. No NPC travels between towns yet, so a Bodyguard guards the issuer.

### Gather

For a Gather commission, **any copy of the item** counts. Its stats, its sockets and its
[level](/docs/mechanics/items-crafting/items/#item-level) are ignored. An issuer who wants a better copy buys it at the
[auction house](/docs/mechanics/towns-trade/economy-trade/#how-auctions-work) instead. The issuer sets the coins per
unit, and each unit is paid when it is handed in.

### Transport

The issuer **packs the goods at a board**. The board takes them from the issuer's bag and seals them into a **crate**.
The crate weighs what the goods weigh, so the carrier's [weight limit](/docs/mechanics/items-crafting/items/#weight-limit)
decides who can take a heavy load. The issuer names the **destination town** and the reward.

The accepter picks the crate up at the board where it was packed. They deliver it at the **board or the post office**
of the destination town. The goods are then in the issuer's mailbox at once, and the accepter is paid.

The crate lives in the world:

- When the accepter dies, the crate **drops** where they fell. The accepter may pick it up again and go on.
- Anybody else who picks it up **steals** it: they get the Thief mark and lose honor, as for any
  [theft](/docs/mechanics/society/pvp/#negative-honor). A thief may break the crate open, and the goods spill to the
  ground.
- When the accepter breaks the crate open, that is dumping the cargo: the commission is
  [abandoned](#collateral).
- When the job time runs out and the crate is still in the accepter's bag, the goods go back to the issuer by post.

So a courier with valuable goods on a dangerous road has a reason to hire a Bodyguard.

A Transport cannot be posted from the [companion app](/docs/mechanics/companion-app/), because the goods must be packed
at a board.

### Bounty

A bounty names one of three kinds of target:

- **A world boss.** A [world boss](/docs/mechanics/world/world-events/) in its lair. The issuer can only name a boss
  they **know about**: one they have seen in their [Compendium](/docs/mechanics/bestias/bestia/#bestia-compendium). The
  board never reveals a boss nobody has found.
- **_N_ bestias of a species in an area.** "Kill 20 wolves around Eastholm." The area is a circle of `2 km` around
  the board it was posted at. The issuer can only pick a species they have seen. Each kill is paid when it happens.
- **A marked outlaw.** A player who carries the **Dishonored** or the **Thief** mark, named by the issuer. The target
  must be in the world and carry the mark when the bounty is posted, and carry it again when they die. One kill
  completes the bounty. The bounty does not replace the [honor bounty](/docs/mechanics/society/pvp/#negative-honor):
  the killer gets both.

A bounty pays like an **MVP**: the signer who dealt **the most damage** takes the coins, not whoever landed the last
hit. Damage by players who did not sign counts for nobody. **Catching** a target in a trap ends it like a kill, for a
world boss and for a species alike; the one who set the trap is not special.

Alpha, apex and rare bestias take no bounties. A world event already posts them as a
[public contract](/docs/mechanics/world/world-events/) that pays loot and honor, so nobody needs to pay for them.

When a named target is gone without the accepter's fault (somebody else killed it, it was caught, or it vanished), the
bounty ends. The unspent pot goes back to the issuer, and the collateral of an assigned bounty is returned in full.

### Bodyguard

The issuer posts a Bodyguard commission for **their own trip** to another town. The accepter's job is to keep the
issuer alive on the road:

- The job starts when the accepter signs. The issuer then travels as they like.
- It is **completed** when the issuer arrives in the destination town alive, before the job time runs out, with the
  bodyguard within `50 m`.
- When the issuer dies, the job has **failed after a genuine attempt**: half of the
  [collateral](#collateral) goes to the issuer.

## Difficulty and Level Range

Every commission shows a **suggested level**. The server works it out; the issuer cannot set it. It is **only a
suggestion**: a master of any level may sign any commission. A Gather commission asks for an item, not for a fight,
and buying the item at an auction house is fair play.

For a Gather commission the suggested level is:

1. the lowest **minimum level** of all Bestia species whose loot holds the item, or
2. the item's [base level](/docs/mechanics/items-crafting/items/#item-level), when no species drops it (ores, herbs).

The level is fixed when the commission is posted. The board and the quest log colour it against the reader's own level,
from grey (far below you) to red (far above you), as in other MMOs. The board shows a
["!" marker](/docs/mechanics/towns-trade/blackboard/#the-board-marker) when at least one open commission fits your level.

### Danger and effort

{{< alert context="warning" text="**Being built.** This is the design for the types after Gather." />}}

The other types derive their level from the world, along two separate axes:

- **Danger** is expressed as a **Contract Danger Level (CDL)**, on the same scale as player levels. It is the suggested
  level of the commission.
- **Effort** measures how much work the task is. It decides how much experience the task is worth.

The danger of a road is the **highest level of the wild bestias** that may live along it. The world generator already
decides that level for every spot, from the biome, the
[mana concentration](/docs/mechanics/world/environment/#mana-concentration) and the corruption of the land.

```text
CDL(gather)    = the suggested level above
CDL(transport) = danger of the road between the two towns
CDL(bodyguard) = danger of the road between the two towns
CDL(bounty)    = target level (+5 for a boss)
```

```text
effort(gather)    = units handed in
effort(transport) = road distance in km, more for a heavy crate
effort(bodyguard) = road distance in km
effort(bounty)    = kills
```

A commission never stops a master from signing. The post's
[route boards](/docs/mechanics/towns-trade/postal/#taking-a-sack) use the same danger level, but there it is a limit: a
courier may not carry mail on a road more than 10 levels above its own.

## Open vs. Assigned

You **sign** a commission at a board before your work counts. Gather is **open**:

- **Many players may sign it.** Each signer hands in units at any board and is **paid per unit at once**, from the pot,
  at the price the issuer set.
- You hand in what you carry, up to what is still missing. Five players who each haul a fifth of the order each earn a
  fifth of the pot. Nobody who did real work goes home with nothing because somebody else arrived first.
- When _N_ units are in, the commission is **completed for everybody** and leaves every board.
- A signer may **abandon** it at any time, from the quest log. Nothing is at stake, and what was already paid stays paid.

**Assigned** commissions (Transport and Bodyguard) **lock to a single accepter** on signing. A sealed crate and a
person on the road cannot be split across several couriers. The accepter posts [collateral](#collateral) when they
sign, so that a contract cannot be blocked by somebody who signs and then stalls.

An assigned commission has **two clocks**:

- **Board time**: how long it waits on the boards for an accepter, 1, 3 or 7 days, as for every commission.
- **Job time**: how long the accepter has, from the moment they sign. The issuer sets it when posting. Picking a town
  asks the board for a **quote**: the road, its danger, the collateral, the experience, and a suggested job time of
  twice the walk. The board refuses a job time **shorter than the walk**, so no issuer can post a job nobody can do
  to pocket the collateral.

So nobody signs a 7-day posting on its last day and finds that only an hour is left.

A **Bounty** on a world boss may be posted either way. An assigned bounty pays its single accepter if they hit the
boss at all. An **open** one pays the whole reward to the signer who dealt the most damage, and every signer who hit
the boss earns **experience by its share** of the damage. Bounties on a species and on an outlaw are always open:
each kill pays the signer who dealt the most damage.

## Bestias at Work

A master's bestia can work commissions like the master: it posts, signs, hands in, carries a crate, guards a trip and
hunts bounties. It has to **stand at a board** to post or sign there, the same as its master.

- **One purse.** It pays from its own coins first and from its master's after them, the way it buys from an NPC.
- **Its own pay.** The reward and the experience of a job it did go to the bestia. A bestia carries no honor: its
  master gains or loses it, and the town that brokered the job remembers even while only the bestia is out.
- **One log, one weariness.** Its commissions show in its master's quest log with its name, under the master's limit
  of 25, and count towards the master's [weariness](#weariness).
- **Its own hits.** A bestia that signed a bounty itself earns by its own damage; any other bestia's damage counts for
  its master.
- **Arriving.** The player routes it, from the [companion app](/docs/mechanics/companion-app/) or the game. Once a
  bestia with a Transport crate stands in the town the crate is for, it walks to the board there and hands it over
  by itself.

A bestia that dies with a crate drops it where it fell, like a master; its master's side may take it on again.

## Collateral

{{< alert context="warning" text="**Being built.** Gather needs no collateral, because it is open." />}}

An assigned contract is a promise to be somewhere with something. To make that promise cost something, the accepter
posts **collateral** in gold when they sign:

```text
collateral = max(20 * subject_level, 25% of the reward)
```

where `subject_level` is the [item level](/docs/mechanics/items-crafting/items/#item-level) of the cargo for a
**Transport**, the level of the target for a **Bounty**, and the level of the issuer for a **Bodyguard**. Hauling a
Legendary crate is therefore a serious financial commitment. Walking away from the job must be the expensive option,
not the convenient one.

This does mean a fresh player cannot immediately take the high-value hauls, and that is intended. Those contracts are
trusted work, and the trust is bought with gold you already have.

On settlement:

- **Completed in time.** The collateral is returned in full, on top of the reward.
- **Job time ran out.** Whatever the reason, death on the road included: **half** the collateral goes to the issuer as
  compensation, half returns to the accepter. This mirrors the
  [post's couriers](/docs/mechanics/towns-trade/postal/#the-deadline), where being killed on the road is a real outcome
  of the world rather than cheating.
- **Abandoned.** The accepter presses *Abandon* in the quest log, or breaks the crate open. The **full** collateral goes
  to the issuer, **and the accepter loses honor**: `-5` global honor and `-20` local honor with the **town of the board
  where they signed**. That town is the broker of the contract, and towns
  [remember](/docs/mechanics/society/pvp/#negative-honor).

The money moves by post: what the issuer gets and what the accepter gets back are in their mailboxes at once.

## Withdrawing a Commission

The issuer withdraws a commission **at a board**, in the *My postings* tab. Escrow-as-trust would be worthless if the
issuer could pull a commission out from under people mid-haul, so a withdrawal gives notice:

- The commission is flagged as **closing** on every board for **1 real hour**.
- During that hour **work is still paid** from the pot. Work already in flight is always paid for.
- When the hour is over, the commission is **withdrawn**. The unspent pot is in the issuer's mailbox at once, like
  [auction mail](/docs/mechanics/towns-trade/postal/#auction-mail).
- The posting fee is **not** refunded.

Once somebody signed an **assigned** commission, the issuer can only **cancel** it by paying the accepter the **full
reward**. The accepter also gets their collateral back. Somebody is already on the road.

A commission whose deadline passes **expires** the same way, without the notice hour: it leaves the boards, and the
unspent pot goes back to the issuer's mailbox the same way.

## Rewards, Experience and Settlement

You hand in a Gather commission at **any blackboard**. You do not report back to a magical quest-giver, and you do not
travel back to the board where it was posted.

- The **coins** for the units you hand in go straight into your bag.
- The **goods** are in the issuer's mailbox **at once**, like
  [auction mail](/docs/mechanics/towns-trade/postal/#auction-mail). They need no coach and no freight, the issuer
  collects them at any post office, and the issuer does not need to be online.

A completed assigned commission pays its reward into your bag where you complete it. It also earns you `+1` global and
`+5` local honor with the town of the board where you signed.

{{< alert context="warning" text="**Being built.** Commissions pay no experience yet. The rules below are the design." />}}

Player commissions **do not let issuers mint experience**. The server decides the experience from the danger and the
effort of the work, never from the pay:

- The **accepter** earns **half** the experience that the same time spent fighting at the commission's danger level
  would earn. Commissions are a steady income of gold, and a side income of experience. Levelling is faster in the
  wild.
- The **issuer** earns no experience.
- A commission whose effort is trivial pays **no** experience at all, only its gold.

### Weariness

Experience from commissions wears off when you do many of them. Every commission that paid you experience in the last
**24 real hours** counts:

| Commission in the last 24 h | Experience |
| --------------------------- | ---------- |
| 1st to 3rd                  | full       |
| 4th                         | `-33%`     |
| 5th                         | `-66%`     |
| 6th and later               | none       |

You see it as the **Weary** status on your master, with the number of commissions it counts. A commission counts once,
however many hand-ins it took. **Gold is never reduced**: a dedicated hauler can run all day for pay, they simply
cannot grind levels off the boards.

Because experience follows the work, chopping one big order into many small ones gains nothing: the total effort stays
the same, every piece costs a posting fee, and every piece counts towards weariness. Two players who trade small
contracts back and forth hit the weariness after three of them.

{{< alert context="warning" text="The weariness steps and the factor of one half are **first drafts for balancing**." />}}

## The Text of a Commission

The issuer writes **no text of their own**. The board builds the text from a template and the commission's data: the
item, the amount, the coins per unit and the deadline. So every commission reads the same way, in every language the
game is played in, and the boards carry no spam and no insults.

## Limits

| Limit                                  | Value |
| -------------------------------------- | ----- |
| Open commissions one master has posted | `10`  |
| Quests in one master's quest log       | `25`  |

An ended quest stays in the log, and counts, until the player clears it or 3 days pass. Both limits are server settings.

## Discovery

Commissions are found at the **[city blackboards](/docs/mechanics/towns-trade/blackboard/)**. All boards form **one
network**: every board shows every open commission in the world, and every board takes signatures and hand-ins for any
of them. A board in a small player town is as useful as the one in a start town.

Finding work still means going somewhere. You read the list only while you stand at a board; there is no
world-spanning quest finder in a menu. A ["!" marker](/docs/mechanics/towns-trade/blackboard/#the-board-marker) above a board
tells you from a distance that it holds work for your level.

{{< alert context="warning" text="**Not built.** Town-crier NPCs, tavern chatter and classic NPC conversations will announce local needs as well." />}}

# NPC Commissions

NPCs also generate work of their own: a farmer who cannot bring in a harvest before it spoils, a merchant who needs an
escort, a village that wants a guardian Bestia dealt with. These will be quest records like player commissions,
funded from the NPC side rather than from a player's purse, and they are the reason a quiet corner of the world still has
something to do in it.

{{< alert context="warning" text="**Designed, not built.** The server side is the [Quest Manager](/docs/server/quests/quest-manager/). NPC quests are contracts like any other, and their coins are paid from money the town really has, never minted." />}}

What is settled for quests the world makes:

- **Real causes only.** A town asks for timber because a storm really damaged its temple, or for grain because its
  stores are really low. When the cause is gone, the quest is gone.
- **Local quests are shared.** Many players add to one goal, like a blackboard Gather.
- **Global quests have one prize.** There is one lost book on one battlefield. Everybody who found the lead may
  try. The first one takes it. For the others the quest does not just fail: it turns into a new lead, such as where
  the book is now.
- **Chains with a choice.** A quest is a few steps: ask somebody, read an old stone, dig at a spot, and then decide,
  for example to keep a relic or to return it. Each ending changes the world in its own way.
- **Who offers them.** Townsfolk in conversation, things you find and read, and the blackboard.
- **What they pay.** Coins from the town, the thing you found, knowledge (a lead, a hint, a weakness) and
  experience.

The world's history is meant to be one source of these quests: heirlooms that descendants want back, offerings and
deeds for the gods, and once-per-world quests such as returning a unique artifact to its temple. See
[Quests from History](/docs/mechanics/world/world-history/#quests-from-history) and
[Quests for the Gods](/docs/mechanics/world/pantheon/#quests-for-the-gods).

# World Events

Occasionally the world itself produces a quest. These are **rare and emergent**, never on a fixed timer. A regional
**Director** watches the world, above all the [mana density](/docs/mechanics/world/environment/#mana-concentration),
and when an event such as a [rift](/docs/mechanics/world/world-events/#rifts) becomes real, it posts a **public
contract** on the blackboards nearby. Everyone may help, and nobody has to sign first.

- **Rewards are loot and honor, never coin.** No treasury pays for a world event, so a poor and empty region can
  still have one, and an event is a reason to go there.
- **Contribution is scored on three lines:** fighting, work (rituals, crystal nodes, wards) and holding the area. A
  Scholar, a ritualist and a fighter are each paid for what they did, and nobody has to out-damage anyone.
- **Events cannot be farmed** because they are rare: each province can afford one only now and then and rests after
  it. There is no shrinking payout.
- **The Orders contest them:** Eternity seals, Chaos feeds, the Circle holds the rift in stasis, and the outcome moves
  their [influence](/docs/mechanics/society/factions/#sphere-of-influence).

What world events there are, how a rift runs and how players learn of them is on
[World Events](/docs/mechanics/world/world-events/).

# How Completion Is Verified

Player commissions, NPC commissions and world events all run on the same machinery, which fits the event-based
[server architecture](/docs/server/architecture/ecs/):

1. A quest is a small **state machine**: `Open → Closing → Completed | Expired | Withdrawn`.
2. Its objectives come from a small set of kinds with parameters — "hand in _N_ of an item", "kill _N_ of a species in
   an area" — and each kind is checked against facts the world already reports: a hand-in at a board, a kill that pays
   experience. A player never reports their own progress.
3. A **shared** objective, such as an open Gather, keeps one counter on the quest, and the log of each signer shows what
   they delivered themselves. A **personal** objective keeps a counter per master. Pro-rata pay is bookkeeping over
   those counters, not a separate system.
4. World events will reuse the same records. They differ from a commission in two ways: anyone may contribute without
   signing, and they pay loot and honor instead of coin.

How the server stores and tracks quests, and how it tells the clients, is on the [Questing](/docs/server/quests/quest-system/)
server page.
