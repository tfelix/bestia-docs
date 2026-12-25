---
weight: 180
title: Path to a Cluster
aliases: ["/docs/server/cluster-path/"]
description: How zone-server came to run one world on several nodes - what stood in the way, the two ways to grow (realm shards, spatial cells), what is built, how to run it, and what is still open.
---

{{< alert context="info" text="Spatial cells are built: several zone nodes run one world. A single node still runs with no extra service. The list under 'Already in the code' says what each part does and where its limits are." />}}

zone-server started as one process that owned all players, all rows and all global counters. This page keeps the
analysis of what stood in the way, and then lists what was built. Several zone nodes now share one world: each
simulates a part of the ground, players cross between them without a reconnect, and ground moves between
running nodes.

# Running a cluster

1. The first host runs `compose.yaml` with `compose.cluster.yaml`. It holds the database and Valkey. Its zone
   node owns the whole world at first.
2. Each further host runs `compose.node.yaml` with its own `NODE_NUMBER`. The node boots after the first one
   (one node boots at a time), connects to the others and owns no ground yet.
3. A GM with the `CLUSTER` right gives it ground in the game. `/cells` shows how many cells each node owns and
   the move group the GM stands in. `/cells move here 2` gives that group to node 2, `/cells move 130 2` gives
   group 130.
4. Or set `CLUSTER_BALANCER=true` on every host. The nodes then move ground by themselves, see below.
5. A node that stops is started again by Docker and loads its own ground. No other node takes it over. Players
   on that ground are held and go on when it is back.

A move of ground costs the players on it a moment: their bestias and the wild ones around them stand still
until the other node has loaded the ground, about as long as the load takes. Nobody is disconnected.

# A target shape

```mermaid
graph TB
  C["Game clients"] -->|TLS| GW["<b>Gateway</b><br/>auth · rate limits · idle checks<br/>per-client batches · session epoch"]
  subgraph SIM["Simulation nodes"]
    direction LR
    A["Sim node A<br/>owns chunk cells 0…k"] <-->|"ghosts,<br/>handoff"| B["Sim node B<br/>owns chunk cells k…n"]
  end
  GW <-->|"commands,<br/>encoded batches"| SIM
  GW -->|route lookup| DIR["Directory<br/>account → node · region → node<br/>node ids · leases"]
  SIM -.->|lease| DIR
  SIM <-->|events| BUS["Message bus<br/>party · chat · trade escrow · economy"]
  SIM -.->|write-behind| DB[("Database<br/>owner column · @Version")]
  W["Web client"] -->|"REST · WebSocket"| API["<b>API server</b><br/>REST · live push · map tiles"]
  API -->|route lookup| DIR
  API <-->|"requests,<br/>pushes"| BUS
```

This is a target shape, not a spec. The boxes are roles, not processes: the first version runs the gateway
role inside every zone node. Clients only talk to the gateway, so an entity can move between nodes without a
reconnect. Each node is the single writer for its chunk cells. Neighbours see border entities as read-only
ghosts, and they replicate and hand over directly between nodes, not through a broker. Party, chat, trade and
economy leave the World and talk over a bus. [Spatial Cells](/docs/server/architecture/spatial-cells/) explains the nodes,
the gateway role and the handoff. The web client does not use the gateway. A separate
[API Server](/docs/server/services/api-server/) serves its REST calls and live pushes, as a second client of the
directory and the bus.

# What blocked it

This table is the state before the work. Most rows are solved; "Already in the code" below says how.

Each row is state that assumes one process. The last column says which way to grow needs it fixed. A realm is
one node with its own database, so state that stays inside one node is fine there.

