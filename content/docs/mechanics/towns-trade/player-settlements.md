---
weight: 660
title: Player Settlements
description: "How players found their own towns: the city sign, the sphere of influence that grows with every building, the post office and auction house a town can hold, and what happens when the sign falls."
---

The world generates its towns. Players can found more. A [Prospector](/docs/mechanics/master/survival-tree/#prospector)
with [Founder](/docs/mechanics/master/survival-tree/#skill-founder) plants a **city sign**, and a settlement grows around
it. The skill only starts the town. It grows because players keep building inside it.

A player settlement is what makes four buildings possible: a [post office](/docs/mechanics/towns-trade/postal/#in-player-cities),
an [auction house](/docs/mechanics/towns-trade/economy-trade/#building-an-auction-house), a
[storage center](/docs/mechanics/bestias/bestia-storage/#storage-centers) and an [inn](#the-inn). None of them works
anywhere else.

{{< alert context="info" text="**Conventions used on this page.** Durations are in **real time**, distances in metres on the ground." />}}

# Founding

## The Sign Site

The founder names the town and casts Founder on the ground. The cast plants a **sign site**, not a sign:

- The name is fixed. It is unique in the world, 3 to 24 characters, and follows the rules for guild names.
- The site claims the spot at once. No other founder can plant a sign too close to it.
- Anyone may help build the sign. It takes **10 min** of work.
- The settlement only exists once the sign is finished. Until then there is no sphere, no map entry and no post office.
- A site that is destroyed, or that nobody works on for **24 h**, disappears.

<figure class="figure d-block my-4">
  <a href="/images/artwork/founding.jpg"><img class="figure-img img-fluid rounded" src="/images/artwork/founding.jpg" alt="Concept art: a town is founded" loading="lazy"></a>
  <figcaption class="figure-caption">A town is founded</figcaption>
</figure>

A master can found one settlement at a time. While their sign or sign site stands, Founder refuses to cast.

## Where a Town May Stand

- At least **5 km** from the centre of every other settlement: generated ones (hamlets too), player towns and sign
  sites.
- Outside every [ward stone](/docs/mechanics/society/pvp/#protected-zones) field.
- At least **1 km** from every awake [Empyrite Seed](/docs/mechanics/society/guild-strongholds/#empyrite-seeds).
- Not within 5 km of a town that [fell](#when-the-sign-falls) less than 48 h ago.

Because of the 5 km rule, every player town has room for an auction house of its own.

# The Sphere of Influence

The sphere is a circle around the sign. Its size depends on what is built in it.

**Radius = 150 m + 25 m per building point**, up to **500 m**.

Every finished player structure inside the sphere counts:

| Structure                                  | Building points |
| ------------------------------------------ | --------------- |
| Post office, auction house, storage center, inn | 5          |
| Each level a post office was raised by     | 1               |
| Crafting station (workbench, forge, ...)   | 1               |
| Wall, floor or stairs piece                | 0.1             |
| Campfire, war banner                       | 0               |

A structure counts if it stands inside the current radius. So a town grows outwards: a building on the edge pushes the
edge a little further.

## Town Levels

A player settlement starts as a **Village**. It rises a level once its buildings are worth enough points **and** its
people gave the gold for it:

| Level   | Building points | Gold     | What it allows                                                     |
| ------- | --------------- | -------- | ------------------------------------------------------------------ |
| Village | -               | -        | A post office, an inn, crafting stations and houses                |
| Town    | 14              | 100,000  | An auction house and a storage center; post office level 2         |
| City    | 30              | 250,000  | Post office level 3                                                |

- **Anybody may give gold** at the city sign, as a [town work](/docs/mechanics/towns-trade/settlements/#town-works). The
  gold returns to the world reserve, and donors earn honor as for any town work.
- **The gold stays given.** If buildings are lost and the points drop below the level, the town falls back a level
  until it is built up again. What stands, stays.
- A settlement that falls loses its level and its gold. If it rises again, it starts as a Village.

**Anybody may build in a player settlement.** The founder does not decide who builds, and nobody needs permission.
Houses, crafting stations and town buildings only go up in a settlement, within 30 m of the sign or of a building that
is already there. [Where to Build](/docs/mechanics/towns-trade/where-to-build/) has the rules.

# The City Sign

The sign is the heart of the town. It can be attacked like any building, and the town makes it stronger.

| Value         | Base    | Per building point | Highest  |
| ------------- | ------- | ------------------ | -------- |
| HP            | `2,000` | `+500`             | `30,000` |
| DEF           | `10`    | `+2`               | `60`     |

A bare sign falls to a small party. A grown town needs a siege, so an attacker has two ways in: knock down the town's
buildings first so the sign gets weaker, or go straight for the sign.

The sign heals **1% of its HP per minute** once nobody has hit it for **5 min**.

Destroying a town costs **no honor**.

At the sign, the founder can:

- **Hand the town over** to a master standing nearby who has Founder and no settlement of their own. They must accept.
  The old founder can found again after Founder's cooldown.
- **Tear the sign down**, but only while no post office, auction house, storage center or inn stands in the sphere. This
  ends the town without the 48 h lock below.

## When the Sign Falls

When the sign is destroyed, the town ends:

- The sphere is gone and the town leaves every map.
- Every building that only works in a settlement **stops working**:
  - The **post office** is [lost](/docs/mechanics/towns-trade/postal/#losing-an-office). Waiting sacks go on through the
    nearest other office with their promise kept. Masters who had it as their home get the nearest office instead.
  - The **auction house** closes. Every listing is posted back to its seller, and every bid back to its bidder. The
    till is posted to the owner.
  - The **storage center** closes. Stored Bestias stay safe in the storage; masters use another center or their ledger.
  - The **inn** closes. Masters who had it as their save point get the nearest start town instead.
- Those buildings **decay**. A building at full HP breaks after **96 h**; a damaged one sooner. They cannot be repaired
  outside a settlement.
- For **48 h** nobody can found a town within 5 km of the fallen sign.

After 48 h anyone with Founder can **reclaim** the place. A new sign near the old buildings brings them back into a
sphere: they stop decaying, start working again and can be repaired. The reclaimed post office starts with no sacks and
no residents.

# The Inn

A player town gets an [inn](/docs/mechanics/towns-trade/settlements/#the-inn) when its players build one from an Inn Kit
(a [Carpentry](/docs/mechanics/master/craftsman-tree/#skill-carpentry) Lv. 3 recipe). It follows the rules of the
post office: one per settlement, no owner, 5 building points. It is always open: it sets the save point and tends
Bestias like the innkeeper of a generated town, for the same fee. It stops working when the city sign falls.

# Repairing

Any player structure inside a settlement can be repaired. Outside a settlement it cannot.

1. **Deposit materials.** Open the building and put in a share of its kit's materials. Restoring all of its HP needs
   **half the kit**; a smaller repair needs its share, rounded up per material.
2. **Work on it**, like a construction site. Restoring all of its HP takes **half the kit's build time**. Anybody can
   help.

Materials are used up as HP comes back. Leftovers stay in the building for the next repair. The sign has no kit, so it
needs only work: up to 5 min.

# On the Map

A player town appears on the [world map](/docs/mechanics/world/world-exploration/) for everyone who has charted the
spot of its sign, in the game and in the [companion app](/docs/mechanics/companion-app/). The map shows its sign under
its name, and its post office, auction house, storage center and inn as services of the town.

{{< alert context="warning" text="All numbers on this page are placeholders. Not built yet: the sphere's outline on the map, and repairing wall, floor and stair pieces from the client, which cannot click them." />}}
