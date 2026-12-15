---
weight: 120
title: Networking
description: How the client talks to the zone-server - the Envelope wire format, BnetSocket, the message wrappers, ConnectionManager, liveness and disconnects - and which HTTP services sit beside it.
aliases:
  - /docs/client/networking/
---

The client speaks to three backend services. The game itself runs over one TCP socket to the zone, in the
protobuf message contracts defined in `libs/protocol` — see the server's
[Networking](/docs/server/architecture/networking/) page for the authoritative wire-format description. This page
covers the client side of that protocol. How the client gets the token it opens the socket with is on
[Sign-in](/docs/client/architecture/sign-in/); the HTTP routes are in the [REST API](/docs/api/) reference.

| Service        | Protocol                                     | Purpose                                                                                                               |
| -------------- | -------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| `login-server` | HTTPS REST, plus the system browser          | Signs in with a passkey and hands out the zone token. Later starts trade a stored refresh token for a new one.        |
| `zone-server`  | Raw TCP, length-prefixed protobuf `Envelope` | The actual game: entities, movement, combat, inventory, chat, terrain.                                                |
| `api-server`   | HTTP                                         | Map tiles and guild emblems, sent with the ticket the zone hands out in `AuthenticationSuccess` (`Authorization: Ticket …`). |

All three addresses come from `ClientSettings` (`Settings/client_settings.gd`): the shipped defaults in
`Settings/default_settings.tres` point at a local dev stack, `release_settings.tres` at the public servers, and
a player's own `user://settings.json` overrides either. `SettingsManager.get_instance()` loads them.

# The Wire Format

Every message, in both directions, is one `Envelope` protobuf message (a big `oneof` covering
every leaf message type) wrapped in a 4-byte big-endian length prefix — the same framing
`zone-server`'s Netty pipeline uses. Naming convention: client → server messages are `*CMSG`,
server → client messages are `*SMSG`.

```mermaid
graph LR
  A[ICMSG.ToEnvelope] --> B[CodedOutputStream]
  B --> C["4-byte length prefix + bytes"]
  C -->|TCP| D[zone-server]
  D -->|TCP| E["4-byte length prefix + bytes"]
  E --> F[Envelope.ParseFrom]
  F --> G["ISMSG.FromProto"]
  G --> H["BnetSocket.MessageReceived signal"]
```

## BnetSocket

