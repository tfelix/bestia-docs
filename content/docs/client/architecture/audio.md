---
weight: 140
title: Audio
description: The audio buses and their volumes, the music library and player, and how the music director picks a song in the world.
---

Sound is owned by the `AudioManager` autoload (`Manager/AudioManager/AudioManager.gd`). It is an autoload because the
music and the volumes have to carry on across the menus and the world (see
[App Structure](/docs/client/architecture/app-structure/)).

# Buses and volumes

The buses come from `Manager/AudioManager/default_bus_layout.tres`:

| Bus       | What plays on it                                              |
| --------- | ------------------------------------------------------------- |
| Master    | Everything                                                    |
| Music     | The songs, the combat layer and the stingers                  |
| Ambience  | Weather loops and thunder (see [Environment](/docs/client/world/environment/)) |
| Effects   | Sounds in the world; today only the level-up sound            |
| Interface | UI sounds; nothing plays on it yet                            |

Each bus has a `<bus>_volume` setting in `ClientSettings`, stored linear so a slider in the settings panel maps
straight onto it. `AudioManager.volume_of()` and `set_volume()` read and change it.

# Music

Three parts, each with one job:

- **`music_library.tres`** (`music_library.gd`) lists every song by **cue**. Every cue the game asks for is listed,
  so a song that does not exist yet is an empty entry, and an empty entry plays silence instead of failing.
- **`MusicPlayer`** (`music_player.gd`) plays one cue at a time, crossfaded, with a looping combat layer over it and
  stingers on top. A cue left and taken up again shortly after carries on where it was, so a short fight does not
  restart the song.
- **Who decides** depends on where the player is. In the menus it is the scene (`CONTEXT_OF_SCENE` in
  `music_player.gd`); a scene not listed there keeps whatever is playing, so the settings and credits screens do not
  restart the menu music. In the world it is the `MusicDirector` (`Game/Music/music_director.gd`), a node in
  `Game.tscn`, which calls `play_cue`.

## The music director

The director picks the song in the world, highest rule first:

1. Silence while the master is dead.
2. The battle song in a hard fight.
3. The inn's song while the inn window is open.
4. The old-place song near a standing stone or a grave.
5. The guild's own Stronghold.
6. A settlement's song, by its size.
7. Otherwise the region's song for the time of day.

Any fight also lays drums over the music for a few seconds after the last blow, and learning a skill plays a stinger.
Where the master is comes from `MasterSurroundings`, which smooths it so the music does not flip at a border; the
director only decides.

# Adding a sound

- A new song: add a cue to `music_library.tres` and its stream, then make the director (or the scene table) ask for
  it. Audio files are converted with ffmpeg and live under `Manager/AudioManager/audio/`.
- A new effect: play it on the `Effects` or `Interface` bus, so the player's volume settings apply to it. The
  level-up sound in `Game/Entity/entity.gd` is the pattern for a one-shot: an `AudioStreamPlayer` created for the
  sound that frees itself when it has finished.

The world has almost no sound effects yet: skills, hits, footsteps and the UI are silent.
