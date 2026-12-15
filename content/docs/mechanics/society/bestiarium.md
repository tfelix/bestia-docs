---
title: Bestiarium
weight: 1100
aliases: ["/docs/mechanics/ideas/bestiarium/"]
description: A collectible card game inside the game. Mobs drop rare species cards, a dealer sells packs, and two players can play a match that needs no server and still proves who cheated. Ownership starts on the Bestia server and can move to a blockchain later.
---

{{< alert context="warning" text="**Idea, not designed.** Nothing on this page is decided or built. It records a design discussion so it can grow into a real feature later." />}}

**Bestiarium** is a collectible card game played inside Bestia. The cards show the creatures of the world. Wild mobs
drop the card of their species very rarely, and a card dealer sells packs. A player collects cards, trades them,
builds a deck and plays against other players.

The idea has three goals:

1. **A chase in the world.** Like the cards of older MMOs, a rare drop gives players a reason to hunt: "today it
   could happen".
2. **An open game.** The rules are public and machine-readable. Other people can build their own clients, deck
   builders or tournament tools that play with the same cards.
3. **Matches without a trusted server.** Two players can play a match only by sending messages to each other. Each
   player can check afterwards that the other one played fair, and can prove it if not.

# The Cards in the World

## Getting Cards

There are two ways to get cards. Wild mobs drop them, and a card dealer sells them. **Cards can never be crafted.**

### Species Cards From Mobs