`BnetSocket` (`src/Bnet/BnetSocket.cs`) is a Godot `Node` (`[GlobalClass]`) that owns the actual TCP connection. Connecting
spins up a background thread (`SocketThreadWorker`) that reads raw bytes, hands them to an
`EnvelopeFrameReader` to cut out complete length-prefixed frames (capped at
`MaxFrameLength = 1_048_576`, matching the server's `SocketServer.MAX_FRAME_LENGTH`), parses each as
an `Envelope`, and pushes it onto a `ConcurrentQueue<Envelope>`.

`EnvelopeFrameReader` hands each frame out where it lies in its buffer and moves only an unfinished
frame, once per read, so every byte is copied once however many reads a large frame takes. It has
no Godot dependency, so `EnvelopeFrameReaderTest` covers it. A frame that claims more than the limit
means the stream is out of step for good, so the socket disconnects instead of allocating it. The
socket sets `NoDelay`, because every message is small and waits on latency, not bandwidth.

Godot's `_Process(double delta)` drains that queue **on the main thread** once per frame. It handles
`Disconnected` itself and hands every other envelope to `EnvelopeDecoder`
(`src/Bnet/Message/EnvelopeDecoder.cs`), one table entry per case:

```csharp
[Envelope.MessageOneofCase.DamageEntity] = e => Entity.DamageEntitySMSG.FromProto(e.DamageEntity),
// Converted but not decoded here — decoding a login's worth of chunks inline would
// spike this one frame. ChunkStreamManager decodes a budgeted amount per frame instead.
[Envelope.MessageOneofCase.ChunkData] = e => Map.ChunkDataSMSG.FromProto(e.ChunkData),
```

Entity state arrives as one `StateBatchSMSG` per server tick (see
[server Networking](/docs/server/architecture/networking/#entity-state-one-batch-per-client-per-tick)).
`Entity.StateBatchMessages.Unpack` turns it back into the usual wrappers, in order: each component
wrapper's `FromProto(entityId, proto)` takes the id from the batch's `EntityUpdate`, because the
component message no longer carries it. `BnetSocket.LastServerTick` keeps the newest tick. So the
rest of the client still sees one `EntitySMSG` per component, as before.

`EnvelopeCases` reads off the proto descriptor which cases the server sends. `EnvelopeDecoderTest`
fails when one of them has no entry, unless it is listed in `EnvelopeCases.NotUsedYet`, and `BnetSocket`
reports any such case as an error at start-up.

Every incoming message — regardless of type — is re-emitted through **one** Godot signal,
`MessageReceived(ISMSG message)`. There's no per-message routing at this layer; every downstream
listener (GDScript's `ConnectionManager`, the C# `ChunkStreamManager`) filters the same signal for
what it cares about. A second signal, `ConnectionStatusChanged(ConnectionStatus status)`, fires
whenever the TCP connection state changes (`Disconnected` / `Connecting` / `Connected`).

Sending is synchronous from the calling thread:

```csharp
public void SendMessage(ICMSG message)
{
  var envelope = message.ToEnvelope();
  SendEnvelope(envelope); // CodedOutputStream, then 4-byte length prefix, then bytes
}
```

## Message Wrappers

Generated protobuf classes live under `src/Protocol/` (regenerated from `.proto` files by
`./gradlew :protocol:genCSharp` — see the server docs' protobuf notes). They're never touched
directly outside this wrapper layer. Every hand-written wrapper implements exactly one of:

- **`ICMSG`** (outgoing) — implements `ToEnvelope()`.
- **`ISMSG`** (incoming) — implements a static `FromProto(...)`.

```csharp
// AttackEntityCMSG.cs — client → server
public override Envelope ToEnvelope()
{
  var attackEntityCmsg = new global::Protocol.AttackEntityCMSG
  {
    EntityId = EntityId, UsedAttackId = UsedAttackId, SkillLevel = SkillLevel
  };
  return new Envelope { AttackEntity = attackEntityCmsg };
}
```

```csharp
// DamageEntitySMSG.cs — server → client
public static DamageEntitySMSG FromProto(global::Protocol.DamageEntitySMSG proto)
{
  return new DamageEntitySMSG {
    EntityId = proto.EntityId, SourceEntityId = proto.SourceEntityId,
    AttackId = proto.AttackId, Damage = proto.Damage, Div = proto.Div,
    SkillLevel = proto.SkillLevel, Type = MapDamageTypeFromProto(proto.Type)
  };
}
```

Domain subfolders mirror the server's proto layout: `Entity/`, `Inventory/`, `Map/`, `Master/`,
`System/`, plus flat top-level files (`Authentication`, `Ping`/`Pong`, `OperationSuccess`/
`OperationError`).

## ConnectionManager

`ConnectionManager` is an autoload singleton (`src/Manager/connection_manager.gd`) and the single point of contact between GDScript
gameplay code and the C# networking layer. It holds `BnetSocket` as a child node and exposes a
large API of outbound senders (`move_to`, `send_attack_entity`, `use_item`, `equip_item`,
`activate_skill`, `send_chat`, ...), each building the matching C# `ICMSG` class and calling
`_socket.SendMessage(...)`.

Notably, it instantiates C# message classes from GDScript by loading the `.cs` file as a resource:

```gdscript
func send_attack_entity(entity_id: int, attack_id: int, skill_level: int) -> void:
    assert(is_ready_to_send())
    var msg = AttackEntityCMSG.new()
    msg.EntityId = entity_id
    msg.UsedAttackId = attack_id
    msg.SkillLevel = skill_level
    _socket.SendMessage(msg)
```

On the inbound side, `ConnectionManager` is the sole listener that turns `BnetSocket`'s single
`MessageReceived` signal into many domain-specific GDScript signals (`entity_received`,
`self_received`, `master_info_received`, `chat_received`, `operation_success`/`operation_error`,
...) by type-checking the message:

```gdscript
func _on_bnet_socket_message_received(message: Object) -> void:
    if message is AuthenticationSuccess:
        ...
    elif message is EntitySMSG:
        entity_received.emit(message)
    elif message is SelfSMSG:
        self_received.emit(message)
    ...
```

`Game/World/ChunkStreamManager.cs` (see [Terrain](/docs/client/world/terrain)) listens to
the same `MessageReceived` signal independently for `ChunkData`/`ChunkManifest`/`ChunkPatch`
messages — `ConnectionManager` explicitly ignores those to avoid double-handling.

## Disconnects

There's no automatic reconnect. Any drop routes to `Menu/ConnectionLost`, keyed by
`ConnectionManager.ConnectionError` (`ZONE_CONNECTION_LOST`, or `PROTOCOL_MISMATCH` when the zone
refused this client's protocol version). The zone names its reason in a `Disconnected` message
before it closes; `BnetSocket.LastDisconnectReason` keeps it, read on the socket thread because the
close can reach the main thread before the message does:

```gdscript
if status == 0: # Disconnected
    _connection_state = ConnectionState.DISCONNECTED
    if _intentional_disconnect:
        _intentional_disconnect = false
        SceneManager.goto_scene("res://Menu/Main/Main.tscn")
    elif _socket.LastDisconnectReason == "PROTOCOL_MISMATCH":
        _goto_connection_lost(ConnectionError.PROTOCOL_MISMATCH)
    else:
        _goto_connection_lost(ConnectionError.ZONE_CONNECTION_LOST)
```

The `_intentional_disconnect` flag distinguishes a deliberate client-side logout from an
unexpected server-side drop — only the latter shows the ConnectionLost screen. Confirming that
screen sends the player back to the main menu, which re-runs the whole handshake on the next
**Sign in** press.

Once authenticated, `ConnectionManager` sends a `Ping` every 10 s (`PingTimer`) and stops on
disconnect. The zone closes a connection that sends nothing for 30 s with
`Disconnected("IDLE_TIMEOUT")`, so the ping is what keeps an idle player connected. The time from
`Ping` to `Pong` is kept in `ConnectionManager.rtt_ms` (-1 before the first pong). The server side
of this is in [server Networking](/docs/server/architecture/networking/#liveness-and-backpressure).

The client itself does not detect a dead server faster than TCP does: it notices a lost
connection when the stream errors or closes.

## Adding a new message type

Message contracts are shared with the server. If you're adding a new `CMSG`/`SMSG`, follow the
end-to-end recipe in the server's architecture docs (proto → Kotlin → regenerate → C# wrapper);
the client-side steps are:

1. Add the C# wrapper under `src/Bnet/Message/<Domain>/`, implementing `ICMSG.ToEnvelope()` or a
   static `ISMSG.FromProto(...)`, following `AttackEntityCMSG.cs` / `DamageEntitySMSG.cs` above as
   templates.
2. For an incoming message, add one entry to `EnvelopeDecoder`. `EnvelopeDecoderTest` fails until
   you do.
3. For an outgoing message, add a thin `send_xyz(...)` wrapper method to
   `connection_manager.gd` that instantiates the C# class and calls `_socket.SendMessage(...)`.
   Incoming `EntitySMSG` subclasses need no extra branch — they're already caught generically by
   the `entity_received` signal.
4. Regenerate the C# protobuf classes with `./gradlew :protocol:genCSharp` and commit them
   alongside the `.proto` change.
