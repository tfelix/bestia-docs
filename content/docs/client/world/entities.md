---
weight: 210
title: Entities
description: How server entities become Godot nodes - EntityManager, client-side movement prediction and long walks, the per-kind Visual, and Master vs. Bestia.
aliases:
  - /docs/client/entity-sync/
---

Every networked "thing" in the world — the player's own Master, other players' Masters, Bestia
(creatures/mobs), dropped items — is represented client-side as a generic `Entity` node with a
swappable `Visual` child that supplies the actual per-kind look and reactions.

# EntityManager — the entity registry

`src/Game/entity_manager.gd` is a scene-local node (found via
`get_first_node_in_group("entity_manager")`, not an autoload — it only makes sense while the
`Game` scene is loaded). It owns a `Dictionary[int, Entity]` keyed by the server's entity id,
lazily creating an `Entity` node the first time a message references an unseen id, and is the
single dispatch point that routes every incoming `EntitySMSG` subtype to the right `Entity`
method:

```gdscript
func _on_entity_message_received(msg: EntitySMSG) -> void:
    var entity = _get_or_create_entity(msg.EntityId)
    if msg is PositionComponent: entity.update_position(msg)
    elif msg is BestiaVisualComponent: entity.update_bestia_visual(msg)
    elif msg is CastingComponentSMSG:
        if msg.Removed: entity.clear_casting()
        else: entity.update_casting(msg)
    ...
```

This mirrors the server's ECS component model: each SMSG is effectively one component update, and
`Entity` acts as the reducer that folds it into local state. `EntityManager` also tracks
`_owned_master_entity_id` (populated from `SelfSMSG`) and exposes `get_owned_entity()` for
anything that needs "my own character" (HUD, camera, input).

{{< alert context="warning" text="Only one owned entity is tracked today. Pet/owned-Bestia ownership isn't wired up yet." />}}

# Entity — client-side movement prediction

`src/Game/Entity/entity.gd` (`class_name Entity extends Node3D`) doesn't just snap to server
positions — it predicts movement locally and reconciles against authoritative updates:

- A `PathComponentSMSG` gives a queue of tile waypoints (sent as a `DeltaPath` and decoded by
  `DeltaPathConvert`) and a speed; `Entity` walks that queue
  itself every frame instead of waiting for a position update per tile.
- The player's own walk starts at the click. Each click carries a number (`MoveEntity.click`), and the path the
  server answers with names it, so an answer to an older click never pulls the body back.
- Everybody else is drawn by the server's clock. `StateBatchSMSG.server_time_ms` says when a path was true;
  `ServerClock` turns that into a steady playback time a little behind the newest message, so messages that
  arrive late or bunched together change nothing on screen.
- What still differs after that, such as a route the server changed, is taken out over a moment as an offset
  that fades. Only a large difference (a teleport) snaps.

## Casts and blows

The cast bar goes up at the key press, for the time the server named for that skill and level last. The server's
`CastingComponent` then corrects how fast the rest fills. Its removal says how the cast ended (`CastOutcome`):
the bar flashes when the skill goes off and turns red when it was broken off. A refusal, or no answer, takes the
bar down again. A skill pressed up to 0.35 s before it is ready is sent the moment it is
(`SkillRequests.QUEUE_SECONDS`).

The caster stands still while the bar runs. `SkillRequests` has the pilot end the walk on the tile being stepped onto
before it sends the skill (`MovementPilot.stand_still`), and walks are not sent until the bar is gone
(`Entity.is_held_by_cast`). A goal the pilot walks to is kept and walked on to afterwards. With Free Cast the server
sends a `cast_move_percent` above 0 in the combat stats, and the caster walks on. The server refuses a walk during a cast
as well, so none of this has to be trusted.

A click on a target turns the body and swings at once. When the target walks off, the pilot follows it and
attacks again on arrival.

## Long walks

A click on the ground sends one path to the clicked tile. A longer walk (to a map pin, a prop or an
attack target) is steered by `MovementPilot` (`src/Game/Movement/movement_pilot.gd`), one leg of
at most 24 tiles at a time, because the server cuts a path at the first step it cannot walk.

The pilot sends the next leg while the current one is still walked: when the remaining steps drop
to one round trip (`ConnectionManager.rtt_ms`, from the ping) times the speed, plus two. The leg
starts next to the walk's last tile and goes out with `append = true`, so the server adds it to
the walk under way (see [server Networking](/docs/server/architecture/networking/#movement-requests)). The entity
therefore walks on without stopping. If the server refuses the leg, the walk ends and the pilot
sends a fresh one from where the entity stands.

`Entity` also caches the last-known buffs, skill points, equipment and status values it has seen,
so UI windows (Skills, Equipment, Status) can seed their display immediately when opened instead
of waiting on the next server push.

# Visual — per-kind appearance

`Visual` (`src/Game/Entity/Visual/visual.gd`) is a stub base class (`show_damage`,
`update_health`, `update_animation`, `set_selected`, `show_chat`, ...). `Entity` swaps in one of:

- `MasterVisual` (`Visual/MasterVisual/master_visual.gd`) — the player-controlled avatar.
- `BestiaVisual` (`Visual/BestiaVisual/bestia_visual.gd`) — creatures/mobs; owns a name tag,
  health bar and cast bar, and is the actual `Area3D` click/hover target (reports clicks to
  `MouseManager`, see [Mouse & Camera](/docs/client/ui/mouse-and-camera)).
- `ItemVisual` (`Visual/ItemVisual/item_visual.gd`) — dropped-item pickups. Their glow
  (`src/Game/VFX/LootGlow/`) follows the [item level](/docs/mechanics/items-crafting/items/#item-level) in the message.

as a child node named `"Visual"`, and delegates through `_get_visual_for_method` — so it's fine
for a given visual to only implement the subset of methods relevant to its kind.

# Master vs. Bestia

**Master** is the player's own controlled avatar. There is no `Master` script/class at all —
`src/Game/Master/` only holds static model assets (mesh, textures, idle animation) consumed by
`MasterVisual`. "Which entity is mine" is tracked entirely in `EntityManager`, not on the entity
itself.

**Bestia** is a creature/mob species, described by small, data-driven metadata the client needs
locally but doesn't want streamed on every spawn:

```gdscript
# bestia_resource.gd — regenerated from the server's mob YAML via `./gradlew syncBestiaDb`
class_name BestiaResource extends Resource

@export var bestia_id: int
@export var equip_slots: int  # bitmask — which equipment slots this species has
@export var armor_types: int  # bitmask — which armor types (cloth to heavy) it can wear
```

`BestiaDB` (`src/Game/Bestia/bestia_db.gd`) scans `Game/Bestia/DB/*.tres` once at startup and
looks species up by id — the same shape as `ItemDB` and `AttackDB`, see
[Static game data](/docs/client/architecture/app-structure/#static-game-data-the-resource--db-pattern).
