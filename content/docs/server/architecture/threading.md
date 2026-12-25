---
weight: 130
title: Threads and the Tick
aliases: ["/docs/server/threading/"]
description: Which thread in zone-server does what — the tick thread that owns the World, the per-account inbox with its two lanes, leases, the outbox and the DB executor — and how a message travels from the socket to the client and the database.
---

# The rule

**The tick thread owns the `World`.** It runs every system and touches components with no lock at all.
Every other thread either hands work to the tick thread, or borrows the world for a moment between two
ticks. Nothing on the tick thread waits for the network or the database.

# How a message flows

```mermaid
graph LR
  NR["Netty read<br/>decode only"] -->|enqueue| IN["Inbox<br/>per account, in order"]
  IN -->|tick lane| TT["Tick thread<br/>owns the World"]
  IN -->|IO lane| IO["IO lane<br/>4 threads"]
  IO -.->|lease| TT
  TT -->|batch| OB["TickOutbox<br/>one batch per account"]
  OB -->|one flush per tick| NW["Netty write"]
  IO --> DB[("MariaDB")]
  TT -->|snapshot| WB["DB executor<br/>write-behind, keyed"]
  WB --> DB
```

A Netty thread only decodes a frame and puts the message into the sender's **inbox**. The inbox hands
it to one of two lanes. Gameplay messages run on the tick thread; handlers that need the database run
on the IO lane and reach the world through a short **lease**. Whatever the tick sends is collected in
the **outbox** and leaves as one batch per account. Durable changes leave as snapshots through the
**DB executor**.

This replaced a design in which every thread shared one lock:

```mermaid
graph LR
  NR["Netty read<br/>handlers inline"] -->|waits| L["World lock<br/>one for all"]
  TT["Tick thread<br/>20 Hz"] -->|holds| L
  TT -->|jobs| AP["Async pool<br/>4 queues"]
  AP -->|write| NW["Netty write<br/>flush per entity"]
  NR -->|JPA in handler| DB[("MariaDB")]
  TT -->|sync writes| DB
  AP -->|DB jobs| DB
```

There, the tick held the lock for its whole run, and handlers ran on the Netty event loop. So every
connection on that event loop stalled while a tick ran, and three paths called the database, two of them
while the world was locked.

# The threads

