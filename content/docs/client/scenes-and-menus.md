---
weight: 200
title: Scenes & Menus
description: Autoload singletons, the SceneManager transition mechanism, and the boot flow from the main menu into the game world.
---

# Autoload singletons

Four autoloads are registered project-wide (`project.godot`), available from any script by bare global
name. They are the ones that have to outlive every scene; everything else is deliberately not an autoload:

| Singleton           | File                                   | Responsibility                                                                                                   |
| ------------------- | -------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| `SceneManager`      | `Manager/scene_manager.gd`             | Scene transitions behind `SceneFade` and the `LoadingScreen`, threaded loads, blocking transitions              |
| `ConnectionManager` | `Manager/ConnectionManager.tscn`       | Owns the network layer and the sign-in — see [Networking](/docs/client/networking)                              |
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

# Boot flow

```mermaid
stateDiagram-v2
  [*] --> Main
  Main --> MasterSelect: Sign in → token → socket authenticated
  MasterSelect --> Game: existing master selected
  MasterSelect --> CreateNewMaster: empty slot selected
  CreateNewMaster --> MasterSelect: master created / cancelled
  Game --> MasterSelect: "Master Select" from ESC menu
  Game --> Main: disconnect / logout confirmed
  MasterSelect --> ConnectionLost: socket drops
  Game --> ConnectionLost: socket drops
  ConnectionLost --> Main: confirm
  Main --> Settings: Settings button
  Settings --> Main: Back
```

## Menu/Main — main menu

`main.gd`'s `_ready()` applies the display settings, defensively calls
`ConnectionManager.disconnect_from_server()` and resets the buttons, so returning here, e.g. after a
disconnect, always starts from a clean state. **Sign in** starts the
[sign-in handshake](/docs/client/networking#sign-in--jwt--socket-auth-handshake): with a stored session it resumes
without the browser, otherwise it opens the passkey page in the system browser and offers **Cancel sign-in** while
it waits. A failed passkey sign-in stays on the main menu and shows the reason. **Sign out** forgets the stored
session on this computer.

```gdscript
func _on_login_button_pressed() -> void:
    _set_buttons_disabled(true)
    if ConnectionManager.has_stored_session():
        ConnectionManager.resume_session()
    else:
        ConnectionManager.login_with_passkey()
```

## Menu/MasterSelect — choose or create a character

Loaded blocking (see above), so by the time its `_ready()` runs the socket is authenticated.
It calls `ConnectionManager.list_bestia_master()`, which round-trips a request and renders the
result: one `MasterInfo` slot per existing master, `EmptyMasterSlot` for the remaining slots.

- Clicking an existing master → `ConnectionManager.select_bestia_master()` →
  `SceneManager.goto_scene("Game/Game.tscn")`.
- Clicking an empty slot → `SceneManager.goto_scene(CreateNewMaster.tscn)`.

## Menu/CreateNewMaster

Submits `ConnectionManager.create_master(...)` and listens for `operation_success`/
`operation_error`, the shared result messages every request answers with. On success (`OP_SUCCESS_MASTER_CREATED`) it returns to Master Select; Cancel
does the same without submitting.

## Menu/ConnectionLost

Shown whenever the socket drops unexpectedly — see
[Networking → Disconnects](/docs/client/networking#disconnects) for exactly what triggers it and
how it's distinguished from an intentional logout. Displays an error string keyed off
`ConnectionManager.last_connection_error` (`ZONE_CONNECTION_LOST`, or `PROTOCOL_MISMATCH` when the zone
refused this client's version); confirming returns to `Main.tscn`.

## Menu/Settings

Reachable from Main. It shows `SettingsPanel` (`Menu/Settings/settings_panel.gd`), the same panel the in-game ESC
menu opens, built in code, with the tabs Audio, Video and Keys. Every change applies at once and is saved
to `user://settings.json` when the player lets go of a slider or flips a switch.

## Once in the game

`Game/Game.tscn` hosts gameplay — see [Entity Sync](/docs/client/entity-sync),
[World & Terrain](/docs/client/world-terrain), [Interaction](/docs/client/interaction) and
[UI Overview](/docs/client/ui-overview). The in-game ESC menu (confusingly named `Options` in the
source, `Game/UI/Options/options.gd`) offers Continue / Settings / Master Select / Disconnect / Exit, the last three
funneled through a cancellable, server-confirmed logout countdown
(`ConnectionManager.request_logout()`/`cancel_logout()`, completing on the owned master's
`VanishEntitySMSG`).
