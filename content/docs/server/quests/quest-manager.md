---
weight: 453
title: Quest Manager
description: "Design of the QuestManager - how the zone plans quests from the world history and from real events in the live world, offers them through townsfolk, found things and the blackboard, runs chains with a choice, and writes their endings back into the world."
aliases:
  - /docs/server/quest-manager/
---

{{< alert context="info" text="**Built.** All steps of the [build order](#build-order) are built. What is still missing is listed on [From History to Quests](/docs/server/quests/history-to-quests/#what-is-built)." />}}

The [quest core](/docs/server/quests/quest-system/) keeps quests, but only players make them, on the
[blackboard](/docs/mechanics/towns-trade/blackboard/). The **QuestManager** is the part that lets the world make
quests. It has three goals:

- **Local and global quests.** A local quest is work many players share: bring timber to repair the temple roof. A
  global quest has one prize in the whole world: the one lost book of a battlefield.
- **History matters.** A quest leads the player into the [world history](/docs/mechanics/world/world-history/), and
  what the player learns there helps.
- **Not only "kill x, collect y".** A quest is a short chain of steps with a choice, and its ending changes the
  world.

# Rules

These rules were decided before the design. Everything below follows from them.

| Rule                | Meaning                                                                                                        |
| ------------------- | -------------------------------------------------------------------------------------------------------------- |
| Real causes only    | A quest starts from a fact the game can show: a real shortage, a really damaged roof, a real thread of history |
| Payoff first        | The planner starts from a payoff and walks back to the clues. A quest without a payoff is never offered        |
| Data, not code      | A quest shape is an entry in a catalogue. A single quest never has code of its own                             |
| Text before play    | All text is planned at world creation. See [Dynamic Text](/docs/server/quests/dynamic-text/)                          |
| Unique means a race | Everyone may try for a unique prize. The first one takes it; the others get a follow-up                        |
| Endings are real    | An ending writes a world fact, changes the thing itself and changes how people see the player                  |
| Nothing is minted   | Coins come from money a town really has, see [Money Supply](/docs/server/simulation/money-supply/)                        |

# Overview

```text
 sources ──seed──▶ planner ──plan──▶ plan store ──▶ director ──offer──▶ givers ──▶ quest core
 (threads,          (step catalogue,   (quest_plan)    (budget,          (townsfolk,     (stages,
  shortage,          score)              │              real cause)       carrier,        observers)
  damage, rumour)                        ▼                                board)             │
                                   text jobs ─▶ world_text ─▶ api-server                    ▼
                                                               endings ─▶ world facts, thing, standing, rewards
```

The QuestManager is a slice of the zone server (`questgen`). For the quest core it is one more **source**, next to
the blackboard: it makes quest records and pays its own rewards. The quest core stays a neutral record keeper.

# Sources and Seeds

A **source** watches one part of the world and reports **seeds**. A seed says: here is a reason for a quest. It
holds the kind, the subjects (records of the chronicle), the place, whether the prize is unique, the real cause, and
how urgent it is.

