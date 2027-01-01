---
weight: 342
title: Movement & Pathfinding
description: How a move request becomes a path, how MoveSystem walks it tick by tick, how positions reach the client, and the local and macro tiers of pathfinding with the region grid between them.
---

Every walking entity, a player's master, a bestia or an NPC, moves the same way: it gets a `Path` of waypoints and
`MoveSystem` walks it. What differs is who plans the path. The code lives in `servers/zone-server/.../movement/`,
`navigation/`, `control/` and `travel/`. Journeys across the world are on their own page,
[Long-Distance Travel](/docs/server/npcs/long-distance-travel/).

# From a click to a path

The client sends `MoveEntityCMSG` with waypoints for one of the player's own entities, not only the one being driven.
`MoveEntityHandler` cancels a logout, a cast or an attack, refuses the dead, and sends the entity on a journey through
the waypoints (or stops it).

The server owns every step. The client predicts its own click so the entity moves at once; `ClientLeg` takes those
first steps toward the first waypoint as they are, as far as each one is walkable, and the journey plans only what lies
past them. Planning the first leg anew would answer with a different, equally good walk that the client ignores.

Move requests are rate limited per account (`world.move-requests-per-second: 10`, burst 20), because every accepted
request broadcasts a path to everyone in range.

# Walking

The components, in `movement/ecs/`:

| Component        | What it is                                                                                   |
| ---------------- | -------------------------------------------------------------------------------------------- |
| `Position`       | Where the entity stands, in whole voxels                                                     |
| `Path`           | The waypoints still to walk; sent when it changes, and its removal is the stop message        |
| `Speed`          | How fast it walks                                                                            |
| `Facing`         | Which way it looks                                                                           |
| `Ungrounded`     | Its height is a guess: it is not on the terrain yet. Comes with every new `Position`         |
| `CoarseMovement` | Moves only every few ticks; for walkers nobody can see                                       |
| `Teleporting`    | It stands still while it vanishes, then `TeleportSystem` puts it down elsewhere             |

`MoveSystem` advances each entity along its path and charges each step the ground it actually covers: a diagonal step
is √2 m and takes √2 times as long. The pathfinder's cost model (`LocalWalkGraph`) charges the same, and the client
walks with the same arithmetic.

**What the client is told.** A `Path` is sent when it changes, not while it is walked: the client follows the
waypoints itself. A step along the path goes through `Position.stepTo`, which does not mark the position for sync;
`MoveSystem` publishes the position once every eight steps as insurance against a lost message or a stall. The removal
of a `Path` is the stop notification. Only one of the places that remove a path is a walk finishing; combat, sleep,
death, a client stop and a GM teleport cut it short, and none of them changes `Position`.

**The ground.** `GroundHeight` asks the chunk service where the ground is, so movement puts an entity on it instead of
trusting the height it was told. Only the tick thread may ask. A position made off the tick (a new master, a script,
a row loaded from the database) is a guess as long as `Ungrounded` is set; a guess too low puts the entity inside solid rock,
which on the client looks exactly like terrain failing to load.

**Forced movement.** A dash, a leap or a knockback (`ForcedMovement`) moves the entity at once in a straight line, tile
by tile, so a wall or a cliff stops it where a walker would stop.

Walking also leaves marks: `GroundTrample` wears the ground and lays footprints, which the client lays too (see
[World Detail](/docs/client/world/world-detail/#marks-on-the-ground)). `OffRoad` tracks ground no one made, for the
Trailblazer skill.

# Pathfinding

`NavigationService` is where an NPC asks how to get somewhere. Two tiers answer, depending on the distance:

- **Local**, for anything within sight: real columns, accurate to the tile. Wandering, closing on a target and backing
  off all live here.
- **Macro**, for anything further: a route over the world's node graph, filtered and weighted for the creature, whose
  legs are refined into tiles one at a time as the traveller reaches them.

A tile-accurate search across a continent would expand millions of columns, and a graph whose nodes are kilometres apart
cannot say which side of a boulder to pass. Neither tier can do the other's job.

## The local tier

`LocalPathfindingService` runs A* over `LocalWalkGraph`. No grid is built: the neighbours of a column are its eight
adjacent columns, and whether each is walkable is asked of `LocalWalkQuery` at that moment, against the merged voxels,
so a wall built a minute ago is a wall (see [Structure Collision](/docs/server/world/structure-collision/)). A search is
bounded by a node limit, which stops an unreachable goal, and by a box, which stops a reachable goal from being reached
the long way round.

Two budgets keep it affordable:

- Ground that is not resident counts as impassable, instead of decoding half a megabyte to find out.
- `navigation.local-expansions-per-tick` (4096) caps how many columns the searches of one tick expand, for all NPCs
  together. Columns rather than searches, because a walk over open ground needs a dozen and an unreachable goal two
  thousand. A refused search costs nothing: the NPC keeps walking what it had and asks again next tick.

## The macro tier

Worldgen generates a navigation graph of places and routes. `RuntimeNavGraph` converts it once, at world load, into
voxel coordinates. It is immutable; `MacroGraphService` keeps an overlay of edges that are currently blocked, for
example by a destroyed bridge. A voxel edit costs a set lookup and maybe one queued edge, never a rebuild, and
`MacroGraphMaintenanceSystem` works the queue.

A creature's `MovementProfile` (`MovementCapability` names it; absent means the default) says what it can do and what it
prefers. An edge that demands a capability the creature lacks is unusable; a merchant discounts roads and a wild animal
marks them up. One graph serves every creature.

## The region grid between them

`RegionGrid` cuts the world into 32 m cells, each with its ground height and whether it is water, too steep to walk,
or on a road. A journey's way is laid over it: a step costs what walking it costs, uphill dearer, a road a little
cheaper, a shore or a ford dearer. So a way keeps to valleys and roads, which the macro graph, blind to a lake between
two of its nodes, cannot see. The grid is built a block at a time, the first time a way is asked through it, and kept.

See [Long-Distance Travel](/docs/server/npcs/long-distance-travel/) for how journeys use all three, and
[Artificial Intelligence](/docs/server/npcs/ai/) for how many searches the NPCs can afford.
