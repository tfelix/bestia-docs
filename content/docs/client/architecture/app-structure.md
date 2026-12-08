---
weight: 110
title: App Structure
description: How the client's code is organised - the four autoloads, how other nodes find each other, SceneManager's transitions and loading screen, and the Resource + DB pattern for static game data.
---

The client is one Godot project with GDScript and C# side by side (see the [Overview](/docs/client/overview/)). This
page covers what every part of it relies on: the few global singletons, the way everything else is wired, how scenes
change, and how static game data is looked up by id.

# Autoload singletons

Four autoloads are registered project-wide (`project.godot`), available from any script by bare global
name. They are the ones that have to outlive every scene; everything else is deliberately not an autoload:

| Singleton           | File                                   | Responsibility                                                                                                   |
| ------------------- | -------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| `SceneManager`      | `Manager/scene_manager.gd`             | Scene transitions behind `SceneFade` and the `LoadingScreen`, threaded loads, blocking transitions              |
| `ConnectionManager` | `Manager/ConnectionManager.tscn`       | Owns the network layer and the sign-in — see [Networking](/docs/client/architecture/networking)                              |
| `DialogManager`     | `Manager/dialog_manager.gd`            | Queues dialogs, server-pushed and client-only, until a UI that can show one has registered                       |
| `AudioManager`      | `Manager/AudioManager/AudioManager.gd` | The audio buses, their volumes and the music, which carry on across menus and the world                          |

Two former autoloads are now reached differently:

- **`SettingsManager`** (`Settings/settings_manager.gd`) is a lazy singleton like `ItemDB` and `AttackDB`:
  `SettingsManager.get_instance()` loads `ClientSettings` (shipped defaults, the player's
  `user://settings.json` on top) on first use. `SettingsManager.VERSION` is the client build identity sent in
  the handshake.
- **`MouseManager`** (`Game/Mouse/mouse_manager.gd`) is a node inside `Game/Game.tscn`, because the selection
  and what the cursor is over stop meaning anything once the world is gone. Callers reach it with
  `MouseManager.get_instance()`, the same way they reach `EntityManager`.

There is deliberately **no** `GameManager` autoload — the game world itself is a plain scene
(`Game/Game.tscn`), loaded like any other, not a global singleton. A new piece of state belongs in a node of
that scene first; see the `godot-scene-wiring` skill in the monorepo for how such nodes are wired.

# SceneManager: scene transitions

Every scene change funnels through `SceneManager.goto_scene(path)`, which:

1. Fades out with `Menu/SceneFade/SceneFade.tscn`.
2. Loads the target scene asynchronously via `ResourceLoader.load_threaded_request`.
3. Swaps it in and fades back.

The **loading screen** (`Menu/LoadingScreen/LoadingScreen.tscn`) is separate from the fade and outlives the swap
it covers: `show_loading(caption)` raises it for a wait of unknown length, `set_loading_progress(value, caption)`
gives it a figure, and `hide_loading()` takes it down and emits `loading_finished`. Entering the world is the
main user: a world-load watch in `ConnectionManager` keeps the screen up until the terrain around the player has
arrived, so the player never sees a half-built world. Anything that would interrupt the player, such as a
dialog, checks `is_loading_screen_up()` and waits for `loading_finished`.

It also supports a **blocking** mode: `goto_scene(path, true)` starts the transition but holds on
the loading screen until something else calls `unblock_transition()`. This is the mechanism that
makes Master Select wait for the zone-server authentication handshake — the scene load finishes
long before `AuthenticationSuccess` arrives, so `ConnectionManager` explicitly holds it open:

```gdscript
# connection_manager.gd — _accept_login_token() starts a *blocking* transition...
SceneManager.goto_scene("res://Menu/MasterSelect/MasterSelect.tscn", true)
SceneManager.show_loading("Signing in...")
_socket.ConnectToServer()

# ...and only once AuthenticationSuccess arrives does it release the scene:
func _on_bnet_socket_message_received(message: Object) -> void:
    if message is AuthenticationSuccess:
        _connection_state = ConnectionState.CONNECTED_AUTHED
        SceneManager.unblock_transition()
```

Without this, a player would land on Master Select before the socket had finished authenticating
and any request they made (e.g. listing their masters) would have nothing to talk to yet.

# Static game data: the Resource + DB pattern

Three separate systems reuse the same shape for static, per-id game data that's authored as
`.tres` files and looked up at runtime by an id that matches the server's data:

| Data           | Resource class       | DB singleton                | Directory         | Keyed by    |
| -------------- | -------------------- | --------------------------- | ----------------- | ----------- |
| Items          | `item_resource.gd`   | `ItemDB` (`item_db.gd`)     | `Game/Item/DB/`   | `item_id`   |
| Attacks/Skills | `attack_resource.gd` | `AttackDB` (`attack_db.gd`) | `Game/Attack/DB/` | `skill_id`  |
| Bestia species | `bestia_resource.gd` | `BestiaDB` (`bestia_db.gd`) | `Game/Bestia/DB/` | `bestia_id` |

Each `*DB` singleton directory-scans its folder once, caches every `Resource` by id, and hands
back "unknown id" gracefully (logging, not crashing) when a server message references something
the client's `.tres` files haven't caught up with yet — since these files are hand-authored or
synced separately from the server's source of truth and can drift.

`ItemResource` additionally carries `name_key`/`description_key` — localization lookup keys
resolved via `tr(...)` against `Localization/items.csv`, not stored as literal text (the same
mechanism `AttackResource.description_key` uses against `Localization/skills.csv`). It also
supports an optional `item_script` (a custom `ItemUse` subclass, `item_use.gd`) for scripted item
behavior like a targeted potion, which routes through `MouseManager`'s item-targeting mode instead
of firing immediately — see [Mouse & Camera](/docs/client/ui/mouse-and-camera).

Live inventory _state_ (what a player actually owns) is not part of this pattern — it's runtime
data owned by `Game/UI/Inventory/inventory.gd` (see [HUD & Windows](/docs/client/ui/hud-and-windows)),
built from `InventoryComponentSMSG` and cross-referenced against `ItemDB` only for the static
parts (icon, name, description).
