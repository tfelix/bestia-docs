---
weight: 322
title: Dialogs & Conversations
description: The DialogManager queue, server-pushed and client-only dialogs, how their text is built from translation keys, and how an NPC conversation is shown and answered.
---

A dialog is a box low in the middle of the screen: who speaks, a block of text, and a button to read on or answers to
choose from. Messages from the server, primers the client shows by itself and conversations with NPCs all use the same
box and the same queue.

# The queue

`DialogManager` (`Manager/dialog_manager.gd`) is an autoload because a `DialogSMSG` can arrive before the game UI
exists: the server sends a dialog as soon as it has something to say. The manager collects every `DialogSMSG` through
`ConnectionManager.on` and holds them until a presenter can show one.

- Dialogs are shown **one at a time**, because the presenter is a single window.
- The queue also holds while the loading screen is up (`SceneManager.is_loading_screen_up`) and drains on
  `SceneManager.loading_finished`, so a dialog does not pop up over the loading art.
- A dialog is account-scoped. Its source entity is only used to show who speaks.

`MessageDialog` (`Game/UI/Dialog/message_dialog.gd`) is the presenter. It registers itself with the manager and only
ever deals with the dialog on screen. It is not modal: the rest of the screen, including the bug report button, stays
usable while it is open.

# Text comes from keys

The server never sends dialog text. A `DialogSMSG` carries a dialog id and typed placeholder values, and the client
builds the sentence:

- `DialogContent` (`dialog_content.gd`) reduces every dialog to a text key, an optional title key, placeholder values
  and, for a conversation, options. Server-pushed and client-only dialogs look the same from here on.
- `DialogText` (`dialog_text.gd`) resolves the key in `Localization/dialogs.csv` (`DIALOG_<id>_TEXT`) and fills each
  `{placeholder}` from the values.

Translation happens when the dialog is shown, not when it arrives, so a language change while a dialog waits in the
queue still shows the new language.

`DialogText` treats a translated string as a template. New player-facing text should follow it, instead of gluing a
translated word into an English sentence in code.

The server's dialog ids live in `servers/zone-server/src/main/resources/dialogs.yml`. `./gradlew :zone-server:checkDialogDb`
checks that every id has its row in `dialogs.csv`, and `syncDialogDb` adds stubs for missing ones (see
[Localization](/docs/client/architecture/localization/)).

# Client-only dialogs

Static information that needs nothing from the server (what a skill unlocks, how a screen works) is not a wire
message. `DialogManager.show_local(key)` queues a dialog built from a key in the same `dialogs.csv`.
`show_local_once(key)` does the same but remembers per master that it was shown, for a primer that should be read
only once; `forget_local(key)` lets it show again. Nothing in the client calls either yet; the
[tutorial hints](/docs/client/ui/tutorial-hints/) have their own panel and only wait while a dialog is showing.

# Conversations

Talking to an NPC opens a conversation (see [Dialog & NPC Conversation](/docs/server/npcs/dialog/) for the server
side). `conversation_presenter.gd`, a node in `UI.tscn`, turns a conversation from the server into a `DialogContent`
whose options are not empty, and a clicked option into an answer. In `MessageDialog` the options become buttons and
the continue button disappears, because a conversation is answered by choosing.

The server keeps no conversation state. An option id is a topic id, so a late click simply resolves to whatever that
topic resolves to now.
