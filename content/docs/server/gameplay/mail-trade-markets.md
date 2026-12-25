---
weight: 445
title: Mail, Trade & Markets
description: How the zone moves goods between players - letters and parcels through the post and its couriers, face-to-face trades, street stalls, and the auction houses with their trade agreements.
---

Every way goods change hands between players keeps one rule from [Items & Inventory](/docs/server/gameplay/items-and-inventory/):
goods are in exactly one place at any time. The design rules are on [Postal Service](/docs/mechanics/towns-trade/postal/)
and [Economy & Trade](/docs/mechanics/towns-trade/economy-trade/). The code lives in
`servers/zone-server/.../postal/`, `trade/` and `auction/`. Most of it runs off the tick, because every request
reads or writes the database; the world is only borrowed for reach checks and the live bags.

# The post

## Letters

`LetterService`: a letter goes by pigeon to a master's name, arrives at once and is kept in the recipient's mailbox for
a while. A letter arriving publishes `LetterArrivedEvent`, which reaches the game (`LetterArrivedSMSG`) and the web
client. Letters are delivered as written; the clients mask bad words on display (see
[Party, Guild & Chat](/docs/server/gameplay/party-guild-chat/#bad-words)).

## Post offices

`PostOffices` knows two kinds: the generated ones, one in every village and town, kept by a postmaster NPC, and the
ones players build in their towns. Both are named by an int, as parcels and masters store them: the settlement index
for a generated office, a fixed base plus the town id for a player one. A window is open only while its postmaster is
on shift or its town's sign stands (`PostCounter`). Player offices can be upgraded (`office/upgrade/`). Each master has
a home office where parcels for them arrive.

## Parcels

`ParcelService`: a parcel is sent at a post office, carried by the coach, and collected at the recipient's home office.
The recipient may also refuse it or forward it.

- `Freight` says what a parcel may weigh and what sending it costs; `QuoteParcelCMSG` asks before paying.
- `CoachTimetable`: the coach leaves on the hour set by the office level, counted from the epoch, so every office of a
  level departs at the same times and a player can learn them. It takes twice as long as a walking master, so the
  departure and the road distance (`RoadDistance` over `TownRoads`) give a parcel's latest arrival.

## Couriers

Players can carry the mail faster than the coach (`CourierService`). A courier takes parcels from an office's route
board as a sealed mail sack and delivers it at the destination office. `RouteLevel` keeps a carrier off roads whose
danger is far above its own level.

- The sack carries the **postal seal**, item enchantment 1 (`PostalSeal`). A courier who is killed drops its mail sacks
  but keeps the rest of the bag (`MailSackDropSystem`). Nobody else can keep a fallen sack: a `GroundPickupRule` has a
  say, and when the seal's time on the ground runs out, `SealReturnSystem` sends the sack back to the post.
- A bestia under `COURIER` orders runs the mail too (`BestiaMailRuns`), by the same route board rules; its master
  answers for it.
- Other features hand goods over at the post desk through `OfficeDeliveries`, such as the sealed crate of a transport
  commission.

# Face-to-face trades

`TradeService` runs a trade between two players standing together: request, answer, offer and retract items or party
bestias, lock, confirm.

- **Sessions live in memory.** `TradeSession` holds one trade; only `TradeService` changes it, always inside
  `synchronized(session)`, because handlers run on IO threads and the range check on the tick.
- **Offered goods are reserved in place.** The moment an item is offered it is marked on its owner's container row
  (`InventoryService.reserveForTrade`) and taken out of the live inventory, so it cannot be dropped, eaten or crafted
  while it sits in the window. The row never leaves its owner. An offered bestia stays in the world until the trade
  goes through, and the trade fails if its bag changed in the meantime.
- **One transaction at the end.** `TradeSettlement` moves the items and the bestias together, or nothing.
- **Crash recovery is one column.** A trade that existed only in memory is gone after a restart, so
  `TradeReservationCleanupBootRunner` frees every reservation of this node's trades. A trade id carries the node
  that opened it, so another node's open trades are left alone.
- **Face to face throughout.** `TradeRangeSystem` checks twice a second and ends a trade whose parties walked apart.

Trading needs Basic Skill rank 1.

# Street stalls

A Trader puts down a stall, lists goods from their bag on it, and other players buy on the spot (`StreetStalls`).
Listed goods move into an escrow container per listing, so they are in one place at any time. The stall itself is only
a live entity: `StreetStallSystem` packs it up when its hour is over or its seller walks away or leaves, and the goods
go back to the seller, also after a restart.

# Auction houses

`AuctionService` runs the markets: the shared one of the start towns, and the houses players build with Trade Post
Owner (`PlayerAuctionHouse`). Goods move in the database first and are mirrored into the live inventory after the
commit, as in a trade. Since a client can name any entity, `AuctionHouses` checks on every request which house the
player actually stands at.

- **Listings.** `ListingTerms`: a fixed price, or an auction of 1, 2 or 5 days with a starting bid and an optional
  buyout above it. Listed goods sit in escrow.
- **Fees.** `AuctionFees`: a share of the asking price, paid up front, which returns to the world reserve rather than
  being burned. A player house adds its owner's fee, half to the house's till and half to NPCs. The start towns' houses
  have no owner and no owner fee. The owner collects the till (`CollectAuctionTillCMSG`).
- **Trade agreements.** Two house owners can link their houses (`TradeLink`): every house of each shows the listings
  of every house of the other. Goods bought or won from a linked house wait there as an `AuctionPickup`, to be
  collected in person or sent by post. Unclaimed by its expiry, a pickup goes back to the seller, who keeps the payment.
- **A house that closes** sends its goods to their sellers and running bids to their bidders.
