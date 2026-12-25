---
weight: 415
title: Party, Guild & Chat
description: How the zone keeps parties and guilds, sends their rosters, shares EXP and loot, taxes members for the guild, and routes every kind of chat line, from the game client and the web client alike.
---

Parties, guilds and chat live in `servers/zone-server/.../party/`, `guild/` and `chat/`. The rules a player sees
(seats, shares, ranks, guild skills) are on the design page [Party & Guild](/docs/mechanics/society/party-guild/);
this page is about how the zone carries them out.

All three follow the usual pattern: a CMSG, a handler, a service that changes the database, and a publisher that
tells the clients (see [Networking](/docs/server/architecture/networking/)). Denials go back as
`OperationErrorSMSG` with an `OpError`.

# Basic Skill opens the doors

The social features are locked behind ranks of the Basic Skill (`skill/BasicSkillGate.kt`): trading at rank 1, chat
and emotes at rank 2, trade posts at rank 3, parties at rank 5. A player driving a bestia is still the master who learned
the skill. Chat commands are not gated, because a GM command only shares the chat transport.

# Parties

A party is a database row; its members are master rows that point to it. `PartyService` makes every change: it locks
the party row first, then writes only the masters' `party_id` (master rows use `@DynamicUpdate`), so a party change
cannot overwrite a level the persister just saved.

The service tells nobody. Handlers hand what changed to `PartyRosterPublisher`, the one way a roster reaches the
members:

- Every member being played gets the **whole** roster whenever anything in it changes; no client patches one together.
- A roster is built off the tick on a job keyed by the party. Requests that arrive while one is queued fold into it,
  and a disband queued behind it can never be overtaken.

On the tick, a master in a party carries a `PartyMembership` component. `PartyMemberBeaconSystem` keeps each member's
`PartyMemberBeacon` current once a second (where it stands, who in the party hears it), so members see each other on
the map. A beacon is sent only when it changes, and sent again when its audience gains someone.

Settings in `application.yml` under `party:`: 12 seats including open invitations, invitations time out after 60 s.

## Sharing EXP and loot

The owner picks both modes; every member sees them in the roster.

| Setting    | Modes                                                                  |
| ---------- | ---------------------------------------------------------------------- |
| EXP share  | `EACH_TAKE` (everyone keeps their own), `EVEN_SHARE`                    |
| Loot share | `PARTY_SHARE` (the whole party may pick up), `TAKE_TURNS`               |

Even share and take turns apply to members within `exp-share-range-metres` (100 m) of the kill. Even share adds a
30 % bonus when at least two members share. With take turns, a drop waits 30 s for the member whose turn it is, then
the party may pick it up. That wait is a `LootClaim` on the drop's `LootProtection` (see
[Items & Inventory](/docs/server/gameplay/items-and-inventory/)).

# Guilds

`GuildService` founds, joins, leaves and runs a guild. Every change takes the guild row's lock first, so a rank check
sees the guild as it is, not as an officer's window last showed it. What the live world mirrors (the
`GuildMembership` on a member's master, the founder's seal leaving the bag) is applied once the change has
committed. As with parties, the handlers hand the change to `GuildInfoPublisher`.

- **Ranks.** `GuildRankRules` is pure, so the hierarchy is tested without a database. The leader acts on everyone but
  themself; anyone else only on members and ranks below their own rank, so a rank that may manage ranks cannot
  promote itself. Nobody gives a rank a permission they lack. Up to 10 ranks.
- **Disbanding.** Refused while the guild storage holds goods. What a member puts in at the last moment goes to the
  leader by post.
- **Levels and seats.** `GuildLevels` uses Ragnarok Online's guild curve scaled by `guild.exp-unit`. A new guild has
  16 seats; each level of Guild Extension adds 4.
- **The guild tax.** `GuildExpLevy` takes the member's rank percentage (default 5 %, 1 to 50 %) of every kill EXP
  share and puts it into the `GuildExpLedger`. Work EXP is taxed the same way (see [Crafting](/docs/server/gameplay/crafting/)).
- **Guild skills.** `guild_skill_tree.yml`, loaded at boot into `GuildSkillTree`, which refuses a tree a guild
  could get stuck in. The skills live in `guild/skill/`: auras, war banners, recalls, regeneration. Some work only
  inside a guild Stronghold (`GuildStrongholds`, see [Guild Strongholds](/docs/mechanics/society/guild-strongholds/)).
- **Emblems.** `EmblemImage` accepts a 32×32 PNG of at most 8 KiB. What is stored is never the upload: the pixels are
  decoded and written out as a fresh PNG, so nothing hidden in the file reaches other players. The name is the
  content's SHA-256, so a cached emblem never goes stale. The api-server serves them.
- **The log and expulsions.** `GuildLog` records joins, kicks, rank changes, skills learned, storage taken and Stronghold events; an expelled master is kept
  in `guild_expulsion` and no invitation reaches it until the entry is lifted.

When a world ends, `GuildHouseWipe` removes the guilds' houses from the old history; the guilds keep their arms.

# Chat

`ChatHandler` takes every `ChatCMSG`. It strips control characters, drops a line that is too long or empty, checks
the Basic Skill gate, and routes by `ChatType`:

| Type      | Who hears it                                                                                             |
| --------- | -------------------------------------------------------------------------------------------------------- |
| `PUBLIC`  | Everyone who sees the speaker's active entity (or, while scrying, those who hear the scrying eye)        |
| `WHISPER` | The named master, wherever it is played, and the writer as proof it arrived                              |
| `PARTY`   | Every party member, through `GroupChat`                                                                  |
| `GUILD`   | Every guild member, through `GroupChat`                                                                  |
| `COMMAND` | Nobody: a [chat command](/docs/server/gameplay/chat-commands/) for `ChatCommandHandler`                  |

`ERROR` and `GM` only go from the server to the client.

An account may send eight lines or invitations at once, then one a second (`world.talk-burst`, `world.talk-per-second`).
The player is told when one was not sent. Commands are not limited.

The web client is part of the same conversation. `GroupChat` and `WhisperChat` deliver a line typed in either client:
in the game to members being played, and to the web client of every member, played or not, through the bus. A
whisper does not wait: if the named master is neither played nor has the app open, the writer gets
`CHAT_WHISPER_TARGET_UNAVAILABLE`. That is what letters are for (see [Mail, Trade & Markets](/docs/server/gameplay/mail-trade-markets/)).

Creatures speak too. `CreatureSpeech` sends a creature's line as public chat signed with its species identifier
(the display name lives in the client's translation file); a townsperson signs with their own name.
`TremorLines` tells every master online which way the ground trembled.

## Bad words

The word lists are in `libs/shared` (contains, words, allow, reserved) and read by `WordFilter` on the server and by
ports in both clients, held to the same answers by `wordfilter-vectors.json`. The server **refuses** a name with a
bad or reserved word: masters, bestias, guilds and ranks, parties, towns, card decks, presets, work areas, map marks
and the login display name. Chat, letters and the guild message are delivered as sent; each client masks them on
display, behind a setting that is on by default.
