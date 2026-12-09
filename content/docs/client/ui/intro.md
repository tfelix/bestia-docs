---
weight: 360
title: Intro
description: The scripted, offline prologue that plays before character creation and teaches the controls.
---

The **intro** is a short scripted prologue. The player wakes up in a small home, helps their partner Dörthe, and is
torn into the world of Bestia by a rift. It teaches walking, looting, eating, equipping, talking and fighting
before the player has an account, and it ends where the player creates their character.

It is not a tutorial island. The [tutorial hints](/docs/client/ui/tutorial-hints/) still teach the real game
later. The intro is a story with a few hints of its own.

## Where it sits

- **For now:** the main menu has a "Play intro" entry. It starts the intro at any time, for testing.
- **Later:** the intro plays once per machine, on the first launch, before sign-in. It cannot be skipped the first
  time. After it, the player signs in and creates a master.

## How it runs

The intro needs no server and no account. The client's socket talks to a small **local zone** inside the client
instead of the zone server. The local zone answers the client's messages the way the zone server does, so the
normal game scene, camera, movement, windows and entity drawing run unchanged.

- **Story script.** The story is a list of *beats*. Each beat waits for one trigger and then runs its actions.
  Triggers are things the local zone sees: the player enters an area, clicks an entity, takes or uses an item,
  kills a creature, or falls to low health. Actions are normal server messages: dialog, weather, props, creatures,
  items.
- **Stage cues.** Some effects have no server message, for example the screen clearing up, a camera shake, a
  lightning strike at a chosen spot, a sound, the dissolve or a video. The script sends a named cue, and the intro
  scene plays it.
- **Gates.** The local zone stops a walk at an invisible line while the story is not ready for it, and the
  player thinks a short line about why.
- **Dialog.** All dialog uses the conversation window: a speaker, a text, and up to three answers. Thoughts of the
  player use the same window with no answers. Text lives in the client's translation tables.
- **Scene.** The intro has its own game scene with a small HUD built from the game's own parts: the master
  profile, the escape menu, the dialog window, the hint card, and later the inventory and equipment windows.

The player is premade and has no name yet: the name tag shows "…".

## The map

A walled valley of 224 × 224 tiles. Steep cliffs surround every area, so the cliffs are the only border. All
paths are 10 tiles wide.

| Area | Size (tiles) | Contents |
|---|---|---|
| Home (south-east) | 90 × 50 | The house with a chest and a desk, trees, a pond fed by a stream that runs out through the cliff, a small field. Dörthe works near the field. |
| Forest (south-west) | 40 × 48 | A loose stand of trees to chop. |
| Paths | 10 wide | A T: from the home west to the forest, and north to the arena. A trail of trodden earth runs along them. |
| Arena (north) | 120 × 120 | Trees in the corners, a wide stone circle in the middle with a summoning ring, four places where rifts open. Boulders block the way out to the north. |

## The story

1. **Waking up.** The screen is black and clears like a blindness wearing off. The player thinks: *"Oh, what a
   strange dream… wait, where is my girlfriend?"*
2. **The house.** A hint asks the player to take the items from the chest (a stone hatchet and a leather jerkin)
   and to eat the apple on the desk. When the chest is empty and the apple is eaten, the door opens.
3. **Dörthe.** She works near the field. Until the player has talked to her, the way out of the home is closed:
   *"Well, I should talk to Dörthe first…"* She complains that the field rats are wild again, says they need food
   from the market in the next town this week, asks how the player slept, and asks for some firewood.
4. **Firewood.** The forest is open now; the way north is still closed: firewood comes first, the town later.
   The player chops a tree and picks up the logs.
5. **The world breaks.** After two logs, the sky turns red, a storm breaks, the ground shakes, and a scream rings
   from far away. *"Oh damn… what's happening? DÖRTHE?!"* Dörthe is gone. Where she stood lies a note: *"Went to
   the market."* Reading it opens the way north.
6. **The circle.** Lightning and fireballs strike the arena, and patches of grass burn. At the stone circle the
   player stops. A rift opens and a boss steps out. It speaks to the player: this world is ending.
7. **The fight.** The player asks about Dörthe, and the fight starts. Rift creatures pour out of four rifts. They
   are weak: three hatchet blows kill one. The boss joins later. It blocks every blow, and its own blows grow
   stronger. The player always loses. A player who only stands there falls after about a minute; a player who
   fights lasts longer, but never more than 85 seconds.
8. **Death.** The screen goes black. When it clears, the player's body lies alone in a small circle of light; the
   creatures, the boss and the rifts are gone. The body dissolves into mana: *"Am I dead… what is happening…"*
   The screen goes black again, a video plays, and then the player rebuilds a body in character creation.

The intro lasts about 8 to 12 minutes. It has no checkpoints: a restart begins at the start.

## Testing

- **Unit tests** drive the local zone and the story script directly, message in and message out. They check
  the reply order the client relies on, that every chunk decodes unchanged, that no area can be left except by
  its paths, and every beat of the story.
- **A list of ignored client messages** makes every new client message a decision: it fails a test until someone
  decides whether the intro must answer it.
- **A smoke run** plays the intro in the real client, also without a window, and reports pass or fail.

## Not built yet

- A door that opens, a roof that fades when the player is inside, and a desk model.
- Models for the rift creatures and the boss. They are coloured placeholder shapes.
- A fireball model (a glowing sphere for now) and the rift opening effect.
- Sound: thunder, the scream, fire, and the boss's voice. Missing sounds are skipped.
- The video. A missing video is skipped.
- Character creation before sign-in. Until then, the intro ends in the main menu, and creation follows sign-in.
