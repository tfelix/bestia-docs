---
weight: 230
title: Entity Effects
description: The entity uber material and what it draws, the equipment palette, how effects like a teleport's dissolve drive its knobs, how to add a new effect, how a body comes apart at a violent death, and the health bars, cast bars and targeting indicators.
aliases:
  - /docs/client/entity-effects/
---

Characters need looks that their own material cannot give them: dissolving away during a teleport, glowing as a
silhouette, a status effect's tint. The client gets all of these from one shader with a set of knobs, plus one
small node per entity that moves those knobs over time.

# The entity uber material

Every character body (masters, bestias, townsfolk) is drawn with `Game/Entity/Fx/Shader/entity_uber.gdshader`,
and so is everything a character wears or holds, and every item lying on the ground. See
[Which shader draws what](#which-shader-draws-what). It draws three things in one pass:

- **The base look:** albedo colour and texture, metallic, roughness, and optionally a normal map, emission and an
  alpha cut-out. These are ordinary material parameters, set per material in the inspector.
- **The weather:** wet and snow, the same rule the prop overlay uses (`weather_cover.gdshaderinc`). Characters
  therefore get no weather overlay, which saves a second draw per body in rain.
- **The fx knobs:** instance uniforms, set per body. With every knob at its default, the body looks exactly like
  its base material.

A pass on top could not do this. An overlay draws over the body, but it cannot make the body under it disappear,
so a dissolve needs the body's own material.

| Knob | What it does |
| ---- | ------------ |
| `fx_tint` | A colour laid over the base look; alpha is how strong. |
| `fx_tint_reach` | How far down from the head the tint reaches. 1 covers the whole body. |
| `fx_stone` | Turns the body to plain, rough stone. The edge climbs from the feet, 1 is stone all over. |
| `fx_rim`, `fx_rim_colour` | A glow around the outline. |
| `fx_flash` | A white flash, as on a hit. |
| `fx_silhouette` | 1 replaces the look with a flat body glowing in `fx_glow_colour`. |
| `fx_glow`, `fx_glow_colour` | How bright the silhouette and the dissolve edge glow. |
| `fx_dissolve` | 0 is whole, 1 is gone. The edge sweeps along `fx_dissolve_dir` across the body. |
| `fx_inside` | The colour of the cut faces of a body that came apart, see [Gore](#gore-violent-deaths). |

Instance uniforms belong to one mesh instance and are not shared through the material. So a hundred masters
still share one material per hair and skin colour, and each can fade on its own.

## Which shader draws what

An effect on a character must reach everything it carries. A cloaked master whose sword stays visible gives the
cloak away, and a dissolving bestia must not leave its saddle behind. An item on the ground is the same model as in
the hand, so it uses the same material.

| What | Shader | State |
| ---- | ------ | ----- |
| Masters, bestias, townsfolk | entity uber | decided, built |
| Their equipment, worn and held | entity uber | decided, built for the parts in `master_parts.glb` |
| Items lying on the ground | entity uber | decided, built (`Game/Entity/Visual/ItemVisual/Items/`) |
| Terrain | its own shader | decided, built |
| Effects (VFX) | their own shaders | most likely |
| Props, buildings, trees | their own shaders or entity uber | open |

Each visible part is its own `MeshInstance3D` and so its own draw call anyway. A second material on the same
shader, like the equipment's, adds no draw calls, only a cheap switch between materials.

## The equipment palette

Weapons and armor are coloured from one shared palette texture, as is common for low poly games.
`Game/Item/Equipment/equipment.tres` is an uber material with that texture in `albedo_texture`. Every equipment
model uses it as its only material.

- **The texture:** `Game/Item/Equipment/equipment_palette.png`, built by
  `tools/client/build_equipment_palette.py`. Each column is one colour, such as `iron`, `steel_blue`, `leather` or
  `gem_red`, as a vertical gradient: dark at the bottom, the base colour in the middle, light at the top.
- **UVs:** a face sits in the middle of its column. How far up it sits picks the shade, so one column gives a
  pommel both its dark face and its light rim. A generator in Blender imports the script and asks for
  `uv("steel_blue", 0.5)`.
- **Adding a colour:** take the next free column at the end. Never reorder or remove a column, and never change
  the column count (32): a model stores the column in its UVs.
- **Variants:** an iron and a steel sword can share one mesh. Only the blade's UVs move to another column.

The masters' own atlas (`Game/Master/Parts/master_parts_master_parts.png`) is not used for equipment.
`build_master_parts.py` builds it from the KayKit pack's cells, and its columns can change on every run.

## A new visual

The shader is assigned in the editor, never by code:

1. For a model (`.glb`), open **Advanced Import Settings → Materials** and, for each material, enable
   **Use External** with a `ShaderMaterial` `.tres` next to the model. The `.tres` uses `entity_uber.gdshader`
   with the model's texture in `albedo_texture`. See `Game/Master/Parts/master_skin.tres`.
2. For a scene-built visual, give the mesh a `ShaderMaterial` with the uber shader directly, as
   `BestiaVisual.tscn` does.

In a debug build, a body drawn without the uber material says so once in the log, because its effects would
otherwise silently not show.

# Playing effects: `EntityFx`

Every `Entity` has an `EntityFx` child (`Game/Entity/Fx/entity_fx.gd`). It plays an `EntityFxDef`
(`entity_fx_def.gd`), a resource with one `Curve` per knob over the effect's duration, plus colours, a dissolve
direction, an optional particle burst, and these flags:

- `freeze` holds the body's animation still while the effect plays.
- `reverse` plays the curves backwards, so a vanish def can also serve as an appear.
- `hold_end` keeps the end state until the next effect plays: a vanished body stays gone until it appears.

**Effects layer.** A teleport can play over a status tint. Each knob shows the strongest effect driving it. A knob
no effect drives is left alone, so a visual's own animation of it (the placeholder bestia's death fade) still
works.

**Idle costs nothing.** `EntityFx` processes only while an effect moves, and writes knobs only then.

**What cannot dissolve fades instead.** A carried torch is not part of the body's material, so it dims with the
dissolve and is gone halfway (`Visual.set_effect_fade`).

## Three ways to trigger an effect

| Trigger | When to use it | How |
| ------- | -------------- | --- |
| Server component | The server times it, and observers must see it too | The server sets an `EntityFx` component; the client plays the def whose `kind` matches |
| Status effect | A look that lasts as long as a status effect | Set `status_effect_id` on the def; `Entity.update_effects` sustains and releases it |
| Local | Client-only feedback | `entity.fx.play(def)`, or `sustain(key, def)` and `release(key)` |

The server component is synced like any other: an observer who walks into view while it plays gets it with the
entity's snapshot. That is why a teleport's appear shows even to somebody who only sees the destination.

# The teleport effects

The fly wing and the butterfly wing use four defs in `Game/Entity/Fx/DB/`:

| Def | Look | Default length |
| --- | ---- | -------------- |
| `WING_VANISH` | freezes, turns white, dissolves upward with rising streaks | 0.35 s |
| `WING_APPEAR` | the same in reverse | 0.25 s |
| `HOME_VANISH` | the same, slower | 0.9 s |
| `HOME_APPEAR` | the same in reverse | 0.3 s |

The server holds the body still for the vanish, then moves it and sends the appear. It sends the duration with each
effect, so the lengths are tuned in the zone's `application.yml` (`teleport-items.*`) without a client build.

A jump onto ground the client has already drawn shows no loading screen. A fly wing only lands on such ground, so
it never shows one. A butterfly wing goes far, so it does.

# Turning to stone

Two status effects share the look. While `Stoning` runs, stone climbs from the feet to the hips and the body can still
move. `Stone` takes over at that height, covers the rest in under a second and holds the body still.

# Looks a skill uses

`glow_heal`, `glow_holy`, `flash_white` and `sicken` have no `kind` and no status effect. A part of a
[skill effect]({{< relref "skill-effects.md" >}}) names one in its `look`. `sicken` sinks from the head to the feet, as
everything that weakens a body goes downwards and everything that helps it rises.

# Tuning: the effect harness

`Dev/EntityFxHarness/EntityFxHarness.tscn` shows a master and the placeholder bestia, with a panel to:

- play any effect, or a vanish followed by its appear, once or in a loop;
- slow everything down, or scrub through an effect frame by frame;
- drive every knob by hand, with the dissolve direction;
- lay a status tint underneath, and switch the weather between dry, rain and snow.

```bash
godot --path clients/godot/src res://Dev/EntityFxHarness/EntityFxHarness.tscn
```

With `-- --out=DIR --shots=name:KIND:progress[:weather],...` it renders screenshots and quits instead.

# Adding an effect

1. Create an `EntityFxDef` resource in `Game/Entity/Fx/DB/` and shape its curves in the inspector.
2. Tune it in the harness.
3. Hook it up:
   - for a server-timed effect, give it a `kind`, add the same name to `EntityFxKind` in
     `entity_fx_component_smsg.proto` and to `EntityFx.Kind` on the server;
   - for a status effect's look, set `status_effect_id`;
   - for client-only feedback, call `entity.fx.play(def)`.

# Gore: violent deaths

A [violent death](/docs/mechanics/bestias/bestia/#violent-death) tears the body apart. The server only says that a
death was violent (`violent` in `vanish_entity_smsg.proto`). Everything you see happens on the client alone.

1. `BestiaVisual.vanish` hands the body to the `GoreLayer` in `Game.tscn` (`Game/Entity/Gore/`).
2. The layer reads the body's meshes in their current pose and cuts them into pieces on another thread. This works
   for every body, a placeholder too. No species needs broken models of its own.
3. The pieces and some extra lumps fly off as rigid bodies, away from whoever struck.
4. The body leaves a pool, and every piece leaves a stain where it lands.
5. After about `10 s` the pieces dissolve and the stains fade.

These stains are not the blood that stays on the ground. That blood belongs to the server, everybody sees it, and it
is only for red blood.

## The setting of a species

Two fields of the species decide how it comes apart. They start in `data/bestias.yaml` of these docs,
`tools/bestia_export.py gore` writes them into the zone's `mob/*.yml`, and `./gradlew :zone-server:syncBestiaDb` copies
them into the client's `Game/Bestia/DB/`. A mob YAML without the "Generated from bestia-docs" line is edited by hand.

| `data/bestias.yaml` | `mob/*.yml` | Values |
| ------------------- | ----------- | ------ |
| `gore` | `gore` | `FLESH`, `SLIME`, `MACHINE`, `BRITTLE` or `NONE`. Every species needs one. |
| `goreColour` | `gore-colour` | Optional, `'#rrggbb'`: what comes out of the body. Without it, the style's own colour. |

| Style | The body | What flies off | On the ground | For |
| ----- | -------- | -------------- | ------------- | --- |
| `FLESH` | breaks into pieces with ragged, wet cuts | chunks | blood | animals, people, insects, plants |
| `SLIME` | stays in no piece at all | soft lumps that flatten where they land | slime | blobs, snails, jellyfish |
| `MACHINE` | breaks into pieces with straight cuts | nuts and plates | black oil | robots, of which there are none yet |
| `BRITTLE` | breaks into many pieces with straight cuts | rubble and dust | nothing | stone, bone, ice, crystal, wood |
| `NONE` | dies the usual way | nothing | nothing | ghosts, townsfolk |

Only `FLESH` without a `gore-colour` leaves the server's red blood on the ground, at any death.

## Changing a style

A style is a `GoreStyle` resource in `Game/Entity/Gore/DB/`: number of pieces, roughness of the cuts, lumps, flight,
stains and spray. Most species need only a colour. Add a style only for a body that none of the four fits, and give
the name to `GoreStyle` on the server and to the `Styles` of `GoreLayer.tscn`.

Tune it in the harness. A click or the space bar blows up the next body:

```bash
godot --path clients/godot/src res://Dev/GoreHarness/GoreHarness.tscn -- --ids=1,40,46
```

## Limits

- At most 90 pieces and 60 stains exist at once. The oldest go first.
- A body farther than 60 m from the camera dies the usual way. So does one over ground without a collider.
- The pieces touch only the ground. They stop no player and take no click.

# Bars and indicators

Beside the uber material, a few small, self-contained effects live under `src/Game/VFX/`. Server messages drive them
directly, not `EntityFx`:

- **`HealthBar/health_bar.gd`** — a billboarded `Sprite3D` progress bar above an entity;
  `update_health(HealthComponentSMSG)` shows it and restarts a fade-out timer after a few seconds
  of no further damage.
- **`CastBar/cast_bar.gd`** — shown while an entity channels a skill. `CastingComponentSMSG`
  carries total/remaining seconds; between server re-syncs the bar ticks down locally for
  smoothness. `Removed = true` on the same message type hides it (a normal cast completion looks
  identical to a cancelled one at this layer).
- **`AreaMarker/area_marker.gd`** — the ground a skill is about to hit: a magic circle turning inside a square line
  around the tiles, and a dashed line as far as a stray strike, like a meteor's, may land. It is a mesh with the
  ground's own heights, so it follows slopes, lies on water and floors, and never paints a body. See below.
- **`EntitySnapIndicator/`** — a scene-only marker shown over whichever entity a skill-target snap
  has currently picked.

## The marker of a cast area

The marker shows while a skill is aimed (see [Mouse & Camera](/docs/client/ui/mouse-and-camera)) and stays on the
ground for as long as the cast runs, for everyone in range. It fades out within 0.2 s when the cast ends, whether it
went off or was broken off.

| Colour | Meaning |
| --- | --- |
| White | Your own cast, or one that cannot hurt you. Another player's area spells spare every player. |
| Red | Step out of it. |

The server says what to draw. `CastingComponentSMSG` carries a `SkillArea` and the tile it is aimed at, and
`SkillListSMSG` carries the same area for every level, which is what the aiming marker shows as the mouse wheel changes
the level. A skill script whose reach differs from its `aoeRadius` in `skills.yml` says so in `costOf`.

A wild bestia's area attack is marked in the same way, see
[Designing a Bestia](/docs/mechanics/bestias/bestia-design/#area-attacks-have-a-cast-bar).
