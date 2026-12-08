---
weight: 310
title: Boot Flow & Menus
description: The way from the main menu into the game world - Main, Master Select, Create New Master, Connection Lost, Settings - and the in-game ESC menu.
aliases:
  - /docs/client/scenes-and-menus/
---

Before the world there are a handful of menu scenes under `Menu/`. Every change between them goes through
`SceneManager` (see [App Structure](/docs/client/architecture/app-structure/#scenemanager-scene-transitions)), and
the sign-in they start is on [Sign-in](/docs/client/architecture/sign-in/).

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
[sign-in handshake](/docs/client/architecture/sign-in/): with a stored session it resumes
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
[Networking → Disconnects](/docs/client/architecture/networking#disconnects) for exactly what triggers it and
how it's distinguished from an intentional logout. Displays an error string keyed off
`ConnectionManager.last_connection_error` (`ZONE_CONNECTION_LOST`, or `PROTOCOL_MISMATCH` when the zone
refused this client's version); confirming returns to `Main.tscn`.

## Menu/Settings

Reachable from Main. It shows `SettingsPanel` (`Menu/Settings/settings_panel.gd`), the same panel the in-game ESC
menu opens, built in code, with the tabs Audio, Video and Keys. Every change applies at once and is saved
to `user://settings.json` when the player lets go of a slider or flips a switch.

## Once in the game

`Game/Game.tscn` hosts gameplay — see [Entities](/docs/client/world/entities),
[Terrain](/docs/client/world/terrain), [Mouse & Camera](/docs/client/ui/mouse-and-camera) and
[HUD & Windows](/docs/client/ui/hud-and-windows). The in-game ESC menu (confusingly named `Options` in the
source, `Game/UI/Options/options.gd`) offers Continue / Settings / Master Select / Disconnect / Exit, the last three
funneled through a cancellable, server-confirmed logout countdown
(`ConnectionManager.request_logout()`/`cancel_logout()`, completing on the owned master's
`VanishEntitySMSG`).