Every species in the [Bestia Compendium](/docs/mechanics/bestias/bestia/#bestia-compendium) has its own card, for
example the Wolf Card. A wild mob drops the card of its own species with a chance of **0.01 %** per kill. NPCs like
guards and townsfolk have no card.

A player who wants one card must hunt that creature, often in one biome or region. This is the chase: "today it could
happen".

Every card is its own copy and does not stack. A copy keeps its **origin**: the world, the date and the master who
found it. A card found in the first week of a world can then be told apart from a later one. The origin also moves
with a card to a [chain later](#moving-to-a-chain-later).

### The Card Dealer

A card dealer stands beside the market hall in each of the **three largest settlements** by population. The dealer
sells for coin and buys nothing back. The coin goes to the world reserve, so the dealer is a
[coin sink](/docs/mechanics/towns-trade/economy-trade/).

| Good                      | Content                                                         | Stock             |
| ------------------------- | --------------------------------------------------------------- | ----------------- |
| First Hunt Starter Deck   | A fixed deck of the "First Hunt" set to start playing          | Unlimited         |
| First Hunt Booster        | A sealed pack of random "First Hunt" cards                      | Limited each week |
| Card Album                | Holds a collection of cards, see [below](#card-album)           | Unlimited         |

The prices are server settings. Each dealer has a **weekly booster stock**. It fills up again at the start of each
real week. The limit keeps the sink steady and makes it harder for bots to turn farmed coin into packs. The first
values are 1,000 coins for a booster, 2,500 for a starter deck, 5,000 for an album, and 50 boosters per dealer and
week. Nobody may harm the dealer.

A double click opens a pack, and its cards go into the bag. A pack whose cards do not fit stays sealed. A booster
holds 15 cards: one Wellspring, ten Common, three Uncommon and one Rare. In one booster of eight, the Rare is Ultra
Rare instead. The booster's item text shows the chance to find one given card. A starter deck holds a fixed list of
60 cards, and opening it also saves the list as a deck.

The rarest cards should come from the world, not from the dealer. If packs held every rare card, the price of a card
at the auction house would fall to the price of a pack, and the drops would stop mattering.

### Card Album

A Card Album holds up to **1000 cards** and weighs **2 kg**, however many cards it holds. A double click opens a window
with the cards in the album, grouped by species, and a search box. Cards are dragged from the bag into the album and
back out.

The album is an item like a bundle: the cards stay inside it when the album is traded, mailed or dropped. Only cards
fit in an album, not packs or other items. The dealer sells the album, and a master can also craft one at a workbench
from leather and parchment.

### Packs and Loot Boxes

Random packs for sale look like loot boxes. Most rules on loot boxes, for example in Belgium or for the age ratings
of the USK and PEGI, are about packs **paid with real money**. Bestia sells no coin, no packs and no premium currency
for real money. Packs are bought only with coin earned in the game. Selling coin or cards for real money stays
forbidden by the rules of the game.

The odds of a pack will be shown anyway. The [move to a chain](#moving-to-a-chain-later) would change this: cards with
a real-money price plus random packs is the case regulators look at. Before that step, the dealer would stop selling
random packs.

The name **Bestiarium** keeps the cards apart from [Bestia Essences](/docs/mechanics/items-crafting/essences/). An
essence is a socket item made by etching an owned Bestia. A card is only for the card game and never changes a fight.

## Ownership and Trade

A card is an item with a **stable instance id**, not only a card type id. Two copies of the same card are two
instances. The instance id never changes. This matters for a later [move to a blockchain](#moving-to-a-chain-later).

Cards are traded like other items: direct trade, the post and the auction house. No new trade channel is needed.

## Why No Blockchain at the Start

Cards could be NFTs from day one. This idea starts without a chain, for these reasons:

- **Steam does not allow it.** Steam rejects games that issue or trade NFTs or crypto.
- **Bots.** A rare card with a real-money price makes bot farming pay off at once. That hurts the whole MMO, not only
  the card game.
- **Regulation.** Random packs with a tradable real-money value are close to the loot box debate. Large series of
  equal tokens may also fall under the EU rules for crypto assets (MiCA).
- **Player reaction.** Many players reject NFTs in games. A small project gets the label fast and keeps it.
- **Onboarding.** A wallet, gas fees and a seed phrase stop most players at the door.

The [match protocol](#a-match-without-a-server) does not need a chain. The Bestia server takes the role of the chain
until players want more. The path to a chain [stays open](#moving-to-a-chain-later).

# Rules as Data

The rules are not code in a client. They are data in a small formal language, so that:

- every client plays by the same rules,
- a rule change is a readable diff that people can vote on,
- a client can show that it follows the standard.

## Lessons From Other Games

The rules of large card games like Magic: The Gathering are long natural-language texts with many special cases.
Magic was even shown to be **Turing complete** (Churchill, Biderman, Herrick 2019): some questions about a game
state cannot be decided at all. A language that can express everything in Magic is a full programming language.

Bestiarium therefore uses a **bounded language** on purpose: a fixed vocabulary, no loops, a limit on how deep effects
can chain. New mechanics extend the vocabulary instead of adding free-form text.

Prior work worth reading:

| Work                                        | What it shows                                                            |
| ------------------------------------------- | ------------------------------------------------------------------------ |
| **Ludii** (Maastricht University)           | Over 1000 games described with "ludemes", small rule blocks that combine |
| **GDL-II** (General Game Playing, Stanford) | Logic-based game description, including hidden information               |
| **RECYCLE / CardStock**                     | A description language made for card games                               |
| **Forge**                                   | An open-source Magic engine with one script per card                     |

## Three Layers

**1. The kernel.** Turn structure, zones (deck, hand, board, discard), the order in which effects resolve, and the win
conditions. It is a small state machine:

```
step(state, action) -> new_state
```

The kernel is strictly deterministic. Randomness comes only from the [seeds of the match](#seeds-and-randomness).
The kernel changes rarely. It is the "constitution" of the game.

**2. The cards.** Each card is data built from a fixed vocabulary of triggers, conditions, effects and targets:

```yaml
id: 17
name: Fire Wolf
cost: 3
stats: { attack: 3, health: 2 }
abilities:
  - on: played
    effect: damage
    amount: 1
    target: { choose: 1, from: enemy.units }
```

The kernel must define an exact order for effects that apply at the same time. Magic needed its "layer system" late
in its life because it had no such order from the start.

**3. Conformance tests.** A formal proof that a foreign client is correct is not practical. What works instead is a
**reference implementation** plus **test vectors**: _state + action → expected state_. WebAssembly and Ethereum check
their clients the same way. A client is conformant for a rules version if it passes all vectors of that version.

## The Rules Hash and Governance

The card data and the kernel parameters are one JSON document. Its hash is the **rules hash**, and it names one rules
version. The document can live on IPFS, so anyone can fetch a version by its hash.

- **Every match pins the rules hash at its start.** A rule change never affects a running match.
- **Balancing stays possible.** A new rules version can weaken a card that is too strong.
- **Who decides?** At first the Bestia team. Later a vote, for example a Bestia DAO, can approve the next rules hash.
  The contract or the server then points to the new hash.

A rule change proposal should carry evidence, not only an opinion. A bot plays a few thousand matches with the old and
the new rules, and the proposal shows the win rates before and after.

# A Match Without a Server

Each player shuffles only their **own** deck. There is no shared deck that two parties must shuffle together, as in
"mental poker". This makes the protocol much simpler.

## Building Blocks

- **Commitment:** a player publishes `H(value || salt)` and reveals `value` and `salt` later. Nobody can change a
  committed value, and nobody can read it before the reveal.
- **Signed transcript:** every message is signed by its sender and contains the hash of the previous message. The
  chain of messages cannot be rewritten or denied later. Without signatures, a cheat cannot be proven to a third
  party.
- **Merkle commitment of the deck order:** the shuffled deck is the leaf list of a Merkle tree, each position with its
  own salt. A player reveals one card with its Merkle path, and keeps all other cards hidden.
- **Beacon:** an outside source of randomness that nobody controls and that was unknown when the players committed.
  With a chain this is a block hash. With a [server](#the-server-as-referee) it is a public beacon like **drand**.

## Seeds and Randomness

If a player shuffled with their own seed only, they could try millions of seeds offline and keep the one with the best
start hand ("seed grinding"). The shuffle seed therefore mixes in values that were unknown at commit time:

```
shuffleSeed_A = H(secret_A || public_B || beacon)
```

Player A can compute their own deck order. Player B cannot, because B does not know `secret_A`. A cannot grind,
because `public_B` and the beacon came after A's commitment.

Some effects need fresh randomness in the middle of a match: a coin flip, or "your opponent discards a random card".
The seeds cannot help here, because both stay secret until the end. Each player therefore commits to the end of a
**hash chain** `h^n(x)` at the start, and reveals the next earlier value for each random event. The values of both
players together give the random result. No extra round of messages is needed.

## Flow

```mermaid
sequenceDiagram
    participant A as Player A
    participant B as Player B
    participant R as Referee (server or chain)
    A->>B: commit(deck list, secret_A, public_A, hash chain A)
    B->>A: commit(deck list, secret_B, public_B, hash chain B)
    R-->>A: beacon value (after both commits)
    R-->>B: beacon value (after both commits)
    A->>B: reveal public_A
    B->>A: reveal public_B
    Note over A,B: each shuffles their own deck
    A->>B: Merkle root of A's deck order
    B->>A: Merkle root of B's deck order
    loop the match
        A->>B: signed move (+ card leaf and Merkle path)
        B->>A: signed move (+ card leaf and Merkle path)
    end
    A->>R: reveal secret_A, deck list, transcript
    B->>R: reveal secret_B, deck list, transcript
    Note over R: replay and verify, then rate the match
```

1. **Commit.** Both players commit to their deck list, their `secret`, their `public` value and the end of their hash
   chain.
2. **Beacon.** A beacon value appears that is newer than both commitments. Each commitment names the beacon round
   it waits for, for example the current drand round + 2. The order is then fixed by the data, not by trust.
3. **Reveal and shuffle.** Both reveal `public`, shuffle their own deck and commit to its order as a Merkle root.
4. **Play.** Every move is a signed message. A played card comes with its leaf and Merkle path, so the opponent checks
   **at once** that the card really was at that position.
5. **End.** Both reveal their `secret` and deck list. Anyone can now replay the whole match.

## Shuffling During a Match

Many effects shuffle the deck again. A single Merkle root for the whole match is therefore not enough: **every change
to the deck is a signed move with a new root.**

1. An effect says "shuffle your deck".
2. The opponent reveals the next value of their hash chain.
3. The owner shuffles the remaining cards with
   `H(secret_A || chainValue_B || moveNumber)` and sends the new Merkle root.
4. From now on, drawn cards are checked against the new root.

The same pattern covers searching the deck, shuffling a card back in, or putting cards from the top to the bottom.
All of this stays off-chain: it is only one more message between the two players.

| Check                                                           | When                                     |
| --------------------------------------------------------------- | ---------------------------------------- |
| Was the played card really at this position?                    | At once, against the current root        |
| Is a new root an honest shuffle of exactly the remaining cards? | At the end, after `secret` is revealed   |
| Did the player own all cards in the deck at match start?        | At the end, against the ownership record |

## Deck Privacy

Proving card ownership at the start with a **zero-knowledge proof** would keep the deck list hidden forever. But the
decks are revealed at the end anyway. So a commitment to the deck list at the start is enough, and the ownership
check runs at the end.

A zero-knowledge proof is only needed if a deck list must stay secret **after** the match too, for example to hide a
strategy before a tournament. This is a possible later extension, not a requirement.

## A Player Who Stops

A player who sees that they will lose can stop answering and never reveal their seed. Then there is no result and no
proof of a cheat.

The rule is simple: **who does not move or reveal within the time limit loses.** The other player sends the signed
transcript up to the last move to the referee. The penalty is a large rating loss. This works as long as a new account
is expensive, which is true for an MMO account with game progress.

# The Server as Referee

The protocol is verifiable, so nobody must trust the referee blindly. Anyone can replay a match from the signed
transcript and check the referee's decision. This is why the Bestia server can do the job of a chain at the start,
and players never need to send a blockchain transaction.

| Task                           | With a blockchain                    | With the Bestia server                            |
| ------------------------------ | ------------------------------------ | ------------------------------------------------- |
| Card ownership                 | NFT in a wallet                      | Item in the account                               |
| Ownership proof at match start | Archive node or zero-knowledge proof | The server signs "deck X belonged to A at time T" |
| Outside randomness             | Block hash                           | Public beacon, e.g. drand                         |
| Timeout and penalty            | Smart contract with a stake          | Server checks the transcript, rating loss         |
| Rules version                  | Hash stored in a contract            | Hash published by the server                      |

The beacon should come from **drand**, not from the Bestia server itself. drand is free and publicly verifiable, so
nobody can claim the server bent the randomness.

# Moving to a Chain Later

Ownership starts on the Bestia server. If players want it, cards can later move to a blockchain as NFTs. For that move
to be trustworthy, two things are needed from day one:

- **Stable instance ids.** The instance id of a card becomes its token id.
- **A public ownership log.** Every change of owner goes into an append-only log. The server publishes the Merkle
  root of the log at regular intervals, like Certificate Transparency does for TLS certificates. A later contract can
  take over the history, and nobody has to believe that the server changed nothing in between.

The move would be a **bridge**: a player asks for a card to be minted, and the item is locked in the game while the
token exists. The [reasons against a chain at the start](#why-no-blockchain-at-the-start) apply again at that point,
so the bridge is a separate decision.

To keep the cards meaningful without the Bestia server, card stats and art could be stored fully on-chain (stats as
numbers, art as a small SVG), with a contract that has no admin key. The rules hash points to the rules on IPFS.

# The Engine

The engine is a separate artifact in **Rust**, compiled to **WebAssembly**. One implementation for every client is the
best conformance: all clients compute with the same code and get the same result. The test vectors then mainly check
foreign implementations.

| Target                                  | How                                                                          |
| --------------------------------------- | ---------------------------------------------------------------------------- |
| Browser game                            | WebAssembly directly                                                         |
| Zone server (JVM, verifies transcripts) | WebAssembly through **Chicory** (pure Java, no native library), or JNI / FFM |
| Godot client                            | GDExtension (godot-rust), or native through P/Invoke from C#                 |
| Third-party apps                        | WebAssembly or the Rust crate                                                |

**What goes in:** only pure logic, no I/O. The state, `step(state, action)`, the parser and validator for the card
language, shuffling, Merkle commitments, transcript verification and the test vectors. Networking, UI and storage stay
outside.

**Determinism rules,** fixed from the start:

- No floating-point numbers, only integers.
- No iteration over hash maps with a random order. Use ordered maps (`BTreeMap`, `IndexMap`).
- One fixed hash function and one fixed RNG (the engine uses SHA-256 for both), as part of the
  specification.

**Where it lives.** The engine is in the `bestiarium/` directory of
[bestia-behemoth](https://github.com/tfelix/bestia-behemoth). Its README has the rules of the game, the game's own
terms (for example Wellspring, Quick, Ritual, Chain and Initiative) and a list of all cards. Later the engine, the
specification and the test vectors can move to their own repository with their own license. That would make clear
that they are the open protocol and not part of the MMO.

**The cost.** Rust is a new language next to Kotlin, C# and GDScript, with Cargo next to Gradle and a binding layer to
the JVM and C#. Kotlin Multiplatform would be closer to the team and runs on the JVM and in the browser, but the
binding to Godot and C# is much harder. For "open, in the browser, usable by others", Rust is the better fit.

# What Is Built and What Is Missing

The engine is a proof of concept. It plays a full match, proves it and judges it. It is not connected to the game.

## Built

| Part               | What it does                                                                                    |
| ------------------ | ----------------------------------------------------------------------------------------------- |
| Kernel             | Turn, phases, mana, chain, battle and keywords. It works on the public state only               |
| Mulligan           | A master shuffles the start hand back and draws one card fewer                                  |
| Relics and Sigils  | Cards that stay on the field and boost Bestias or give them a keyword                           |
| Abilities          | A card on the field does something when its master pays mana or exhausts it                     |
| Keywords           | 17 keywords, like Flying, Venom, Leech, Warded, Unbreakable, Daunting, Stride and Immune        |
| Leaving the field  | Destroy, Bury, Banish and Regrow. An ability can sacrifice its own card                         |
| Costs              | X in a cost, effects that add mana, and an upkeep that a card asks for at each Dawn             |
| Hidden cards       | Mill and Foresee: the owner proves a milled card, and orders the deck top without showing it    |
| Packs              | Two attackers fight as one, and the attacker names the one that takes the damage                |
| Card set           | "First Hunt": 304 cards in six elements, as one data file. Its hash is the rules version        |
| Commitments        | Shuffle from both masters' random values, Merkle root over the deck order, proof for each card  |
| Shuffle in a match | A new deck order during the match, also for the mulligan, with a fresh random value             |
| Signed log         | Every message is signed and chained to the one before. A judge finds the result or the cheater  |
| Referee            | Takes the messages in order and runs a chess clock. A master who does not answer loses          |
| Referee module     | The referee as a WebAssembly module with a JSON interface. A test runs it on the JVM            |
| Browser demo       | A match against a simple bot, with the signed log and the clocks on the page                    |
| Test vectors       | One recorded match and one recorded signed match. Any other implementation must reach the same  |

The costs follow a rule of thumb: a Bestia gets about two points of attack, health and keywords per mana. Nobody has
played the set between people yet, so the numbers are a first draft. The engine README lists every card and names the
common card game word for each term.

By decision the set has no card with a random result, like a coin flip. Such cards cause arguments and need more
protocol. The only randomness is the order of the decks.

## Missing

**In the game.** None of this exists yet.

- **Messages.** There are no card game messages between client and server. The server would pass the signed entries
  between the two masters and feed them to the referee.
- **Server.** No server runs the referee. Open: which server does it, where a running match is kept, and what happens
  to a match when the server restarts.
- **Shipping the module.** The built referee module is not part of a server image. The build must produce it, because
  no built binary is kept in the repository.
- **Client.** There is no binding for Godot and no card table in the client. The client needs the engine too: it
  holds the master's secret deck order and signs the moves.
- **Player keys.** Each master signs with a key. Open: where the key comes from, where the client keeps it, and how
  the server knows that a key belongs to an account.

**Cards as property.** The match works with any deck list today.

- **Deck building.** The zone saves decks, and opening a starter deck saves one. A window to build them is missing.
- **Ownership check.** At the start of a match the server must check that the master owns the cards of the deck.
- **Trade.** Cards in trades, by post and in the auction house.
- **The result.** A finished match changes nothing: no rating, no reward, no record.

**Protocol.**

- **A real beacon.** The public random value both masters mix into the shuffle is a fixed test value. It must come
  from a source that neither master controls.
- **A match without a server.** Two masters who play directly would hand in their logs afterwards. The referee then
  needs a time window, so that the other master can answer with a longer log.
- **Rules versions.** The rules file has a hash, but nothing publishes a rules file or lets players vote on one.
- **A chain.** Card ownership and the result on a chain stay a later step, see
  [Moving to a Chain Later](#moving-to-a-chain-later).

**The game itself.**

- **Balance.** The cards are a test set. Nobody has tuned costs and numbers.
- **More rules.** Lasting effects only change Bestias. There are no effects that change costs or the rules of a turn,
  no cards with several chosen targets, and no effects that trigger on events other than "played" and "died".
- **A better bot.** The bot plays the most expensive card it can pay. It is good enough for tests, not as an opponent.

# Open Questions

- **Name.** Bestiarium is a working title.
- **Drop rate.** Is 0.01 % per kill right for the number of kills a player makes per hour? Should bosses drop their
  card more often?
- **Pack contents.** How many cards per pack, how are rarities split, and which cards does the starter deck hold?
  [Bestiarium Cards (Review)](/docs/mechanics/society/bestiarium-cards/) proposes an answer.
- **Dealer stock and prices.** How many boosters per dealer and week, and what does each good cost?
- **Matches in the world.** Where do players meet for a match: a tavern table, anywhere, or in the web client too?
  Is there a game against NPCs for players without an opponent?
- **Rewards.** Does winning give anything beyond rating? Real items as prizes would bring back the bot problem.
- **Governance.** Who votes on a rules hash, and how much weight does each vote have? Votes by token amount favor rich
  players.
- **Timing leaks.** Can the time a player needs to answer reveal hidden cards? Does the protocol need fixed answer
  windows?