| Source   | What it reads                                                             | When                                       | Quests                             |
| -------- | ------------------------------------------------------------------------- | ------------------------------------------ | ---------------------------------- |
| Threads  | The [open threads](/docs/server/world/history-generation/) of the chronicle     | At world creation, and when a thread opens | Unique and personal history quests |
| Shortage | The settlement ledger of the [economy](/docs/server/simulation/economy/)             | Each director run                          | Local shared deliveries            |
| Damage   | The destroyed buildings of a town                                         | Each director run                          | Local shared repairs               |
| Rumours  | The [rumour ledger](/docs/server/npcs/dialog/#recent-events-the-rumour-ledger) | Each director run                          | Carry news to the next town        |
| Families | The fallen soldiers on battlefields and ruins, and the families they left | At world creation                          | Personal heirloom quests           |
| Seals    | The world boss seals that crack now, from the Old Seal event              | Each director run                          | Personal seal quests               |
| Temples  | Each temple's stock of its god's good                                     | Each director run                          | Local shared temple requests       |
| Idols    | The fallen idols of ruined towns whose god a town still keeps             | Each director run                          | Shared restores at the ruin        |
| Gods     | The open `FORGOTTEN_GOD` threads, and the temple towns nearest each shrine | Each director run                          | A shared restore, then offerings   |

A seed from the live world is dropped when its cause is gone: the stock recovered, somebody repaired the building.

Built today: the thread source for lost artifacts, world bosses at large, oaths of vengeance, houses without heir and
hunted cults, the family and seal sources, the shortage, damage and rumour sources, and the temple, idol and god
sources. Worn buildings are
not a cause yet, only destroyed ones.

## A town that lacks a good

This is the first quest from the live world, and the first shared one.

- **Cause.** A town's stock of a good is far below what it should hold: by default at least half is missing, and
  at least 20 units. That happens when players bought the town empty or its workplaces were destroyed. A town asks
  for one good at a time, the one it lacks most.
- **Plan.** One step: deliver the good. All comers fill one counter. The town asks for a part of what is missing,
  60 percent by default; the rest comes back by its own trade.
- **Offer.** The request goes on the blackboards, at a price a little above the town's own market price.
- **Hand-in.** Every board lists the request. Only the board of the town that asked takes the goods. They go into
  the town's stock, and the town pays from its own treasury. So a delivery really ends the shortage, and no coin is
  minted. A town with an empty treasury pays what it has.
- **End.** The quest is complete when the counter is full. When the town has enough again before that, the request
  comes down. A request that ran out of time ends too, and the town is asked anew what it lacks.

# The Planner

The planner turns one seed into one **plan**, or into none. It is a pure function of the seed, the world and the
catalogues. It uses no randomness. So it can be tested alone, and the same world always gets the same plans.

The planner is built for the lost artifact. The thread source and the plan store are built too.

## Catalogues

Two YAML files hold everything a designer can change:

- **Step patterns** (`quest-steps.yml`). A step pattern is one thing a player does. It has an objective kind, the
  kind of real thing it points at, what must be true before, what is true after, a tension value from 1 to 3, and a
  text template.
- **Motifs** (`quest-motifs.yml`). A motif belongs to a seed kind. It names the goal, the step patterns that fit,
  and what the player may decide at the end. The motif keeps a chain about one thing, so a quest does not wander
  between unrelated tasks.

The conditions are short statements. A step may be used when the steps before it give what it needs:

```text
knows:legend      knows:site      holds:relic      at:relic:home
```

## Planning

1. Take the goal of the motif, for example `holds:relic`.
2. Chain **backwards**: which step gives this, and what does that step need? When two steps give the same thing,
   both ways become a chain.
3. Bind each step to something real. A chain with a step that points at nothing is dropped.
4. Add the decide point of the motif, but only when the step after every choice can be bound too.
5. Score the chains that are left. The best one is the plan.

A chain has 2 to 5 steps. A seed with no chain gets no plan, and the log says what the world was missing.

For a lost artifact the planner binds these things:

| Step                | Points at                                                           |
| ------------------- | ------------------------------------------------------------------- |
| Hear the legend     | A household that tells the **true** legend of the artifact          |
| Ask about the loss  | A household that remembers the event the artifact was lost in       |
| Read the epitaph    | The named grave of a figure who held the artifact                   |
| Dig up the artifact | The treasure cache it lies in. This is the payoff                   |
| Bring it home       | The standing town whose temple first kept it. Only after "return"   |

## Score

The parts are multiplied.

| Part           | Favors                                                                      |
| -------------- | --------------------------------------------------------------------------- |
| Tension arc    | A chain that rises to one peak and then falls, from the step tension values |
| History weight | More facts taught along the way                                             |
| Novelty        | Things that no other plan points at                                         |
| Walk           | A short way from step to step                                               |

The level of a plan is the highest level of the wild bestias at the places its steps point at. The prize does
not count: a relic of level 80 that lies in a meadow is a quest for a beginner.

## The plan

A plan holds the seed, the motif, the title, where the quest starts, the steps with their stage and text, and what
each step teaches. The reward plan comes with the endings. Every target in a plan is a **stable world id**: a
townsperson's identity, the figure of a grave, the id of a cache, a settlement. It is never a live entity id.

| Uniqueness | Meaning                                                 | In the quest core                                    |
| ---------- | ------------------------------------------------------- | ---------------------------------------------------- |
| Unique     | One prize per world. Open race                          | One quest, many log entries, first to finish ends it |
| Shared     | Many players fill one counter                           | A shared objective                                   |
| Personal   | Each player does it alone; the prize is made per player | Personal objectives                                  |

# Plan Store and Director

Plans are rows in `quest_plan`. The table belongs to the world and is wiped with it.

```text
PLANNED ──▶ OFFERED ──▶ RUNNING ──▶ ENDED(ending)
```

When the zone starts, the QuestManager plans every seed that has no plan yet. So a new world is planned once, and
a restart changes nothing. Later it also plans, for each town, the live quests that are **possible** there: repair
this temple, feed this town. They stay `PLANNED` until their cause really happens, but their text can be written
ahead.

The **director** runs off the tick, every five minutes and once at start. It decides which plans are offered now:

- A budget per town by its size: one quest, and one more for every 400 people. The best plans go first.
- A town offers a quest only up to 10 levels above the wild bestias around it. A start town offers nothing
  above level 15. A plan that is too hard for its town waits; it is not offered elsewhere, because a plan starts
  with one giver.
- A province holds at most 2 races for a unique prize at once, so the races spread over the world. A town's own
  requests do not count against it.
- A plan nobody took is withdrawn when its cause is gone.
- Heirloom quests are offered outside the budget, see [below](#a-familys-heirloom). So is a temple's request: a town
  has one temple, and it asks on its own.
- A request on the boards counts against the town that asks. For a fallen idol that is not the ruin, see
  [below](#a-fallen-idol).

## A town with destroyed buildings

- **Cause.** A building of a town was destroyed. It does not come back by itself.
- **Plan.** The same single step as for a shortage: deliver the repair material. By default that is 20 planks for
  each destroyed building, at a fixed price of 15 coins each.
- **Offer and hand-in.** As for a shortage: on every board, taken at the town's own board, paid from its treasury.
- **End.** When the counter is full, every destroyed building of the town stands again. A request that ran out of
  time ends, and the town counts anew.

## News that stopped on the way

A [rumour](/docs/server/npcs/dialog/#recent-events-the-rumour-ledger) reaches the towns inside its reach and goes no
further by itself. This quest moves it on.

- **Cause.** A town talks of big news, a slain boss or a fallen town, and a standing town within 40 km has not
  heard it. Small news (strength below 0.5) and a misdeed somebody saw are not carried.
- **Seed.** One per piece of news: the shortest way from a town that knows to a town that does not. A town is told
  one thing at a time.
- **Plan.** Two steps: hear the news from a townsperson who tells it, then talk to anybody in the other town.
  The first step is done as the master accepts.
- **No race.** Up to 100 masters may take the quest, and each one finishes it for themself. Each gets experience
  and a little honor (5) in the town that was told.
- **Effect.** When the first master tells it, the town holds the rumour itself, with the same last day as in the
  town it came from. Its people talk of it, and the next town on the way can be asked for.
- **End.** 36 hours after the first master told it, the quest closes for all: the news counts as known. Masters
  who made it keep their completed quest. Without any master it ends at the normal deadline.
- **Text.** News happens in play, long after the [text job](/docs/server/quests/dynamic-text/) has run. So the job
  writes the giver's words ahead: 10 texts per kind of news, each in another voice (an old farmer, a busy
  innkeeper, ...). A text tells what happened and leaves the town open as `{town}`. A plan uses one of them, always
  the same one, and the client fills in the town. The translation must keep `{town}` as it is. Without a written
  text the giver speaks a template line per kind of news.
- **Gone cause.** When the other town hears of it another way, or the news is too old, an offer nobody took is
  withdrawn. News that got too old on the way arrives nowhere.

## A family's heirloom

The chronicle counts the dead of a battle but names nobody below the ruling houses. So the soldier is one of a
town's own people, and his family still lives there.

- **The fallen.** The world generator marks fallen soldiers as props of their own: on a battlefield one for every
  60 dead (2 to 12), and 3 at the edge of every town that was razed or buried. Each names its site.
- **The family.** Each fallen soldier belongs to one household in one of the 3 towns nearest his field, the one
  that has lost the fewest so far. A household lost at most one. He fell in a battle of his field, or in the end of
  his town. The zone gives him a name in the tongue of his family's town. Nothing of this is stored.
- **An old house.** A household that [claims an old house](/docs/server/npcs/dialog/#hearsay-legends-and-old-houses)
  is asked first. Its heirloom is the house's signet, and the family gives a finer reward.
- **Plan.** Three steps: hear the head of the family, find the fallen and take up the heirloom, bring it back to
  the head. The first step is done as the master accepts. The quest is as hard as the field.
- **Offer.** Outside the town's budget, as long as the field is not too hard for the town. A town shows 3 families
  a week (7 real days from the birth of the world) and others the next week. A quest that runs goes on when its
  family rotates out.
- **Each master alone.** Any number of masters may take the quest. A master who reads the fallen soldier while
  looking for him gets a copy of the heirloom of their own: a locket, a blade or a helm named after him ("Bram's
  locket"), or the signet ("Signet of House Ashford"). It is bound. A master who lost theirs gets another one.
  Everybody else reads bones.
- **Finding him.** The master's map shows a 50 m circle that holds him, off-centre. Within 15 m the spot glints with
  the treasure shimmer, for that master alone.
- **Effect.** The family takes the heirloom back. It gives a piece of gear a master of the quest's level can use,
  rolled up to that level; an old house gives a finer one (10 levels higher, sockets more often). The town thinks a
  little more of the master (honor 3).
- **Once.** Each master brings each family's heirloom home once. Who did hears thanks instead of the offer. The
  quest never ends, so a finished entry leaves the master's log after 3 days.

## A cracking seal

- **Cause.** The [Old Seal event](/docs/server/simulation/world-events/#old-seal-weakens) cracks the crystal of a world boss. The
  event owns the seal; the quest only sends masters there and teaches them how to bind it. A seal stone has no quest.
- **Plan.** Hear in a town how the boss was bound (a household that tells its true legend), read the grave of whoever
  sealed it, and take part in a ritual at the seal. When no grave names the sealer, the tale itself teaches the rite.
- **The rite.** The grave or the tale teaches the rite: the sealer's name and god. A seal held by a ritual rests 7 real
  days before it can crack again, and 30 when a master who knows the rite took part. Such a master counts double in
  the event's reward.
- **Each master alone.** Like news, any number of masters, each for themself.
- **End.** The quest ends with the event, even while masters are on it: the seal holds or breaks.

## A world boss at large

- **Cause.** A world boss in its lair, or freed when its seal broke. An open thread `BOSS_AT_LARGE`.
- **Plan.** Hear in a town where the boss is, read the grave of whoever fought it, and kill it. A boss
  [roams its territory](/docs/mechanics/world/world-history/#a-bosss-day), so its lair may be empty. The grave teaches
  the boss's **bane**; when no grave names a hero, the tale does. A master who knows the bane deals 15 % more to that
  boss with every blow, and so do their bestias.
- **A race, once per world.** Everybody in on the killing blow finishes. Once the boss is slain or caught, by anybody,
  its story closes and the director ends the race for the rest.

## A temple that runs low

- **Cause.** Every temple keeps a stock of one good its god favours, by the god's
  [domain](/docs/mechanics/world/pantheon/#temple-stock): bread, arrows, planks or small health potions. It holds at most
  80 units, and its priests use 3 every Bestia day. A temple first counted starts somewhere between 20 and full, so the
  temples of a new world do not ask on the same day. Below 20 the temple asks. That is about once a real week.
- **Plan.** One shared step, as for a shortage: deliver the good, enough to be full again.
- **Offer.** On the boards, outside the town's budget. The town pays a little above the good's worth (its reference
  price, or 10 coins per item level for a good no market prices), from its treasury.
- **Hand-in.** At the town's own board. The goods go to the priests, not to the market. Each hand-in also pays the
  master's share of one quest's experience, and 1 honor with the town for every 5 units they gave in all.
- **Deeds.** While the request is open, a priest counts deeds in place of goods. A deed joins the master to the
  request and pays the same share, but no coins:
  - **Hunt.** 5 kills of one pack, close to its den (40 m), at a den within 1.5 km of the town. The master tells the
    priest, and the hunt counts as 10 units. Each den counts once per request and master.
  - **Goods to a neighbour.** The priests of the 3 temples nearest the town take its good too. Each unit counts as one
    for the asking temple, and goes into the neighbour's stock when its god favours the same good.
  - **A letter.** The priest gives a sealed letter, a bound item. Any other priest takes it, and it counts as 5 units.
    A master carries one letter per request at a time and gets another one if theirs is lost.
- **End.** When the counter is full, the god **favours** everyone who helped: its blessing at the feast's strength for
  24 real hours, kept over a relog. A request that took any work stays up until it is full or runs out of time.

## A fallen idol

- **Cause.** A ruined town keeps a fallen idol of its god. The nearest town that keeps the same god asks for it to be
  raised. An idol whose god no town keeps any more stays where it fell.
- **Plan.** Two shared steps: 20 cut stone and 20 of the god's good. They point at the ruin. A chain of shared steps
  is one stage, as the quest core counts shared counters at once.
- **Offer.** On the boards, in the asking town's budget. Nobody owns a ruin, so it pays no coins.
- **Hand-in.** At the idol itself; the boards refuse it. Clicking the idol lays down what the master carries and says
  what is still missing. Each master is paid a share as at a temple, with honor in the asking town.
- **End.** The last unit raises the idol for good: it stands as a temple idol, and its god favours everyone who
  helped. Masters can pray there for the god's blessing, as at a sanctuary.

## An oath of vengeance

- **Cause.** An oath nobody kept: an open thread `VENGEANCE_UNFULFILLED`. The history names who swore it, for whom,
  and who slew the fallen: the commander of the side that won the battle.
- **Plan.** A house of the avenger's town tells of the oath, and the grave of the fallen names the slayer. Then the
  master decides:
  - **Avenge.** Kill the slayer's **shade**. One shade rises at night on the field where the fallen died, for as long
    as somebody is on the quest, at the field's level. Only a kill within 80 m of that spot counts.
  - **Forgive.** Lay an offering (bread) on the grave of the fallen and on the slayer's grave. Reading a grave with
    the offering in the bag lays it there.
- **A race, once per world.** The first master to finish writes `VENGEANCE_FULFILLED` or `VENGEANCE_FORGIVEN`. That
  settles the oath for everyone, and the town that told of it gives the master 10 honor.
- **No payoff, no quest.** Forgiving needs both graves. A world without them gets no oath quest.

## A house without heir

- **Cause.** A ruling house that died out with no heir: an open thread `HOUSE_WITHOUT_HEIR`.
- **For guilds.** The steps have the scope `GUILD`: a step one member does counts for every member on the quest.
  Only a master in a guild can take it, and a member who joins later starts with what the guild did.
- **Plan.** A family that claims the house's blood tells of it; an heirloom with the house's mark may lead on. The
  guild takes a **rubbing** of the founder's headstone, prays with it at the idol of the temple the house kept, and
  lays it back on the tomb. Each barrow has a named headstone at its foot for this.
- **A race between guilds.** The first guild to lay the blessed rubbing becomes the house's **heir**: the house's arms
  are its emblem, and its name tag reads "Ironwolves of House Arden". `HOUSE_CLAIMED` closes the house's story, and the
  other guilds lose the race.
- **Tomb rights.** A big wooden chest with gold on it stands beside the founder's headstone. Each member of the heir
  guild opens it once and takes fine gear at the quest's level; others find it shut and learn whose it is. Heir
  members get up at the tomb when they fall, after Base Camp, temple and Stronghold.

## A hunted cult

- **Cause.** A cult a people hunted, whose faithful still hide: an open thread `CULT_PERSECUTED`. In each standing
  town the cult reached, one farming family keeps it in secret.
- **Plan.** A house near the sanctuary tells how the cult was hunted. The master prays at the sanctuary's idol and
  learns the cult's **sign**. A family that keeps the cult opens up only to a master who knows the sign. Then the
  master decides:
  - **Shelter.** The master tells the family. The cult spreads again from that town (`CULT_SPREAD`), and its families
    open a **counter** for every master who knows the sign: holy water, herbs and mana potions. Buying there is a
    witnessed act: a town that sees it thinks less of the master.
  - **Expose.** The master tells the guard of the hunters' nearest town. The cult is wiped out (`CULT_WIPED_OUT`), its
    families keep quiet, and the town pays the master in coins and honor.
- **The first decides for all.** The fact is written when a master decides, and the quest ends for everybody else.
  The decider still tells the family or the guard.
- **Not planned.** A beast cult's sanctuary has only a statue, nothing to pray at. A star cult's sanctuary has an
  idol of the sky.

## A forgotten god

- **Cause.** A god no town, people or active cult keeps any more: an open thread `FORGOTTEN_GOD`. Its last shrine
  lies fallen: the idol of a ruin, or of the sanctuary of its cult that was stamped out.
- **Plan.** As for a fallen idol, 20 cut stone and 20 of the god's good, laid down at the shrine. Then the priests of
  the 3 temple towns nearest the shrine take 10 of the god's good each, in the god's name. Before the shrine stands,
  no priest mentions the god. All steps are shared.
- **Offer.** On the board of the nearest of those towns, with no coins. Each master is paid a share as at a temple.
- **End.** The last offering ends it. The nearest town takes the god in as its **second patron**: a side idol in its
  temple, and its priest and idol bless in both gods' names. The town keeps its own god, feasts and customs.
  `GOD_REMEMBERED` names the three masters who gave most, and closes the god's story.

A plan becomes a quest of the quest core when the first master accepts it. Later masters join the same quest, so a
unique prize is one quest and a race.

# Givers

| Giver       | How it offers                                                                                                                                                 |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Townsfolk   | A new topic in the [conversation](/docs/server/npcs/dialog/) with an action option to accept. Built. A player the town gives the cold shoulder never sees it       |
| Families    | The head of a household offers its heirloom quest, and takes the heirloom back. Built                                                                       |
| Found thing | A **carrier**: a prop or an item with a text, such as an epitaph or a letter. Built for the grave of a relic's keeper, see below                              |
| Blackboard  | A town's request in the same list as the player postings, shown first. Built for shortages and repairs                                                        |

When the first step of a plan is "hear the giver out", it is done as the master accepts: they stand before the
giver.

**The keeper's grave.** Hearing a giver tell of a quest teaches a clue, whether the master takes the quest or not.
A master with that clue who reads the grave of the relic's keeper sees "Follow this lead" on the paper sheet.
Following it joins the same race at the epitaph step: the steps before count as done, and the epitaph is read as
the master joins. A stranger reads only the name on the stone, and a master already in the race is not offered it
again. Letters and other found things do not offer quests yet.

# Changes to the Quest Core

All changes are generic. None is about one quest. Stages, the four kinds and the observers are built. The new
rewards and the superseded state are not.

- **Stages.** An objective names its stage. A master works on one stage at a time, and its log entry holds where it
  is. The log shows only the stages a master reached. A quest of today is a quest with one stage. A quest with more
  than one stage has personal objectives only.
- **Objective kinds.** Each new kind is one enum value and one check.

  | Kind      | The player...                                        | Counted by                                    |
  | --------- | ---------------------------------------------------- | --------------------------------------------- |
  | `EXAMINE` | reads a carrier, examines a site, or digs at a spot  | The quest core, on the tick                   |
  | `TALK`    | asks a named townsperson or anybody of a named town  | The quest core, on the tick                   |
  | `BRING`   | brings an item to a person or a place                | The source, which takes the goods             |
  | `DECIDE`  | picks one of the choices. The pick is final          | The quest core, from the client's own message |

- **Targets.** An examine, talk or bring objective points at a **world target**: a prop, a POI or a townsperson, by
  an id that outlives the entity.
- **Branches.** An objective of a later stage may follow one choice only. So "keep the blade" ends the chain and
  "return it" goes on to the temple. A choice may lead to several steps at once.
- **Guild scope.** Besides personal and shared, an objective can count for a guild: a count for one member counts for
  every guild-mate on the quest.
- **Observers.** Examine and talk are reported through an observer port, like kills today. Readable props, POIs and
  the talk service report. The lookup stays a hash lookup on the master's active quests.
- **Stage event.** When a master meets a stage, the quest core tells the source, with the pick if there was one.
  The source decides what the last stage is worth.
- **Rewards.** The source pays them, not the quest core: coins from a town treasury, experience and honor are
  built. An item or a fact as a reward is not.
- **Superseded.** An end state for the losers of a race. The log entry says who was there first, and the losers
  learn what became of the prize.
- **Joining later.** A master may join a quest at a later stage, such as at a grave on its way. The stages before
  count as done. No decide may lie before it.

Escort and guard steps come later. They need NPC travel and rules for failing.

# What a Player Knows

Steps like "speak the name" need to know what a player has learned. The **fact store** keeps one row per player and
fact: the fact, where it came from, and when.

- A fact is a chronicle record plus an aspect (its name, its place, its fate), or a clue. An event of the chronicle
  is one fact as a whole.
- Facts come from carriers, from history lines of townsfolk, and from quest rewards. Today only townsfolk teach:
  a townsperson who tells a chronicle event teaches that event. A legend or a rumour teaches nothing, because a
  legend may be wrong and a rumour is not in the chronicle.
- A master learns a fact once. The rows are wiped with the world.
- A played master holds its facts in memory, so a check on the tick is a set lookup.
- A fact read before a quest started still counts for that quest.

There is no window for it yet. The quest log shows the open leads.

# The Living Chronicle

The generated chronicle ends in year 1000 and is never stored. The **living chronicle** is the generated chronicle
plus a table of **world facts**: events that happened in play. It answers questions like "who holds this artifact
now" and "is this thread still open".

A world fact uses the event kinds of the generated chronicle, so it reads like the history before it. It holds the
actors, the place, the master who did it and the game day. Today the living chronicle understands these kinds:

| World fact           | Meaning                                                                       |
| -------------------- | ----------------------------------------------------------------------------- |
| `ARTIFACT_TAKEN`     | A master dug it up. It is no longer lost                                      |
| `ARTIFACT_ENSHRINED` | A town keeps it in its temple box. It is away until that town is its home     |
| `ARTIFACT_PLUNDERED` | A master took it out of a temple box                                          |
| `ARTIFACT_LOST`      | Its relic was destroyed. It lies in its old site again, and the search is open |
| `MONSTER_SLAIN`      | Players killed a world boss, in its lair or freed. Its story closes            |
| `MONSTER_CAUGHT`     | A master caught a world boss in a trap. Its story closes                       |
| `MONSTER_AWOKE`      | Its seal broke. A sealed boss is now at large                                  |
| `MONSTER_SEALED`     | A ritual held its seal                                                         |
| `VENGEANCE_FULFILLED` | A master killed the slayer's shade. The oath is settled                      |
| `VENGEANCE_FORGIVEN` | A master laid offerings on both graves. The oath is settled                    |
| `HOUSE_CLAIMED`      | A guild became the heir of a house. Its story closes                           |
| `CULT_SPREAD`        | A master sheltered a hunted cult. It spreads from that town                    |
| `CULT_WIPED_OUT`     | A master exposed a hunted cult. It is gone                                     |
| `GOD_REMEMBERED`     | A town took a forgotten god in. One fact for each of the three main helpers   |

A relic changes hands without a world fact: by trade, by post, as loot. So "who holds it now" is read from the
relic itself, from the bag that holds it. A relic that nobody carries, such as one in storage, counts as with the
master who had it last.

The endings of quests write the artifact facts; the world bosses write their own. A legend of a boss tells what play
did to it, at its old place: who brought it down, or that its seal broke. `MONSTER_CAUGHT` is the one kind the
generated history never writes.

An ending runs a small closed set of effects:

| Effect       | What it does                                                         |
| ------------ | -------------------------------------------------------------------- |
| World fact   | Appends an event to the living chronicle and posts a rumour          |
| Move thing   | Puts the object where the ending says: the relic into the temple     |
| Repair thing | Restores the damaged building                                        |
| Standing     | Changes [honor](/docs/server/gameplay/honor/) and the regard of the household |
| Reward       | Pays coins, items, facts and experience                              |

A new world fact is also a new seed. So the ending of one quest is the start of the next one.

## How a quest ends

This part is built for the lost artifact:

- **The find is a fact.** Whoever opens the cache of an artifact took it, with or without a quest. That is written
  as the world fact `ARTIFACT_TAKEN`. Everything else follows from the fact.
- **The race.** When the fact names a master in the quest, the quest is over for every other master, and the
  winner goes on. When somebody outside the quest took the artifact, the quest ends for all.
- **The offer.** An artifact that was taken is no longer lost, so its offer is withdrawn.
- **The last step.** The master who does the last step of the plan finishes the quest and the plan.
- **The deadline.** A quest nobody finished in time ends. Its plan is offered anew while its cause is real.

- **Bringing it home.** The head of each household in the artifact's home town takes it from any master who
  carries it, bought, traded or stolen. A master on the way home in the quest finishes it, and its ending pays. Anybody
  else is paid by the town at once, by the same rule. The relic goes into the town's temple box, and the world fact
  `ARTIFACT_ENSHRINED` says where it rests.
- **The losers.** The losers of a race learn what became of the artifact. They can buy it from whoever holds it
  and sell it to its home town. There is no follow-up quest.

| Ending | The master gets                                                             | The home town                    |
| ------ | --------------------------------------------------------------------------- | -------------------------------- |
| Keep   | Experience. The artifact itself is the reward                               | Thinks a little less of them     |
| Return | Experience, and coins: a small share of the town's treasury, with a cap     | Thinks more of them              |

The numbers are settings of the zone (`questgen.*`).

## The temple box

Every temple has a treasury box at its door. The artifacts the town keeps lie in it as real relics: the ones the
history left in the temple are laid in once when the world starts, and every artifact brought home goes in too.

- **Theft.** Any master can take an artifact out of a box. It is theft at the highest tier of
  [honor](/docs/server/gameplay/honor/): witnesses cry out and hold a grudge. The world fact `ARTIFACT_PLUNDERED`
  names the thief, and the town talks of it. Townsfolk who saw it name the thief in the rumour.
- **Away again.** A theft from the home temple makes the town want its artifact back, so its heads of household
  offer to buy it again.
- **Lost again.** When a relic is destroyed, it burns on the ground or breaks while worn, the artifact lies in its
  old site again. Its cache is closed and holds the relic alone, and a new race can start.
- **The guard.** The first guard household of a town keeps watch at the temple door through the day shift. A
  guard who saw a theft goes after the thief while the thief is in town, for up to ten minutes. It strikes the
  thief's bestia first, and the thief only where no ward protects them: a ward keeps a master safe on purpose.
  Guards are as strong as the wild around their town.

Not built yet: a rumour about the ending, and a fact as a reward.

# Example: The Lost Artifact Race

This is the first quest shape to be built. A genesis world has about 13 lost artifacts.

1. **World creation.** The thread source reports a lost blade. The planner finds the battle where it was lost, the
   cache that holds it, the tomb of its last keeper and a town that tells the legend.
2. **The plan.**
   - `TALK`: a townsperson tells the legend of the blade.
   - `EXAMINE`: the keeper's epitaph names the battle.
   - `EXAMINE`: dig up the cache on the battlefield.
   - `DECIDE`: keep the blade, or `BRING` it to its home temple.
3. **The race.** Several players follow the leads. The first to dig up the cache has the blade. For the others the
   quest ends as superseded, with a new lead.
4. **Ending "return".** The blade rests in the temple. The chronicle gets a new event, the town talks about it, and
   the player gets honor in that town, coins from its treasury and experience.
5. **Ending "keep".** The chronicle records who took it. The temple's people remember it. A new thread opens for
   everyone else: the artifact is away from its temple.

# Open for a Cluster

Today there is one zone. The [cluster path](/docs/server/architecture/cluster-path/) is not part of this work, but the design
keeps to these rules so it does not block it:

- All truth is in database rows of the world. What a zone holds in memory is a cache for the masters it plays.
- The planner and the director each have **one owner**. Later one node holds a lease for them.
- A step signal is a fact that can be sent twice without harm: "master M examined carrier C". Later it travels over
  the bus from the zone where it happened to the owner.
- Targets are world ids, so a step can be done on any zone.
- Ids come from database sequences, and treasury payments are deltas.
- Text comes from the api-server, so any zone can answer for it.

# Build Order

One reviewable step each:

1. Text arguments and the text reference on the wire
2. Text store, api-server endpoint, client cache, readable props
3. Fact store
4. Stages and the new objective kinds
5. Living chronicle
6. Planner, catalogues, plan store, the thread source for lost artifacts
7. Director, townsfolk topic, carriers
8. Endings, rewards, the race follow-up
9. The text job with its time cap, German texts
10. Live sources: shortage, damage, rumours
11. Client: stages in the log, the decide dialog, a window for readable things

More quest shapes that are not built, and the open work on quest lines that branch, are collected in
[Quest Ideas](/docs/server/quests/quest-ideas/).

# References

- E. S. de Lima, B. Feijó, A. L. Furtado: [Procedural generation of branching quests for games](https://doi.org/10.1016/j.entcom.2022.100491).
  Taken: steps with conditions, the motif, the tension arc, endings as the start of the next quest. Not taken: the
  genetic search, because plans must be the same for the same world.
- V. Prins, J. Prins, M. Preuss, M. Gómez-Maureira: [StoryWorld: Procedural Quest Generation Rooted in Variety & Believability](https://doi.org/10.1145/3582437.3587181).
  Taken: a quest comes from a real event and a need, it is given only on a good relationship, and it leaves a
  lasting change.
