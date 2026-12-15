---
weight: 470
title: Card Matches
description: "How zone-server runs a Bestiarium card match: the engine's table module as the dealer, the challenge and its claim on both accounts, the clock, the guard against walking away and attacks, and the Elo rating."
---

{{< alert context="info" text="As built. The player-facing rules are in [Bestiarium](/docs/mechanics/society/bestiarium/). This page is about how the zone runs a match." />}}

# The Zone Deals

The zone holds both decks and runs every move through the Bestiarium engine. A client only sends plain moves and
receives its own view, so it never sees the opponent's hand or deck order.

```mermaid
sequenceDiagram
    participant A as Client A
    participant Z as CardMatchService
    participant T as CardTable (engine)
    participant B as Client B
    A->>Z: CardMatchActionCMSG (typed move)
    Z->>T: act (engine JSON)
    T-->>Z: verdict or refusal
    Z->>T: view, once per seat
    Z-->>A: CardMatchViewSMSG (seat A)
    Z-->>B: CardMatchViewSMSG (seat B)
```

`CardMatchWire` maps the typed protobuf moves and views to the engine's JSON and back. The rule checks have one
source: the engine decides whether a deck is legal and whether a move is allowed. The zone only adds ownership.

# The Table Module

The engine's `table` crate is a WebAssembly module, `bestiarium_table.wasm`. CI and the release build it before the
zone's jar; in development a build script builds it once. `CardTableLoader` loads it at boot through Chicory. Without
the module the zone still boots, with card matches off (`cards.matches-enabled`), and a challenge is refused with
`CARD_MATCHES_OFF`.

| Operation    | What it does                                                                          |
| ------------ | ------------------------------------------------------------------------------------- |
| `rules`      | The rules parameters, such as the deck limits                                         |
| `check_deck` | The reasons why a deck list breaks the rules, if any                                  |
| `open`       | Starts a match from both deck lists and a seed                                        |
| `act`        | Takes one move of one seat; answers with the verdict, or why the move was refused     |
| `view`       | Runs the clock, then gives one seat's view: public state, own hand, options and moves |
| `verdict`    | The result, once the rules or the clock ended the match                               |
| `close`      | Forgets the match                                                                     |

A move names a hand card **by its position only**. The table fills in the face, so a client cannot claim a card it
does not hold. The table plays forced moves itself, such as milling a card. The `options` in a view list the moves
the rules allow now; the client offers only those.

One module instance holds every match of the node. It is not thread-safe, so `CardTable.ask` takes a lock.

# A Match in Memory

`CardMatchService` follows the trade service. A match lives in the node's memory only: a restart drops the running
matches without a result.

1. **Challenge.** The service checks that matches are on, the challenger is alive, the target is a master within
   10 m, and the deck is playable. It then claims both accounts at once, so neither can join another match or
   challenge. The target gets a `CardMatchChallengeSMSG` with the challenger's rating.
2. **Answer.** A decline releases both accounts and tells the challenger (`CARD_MATCH_DECLINED`). An accept checks
   both decks again, opens the table with a 32-byte seed from `SecureRandom`, and sends both views.
3. **Moves.** Each move runs inside a lock on the match. A refused move sends only the mover a view with the reason.
   A taken move sends both views.
4. **End.** `finish` runs once per match: it closes the table, releases both accounts, records the rating and sends
   both masters a `CardMatchEndSMSG`.

A pending challenge expires after 30 seconds (`CARD_MATCH_EXPIRED` to the challenger). Expiry and the clock run in a
scheduled tick every second. It is a per-node job, since the matches live in this node's memory.

# The Clock

The table keeps a chess clock per seat: a bank of 10 minutes and 15 seconds more for each move (`cards.match`). A view
runs the clock first, so the time in it is current. The tick asks each running match for its verdict, which ends a
match whose clock ran out.

# Early Ends

When a match opens, both masters get a `CardPlaying` component with the match id and the **table spot**, the point
halfway between them. `CardMatchGuardSystem` checks both twice a second, in the UPKEEP wave:

| Check                                      | Result                                     |
| ------------------------------------------ | ------------------------------------------ |
| The master is `InCombat`                   | The match is aborted (`ATTACKED`), unrated |
| The master is more than 10 m from the spot | The master loses (`WALKED_AWAY`)           |
| The master has no position (despawned)     | The master loses (`WALKED_AWAY`)           |

The system hands the end to a worker job, because ending a match sends messages and writes the rating. Nothing holds
the match lock while it waits for the world. A marker that outlives its match is removed when the system finds it.

A disconnect listener (`AccountDisconnectedEvent`) withdraws a pending challenge and makes a master who leaves a
running match lose (`DISCONNECTED`).

# Ownership at the End

The cards are not locked during a match. So `CardMatchService.finish` checks every rated ending again: each master must
still own the deck as the table dealt it (`CardDecks.ownsAll`). A master who does not loses (`CARDS_NOT_OWNED`), even
after a won match. When neither does, the match ends unrated. An aborted match is not checked, since it has no result.

# Rating

The `card_rating` table holds one row per master: rating, wins, losses and draws. A master without a row has the start
rating, 1000. `CardRatings.record` rates both masters of a finished match in one transaction, by Elo with K = 32. The
row is deleted with its master.

The rating reaches the client three times: in the challenge, in the end message (rating before and after), and in
`CardDecksSMSG`, whose `standing` fills the deck builder's header.

# Messages

| Message                  | Direction | What it carries                                                          |
| ------------------------ | --------- | ------------------------------------------------------------------------ |
| `ChallengeCardMatchCMSG` | C → Z     | The target entity and the own deck                                       |
| `CardMatchChallengeSMSG` | Z → C     | The match id, the challenger and the challenger's rating                 |
| `AnswerCardMatchCMSG`    | C → Z     | The match id, accept or decline, and the deck on an accept               |
| `CardMatchActionCMSG`    | C → Z     | One of 16 moves, from Keep and Pass to Guard, Arrange and Concede        |
| `CardMatchViewSMSG`      | Z → C     | The seat's view: phase, both masters, field, chain, hand, options, clock |
| `CardMatchEndSMSG`       | Z → C     | The result, the reason, and the rating before and after                  |

Refusals use `OpError` 505 to 510: matches off, target unavailable, out of range, deck not playable, declined and
expired.

# Tests

`CardMatchScenarios` runs over the real message path: refused decks, challenge, decline and expiry, a whole match
played to its end by a simple autopilot, and concede, timeout, walking away, an attack, a disconnect and a card given
away during the match.
`CardMatchWireTest` plays a whole match through the typed messages.
