---
title: Bestiarium
weight: 1100
aliases: ["/docs/mechanics/ideas/bestiarium/"]
description: A collectible card game inside the game. Mobs drop rare species cards, a dealer sells packs and starter decks, and two masters play a match on a full-screen board. The zone deals the cards and judges the match, and every result changes both masters' rating.
---

**Bestiarium** is a collectible card game played inside Bestia. The cards show the creatures of the world. Wild mobs
drop the card of their species very rarely, and a card dealer sells packs. A master collects cards, trades them,
builds a deck and challenges other masters to a match.

The game has three goals:

1. **A chase in the world.** Like the cards of older MMOs, a rare drop gives players a reason to hunt: "today it
   could happen".
2. **An open game.** The rules are public and machine-readable. Other people can build their own clients, deck
   builders or tournament tools that play with the same cards.
3. **Fair matches.** In the game the zone deals the cards, so no client ever sees the opponent's hand. A
   [match without a server](#a-match-without-a-server), which each master can check afterwards, is built in the engine
   but not used in the game yet.

The rules of a match, the card terms (Wellspring, Quick, Ritual, Chain, Initiative and more) and the list of all cards
are in the [engine README](https://github.com/tfelix/bestia-behemoth/tree/main/bestiarium). The card lists, rarities
and starter decks are on [Bestiarium Cards](/docs/mechanics/society/bestiarium-cards/). How the zone runs a match is
on [Card Matches](/docs/server/gameplay/card-matches/).

# The Cards in the World

## Getting Cards

There are two ways to get cards. Wild mobs drop them, and a card dealer sells them. **Cards can never be crafted.**

### Species Cards From Mobs

Every species in the [Bestia Compendium](/docs/mechanics/bestias/bestia/#bestia-compendium) has its own card, for
example the Wolf Card. A wild mob drops the card of its own species with a chance of **0.01 %** per kill. NPCs like
guards and townsfolk have no card. Species cards are Rare or Ultra Rare, and they never come from a pack.

A player who wants one card must hunt that creature, often in one biome or region. This is the chase: "today it could
happen".

Every card is its own copy and does not stack. A copy keeps its **origin**: the world, the date and the master who
found it. A card found in the first week of a world can then be told apart from a later one. The origin also moves
with a card to a [chain later](#moving-to-a-chain-later).

### The Card Dealer

A card dealer stands beside the market hall in each of the **three largest settlements** by population. The dealer
sells for coin and buys nothing back. The coin goes to the world reserve, so the dealer is a
[coin sink](/docs/mechanics/towns-trade/economy-trade/).

| Good                    | Content                                                 | Price | Stock       |
| ----------------------- | ------------------------------------------------------- | ----- | ----------- |
| First Hunt Starter Deck | A fixed 60-card deck of one element, six to choose from | 2,500 | Unlimited   |
| First Hunt Booster      | A sealed pack of 15 random "First Hunt" cards           | 1,000 | 50 per week |
| Card Album              | Holds a collection of cards, see [below](#card-album)   | 5,000 | Unlimited   |

Prices and stock are server settings (`cards.dealer`). The **weekly booster stock** fills up again at the start of
each real week. The limit keeps the sink steady and makes it harder for bots to turn farmed coin into packs. Nobody
may harm the dealer. A dealer who dies anyway, of the cold for example, comes back after an hour.

A double click opens a pack, and its cards go into the bag. A pack whose cards do not fit stays sealed. A booster
holds 15 cards: one Wellspring, ten Common, three Uncommon and one Rare. In one booster of eight, the Rare is Ultra
Rare instead. The booster's item text shows the chance to find one given card. A starter deck holds a fixed list of
60 cards, and opening it also saves the list as a deck.

The rarest cards come from the world, not from the dealer. If packs held every rare card, the price of a card at the
auction house would fall to the price of a pack, and the drops would stop mattering.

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

# Decks

A master builds decks in the **deck builder** window. It opens from the Decks button of the Card Album and of the
master profile. The owned cards are on the left, with filters for element, kind and rarity, and the deck is on the
right. The window counts the cards, warns about too many copies or missing cards, and shows the master's
[rating](#rating) and record in its header.

| Rule             | Value                                |
| ---------------- | ------------------------------------ |
| Cards in a deck  | At least 60, no maximum              |
| Copies of a card | At most 4. Wellsprings have no limit |
| Decks per master | 10                                   |
| Deck name        | Up to 32 characters                  |

A master may save a deck that breaks the rules yet, as a **draft**, and build it over time. A deck is **playable**
when the rules allow it and the master owns every copy it names. A master owns the copies in the bag and in the card
albums in the bag, unless they are worn or promised in a trade.

Ownership counts only when a match starts. The cards are not locked during the match, so a master may sell a card
while playing with it. The next match then refuses the deck.

# Playing a Match

## The Challenge

Matches happen anywhere in the world, between two masters who stand close together. A master right-clicks another
master and picks **Challenge to a card match**, then picks one of the own playable decks. The challenge fails when
the other master is more than 10 m away, already plays or answers another challenge, or when the deck is not playable.

The challenged master sees the challenge in the invitation tray, with the challenger's rating. The challenge stands
for **30 seconds** on the server. The prompt runs out after 25 seconds and declines, so a Yes always leaves a few
seconds to pick a deck:

- A master may name a **default deck** in the deck picker ("Always play this deck when challenged"). It is kept on
  this computer only. With a playable default deck, a Yes accepts at once.
- Without one, a Yes opens the deck picker, with a bar for the time left. Cancel declines.

A decline or an expired challenge tells the challenger. On an accept the zone checks both decks again, shuffles them
and deals. The challenger sits first.

## The Board

The match opens on a board over the whole screen, like the [world map](/docs/mechanics/world/world-exploration/). The
opponent sits at the top, the master at the bottom, and the chain is in the middle. A side panel shows both masters'
health, mana, deck, hand, grave and clock, the phase tracker (Dawn, First Main, Attack, Guard, Second Main, Dusk) and
a log of the moves. The chat stays open over the board, so the masters can talk.

The world goes on behind the board. A master at the table can be attacked, which [ends the match](#how-a-match-ends).

- **Cards that can be used now** wear a ring. Hovering a card shows it large, with its full text.
- **Aiming.** A card that needs a target is pressed and dragged: a glowing beam follows the mouse and snaps onto a
  ringed target. A click on the card, then on the target, works too. The beam is cyan for spells and abilities,
  orange for guards and green for packs.
- **Attack.** A click marks an attacker. Dragging an attacker onto another Bestia forms a pack, where the rules allow
  one.
- **Guard.** The defender drags each guard onto the attacker it blocks. Each attacker and its guards then stand face
  to face.
- **Prompts** ask for the mulligan, an upkeep, an X cost, a discard, and the order of the deck's top cards.

The client only offers moves the rules allow, and the zone decides. A move the zone refuses changes nothing.

## The Clock

Each master has a chess clock: **10 minutes**, plus **15 seconds** for each move. Only the clock of the master the
match waits for runs. Both values are server settings (`cards.match`).

## How a Match Ends

| End          | When                                                                        | Result             |
| ------------ | --------------------------------------------------------------------------- | ------------------ |
| Played out   | The rules end the match: a master falls to 0 health or cannot draw          | Win, loss or draw  |
| Conceded     | A master concedes: the Concede button or Escape, after a question           | The master loses   |
| Timeout      | A master's clock runs out                                                   | The master loses   |
| Disconnected | A master leaves the game                                                    | The master loses   |
| Walked away  | A master moves more than 10 m from the table, the spot between both masters | The master loses   |
| Attacked     | Either master is in combat                                                  | Aborted, no result |

Every end except an aborted match changes the rating. An attack aborts the match without a result, so nobody can win
by sending a mob or a friend at the opponent.

A result screen shows the result, the reason, the rating before and after, and the master's record.

## Rating

Each master has a card rating, starting at **1000**. A finished match changes both ratings by the
[Elo](https://en.wikipedia.org/wiki/Elo_rating_system) rule with **K = 32**: a win against a stronger master gains
more than a win against a weaker one. Each master also keeps a record of wins, losses and draws. The rating shows in
the challenge prompt, in the deck builder and on the result screen.

A win gives nothing but rating. Real items as prizes would bring back the bot problem, see
[Open Questions](#open-questions).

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

{{< alert context="info" text="**Not used in the game yet.** The engine builds the protocol in this section and the next two, and its test vectors prove it. The game plays the simpler way: the [zone deals](#playing-a-match)." />}}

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

| Check                                                           | When                                                    |
| --------------------------------------------------------------- | ------------------------------------------------------- |
| Was the played card really at this position?                    | At once, against the current root                       |
| Is a new root an honest shuffle of exactly the remaining cards? | At the end, after `secret` is revealed                  |
| Did the player own all cards in the deck at match start?        | At the end, see [Proving Ownership](#proving-ownership) |

## How a Cheat Is Caught

![How a match without a server catches a cheat](images/bestiarium/cheat-detection.svg "The flow of a match without a server. Each cheat on the right sits beside the step that stops or catches it. The two red ones are not solved yet, see below.")

The opponent's own client catches most cheats at once. The referee catches two only at the end, when it replays the
match: a dishonest shuffle and a card the master does not own. A master who is caught loses the match. The penalty
must cost more than a won match is worth, so that a cheat does not pay even when it works for a while.

Two problems are not solved yet: [proving ownership](#proving-ownership) and a deck order that
[the owner can read](#the-owner-knows-the-own-deck-order).

## Deck Privacy

Proving card ownership at the start with a **zero-knowledge proof** would keep the deck list hidden forever. But the
decks are revealed at the end anyway. So a commitment to the deck list at the start is enough, and the ownership
check runs at the end.

A zero-knowledge proof is only needed if a deck list must stay secret **after** the match too, for example to hide a
strategy before a tournament. This is a possible later extension, not a requirement.

## Proving Ownership

The deck stays hidden during the match, so the opponent cannot check ownership at the start. The check needs the
owner of each card **at the start of the match**, not at the end: a card may be sold during a match. There are three
ways:

| Way                       | How                                                                                                                                                           | Cost                                                                            |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| Proof against an old root | The commit names a published root of the ownership log, or a block. At the end the master reveals the deck as copy ids, each with a Merkle path to that root. | The referee needs only the published roots, not the old state                   |
| Archive                   | The referee looks up the owner of each copy at the start time in its own history                                                                              | The referee keeps the whole history, like an archive node                       |
| Signature at the start    | The server sees the deck list and signs "owned by A at time T". The opponent gets only a hash                                                                 | The server must be online for every match start, and both players must trust it |

The first way works with the Bestia server and with a chain alike. It needs two things that do not exist yet: the
[ownership log](#moving-to-a-chain-later) with published roots, and a proof that "copy X belonged to A under root N".
Deck lists also name kinds of cards (rules ids) today, not copies. A proof needs the copy ids in the commitment.

A check at the end is enough if a caught master loses and pays a penalty. The opponent learns only at the end that the
deck was not owned, but the result then goes against the cheater.

## The Owner Knows the Own Deck Order

The deck order follows from the owner's secret, the opponent's value and the beacon. After the beacon the owner knows
all three. A normal client does not show the order, but a modified client can compute it and show the next draws. The
same holds after each reshuffle, as soon as the opponent's hash chain link arrives.

The opponent cannot see the order, because each position has a salt from the secret. The owner cannot choose the
order either: a stacked deck is caught at the end. But knowing the next cards is a real advantage, for example when
deciding on a mulligan or whether to hold a card back.

Matches on the game server do not have this problem. The zone holds both secrets, and a client gets only its own hand.

Two ways would fix it for matches without a server:

- **A random card per draw.** The master commits to the deck as a set, without an order. Each draw picks one of the
  remaining cards from the owner's secret and a fresh hash chain link of the opponent. The opponent reveals that link
  only for this draw. So the owner learns a card only when drawing it, and the opponent never learns it. This reuses
  the hash chain the engine already has, and it costs one message from the opponent per draw. An effect that looks at
  the deck top, like Foresee, fixes those top cards when it shows them.
- **A shared shuffle**, as in "mental poker". Both masters encrypt and shuffle the deck in turn, so nobody knows the
  order. For each draw the opponent removes their layer from one card. This needs more cryptography, and a proof that
  each shuffle was honest.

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

| Target                               | How                                                                 |
| ------------------------------------ | ------------------------------------------------------------------- |
| Browser game                         | WebAssembly directly                                                |
| Zone server (JVM, deals the matches) | WebAssembly through **Chicory** (pure Java, no native library)      |
| Godot client                         | None: the zone deals, and the client reads the typed views it sends |
| Third-party apps                     | WebAssembly or the Rust crate                                       |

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

## Built

**In the game.**

| Part             | What it does                                                                           |
| ---------------- | -------------------------------------------------------------------------------------- |
| Card items       | 377 cards, each an item with a rarity and a link to its rules card                     |
| Drops and dealer | Species cards drop from mobs. Dealers in the three largest towns sell packs and albums |
| Packs            | Boosters and six starter decks open into the bag                                       |
| Card Album       | Holds up to 1000 cards as one item                                                     |
| Decks            | Up to 10 decks per master, drafts included, with the rules and ownership checked       |
| Deck builder     | A client window to build and save decks                                                |
| Matches          | Challenge, answer, deal, clock and the early ends, run by the zone with the engine     |
| Board            | The full-screen board with aiming, guards, prompts and the result screen               |
| Rating           | Elo rating and record per master                                                       |

**In the engine.**

| Part               | What it does                                                                                   |
| ------------------ | ---------------------------------------------------------------------------------------------- |
| Kernel             | Turn, phases, mana, chain, battle and keywords. It works on the public state only              |
| Table              | The dealer the zone runs: holds both decks, deals, and gives each master only the own view     |
| Mulligan           | A master shuffles the start hand back and draws one card fewer                                 |
| Relics and Sigils  | Cards that stay on the field and boost Bestias or give them a keyword                          |
| Abilities          | A card on the field does something when its master pays mana or exhausts it                    |
| Keywords           | 17 keywords, like Flying, Venom, Leech, Warded, Unbreakable, Daunting, Stride and Immune       |
| Leaving the field  | Destroy, Bury, Banish and Regrow. An ability can sacrifice its own card                        |
| Costs              | X in a cost, effects that add mana, and an upkeep that a card asks for at each Dawn            |
| Hidden cards       | Mill and Foresee: the owner proves a milled card, and orders the deck top without showing it   |
| Packs              | Two attackers fight as one, and the attacker names the one that takes the damage               |
| Card set           | "First Hunt": 377 cards in six elements, as one data file. Its hash is the rules version       |
| Commitments        | Shuffle from both masters' random values, Merkle root over the deck order, proof for each card |
| Shuffle in a match | A new deck order during the match, also for the mulligan, with a fresh random value            |
| Signed log         | Every message is signed and chained to the one before. A judge finds the result or the cheater |
| Referee            | Takes the messages in order and runs a chess clock. A master who does not answer loses         |
| Referee module     | The referee as a WebAssembly module with a JSON interface. A test runs it on the JVM           |
| Browser demo       | A match against a simple bot, with the signed log and the clocks on the page                   |
| Test vectors       | One recorded match and one recorded signed match. Any other implementation must reach the same |

The costs follow a rule of thumb: a Bestia gets about two points of attack, health and keywords per mana. Nobody has
played the set between people yet, so the numbers are a first draft.

By decision the set has no card with a random result, like a coin flip. Such cards cause arguments and need more
protocol. The only randomness is the order of the decks.

## Missing

- **An opponent without a master.** There is no match against an NPC yet.
- **Matches without the zone.** Two masters who play directly, with the [signed log](#a-match-without-a-server).
  This needs player keys, a real beacon, a time window for the referee, a way to
  [prove ownership](#proving-ownership), and a deck order that
  [the owner cannot read](#the-owner-knows-the-own-deck-order).
- **Rules versions.** The rules file has a hash, but nothing publishes a rules file or lets players vote on one.
- **A chain.** Card ownership and the result on a chain stay a later step, see
  [Moving to a Chain Later](#moving-to-a-chain-later).
- **Balance.** The cards are a first draft. Nobody has tuned costs and numbers.
- **More rules.** Lasting effects only change Bestias. There are no effects that change costs or the rules of a turn,
  no cards with several chosen targets, and no effects that trigger on events other than "played" and "died".
- **Art.** The cards show a placeholder in the art box.

# Open Questions

- **Name.** Bestiarium is a working title.
- **Drop rate.** Is 0.01 % per kill right for the number of kills a player makes per hour? Should bosses drop their
  card more often?
- **An NPC opponent.** Who plays it, how strong is it, and does a match against it count for the rating?
- **Rewards.** Does winning give anything beyond rating? Real items as prizes would bring back the bot problem.
- **Governance.** Who votes on a rules hash, and how much weight does each vote have? Votes by token amount favor rich
  players.
- **Ownership proof.** Which of the [three ways](#proving-ownership) checks ownership in a match without a server?
- **Hidden deck order.** A random card per draw, or a shared shuffle? See
  [The Owner Knows the Own Deck Order](#the-owner-knows-the-own-deck-order).
- **Timing leaks.** Can the time a master needs to answer reveal hidden cards? Does a match need fixed answer windows?
