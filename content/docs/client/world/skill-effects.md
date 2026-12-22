---
weight: 235
title: Skill Effects
description: How a cast becomes a fireball on screen - the server's cue, shapes and palettes, the effect scenes, and how to give a skill its look.
---

A skill has two looks. What happens at the moment of the cast (a bolt flies, a claw tears, light winds up around a
friend) is a **skill effect** and lives entirely in the client. What stays on the ground afterwards (Sanctuary, a poison
cloud) is an entity of the server, drawn by its effect visual.

# From cast to picture

The zone sends `SkillFxSMSG` to everyone who can see the caster. It names the caster, the skill, its level, the target
and the spot, and nothing about looks. There are two kinds:

| Phase | Sent |
| ----- | ---- |
| `RESOLVED` | Once per cast, before any damage of it |
| `STRUCK` | For each strike of a storm and each beat of a channel, at the spot it hits |

The message is cosmetic. The skill has already taken effect when it arrives, and a client that ignores it plays the
same game.

`SkillFxPlayer` (`Game/VFX/SkillFx/skill_fx_player.gd`), a node of the game scene, looks up the skill in the Attack DB
and draws its effect. Damage of a skill still in flight waits: the number appears when the bolt arrives, not when the
message does.

# Shape and palette

An `AttackResource` has two fields for its look:

- **`fx`**: the *shape*, a `SkillFx` in `Game/VFX/SkillFx/Shapes/`. It says what is drawn, on whom, and when.
- **`fx_palette`**: the *colours*, a `VfxPalette` in `Game/VFX/SkillFx/Palettes/`. Mostly one per element.

So Fire Fang and Shadow Rake share the shape `claws` and differ in their palette. A new skill rarely needs a new file.

A shape is made of these parts, all optional:

| Field | When it plays |
| ----- | ------------- |
| `cast` | At once, mostly on the caster: the swing of a sword |
| `flight` | To the target: thrown, falling from the sky, running along the ground, or a beam |
| `landing` | When the flight arrives, or at once without one |
| `hit` | On every body the skill damages or heals, and not on a miss, a dodge or a block |
| `strike` | A shape of its own, for each `STRUCK` |
| `shake` | A camera shake where it lands |

Each part names a scene, where it goes (caster, target or spot; ground, body or head) and its size, speed and delay.
`follows` carries it along, and `in_front` puts it on the side of the body the camera sees, because a small effect in the
middle of a body is hidden by it. A part with `renews` keeps one effect standing through a channel instead of starting a
new one with every beat, like the whirl of a Blizzard.

A part can also change the body itself: `look` plays an `EntityFxDef` (see
[Entity Effects]({{< relref "entity-effects.md" >}})) on it, such as the green glow of a heal.

## One missile per hit

A mage's bolts hit once per skill level. The zone sends one damage message with the number of hits, and the client shows
that many numbers, 0.12 s apart. A flight with `per_level` sends as many missiles at the same pace, so every number has
its own bolt. `scatter` spreads them around the target and `falls_from` says where in the sky they start.

# Size

An effect grows with the bodies it belongs to. `sized` on a part says with which one:

| `sized` | Grows with |
| ------- | ---------- |
| `AS_BUILT` | Nothing. For a spot on the ground, whose size is the size of the skill |
| `BY_BODY` | The body it plays on: a ward, a heal |
| `BY_CASTER` | The caster, in a damped way: a large bestia throws a larger stone and bites a larger wound |

The size of a body comes from its model. Where that is wrong, for example because long wings make a small body look big,
set **`fx_scale`** on the bestia's resource in `Game/Bestia/DB/`.

# The scenes

Most scenes in `Game/VFX/SkillFx/Scenes/` are made from the free Binbun effect packs (CC0, see `CREDITS.txt`). Their root
is a `VfxScene`: it takes the palette and the size, starts by itself and frees itself. A scene has either the animation
`play`, or `open` and `close` for one that lasts until it is stopped.

The rest is built from a few parts of our own, which are meant to be reused. A new variant is a copy of a scene with other
values in the inspector:

| Part | Draws | Set in the inspector |
| ---- | ----- | -------------------- |
| `VfxEruption` | Pieces that shoot out of the ground and sink back: rocks, pillars, ice crystals | Models, material, layout (cluster, line, field), count, spread, size, lean, timing, holes left behind |
| `VfxMissile` | A model that flies and tumbles, with a trail: stone, bottle, icicle | Model, turns per second, trail |
| `twister.gdshader` | A whirlwind of several shells: frost, fire, wind | The funnel as a curve, height, radius, spin, ribbons, gaps |
| `whirled.gdshader` | Particles carried around such a funnel: flakes, embers | The same funnel, turn, climb |
| `black_sun.gdshader`, `lens.gdshader` | A black disc with a flickering rim, and glass that bends what is behind it | Rim, tongues, strength, fringe |

The models are in `Game/VFX/SkillFx/Models/`, their sources in the `bestia-assets` repo under `effects/skill_pieces`.

Rules for a new scene:

- Everything faces -Z and fits a master, who is 1.8 m tall.
- Shader materials are local to the scene, or two effects on screen share their fade.
- Particles use local coordinates, or they ignore the size.
- Colours come from the parameters `primary_color`, `secondary_color` and `tertiary_color`.
- A billboard shader uses `Shader/Util/billboard.gdshaderinc`, which keeps the scale.

# Lingering areas

An area entity names an effect id, and `Game/Entity/Visual/EffectVisual/DB/` maps it to a scene. They use the same effect
scenes and palettes. The footprint must be readable at a glance, friendly areas are calm, and nothing hides the bodies
standing inside.

Each scene is a `LingeringArea` put together from the parts in `EffectVisual/Effects/Area/`: a mark on the ground, particles,
whirls. The mark follows the slope of the terrain and is as wide as the tiles the skill reaches, so a new area sets the
`width` of its parts to the skill's size. An area that grows by level has a scene and an id per level.

Bestia area skills pick their id by element in `BestiaAreaVisual`.

# Tuning: the skill effect harness

`Dev/SkillFxHarness/SkillFxHarness.tscn` lets a master cast any skill with an effect at a bestia, under the game's sky and
light:

```bash
godot --path clients/godot/src res://Dev/SkillFxHarness/SkillFxHarness.tscn
```

With `-- --out=DIR --skills=4,87 --times=0.1,0.4` it saves screenshots and quits. `--areas=4,24` does the same for the
lingering areas, on a tile grid. `--level=10` casts at another skill level, and `--caster=46` and `--bestia=1` put a
bestia in the place of the caster or the target, to see an effect on a small and a large body.

# Giving a skill its look

1. Open the skill in `Game/Attack/DB/` and set `fx` and `fx_palette`.
2. Look at it in the harness.
3. Only if no shape fits, save a new `SkillFx` in `Shapes/` and put its parts together in the inspector.

Leave both fields empty for a skill that shows nothing: a craft, a survey, or an area that is already drawn as an entity.
A skill used from hiding shows nothing either, because it would give the caster away.