| Thread                | How many   | What it does                                                      | Touches the World    |
| --------------------- | ---------- | ----------------------------------------------------------------- | -------------------- |
| `zone-tick`           | 1          | systems, client sync, tick-lane messages, posted work             | yes, without a lock  |
| Netty event loops     | 1 per core | decode frames, put them into the inbox, write bytes               | no                   |
| `zone-io-lane-N`      | 16         | IO-lane messages                                                  | only through a lease |
| `zone-slow-io-lane-N` | 4          | logins, other rare slow messages, and connection events           | only through a lease |
| `zone-db-job-N`       | 4          | database writes, ordered per owner                                | only through a lease |
| `zone-db-job-server`  | 1          | writes for the whole server, such as saving wild creatures        | only through a lease |
| `zone-handshake-N`    | 4          | checks login tokens, which may wait for the bus                   | no                   |
| `zone-chunk-worker-N` | 2          | generate, encode and compress terrain; results return on the tick | no                   |
| `scheduling-N`        | 1          | `@Scheduled` sweeps: periodic persistence, trade request expiry   | only through a lease |
| `planning-1`          | 1          | sweeps that survey the ground for seconds: bosses and wanderers   | only through a lease |
| `zone-tick-watch`     | 1          | notices a tick that hangs, see [Metrics and Logs](/docs/server/services/observability/#when-the-tick-hangs) | no |
| `map-render`          | 1-4        | map tile rendering for the map                                    | no                   |
| metrics exporter, port 8092 | a few | metrics scrapes                                              | no                   |
| bus readers and request server | a few, and virtual threads | bus questions, kick orders (`bus` module) | only through a lease |

No other code starts a thread. `ThreadingRulesTest` fails a class outside this list that does. A
feature that needs a timer uses a `@Scheduled` sweep that finds the due work and hands it on: as a DB
job, to an account's inbox, or to the tick with `world.post`. Trade requests expire that way. A state
that only matters when it is next used expires lazily instead, like a party invitation.

Services that keep state for several threads (`ConnectionInfoService`, `TradeService`) change it
atomically: one `compute` on a concurrent map, or the per-trade monitor `TradeService` keeps because a
trade spans two accounts' inboxes.

# The inbox and its two lanes

`AccountInbox` keeps one mailbox per account. A mailbox runs one item at a time, in the order the items
arrived, and holds at most 256. The kind of handler decides the lane:

- A **`TickMessageHandler`** runs on the tick thread, between two ticks or at the start of the next one.
  `handle(world, msg)` gets the `World` as a parameter and uses it directly, with no scope. It must not
  touch the database.
- An **`IoMessageHandler`** runs on one of the IO threads. `handle(msg)` may use the database and reaches
  the world only through a `WorldView` scope. A `SlowIoMessageHandler` is one that is rare and may take seconds,
  such as a login. It has threads of its own, so it holds up nobody's chat.

```kotlin
@Component
class LootItemHandler(...) : TickMessageHandler<LootItemCMSG> {
  override val handles = LootItemCMSG::class

  override fun handle(world: World, msg: LootItemCMSG): Boolean {
    val looter = connectionInfoService.getActiveEntityId(msg.playerId)
    world.modify(looter) { id -> add(id, ObtainItemIntent.LootItemIntent(sourceEntityItemStackId = msg.targetEntityId)) }
    return true
  }
}
```

Order holds across lanes: an account's `SelectMaster` (IO) finishes before its next `MoveActiveEntity`
(tick) starts. Connection and disconnection events go through the same inbox on the slow IO lane, so a new
connection's session is never announced before the old one's teardown. They are the one thing a full inbox still
takes, so a flooding client is always logged out.

A database job that lost a lock race or found no connection runs again, up to three times, and so does an IO-lane
message. Both only while they have neither committed nor changed the world (`RepeatableWork`), so nothing happens twice.

A database job a message queues is never refused while the server runs. Instead `AccountBacklog` counts the jobs an
account's messages left behind, and an account with 64 unfinished ones starts no further message until some are done.
Only callers that can cope with a refusal, such as the periodic save, use `trySubmit`, which refuses while too many jobs wait.

A handler that throws a `BestiaException` refused the request: the client gets an
`OperationError` with `REQUEST_REFUSED`, the refusal is logged, and the connection stays open. A full
inbox, or a handler that throws anything else, closes the connection with `INBOX_OVERFLOW` or
`INTERNAL_SERVER_ERROR:<code>`. Dropping a message instead would leave the client and the server
disagreeing about a trade or an equipped item.

# Leases instead of a lock

`WorldView.read`, `modify` and `createEntity` called from a thread that is not the tick thread take a
**lease**: the caller posts a request, the tick thread lends it the world between two tasks and waits
until the block is done. The block runs on the caller's own thread, inside its own transaction, and
never at the same time as the tick. A nested scope inside a lease runs inline. A borrower that is not
granted the world within 5 s gets an exception.

Only a scope borrows. A single accessor such as `world.get` called from any other thread throws an
`IllegalStateException` instead of taking a lease of its own. Two accessors in a row would otherwise be
two leases, with a whole tick in between, so a check and the action that depends on it belong in one
scope:

```kotlin
// One lease: nothing can change between the check and the remove.
worldView.modify(entityId) { id ->
  if (has(id, LogoutIntent::class)) remove(id, LogoutIntent::class)
}
```

A scope returns values, not components. A component that leaves the scope can be changed by the tick
while the caller still reads it.

Before the engine starts (at boot, and in unit tests that tick by hand) there is no tick thread, and
all callers share a plain monitor instead.

`WorldView.post { }` runs a block on the tick thread without waiting for it. Skill resolution and the
cleanup after a disconnect use it.

# What keeps the tick free of I/O

- **`TickOutbox`.** A send made on the tick joins the account's batch and is flushed once when the tick
  ends. `channel.write` only queues onto the event loop.
- **`EntityWriteBehind` and `AsyncJobExecutor`.** The tick takes a snapshot; the write runs on the DB
  executor, keyed by its owner. A status or skill point spend is a tick-lane message for this reason:
  it changes the components, and the master's write-behind saves it. See
  [Architecture](/docs/server/architecture/persistence/#how-the-zone-writes).
- **In-memory catalogues.** Items, species, loot tables, skills and commodity ids are loaded once at boot.
- **`TickSqlGuard`.** Hibernate shows it every statement. A statement on the tick thread, or inside a
  lease, is logged (`zone.sql-on-tick: log`); in tests it fails (`fail`).

# Adding code

- A new message handler is a `TickMessageHandler` unless anything it calls reaches the database; then
  it is an `IoMessageHandler`. `TickMessageHandlerTest` fails for a tick handler that takes a repository.
- Never wait for another thread inside a scope: the tick thread is waiting for you.
- To change the world from a background job, call `world.post { }`, or take a scope if you need the
  answer right away.
- Do not start a thread or an executor. Use the threads above; see [The threads](#the-threads).
