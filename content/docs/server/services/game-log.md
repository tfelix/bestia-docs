---
weight: 227
title: Game Log and Recap
description: What the zone writes down about what happens in the game, how long it keeps it, how a GM searches it, and how a world's recap is told from it.
---

The zone writes down what happens in the game: who got or lost which item, who killed what, who founded a town, and
when and where. This serves two purposes:

- **Following up.** When an account is hacked, a GM can see what became of the master's things.
- **The recap.** When a world ends, the web client [tells its tales](/docs/mechanics/world/doomsday/#the-tales-of-a-world).

# In the game, not in the real world

The log holds what a **master** does in the game. It does not hold who the player is. This line is strict:

| In the log                                                     | Never in the log                                  |
| -------------------------------------------------------------- | ------------------------------------------------- |
| The master's id, and with it its self-chosen name              | A real name, an email address, a phone number     |
| What happened, to which item or bestia, where in the world     | An IP address, a device, a place in the real world |
| When it happened, and when a master entered and left the world | What players write to each other                  |
| Commands a GM types                                            | Anything for advertising or profiling             |

The ids are pseudonyms. Only a GM sees the account number behind a master, because a GM has to be able to act on it.
The privacy notice on the website says the same in plain words. **A new kind of event that does not fit the left
column does not belong in the log.**

A GM cannot restore an item from the log. If something was stolen, the GM creates the item again and trades it to the
player.

# Three layers

| Table             | Holds                                                                       | Kept                               |
| ----------------- | --------------------------------------------------------------------------- | ---------------------------------- |
| `game_event`      | One row for each event                                                      | `game-log.retention-days`, 90 days |
| `world_tally`     | Sums and maxima per world, master or guild, and subject, such as kills of one species | for good                 |
| `world_highlight` | Firsts per world: who did something before anybody else, and on which day   | for good                           |

The recap reads only the last two, so it does not depend on how long the log is kept. They hold ids, not names. When a
master is deleted, its name is gone, and the recap speaks of "a forgotten hero".

On MariaDB `game_event` has one partition per day (UTC). An expired day is dropped as a whole, which costs almost
nothing, where deleting its rows one by one would take hours.

`Derivation` is the one place that says which event counts for which tally or highlight. A new achievement or
statistic starts there.

# Writing

`GameLog` has two ways in:

- **`record`** is for everything in the game loop. It puts the event into a queue in memory and returns. About once a
  second a database job writes everything that waits in one transaction, together with what it counts for. The tick
  never waits. A crash can lose the last second.
- **`recordWithin`** is for items. The rows are written in the same transaction that moves the item, so the log and the
  bag cannot disagree.

Every change to a bag goes through `InventoryService`, so every change is in the log without the caller doing
anything. The log also names the slice and function that moved the item. A trade is two rows: one minus, one plus.

What happens too often to be worth a row, such as walking, is only counted.

If the queue is full, events are dropped and counted. Watch `zone_gamelog_events_total{result="dropped"}` and
`zone_gamelog_waiting` on the [metrics](/docs/server/services/observability/) page.

# For GMs

The web client's game master page has two more entries for GMs who hold the `GAME_LOG` authority:

- **Search the game log** by master, item, a single copy of an item, kind of event and time. A click on a master or a
  copy follows it. A search without a master or item covers the last day.
- **Current numbers** shows every record and first of the running world as it stands now, also those a player only
  reads about itself.

| Request                                     | Answers                                                                   |
| ------------------------------------------- | ------------------------------------------------------------------------- |
| `GET /v1/web-client/gm/game-log`            | One page of the log, newest first                                         |
| `GET /v1/web-client/gm/world-records`       | The numbers of the running world                                          |
| `GET /v1/web-client/masters/{id}/recap`     | The tales of the world that ended last, and the master's own part in them |

The api-server asks the zone for all three. The zone sends facts, never sentences: a kind, who, how many, on which day
of the world's own calendar. The web client words them (`tales.ts`).
