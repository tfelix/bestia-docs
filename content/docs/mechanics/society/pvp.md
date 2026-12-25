---
weight: 1000
title: PvP & Honor
description: "How honor and reputation shape player conflict in Bestia: NPC memory, penalties for griefing, protected and war zones, and redemption at the Shrines of Atonement."
---

In Bestia, players can perform malicious actions that negatively impact others. This is by design, but there are incentives to discourage such behavior, especially to protect low-level players from griefing. Players who maintain good behavior and increase their honor level will receive rewards. Conversely, those with negative honor will gain a bad reputation and face repercussions, potentially becoming targets for player-initiated hunts.

Nobody can harm what they own. A player's own skills, attacks and fires never hurt the player, their bestias or their crafting stations, anywhere in the world. This also means a player cannot knock down their own station.

# Reputation System

Honor belongs to a Bestia Master, not to the account. Each Master of an account has their own. It is tracked on two levels:

- **Global honor.** What the whole world thinks of the Master. Certain actions change it at once.
- **Local honor.** What the people of one settlement think of the Master. Most actions change only this.

Local honor itself starts with a single person and travels from there:

1. **The witness holds a grudge.** A townsperson who saw a misdeed remembers it personally. Only this person knows at first. Their shop prices and their mood towards the Master change straight away.
2. **The town hears of it.** Over the next [Bestia day](/docs/mechanics/world/environment/#in-game-time) the witness tells the people around them. Half of their grudge becomes the settlement's local honor, so every townsperson there now treats the Master the same way.
3. **Nearby towns hear of it.** Once a settlement's local honor falls below **-100**, the news spreads to the towns around it as a rumour. It reaches them at walking pace, and it weakens with distance: a village next door hears most of it, a town far away hears little or nothing. Their townsfolk mention the Master by name when asked about recent events.

Players start with a global **20 honor** and every settlement starts with a **local honor of 10** towards every new Master. A settlement whose local honor falls below **-100** remembers it permanently. Values above that slowly return to the default.

Global honor has a ceiling of **+100**. Good deeds beyond that are not banked, so a Master cannot save up honor and then spend it on a massacre.

## Witnesses

Most honor loss needs a witness. A witness is a townsperson or another player who can see the offender at that moment, or the offence happens inside a settlement. A player who sees it costs the offender only the global part of the loss, because players do not set a town's prices. A misdeed that nobody saw costs nothing, with one exception: the [Protected Zones](#protected-zones) see everything.

# Self-Defense

Players can always defend themselves without any penalty.

The first player who harms another player becomes the **Aggressor** for **180 seconds**. Everybody can see this as a debuff. Harming the Aggressor back, or killing them, costs no honor and has no other negative effect. A defender never becomes the Aggressor by fighting back.

A player who attacks an Aggressor that is fighting somebody else is defending too. They also stay free of penalty.

An Aggressor who closes the game stays in the world for **20 seconds**, like a player who was just hit.

# Negative Honor

Due to the presence of multiple factions with differing interests, defining universally bad behavior can be complex. However, certain core actions are universally considered griefing and will result in honor loss. The following actions lead to a loss of honor (usually an NPC or other player must be present in order for the honor loss to occur):

| Malicious Action                                | Global Honor Loss | Local Honor Loss |
| ----------------------------------------------- | :---------------: | :--------------: |
| Killing NPC                                     |        -10        |       -60        |
| Killing player in non-opposing faction          |        -10        |       -50        |
| Killing player in opposing faction w/ -10 Lv.\* |        -5         |       -10        |
| Killing a Player's Bestia                       |         0         |        -2        |
| Stealing Item (Mundane)                         |         0         |       -10        |
| Stealing Item (Superior)                        |        -5         |       -20        |
| Stealing Item (Rare)                            |        -10        |       -30        |
| Stealing Item (Legendary)                       |        -15        |       -40        |
| Damaging a Building >10% HP                     |        -2         |       -10        |
| Dispelling a ward stone                         |        -5         |       -20        |
| Destroying a ward stone                         |        -20        |       -100       |
| Abandoning an accepted commission               |        -5         |       -20        |
| Killing a town's sacred bestia near it          |        -2         |       -25        |
| Breaking a town's custom                        |         0         |        -5        |

\* The victim is at least 10 levels below the attacker. Killing an opposing-faction player who is not this far below carries no honor penalty.

The local loss falls on the witness first and reaches the settlement later, as described in the [Reputation System](#reputation-system). Killing or harming an [Aggressor](#self-defense) is never a malicious action, whoever the victim is.

Guild structures, such as a Stronghold's Empyrite or a War Banner, can only be damaged by guilds with Official Guild
Approval, and doing so costs no honor. See [Guild Strongholds](/docs/mechanics/society/guild-strongholds/#who-may-attack).

Abandoning a commission means dropping an assigned contract from the quest log, or dumping the cargo — not merely failing at it or running out of time. The local honor loss falls on the **town of the board where the contract was signed**: that town is its broker. The forfeited [collateral](/docs/mechanics/world/questing/#collateral) is a separate, purely financial consequence on top.

If no negative honor is received for a full [real-time](/docs/mechanics/world/environment/#in-game-time) day, the accumulated negative honor decays by 1 point per real-time day. The time a Master is offline counts too. Positive honor can be earned on top of that.

{{< alert context="warning" text="The decay rate is an **initial value for balancing**. At 1 point per day a single NPC kill (-10 global) takes ten days to fade, which may turn out too slow." />}}

{{< alert context="warning" text="**Not decided yet:** whether burning the fields around a town or felling its woods costs honor. Today it does not, although it is the main way to [hurt a settlement](/docs/mechanics/towns-trade/settlements/#what-you-can-break)." />}}

If a player steals something that belongs to an NPC or another player, they lose honor for each item taken, depending on the item level. Stealing means picking up an item from a storage space that does not belong to the player. The owner can also grant certain players access rights to a chest; in this case, removing items is not considered stealing.

Goods that fall out of somebody's keeping count as theirs too: what a knocked-down chest or crafting station held (such as a mint's gold bars or the egg on a breeding farm), the till of a destroyed auction house, and the goods of a robbed mail sack. Picking them up is stealing, unless they are your own. A Trader with [Honorable Citizen](/docs/mechanics/master/scholar-tree/#skill-honorable-citizen) makes thieves of their goods lose up to twice as much honor.

**Note**

Looting a dead NPC or player, however, does not lead to a reduction of honor.

When effects are calculated, the global honor, the settlement's local honor and the personal grudge of the townsperson the Master deals with are added together. Once a player's honor drops below 0, negative effects begin to take place. These effects include:

| Honor Amount | Effect                                                                                                                |
| ------------ | --------------------------------------------------------------------------------------------------------------------- |
| < 0          | No more advantages from NPCs and the NPC will act unfriendly                                                          |
| < -60        | Some NPCs might start to act hostile, attacking the player or fleeing. Trading is no longer possible.                 |
| < -100       | NPCs will permanently remember the player and spread the word, so more NPCs start to act hostile towards the player.¹ |

¹ The word only spreads once a settlement's local honor drops below -100; the global honor part has no effect here.

Prices for trades with an NPC, when negative local honor is present, are calculated as follows:

```text
price_inc_percent = -5/3 * honor
```

This formula only applies while the combined honor is in the `(0, -60]` range. At exactly `-60` the price increase reaches `+100%`, and below `-60` trading with the NPC is no longer possible at all (see the effects table above).

The same share comes off what the merchant pays for goods the player sells. A merchant who dislikes a Master charges more and pays less.

A positive combined honor can earn a small discount, but it never closes the gap between what a shop sells for and what it buys for. A shop always [buys lower than it sells](/docs/mechanics/towns-trade/settlements/#shops-and-stock), whoever is at the counter.

# Positive Honor

A positive honor level leads to very friendly NPCs, which might even give the player discounts or gifts from time to time. To increase your honor level again, you can:

- Kill a player with negative honor, which is indicated by certain debuffs visible to other players.
- Help an NPC, for example by healing or resurrecting a dead NPC.
- Defend an NPC or a low-level player from an [Aggressor](#self-defense). The same Aggressor counts once a day.
- Complete an NPC's quest, or fulfil an assigned player [commission](/docs/mechanics/world/questing/). The local honor goes to the town of the board where you signed it.
- Return a stolen item to its rightful owner (see the **Thief** mechanic below).
- Donate to a [town work](/docs/mechanics/towns-trade/settlements/#town-works): every 10,000 gold given to one work earns
  `+1` global honor and `+5` with that town, up to ten times per work. No witness is needed.
- Help end a [world event](/docs/mechanics/world/world-events/) that threatens a town, such as an apex bestia or a rift.
  You earn honor in the world and with the town nearest the event, without having to accept anything.
- Keep a town's [customs](/docs/mechanics/world/pantheon/#customs): `+2` with that town.
- Lay one of the three richest offerings at a town's [feast](/docs/mechanics/world/pantheon/#feasts): `+15` with that town,
  and `+1` global honor if you are there when the feast ends.
- Trade fairly and repeatedly with the same NPC over time.

Killing a player with negative honor pays at most what the victim's honor is below 0, and only once per victim per real-time day. A Master cannot farm honor from a second character of their own.

A player who steals an item is also marked with the **Thief** debuff, which grants any player who kills them **5 extra honor**. The killing player also receives an honor reward for each item returned to the original owner within 6 real-time hours (18 [Bestia](/docs/mechanics/world/environment/#in-game-time) hours).

# Protected Zones

Every home village where new players arrive has a **ward stone**. The stone carries a powerful spell, and its field reaches about **3.5 km** in every direction. That field is the Protected Zone. Once a Master has charted the land, the map shows the field as a blue circle.

Everything a player owns inside the field is warded: the master, their bestias and their crafting stations. The townsfolk of the village are warded the same way. Everybody can see the ward as a buff on the warded entity. It lasts a few seconds, and the stone renews it as long as its owner stays in the field. While a ward holds:

- No harm passes between players, or from players to townsfolk. A warded player cannot be hurt, debuffed or have their stations broken by another player, and cannot do any of that to another player either. This holds in both directions, so nobody can attack into the field from just outside it, or out of it from inside.
- Monsters are not affected. A creature still attacks a warded player, and a warded player still fights back.
- An attack or harmful skill aimed at a warded target does not start. Clicking a warded bestia only selects it, and if an attack is sent anyway, the attacker is told that a ward stone protects the target.

Nothing of an Order or a guild stands in the field. A Master cannot lay a temple or citadel Cornerstone there, plant a Stronghold's Empyrite or a War Banner. The server refuses and says that a ward stone protects the land.

The ward on a player cannot be dispelled. The only way to end the protection is to deal with the stone itself, which takes a ritual of strong players. The stone's own spell shields it, so nothing can harm the stone while its magic holds. Only once that magic is countered can the stone be attacked. A destroyed stone is gone for the rest of the world incarnation, and so is its Protected Zone. How its magic is countered is described under [Countering the Ward Stone](#countering-the-ward-stone).

Honor still applies inside the field. Killing an NPC there is only possible once the ward stone's magic is countered. It then costs a flat 10 honor (no level-based reduction), even if no observer is in sight. All honor loss inside a Protected Zone is doubled, so such a kill costs **20 honor** in total. Honor-increasing actions are multiplied by 1.5.

## Countering the Ward Stone

The stone's magic is countered with a **Dispel** cast at the stone, and it takes a ritual:

- **Potency `3000`, threshold `120`.** A Dispel with less than `120` Potency has no chance at all. No single caster
  reaches that, so a Dispel without the charge of a [ritual](/docs/mechanics/combat/spell-potency/#rituals) is wasted.
- **A full circle has `5%` per try.** The charge lifts the leader's Dispel to the cap of `150`, and the chance is the
  Dispel's base chance times `150 ÷ 3000`. A circle of five helpers of level 60 has `4%`.
- **One group needs about 20 rituals**, nearly two hours of trying and resting. A guild with several circles tries in
  parallel.
- **Every try costs.** It counts as an offence, see [Negative Honor](#negative-honor), and it uses up a Mana Circle.

The numbers come from [Fixed Potency](/docs/mechanics/combat/spell-potency/#fixed-potency) and the
[ritual cap](/docs/mechanics/combat/spell-potency/#the-charge).

# War Zone

A war zone is where the [Orders](/docs/mechanics/society/factions/) fight openly. It is a circle with a radius of **1 km**, shown on everybody's map. Three things open one:

- **A contested site.** Two opposing Orders do [deeds](/docs/mechanics/society/factions/#deeds) at the same rift, temple or temple site within 30 minutes. The zone opens around that site.
- **An attack on a temple.** A hit by a sworn member of an opposing Order on a finished [temple](/docs/mechanics/society/factions/#citadels-and-temples) opens a zone around it. A monster or a Master who is not sworn opens none.
- **Rival kills.** Members of opposing Orders kill each other `3` times within `10` minutes and `300 m`. The zone opens around these kills.

The zone closes **30 minutes** after the last deed of an opposing Order, the last hit on its temple or the last rival kill in it.

Which Orders oppose each other is set on the Factions page: Chaos and Eternity always, and the Circle opposes the leader of the week, see [The Reading](/docs/mechanics/society/factions/#the-reading). Guild mates never count as rivals.

Inside a war zone, a sworn member pays **no honor** for these acts against an opposing Order:

- Killing one of its members or their bestias, whatever the level difference.
- Damaging or destroying one of its buildings, like a temple or a temple site.
- Killing one of its NPCs, like a temple priest.

Everything else follows the normal rules. A Master who is not sworn gets no special protection. Whoever harms them, and whatever they harm, counts as anywhere else. Damaging a temple outside a war zone, or as anybody but a rival, costs honor like [any other building](#negative-honor).

War zones never appear in a [Protected Zone](#protected-zones).

# Shrines of Atonement

<figure class="figure d-block my-4">
  <a href="/images/artwork/atonement-shrine.jpg"><img class="figure-img img-fluid rounded" src="/images/artwork/atonement-shrine.jpg" alt="Concept art: a Shrine of Atonement above a warded valley" loading="lazy"></a>
  <figcaption class="figure-caption">A Shrine of Atonement above a warded valley</figcaption>
</figure>

Each world has **4 Shrines of Atonement**. They stand as far from every settlement as the land allows, at least 20 km from each other, on dry high ground. Every map shows them, at every zoom.

A Master whose global honor has fallen below **-60** is **persecuted**. Only a persecuted Master may atone; smaller debts heal with time and good deeds. The sacrifice has two parts, and both grow with the honor owed (how far global honor is below 0):

- **Coins:** `1,000` for every point owed. They go back to the world reserve, see [Nothing is burned](/docs/server/simulation/money-supply/#nothing-is-burned).
- **A bestia:** one of the Master's own bestias, of level `owed ÷ 2` or more (at most `80`). It may be out in the world or in storage, but not the one the player is driving. It is gone for good.

Each further atonement of the same Master in the same world **doubles** both: the coins and the level the bestia needs (still at most `80`).

The effect is immediate, an intervention of the gods:

- Global honor rises to `0`. What the Master earned before stays earned.
- Every settlement and every townsperson forgets the Master, also a town that swore never to forget.
- The Dishonored and Thief marks end.

A Master clicks the shrine to see the price and picks the bestia to offer.
