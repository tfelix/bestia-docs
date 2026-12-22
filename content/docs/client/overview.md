---
weight: 10
title: Overview
description: Technical overview of the Godot based game client — tech stack, architecture, and a map of its subsystems.
---

The client is a [Godot Engine](https://godotengine.org) (4.7, Forward+ renderer) project using
**both GDScript and C# (Mono)** in the same codebase, split cleanly by concern:

- **GDScript** owns UI, menus, scene/game-state orchestration, and most gameplay glue — anything
  that benefits from Godot's fast edit-reload cycle.
- **C#** owns the two performance- and correctness-critical layers: the network/protobuf stack
  and the voxel terrain engine.

Both sides interoperate natively through Godot's own scene tree, signals and `[GlobalClass]`
exports — there is no external interop shim. See [Networking](/docs/client/architecture/networking) for a
concrete example of a GDScript autoload driving a C# node.

The client talks to three independent backend services (see the
[server overview](/docs/server/overview/) for their side of this):

```mermaid
graph LR
  subgraph Client [clients/godot - Godot]
    UI[GDScript: UI / Menus / Scene flow]
    NET[C#: BnetSocket + protobuf wrappers]
    TERR[C#: Voxel chunk streaming + meshing]
    UI <--> NET
    UI <--> TERR
  end

  LOGIN[login-server<br/>REST, passkeys, issues JWT]
  ZONE[zone-server<br/>Netty TCP socket, ECS, protobuf Envelope]
  API[api-server<br/>REST: map tiles, emblems]
  B[System browser]

  NET -- "HTTPS /api/v1/auth/game/..." --> LOGIN
  NET -. "opens the passkey page" .-> B
  B --> LOGIN
  NET <-- "TCP, length-prefixed Envelope frames" --> ZONE
  UI -- "HTTP, with the zone's ticket" --> API
```

`login-server` is contacted when the player signs in: the first time through a passkey in the system browser,
afterwards with a stored refresh token. It hands out the signed JWT the zone accepts.
`zone-server` is the actual game: entity state, movement, combat, inventory, chat and terrain all
flow over the same TCP socket as typed protobuf messages. `api-server` serves the map tiles and guild
emblems over HTTP.

To build and run the client against a local server, follow the [Quickstart](/docs/quickstart/).

# Subsystems

**[Architecture](/docs/client/architecture/)** — what every part of the client relies on.

- [App Structure](/docs/client/architecture/app-structure/): the four autoloads, how other nodes are wired, `SceneManager`'s transitions and loading screen, and the `Resource` + `*DB` pattern for items, attacks and bestia species
- [Networking](/docs/client/architecture/networking/): the `Envelope` wire format, `BnetSocket`, the CMSG/SMSG wrappers, `ConnectionManager`, liveness and disconnects
- [Sign-in](/docs/client/architecture/sign-in/): the passkey in the system browser, the stored session, and the socket handshake
- [Audio](/docs/client/architecture/audio/): the buses and volumes, the music library, and the music director
- [Localization](/docs/client/architecture/localization/): the CSV tables, the `.translation` files, and the tasks that fill the English column
- [Development Scenes](/docs/client/architecture/dev-scenes/): the harnesses under `Dev/` and the render debug panel

**[World & Rendering](/docs/client/world/)** — how the world appears on screen.

- [Entities](/docs/client/world/entities/): server entities as Godot nodes, movement prediction and long walks, Master vs. Bestia
- [Terrain](/docs/client/world/terrain/): voxel chunk streaming, decoding, meshing and colliders
- [World Detail](/docs/client/world/world-detail/): ground marks and fire, grass, trees and other props, water and shore, buildings
- [Entity Effects](/docs/client/world/entity-effects/): the uber material, `EntityFx`, and the health and cast bars
- [Skill Effects](/docs/client/world/skill-effects/): what a cast looks like, its shapes and palettes, and the harness
- [Render Budget](/docs/client/world/render-budget/): triangle and draw call budgets for new art, and optimizations for later
- [Environment](/docs/client/world/environment/): the world clock, sun, moon and sky, weather, precipitation, lightning and cloud shadows

**[UI & Input](/docs/client/ui/)** — everything the player clicks.

- [Boot Flow & Menus](/docs/client/ui/menus/): from the main menu through Master Select into the world, and the ESC menu
- [HUD & Windows](/docs/client/ui/hud-and-windows/): every HUD widget and window under `Game/UI`, and the `WidgetWindow` pattern
- [Dialogs & Conversations](/docs/client/ui/dialogs/): the dialog queue, text from translation keys, and NPC conversations
- [Map](/docs/client/ui/map/): the minimap and full map, tiles from the api-server, marks and the notebook
- [Mouse & Camera](/docs/client/ui/mouse-and-camera/): the mouse state machine (move, attack, loot, targeting) and the orbit camera
- [Shortcuts](/docs/client/ui/shortcuts/): the hotbar and its saved slots
- [Tutorial Hints](/docs/client/ui/tutorial-hints/): short hints that point at the right button at the right moment

# Known rough edges

A few areas are intentionally incomplete or provisional — worth knowing before you go looking for
something that isn't there yet:

- The client pings the zone every 10 s so the zone can detect a dead client. It uses the pong only to
  measure latency, not to detect a dead server: it notices a lost connection only when the TCP stream
  errors or closes.
- The world has almost no sound effects yet; see [Audio](/docs/client/architecture/audio/).