| State                                                                                                    | Problem                                                                                                                                                                                                                                                                                                                                                        | Change                                                                                   | Paths |
| -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ----- |
| **World**<br>`World`                                                                                     | The tick thread is the only writer, but a World belongs to one process. Nothing copies or moves a whole entity to another process. There is no ghost, no region and no silent removal.                                                                                                                                                                         | One single-writer World per region, with a [handoff](/docs/server/architecture/spatial-cells/#handoff) | Cells |
| **Sessions**<br>`ConnectionInfoService`                                                                  | A per-process map decides which entity an account controls. It has no epoch. A stale teardown is stopped only by channel identity in `ChannelRegistry`.                                                                                                                                                                                                        | Directory with lease and session epoch                                                   | Cells |
| **Channels, tickets**<br>`ChannelRegistry`, `HttpTicketService`                                         | "One connection per account" holds only inside one node, and a ticket is known only to the node that minted it. The login server already reaches every node: its kicks go to a stream each node reads in a group of its own, because it cannot see where the player is.                                                                                        | Gateway role; the directory answers "which node"                                         | Cells |
| **Party, trade, whisper**<br>`PartyService`, `TradeService`, `ChatHandler`                               | State sits in per-process maps. Each one reads and writes both players in the local World.                                                                                                                                                                                                                                                                     | Bus service; trade as two-phase escrow                                                   | Cells |
| **World coin reserve**<br>`WorldReserve`                                                                 | The balance lives in memory and is saved as one absolute value. With two nodes, the last writer wins.                                                                                                                                                                                                                                                          | Atomic SQL deltas, or one owner                                                          | Cells |
| **Rumour ids**<br>`RumourRegistry`                                                                       | The next id is `max(id) + 1` at boot. Two nodes collide.                                                                                                                                                                                                                                                                                                       | DB sequence or snowflake                                                                 | Cells |
| **Terrain edits**<br>`ChunkService`                                                                      | Held in a `MemoryBlobStore`: node-local and lost on restart. See [Storage](/docs/server/world/chunk-storage/#storage-voxels-chunks-player-edits-and-regeneration).                                                                                                                                                                                                | Shared durable delta store with revisions                                                | Both  |
| **Boot loading and cleanup**<br>`EntityLoaderBootRunner`, `TradeReservationCleanupBootRunner`            | Every node loads all rows: the mob, loot and script persisters read their whole kind at boot, with no owner or region filter. The cleanup frees the trade reservations of the whole table.                                                                                                                                                                     | Owner and region columns; one coordinator                                                | Cells |
| **Entity ids**<br>`EcsConfiguration`                                                                     | The node part is `zone.shard-id`, a static `1` in the config. It is clamped to 0–255 without an error, and nothing checks that nodes differ. Two nodes from one config mint the same ids.                                                                                                                                                                      | Lease node ids; fail fast at boot                                                        | Cells |
| **Login token**<br>`LoginTokenValidator`                                                                 | The audience is just `zone`, so any zone accepts it. Single-use ids are kept per process, so each node accepts the same token once. The key is a shared HMAC secret, so a zone could mint tokens.                                                                                                                                                              | Zone claim; one place for the single-use check; asymmetric keys                          | Both  |
| **Global sweeps**<br>`SettlementEconomySystem` and six more                                              | Seven systems work on the whole world or a whole table, wherever the players are: `SettlementEconomySystem` (`catchUpAll` every 30 s), `RumourExpirySystem`, `IndoorEmergenceSystem`, `MacroGraphMaintenanceSystem`, `GroundLevelDecaySystem`, `ScorchRegrowthSystem` and `GroundFireSystem`. Each node would run every sweep, over state that is not its own. | An owner for each sweep, best sharded by settlement region                               | Cells |
| **World-wide facts**<br>`SharedMemoryService`, `MacroGraphService`                                       | The AI keeps one world blackboard and one per faction. The macro graph has one version counter. The spawner and townsfolk residency maps are per process too. With several nodes a world-wide fact stops being world-wide, and a pack that a border splits gets two boards.                                                                                    | An owner for each fact; boards scoped to a region                                        | Cells |

# Seams that already help

- **Entity ids** are 64-bit snowflakes (`timestamp | node | sequence`). The node part is 8 bits, so 256 nodes
  can mint ids with no coordination. A master gets its id when it is created and keeps it across sessions.
- **Interest** is already "who holds this chunk". `ChunkSubscriptionService` keeps chunk → accounts, and
  `ChunkEntityVisibility` keeps chunk → resident entities and answers `observersOf`. A chunk cell is the
  natural unit of ownership.
- **Audiences are declared, not computed.** Each syncable component returns `SyncTargets`: `PublicInRange`,
  `OwnerOnly` or `Accounts(ids)`. Two of the three name their audience by account id, so they stay correct
  across nodes as soon as message routing exists.
- **Output has one seam.** All game output goes through `OutMessageProcessor` to `OutMessageHandler`.
  `ChannelRegistry` is its one production implementation, and only `socket/` knows Netty channels.
- **Terrain needs no sharing.** A chunk is a base plus player edits. The base is a pure function of the world
  seed, so every node can generate any chunk. Only the edits have to travel.
- **Persister snapshots** are plain data, copied out with the world to itself. They are a start for moving an
  entity between nodes, but they only carry mutable state such as position and HP. A handoff needs more.
- **One writer per World.** The tick thread owns the World, and handlers reach it through the inbox. See
  [Threads and the Tick](/docs/server/architecture/threading/).
- **Login and zone** share no database, only a token. The login server already reaches every zone node, through
  the `kicks` stream in Valkey.

# Two ways to grow

**Realm shards.** Run many separate copies of the world, one node each, with one database per realm. Players
connect straight to their realm, as they do today, so this path needs no gateway process. What is missing:

- The login server must know the realm list and hand out the right socket endpoint. It knows no zone at all
  today: its kicks go to every node through the stream.
- The login token must name its realm.
- Terrain edits must survive a restart.

The last two points are the rows marked "Both" above. This is the cheaper path.

**Spatial cells.** Run one large world across many nodes. You need every row above, plus ghost entities, a
handoff and cross-node global services. The design is on [Spatial Cells](/docs/server/architecture/spatial-cells/).

The single writer per World is done. Measure before you choose: a load test with simulated clients shows how
many players one node holds. If one node carries the players you expect, realm shards are enough.

# Order of work

Each step can ship on its own, and each one also helps a single node.

## Already in the code

- One writer per World: the tick thread, the inbox and leases.
- Inbound messages run off the Netty event loops (`AccountInbox`).
- One batch per account per tick (`TickOutbox`).
- Audiences follow chunk subscriptions (`EntityAudience`, `sendToObserversOf`).
- Player bestias are saved when their owner leaves (`PlayerBestiaEntityPersister`).
- Login tokens are single use, per process.
- A node can take a client's connection and pass it on. The node the account plays on (the sim node) keeps all
  state of the session; the other node (the gateway) only moves bytes both ways over the node link. So one
  account has one place of truth, and a second login anywhere in the cluster ends the first.
- A sim node that loses a gateway takes those players out of the world.
- A gateway that loses its sim node holds its clients: the sockets stay open, the clients show a waiting screen
  and their input is dropped. When a node simulates again, the gateway reports each held connection to it anew
  and ends the hold. The client keeps its socket and its web ticket and needs no new login. The restarted node
  kept no session, so the client selects its master again and loads the scene anew. A hold ends after
  `zone.cluster.hold-time` (3 minutes) with the connection.
- A node fences itself. Its heartbeat row is the proof that the node id is still its own. When the last written
  heartbeat is older than `zone.cluster.fence-after` (4 s), database writes wait. After ten seconds the tick stands
  still too. Both go on with the next heartbeat. A new start of the same id watches the row for 6 s before it takes it, so the
  old process stands still first. A node whose row was taken drops its writes, does not save the world, and exits.
- The table `cluster_cell` says which node simulates which cell of 2 km. A booting node claims the cells that
  have no owner: all of them on a new database, none when other nodes hold them. A node with
  `zone.cluster.simulates-world=false` claims nothing. Every node keeps the table in memory and reads it again
  when an owner changed. A new connection goes to a node that owns cells.
- Nothing moves cells between running nodes yet, so in practice the first node still simulates the whole world.
- One node speaks for what stands in a chunk: the node that owns its cell. A player near a border holds chunks
  of another node. The player's node reports each such chunk to the owner (`CHUNK_WATCH` on the node link). The
  owner takes the account as a subscriber of the chunk, like one of its own players. So its entities, props,
  structure pieces and ground overlay reach the client with no second copy on the player's node. The messages
  go back to the player's node (`CHUNK_VIEW_OUT`), which alone writes to the client.
- The owner also sends the terrain of the chunk, and counts the account as a subscriber once the payload is
  out. So payload and later patches come from one node, in order. The manifest still comes from the player's
  node.
- When an owner is lost, the player's node removes the owner's entities at the client; the terrain stays. It
  knows them because it reads the entity ids off the frames it passes on. It then tells the owner once a second
  to start over and which chunks are held, until all of it was sent. A restarted owner so shows what stands
  there now.
- A node copies its entities in the last chunk before a border to the node across it. The copy is a **ghost**:
  a real entity with the same id and a `Ghost` marker. It is in the area index, so the neighbour's entities can
  find and aim at it. No query yields it, so the neighbour does not move, heal, save or show it.
- Copied are the entities that can be hurt. An image goes out when it changed, ten times a second at most, and
  once a second when nothing changed. The neighbour drops a ghost after three silent seconds, when the owner
  says it left the band, and when the owner is lost. So a lost message or a restart needs no repair.
- A hit on a ghost is not applied. It is sent to the owner, which stages it like a hit of its own. The owner's
  wards, death and loot rules decide; the ghost shows the result with its next image. A hit sent to an owner
  that is gone is lost.
- The attacker is shown to the owner before its hit, wherever it stands, and for as long as the hit is
  remembered (five minutes). So the target turns on it and its kill counts. The master behind an attacking
  bestia is shown with it, so the owner credits and blames the master.
- A kill is counted where the bestia died: mana, corruption, den hunts, bounties and event contracts hear it
  there, once. What counts on the master itself, the quest log, hears it on the master's own node. The kill
  is carried there like a due.
- Honor across a border: the witnesses on the node of the deed decide, and what a townsperson or a town
  thinks is stored there. The change to the master's global honor is a due for the master's node. A player
  who starts a fight across a border is marked as the aggressor on its own node.
- A taunt is a status effect, so it reaches a creature on the other node as a due, and the creature turns on
  who taunted it.
- Limit: a bestia that fights across a border while its master is played on a third node earns EXP for
  itself only. Its master gets no kill and no blame.
- A one-off event about a ghost, such as a hit number, goes to the owner. The owner sends it to everyone who
  watches the entity, also to the players of the node that raised it.
- What a node does to a ghost is carried to the owner ten times a second: experience, heals, status effects
  put on or taken off, mana changes, and pushes, pulls and blinks. The owner applies it with the entity's own
  modifiers and scripts. A new kind plugs in through `OwedToOwner`.
- Nothing on a node can end a ghost. A trap does not spring for one, and destroying one only takes it out of
  that node's world until the next image.
- Capture across a border waits for the handoff: a trap that springs there stands on the other node's ground,
  so the trap has to live on that node. Until then a trap does not spring for a ghost.
- An entity that nobody plays and that walks over a border changes its node (`cluster/handoff`). Its old node
  looks ten times a second for entities on ground of another node. Such an entity leaves the old world at
  once, so two nodes never simulate it. Its image goes to the new node as a call on the link. That node
  removes the ghost, creates the entity under the same id with all its components, and raises its epoch, so a
  late write of the old node is refused.
- The old node keeps the image until the answer. It asks again when no answer comes; the new node answers
  the same a second time. After four tries, or when the link to that node drops, the entity comes back into
  the old world. A saved entity is offered only after the old node's writes about it are in the database.
- No client sees the entity vanish at the border. Who saw it on the old node keeps seeing it until the new
  node shows it. A viewer who does not hold the chunk across the border is told it left sight.
- A den and a ground fire belong to their node and are not handed over.
- The session of a player is on the node of the entity it drives. That entity takes the session over a
  border, together with whatever of the player steps over with it. A master or a bestia the player does not
  drive crosses alone. A bestia is a part of the session only on the node the session is on, and a session
  that arrives takes the bestias that waited there.
- A player can drive a bestia that lives on another node than its master. Selecting it sends the session to
  the node that simulates it (`SESSION_MOVE`); no entity moves. The old node does not know who holds the
  entity, so it asks every node, and only the holder takes the session. When none does, the session is set
  up on the old node again and the client is told that the bestia is too far away. Selecting the master
  takes the session back the same way. An account may ask for another node once a second.
- The node of the master sends a copy of the master to the node its player plays on, wherever the master
  stands. What a bestia does is judged by its master's skills, party, guild and bag, and those are read from
  that copy. A party or guild change for the master is passed on to the node that simulates it. A copy is
  never written to the database.
- Logout and leaving reach the master's node (`MASTER_ORDER`): the countdown runs on the master, and a player
  that disconnects takes the master out of the world there. When the logout is done, that node tells the
  node of the session (`PLAY_IS_OVER`). A master that no node plays for a minute leaves the world, for the
  case that this word got lost.
- The player's bestia list names every bestia the master has out, on any node. The session's node asks the
  other nodes which of them they simulate (`BESTIAS_OF_MASTER`) and waits up to 2 s. A bestia whose node
  does not answer is listed as it was last saved. The status line of a bestia goes to its owner on any node.
- A node that gives a master a bestia while the master is played elsewhere, for one a trap caught, asks the
  player's node to send the new list (`OWNED_BESTIAS_CHANGED`).
- What the session's node changes on the copy of the master goes to the node that simulates it, with the
  dues of a ghost (`GHOST_OWED`). Anything that adds up goes as the small change itself, so two nodes that
  change the same component both count: rank points, a learned recipe, a fact, a quest log entry, the work
  EXP ledger. Also: items made for the master, units taken from its bag, and skill and status points to
  spend. The master's node prices the points and saves the master. Only what the player decides itself, an
  oath to an Order, goes as a whole component.
- A session that leaves without its master carries a copy of the master, so the new node has it from the
  first moment.
- A session move has an id. A node that is asked twice sets the session up once. When the old node gets no
  answer, it takes the session back and cancels the move (`SESSION_CANCEL`), so a node whose answer was lost
  ends the session.
- Before a node loads a selected master from the database, it asks every node for it (`MASTER_HELD`). A
  master that still stands in the world of another node is played there. A master that is being saved and
  removed is answered for only once it is written.
- A node that takes over a master reads its party and guild again from the database. A change only reaches a
  master that a session plays, so a master that stood alone for some seconds may have missed one.
- A bestia is not loaded from its row while a copy of it stands on the node: the copy shows that another node
  simulates it, and the row is only as new as its last save.
- A node that plays a bestia with no copy of its master asks every node for it after 10 s; the node that has
  it sends the copy again. When no node has the master after 20 s, the play ends as after a logout and the
  player selects the master again.
- Limit: while the master's node is down, the first 20 s of what is done for the master are lost.
- The client keeps its connection and is not told to wait. The new node gets who plays which master, the
  ticket, and the chunks the client holds. It tells the node with the connection (`CLIENT_MOVED`), which
  sends the client's messages there from then on. What the client sends during the change is kept by the old
  node and sent after (`MovingSessions`).
- The old node drops the account's stream without a word to the client. The new node holds the chunks of its
  own ground already, because the client watched them. It asks the old node for the others, and that node
  sends their terrain once more.
- On the old node the session ends before the offer leaves. A trade or a card match there ends as for a
  player who went away. Party and guild members see the master go offline and come online.
- Not built yet at a border: orders for a bestia on another node than the session; a scry view, which
  closes; party share and party loot for a kill across it. A hit sent to the old node while the entity changes its node is lost. The player's node does not have
  the owner's terrain edits for its own use, for example for a walk across the border.
- Each node tells its neighbours where its players stand, for every player within 1 km of the neighbour's
  ground: on a change, and once a second without one. A den, the wildlife, the townsfolk and the detail of an
  AI count these players like their own. A node that hears nothing for 3 s forgets them.
- A den raises its creatures on its own node's ground only. A den creature that walks over a border leaves
  its den's count, and the den may raise another. On the other node it is a stray: it is taken out when no
  player is within 220 m for a minute. One that comes home takes a free place in its den, or stays a stray.
- Not built yet for dens and paths at a border: a den does not hear of a creature that dies on the other
  node; a path search across a border reads the terrain as this node last knew it, without the owner's
  later edits. World events and the enter-home check still see the players of their own node only.
- A change of a live bag reaches the node that simulates the bag. The database moves first, as on one node.
  The node that knows the entity as a ghost sends the patch to its owner; a node that does not know it sends
  the patch to every peer, and only the owner acts. A lost patch is seen at the next login.
- Two players trade across a border. The node of the player who asks hosts the trade and reads the partner
  from its ghost. The partner's node says whether the partner is free, ties the account to the trade and sends
  on what its player does. The trade id carries the hosting node. A trade ends when either player changes its
  node, and when the partner's ghost is gone. Bestias are not traded across nodes.
- A street stall pays its seller's live bag by the bag patch. At boot a node sends home only the stock of its
  own stalls. The auction house pays the other side by post and needs no patch.
- Not tested yet: a buyer at a stall that stands on another node.
- Not built yet for trade: player auction houses, trade links and trade offers are lists in the memory of one
  node. Trade has no cluster-wide claim in the database: the claim lives on the node the player plays on.
- Each node tells every other node which accounts play on it, and which master each plays: a change within
  200 ms, the whole list every 5 s. It travels over the node link, so it needs no Valkey. A node that is
  silent for 15 s loses its players on the others.
- A message for an account that plays on another node goes to that node, which passes it to the socket.
- Party and guild reach members on any node: party health and mana, both beacons, party and guild chat, and
  whispers. "Is this player there" asks all nodes; the entity itself is still only on its own node.
- A change of a party or guild sets the membership on each member's master on the node that plays it. A party
  roster asks each member's node for place and vitals. An invitation lives on the node that made it; the
  answer on another node takes it out of there.
- Groups near a border: a party member played on another node shares a kill's EXP and takes loot turns while
  its master is a ghost here, so within the ghost band. Its EXP is owed to its node. Party and guild skills
  reach such mates too; status, heal and mana go to their node as dues. Guild beacons are sent again when a
  member comes online on any node.
- Limits for groups: a member further from the border than the ghost band does not count as near. A guild
  member who plays a bestia on another node than its master has no beacon position.
- Homes for new masters: flood water is known only to the node that simulates the ground. That node tells
  the others every thirty seconds whether its homes are dry.
- A Stronghold's treasure drop is made by the node that simulates its seed.
- The shade of a vengeance oath is raised by the node that simulates its field.
- Some registries are read whole into memory by every node at boot. A node that changes one writes the row
  and tells the other nodes over the node link; they take the change into memory on their tick. This covers
  rumours, local honor, townsfolk deaths, heirlooms, relics, treasure maps and dug caches, player auction
  houses, trade agreements and their open offers, named places, town works, known route blockages and newly
  written texts.
- A node hears each change once and in order, also over a break of the link. The teller numbers its news per
  node and keeps them until the node confirms them. Twice a second each node confirms what it heard, and
  sends again what is unconfirmed for longer than 1.5 s.
- A node that starts later hears nothing of before: it reads the rows at boot. A node that was cut off for
  more than 50,000 changes is told so when it is back, and stops. Its next start reads the rows.
- A rumour id is a small conversation topic number, so it is still counted per node. Each node counts on from
  the ids it hears, but two nodes that post in the same moment can pick the same id.
- A town's ledger and treasury are kept by the node that owns the ground at the town's centre. Only that
  node steps the town and saves its rows. After each save it tells the others, which hold a copy to read
  prices from.
- Coin or goods that move at a town on another node are shown there at once and sent to the keeper as a
  difference. The keeper books it.
- When the ground at a town's centre moves to another node, the giving node saves the town's books first.
  The new keeper goes on from its copy and reads no row.
- The daily balancing of all treasuries runs on one node, under the directing lease. It sets its own towns
  and sends a difference to every other town. The day it balanced through is told to all nodes, so a node
  that takes over the lease does not balance a day twice.
- The world reserve is saved as a difference by every node. A node learns the other nodes' changes only with
  its own next save, so its view of the reserve can lag.
- What a master did for a world event is told to every node, because one node saves the ledger.
- A town's fall is told as a fact. What follows from it (the rumour, the new home of its masters) is done
  once, by the node that saw it fall.
- Still open: which homes are on offer is judged by every node from its own copy of the ground. Stronghold
  dues and attack windows still run on every node.
- The api-server asks the node its directory names for an account. The directory is up to ten seconds behind
  a handover, so a zone node that gets a question for an account that plays on another node passes it on
  over the node link and returns that node's answer. If the other node does not answer, the reply is "busy".
- For an account that is not in the world, the api-server reads which nodes are up. It asks the node the
  account last played on, else the configured node, else any node that is up. When the chosen node does not
  listen, it asks one other node.
- A question about a thing in the world of an account that is not playing (a bestia left at work, a station)
  is answered right only by the node that simulates the thing. This is not routed yet.
- Map markers: each node tells the others its layers, so every node holds all markers. The holder of the
  marker lease counts the revision and sends the marker events. The others follow the revision it tells. When
  the lease moves, the count jumps, and the api-server reads all markers again.
- The mana field and the corruption each have one keeper: the node that directs the world. Mana creeps over
  the whole world, so the field is not split by cell. The keeper lets the field move and saves it. Every other
  node holds a copy, takes the keeper's tiles (mana once a minute, corruption every half minute) and tells the
  keeper what its own play changed. When another node takes over the directing, it goes on from its copy.
- What a field causes at a place is done by the node that owns the ground: a tier change tells the town and
  raises the omen there, and each node raises the Withering's crystals, kills the plants and saves the wards
  of its own ground. The directing node only decides where crystals stand.
- The world's end is decided by the directing node. Every other node reads the window and the end from the
  database every ten seconds: it announces the countdown, plays the final sequence, sends its players away and
  stops. A node on whose ground the Avatar falls wins the Last Stand itself.
- A node that boots into an ended world waits until no other node still runs it. Only then the new world is
  born. A node that started again is not waited for: it stands at the boot lock and loads the new world.
- World events and doom threats are still decided by one node, the directing node. Their creatures live on
  whichever node owns the ground they stand on. Every node tells the others once a second which event creatures
  it simulates (the creature census). An event asks the census whether its creature lives and where it is. A
  creature on a node that is away counts as alive, so an event never pays for it by mistake.
- The directing node changes another node's world by orders: destroy a creature, send it to a place, raze a
  town, break a seal. An order goes to the node that simulates the creature or owns the ground. It is sent
  again until that node answers, for two minutes, and the receiver remembers it, so it happens once.
- A rift runs on the node that owns its ground: the gate, the waves, the crystals and the pull on the mana.
  The rift, ward and seal stone registries are told to every node, so the directing node can form or end a
  rift anywhere. A ward draws mana on one node only.
- The Destroyer and the Harbinger cross the ground of several nodes. The directing node finds them through the
  census, also after its own restart, so it never raises a second one. Their fall is told to every node.
- The director counts the masters of all nodes for the players of a province and for who holds an event's
  ground. Each node tells where its masters stand every five seconds.
- Limits: an order is lost when the directing node stops before it was answered. A creature on a node that
  never comes back stays "alive" for its event until the event's own time is up.
- A move group goes to another running node by `CellMove`. The giving node stops simulating the cells and
  writes what stood in them. Then the cell table names the other node, which is the moment the move is done.
  The other node loads the cells and answers, and only then the giving node reads the table and hands its
  players on that ground over. A node that missed the call finds its new cells at its next heartbeat. If the
  writes take longer than a minute, nothing is given and the node loads the cells again.
- The balancer is off by default. Every node tells how much of its tick budget it uses. The node with the
  balancing lease looks once a minute. When the same two nodes stood out for three looks (the busiest above
  60 % of its budget and 25 points above the idlest), the busiest gives one move group: the largest that fits
  half the gap, next to the other node's ground when there is one. Then nothing moves for ten minutes. A node
  with more than 80 % of its heap in use gets no ground.
- The text job runs on every node at once. A node claims a text row before it asks its model
  (`FOR UPDATE SKIP LOCKED`). A claim that is not finished in 30 minutes waits again. The time spent is added
  in the database, so one budget holds for all nodes. A cluster node writes after its boot, beside the game,
  so it does not hold the boot lock for hours. Each node needs the memory for its model then.
- Each cell has a move group. Cells under one town, one world boss (its lair and its territory, each with 150 m
  round it) or the grounds of one Stronghold share a group, and a group changes its node only as a whole. The
  groups are written at boot; ground that appears later, such as a new player town, joins at the next boot or
  before the next move.
- Zone nodes post a notice to Valkey: address, load, and who plays there. The login server returns the address
  of the account's last node, else of the emptiest one. It is a hint: without it the client uses its own address.
- The client reconnects by itself when the socket drops without a reason from the zone. It gets a new token
  from its stored session and enters the world again as the same master.
- The release bundle has `compose.cluster.yaml` (first host) and `compose.node.yaml` (each further host).
  Database, Valkey and the node link listen on a private address only. A further host simulates ground;
  `NODE_SIMULATES_WORLD=false` makes it a gateway only.

## Both paths

1. Put a zone claim in the login token, check single use in one place, and sign with an asymmetric key.
2. Persist terrain edits in a durable store.
3. Run a load test with simulated clients, and choose.

## Realm shards

1. Give the login server a realm list with the socket endpoint of each realm.
2. Run one database per realm.

## Spatial cells

1. Keep every position inside the world and give each place one cell (`ChunkCoords.insideWorld`, `CellGrid`).
   Built. A wrapping distance and interest grid wait until something can cross the ocean.
2. Move the last radius sender, `BestiaTrapSystem`, to `sendToObserversOf`, and delete the radius path. Then
   encode entity updates once per audience, as chunk data already is.
3. Make healing an intent, like damage. `Heal`, restorative items and regeneration still write `Health`
   directly, and a remote caster must be able to heal through a message.
4. Add `World.evict` beside `destroy`, and a negative term on `Query`.
5. Give `ChunkStreamSystem` an explicit anchor source. It finds the anchor with a local query today.
6. Write the full-entity codec for the handoff, with a boot check that covers every component type.
7. Check `zone.shard-id` at boot. Then lease node ids.
8. Give each global sweep and each world-wide fact an owner. Move party, chat, trade and economy onto a bus.
9. Build the gateway role, the direct node-to-node link and the directory. Then ghosts, then the handoff.
   The link is built (`cluster/link`). Each node opens one TCP connection per peer and per stream (replication,
   relay, calls) and accepts the same from every peer. Peers come from the `cluster_node` table. A node must
   prove the shared `zone.cluster.link.secret`, and an older start of a node is refused once a newer one is
   known. The link stores nothing: a message to a peer that is away is lost, and the sender decides what that
   means. The link port is not encrypted, so only the other nodes may reach it. A single node keeps the link off.
