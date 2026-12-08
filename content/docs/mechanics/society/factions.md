---
weight: 900
title: Factions
description: "In the crucible of rivalry, the true shape of a faction is forged—not by its victories, but by the bonds its members choose to honor.<br>— Seraphine, Keeper of the Citadel"
---

In each Bestia world incarnation there are three **Orders** a Bestia Master can be sworn to. Each holds a different conviction about what the mana flux means and what should be done about it. Each is scored against goals that follow from that conviction.

The Orders give player conflict a shape. Players can fight each other at any time, but the rivalries that matter are the ones between Orders. Most faction mechanics reward collective effort, not single heroes: a ritual that needs six casters, a rift that needs holding for hours, a temple that needs a whole Order to build it.

The Orders exist from the first world on.

{{< alert context="warning" text="**Designed, not built.** The numbers on this page are first values. The server can change them." />}}

{{< table >}}

| Order                   | Short form | Posture    | Conviction                                                        |
| ----------------------- | ---------- | ---------- | ----------------------------------------------------------------- |
| The Order of Chaos      | Chaos      | Destroying | The world is already dying; hasten it so the next one can be born |
| The Order of Eternity   | Eternity   | Preserving | This world can be held, and holding it is worth any cost          |
| The Order of the Circle | Circle     | Balancing  | The cycle is not to be stopped, only kept to its proper hour      |

{{< /table >}}

# The Order of Chaos

Chaos does not see itself as the villain, and its members would object to the word. To them the mana flux is not an affliction but a transition. Every world drowns in mana in the end. The ones that fight it only die slowly and badly instead of quickly and well. What comes after the burning is not nothing. It is the next world, and whatever the Order carries into it.

In practice Chaos amasses mana, **kindles** rifts and breaks the stores that hold mana back. Chaos is the proactive Order: it creates events instead of answering them, and its work is the most visible on the map.

# The Order of Eternity

Eternity is the preserving Order. To them the mana flux and its rifts destabilise the world, and they mean to hold the line. They do not want to abolish mana. They know that is impossible and would kill the world as surely as drowning it. They want to **contain and control** it. A **sealed** rift, a warded settlement, a province whose mana has been walked back down: these are their victories.

Their work is not only reactive. Eternity builds wards ahead of the threat, scouts for Chaos rituals and raids them before they finish. Their research is in dispelling, suppression, and the rituals that make a province hostile to rifts.

# The Order of the Circle

The Circle believes both rivals are right about the mechanism and wrong about the conclusion. The cycle of flux and collapse is not an enemy to defeat or a friend to hurry. It is the shape of the world, and it has a proper hour. A world torn down early wastes everything built in it. A world propped up past its time rots.

So the Circle keeps the clock. It is the Order of instruments and measurement: it reads a province's mana, tracks the doomsday's true schedule and knows how far ahead or behind the world is running. Its signature ritual **tempers** a rift: it holds the rift still, so that neither rival can push it.

The Circle is the smallest and most demanding Order, and that is by design. Its stance changes each week with [The Reading](#the-reading): it opposes whichever of Chaos and Eternity is ahead. It is the swing vote, and it stops the other two from settling into a permanent grudge.

# Joining an Order

## Envoys

Each Order has **Envoys**. All three Envoys stand together in every start town and in every generated settlement of tier town or larger. They explain their Order and start the oath quest.

An Envoy refuses a Master who is still [unsworn](#switching-an-order) after leaving an Order.

## The Novitiate

A Master swears to an Order through a quest line, the **Novitiate**. It starts at an Envoy and needs **level 40**. It has four steps:

| Step       | What the Master does                                                                                                           |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------ |
| Creed      | Hears the Order's conviction and decides to go on                                                                              |
| Proof      | Does a task in the Order's spirit: brings something, defeats something or examines something                                   |
| Pilgrimage | Speaks with the priest of one of the Order's [temples](#citadels-and-temples), or with the Envoy while the Order has no temple |
| Oath       | Decides to swear. Now the Master is a member                                                                                   |

The proof is different for each Order. A Master runs the Novitiate of one Order at a time.

## The Badge

A sworn Master carries the Order's badge on the name tag. Everybody sees it, friend or rival. Their Bestia carry it too.

# Seal, Kindle and Temper

Each Order has one verb for a [rift](/docs/mechanics/world/world-events/#rifts). The three verbs meet at the same gate.

**Eternity seals.** Sealing is the ritual [Dispel](/docs/mechanics/master/scholar-tree/#skill-dispel) in the seal window after the anchor falls. Anyone may seal a rift. Only a sworn Eternity caster earns a deed for it. The seal stone that is left behind earns a second deed.

**Chaos kindles.** **Kindle** is a Chaos [rank skill](#order-rank), cast at the rift gate with the charge of a [ritual](/docs/mechanics/combat/spell-potency/#rituals). It adds `5%` to the rift's mana, and the rift reaches its next stages and its collapse one real hour sooner. Chaos earns a deed for each Kindle and a bonus when the rift collapses. Chaos kindles during the seal window to push the rift on while Eternity tries to seal it. That window is where the two Orders meet.

**The Circle tempers.** **Temper** is a Circle rank skill, also cast at the gate with the charge of a ritual. It puts the rift into **stasis**:

- The rift's stage and its collapse timer stop.
- Seal and Kindle fail while the stasis holds.
- The stasis lasts **8 real hours** and can be renewed.
- A rival's Dispel can lift it.
- A rift that was ever tempered dissolves quietly at its end, also when its stasis ran out before. It brings no storm: its mana flows back thinly over all the land it drew from, not into the dense spill around a collapse. Chaos gets no collapse bonus for it.

The Temper itself is a deed of the Master who cast it. Every further real hour the stasis holds is a deed of the whole Order, worth double when another Order did deeds in the same province that week.

**Eternity holds the window.** **Bulwark**, an Eternity rank skill cast at the gate, keeps an open seal window open `15` real minutes longer, once per window.

# At the Rift Seed

Before a rift opens, it is a [rift seed](/docs/mechanics/world/world-events/#rifts): a spot that gathers mana for a few Bestia days, wrapped in an eerie calm. The rank-5 skills of the three Orders meet there, one step before the gate. Each is cast within `60` m of a rift seed, with the charge of a [ritual](/docs/mechanics/combat/spell-potency/#rituals).

**Chaos quickens.** **Quicken the Seed** tears the rift open at once. It starts at stage 1 with the mana the seed gathered so far: a smaller rift, but one that comes before anybody is ready for it.

**Eternity seals.** **Seal the Seed** ends the seed before it opens. Its gathered mana goes into a seal stone, as if a grown rift had been sealed. The stone is a store like any other: Chaos can [Unbind](#order-rank) it later.

**The Circle holds.** **Hold the Seed** stops the seed's clock for **8 real hours** and can be renewed:

- The seed neither opens nor pulls more mana while the hold lasts.
- Quicken and Seal fail while it holds.
- A Quicken or Seal cast with more [Potency](/docs/mechanics/combat/spell-potency/) than the hold breaks it and goes through.
- When the hold ends, the seed goes on where it stopped.

A rift seed is hard to find. Chaos sees them with Scent the Wound, Eternity with Vigil, and the Circle's Measure tells when one lies within `300` m.

# Wards

**Raise a Ward** is Eternity's rank-1 skill. It is how the Order holds the land before a rift ever gathers. The Master raises a **ward pillar** where they stand. It uses up a Rift Salt, like the other rank-1 skills:

- The ward soaks the mana within `300` m into its charge, slowly over a few Bestia days. It never draws a spot below Stirring (`0.35`).
- It is **full** when it holds as much mana as lowering its whole circle by `0.10` would give.
- A Master keeps one ward at a time: raising a new one takes the old one down. No ward stands within `300` m of another ward or inside a rift's pull.
- An Eternity member **empties** a full ward by casting Raise a Ward beside its pillar. The charge falls out as `20` mana crystals, and the ward starts over. A ward that is not full yet cannot be emptied.
- A ward left full for one Bestia day breaks and spills its charge on the spot.
- Unbind breaks a ward as it breaks a seal stone.

A ward only holds mana it drew from the land itself. Nobody can feed it crystals to farm the deed for emptying it.

# Deeds

Every Order keeps one **ledger of deeds**. A deed is an act that serves the Order's conviction. The [Covenant](#the-covenant), [influence](#sphere-of-influence), [war zones](#war-zones) and [rank](#order-rank) all read from this ledger.

A deed counts in three places at once:

- For the whole Order's Covenant, wherever in the world it happened.
- For the Order's influence in the province where it happened.
- For the rank of the Master who did it.

| Deed              | Order    | Points | When it counts                                                                       |
| ----------------- | -------- | :----: | ------------------------------------------------------------------------------------ |
| Rift sealed       | Eternity |   10   | A Dispel seals a rift in its seal window                                             |
| Seal stone raised | Eternity |   5    | A sealed rift or rift seed leaves its seal stone                                     |
| Seed sealed       | Eternity |   10   | Seal the Seed ends a rift seed                                                       |
| Ward emptied      | Eternity |   3    | A member empties a full ward                                                         |
| Rift kindled      | Chaos    |   4    | A Kindle feeds a rift                                                                |
| Kindled collapse  | Chaos    |   10   | A rift that was kindled collapses. It counts for the Order, not for one Master       |
| Seed quickened    | Chaos    |   6    | Quicken the Seed tears a rift open                                                   |
| Store broken      | Chaos    |   5    | Unbind breaks a seal stone or a ward                                                 |
| Rift tempered     | Circle   |   3    | The Temper, and every further hour it holds; double where rivals did deeds that week |
| Seed held         | Circle   |   3    | Hold the Seed, and every further hour it holds; double as for Rift tempered          |
| Temple rite       | all      |   8    | A rite at the Order's temple moves the province's mana the Order's way               |
| Temple built      | all      |   50   | A temple of the Order is finished                                                    |
| Temple razed      | all      |   60   | A member strikes the last blow on a rival Order's temple                             |
| Temple standing   | all      |   20   | Once a week, for every temple of the Order that still stands; double with a citadel  |
| Citadel standing  | all      |   60   | Once a week, while the Order's citadel stands                                        |
| Rival slain       | all      |   —    | A member of an opposing Order is killed in a war zone; capped per victim per day     |

The points are server settings. The Circle has no deeds for sealing or kindling: it scores with Temper, Hold the Seed and its temple rite.

A rival kill is not counted as a deed yet. Ground [crystals](/docs/mechanics/world/environment/#mana-concentration) are another kind of mana store, and anyone could drop and burn them to farm the deed, so Unbind breaks only seal stones and wards. Both hold mana taken from the land, never mana a player put in.

# Sphere of Influence

The world is divided into **provinces**: the land around each town or city, and stretches of wild land between them, named after their town or a landmark. Province borders are fixed when the world is made, and everyone can see them on the map. In this section a region means a province. Each province tracks a separate **influence** score for every Order. A region's dominant Order is the one with the highest score there. The combined influence an Order holds across all regions is its **sphere of influence**.

Influence comes from the [deeds](#deeds) done in the province: a temple rite at a temple there, a rift sealed, kindled or tempered there, a rival slain in a [war zone](/docs/mechanics/society/pvp/#war-zone) there, a temple that stands there.

Influence decays. At the end of every [Covenant week](#covenant-week) each province keeps `80%` of its influence. A sphere of influence has to be defended all the time, not won once. Two Orders with the same influence in a province both fall short: nobody dominates it.

**Influence buys present power, not persistent power.** Dominating a region gives the Ascendancy buff described below. It does _not_ turn into [Advantage Points](#earning-advantage-points). The day-to-day reward stays apart from the cross-world reward, so a dominant Order cannot carry its lead into the next world.

## Ascendancy

Members receive a small **Ascendancy** buff while inside a region their Order dominates. It is minor on purpose: enough that the three Orders drift into their own territory during ordinary play, not enough to decide a fight.

Ascendancy grants **+3%** of the Order's signature strength (see [Signature Strengths](#signature-strengths)).

If an Order meets or exceeds its [Covenant](#the-covenant), its Ascendancy is **global** for the whole next week. Members carry it everywhere, deep inside rival territory too. This is the immediate reward for a Covenant, and in practice it is often worth more than the Advantage Points that come with it.

# Citadels and Temples

<figure class="figure d-block my-4">
  <a href="/images/artwork/three-orders.jpg"><img class="figure-img img-fluid rounded" src="/images/artwork/three-orders.jpg" alt="Concept art: the three Orders under the storming Rift" loading="lazy"></a>
  <figcaption class="figure-caption">The three Orders under the storming Rift</figcaption>
</figure>

Players build the temples and the citadel of their Order. A temple is a long and costly project for a whole Order. It can be fortified, and it can be destroyed.

## Raising a Temple

A temple starts with a **Temple Cornerstone**, a [wild structure](/docs/mechanics/towns-trade/where-to-build/#wild-and-town-structures) a member places. An Envoy of the Order gives one for free to a member who carries none. The Cornerstone follows rules:

- One temple per Order in each province.
- Never in a start province, and never in the field of a [ward stone](/docs/mechanics/society/pvp/#protected-zones).
- At least `1.5 km` from any other temple, and `400 m` from the town the province grew from.

The ghost keeps the gap every [kit](/docs/mechanics/towns-trade/where-to-build/#before-the-click) keeps from other Masters' structures. The client knows no provinces or temples, so the server checks the temple's own rules and says why when it refuses.

A temple needs materials in **three phases**. The work on the building can only reach one third of the whole per phase delivered, so a new site waits for its first phase. Each phase is a shared quest to bring its materials. A member takes it from an Envoy or with the first hand-over. Only members of the Order can deliver: a member clicks the site while carrying what the phase still wants, and hands it over. Every unit pays `15` experience and `1` [rank](#order-rank) point.

| Phase | Materials                                     |
| :---: | --------------------------------------------- |
|   1   | 200 cut stone, 120 planks, 60 nails           |
|   2   | 300 bricks, 60 iron ingots, 40 glass          |
|   3   | 10 gold bars, 30 mana crystals, 100 cut stone |

The lists are server settings. Once the materials are in, a temple takes `20` hours of work by one builder.

When a Cornerstone is placed, and with each phase, the townsfolk nearby talk about it: a temple is rising. Rivals hear it too.

A site where nobody works or delivers for `72` hours crumbles away.

## What a Temple Gives

- Influence in its province, as a weekly deed.
- The place for the oath and for leaving: its priest takes the pilgrimage step of the [Novitiate](#the-novitiate).
- A ritual circle that is not used up.
- The reading rank skills, like Read the Flux and Vigil.
- The temple rites: Flux Rite, Quiet Rite and Counterweight.
- A recall point for Temple Road.
- A one-hour **Blessing** for members who pray there, at the priest: `+2%` of the Order's [signature strength](#signature-strengths).
- Stronger blessings the priest sells, see [Paid Blessings](#paid-blessings).
- Its own people: a priest, a Quartermaster and the guards the members pay for, see [The Temple's People](#the-temples-people).

{{< alert context="info" text="**Not built yet.** A temple's ritual circle is still the ordinary ritual." />}}

## The Temple's People

A finished temple has a **priest** and a **Quartermaster** of its Order. Both can be killed by its rivals. Killing one costs honor like any townsperson, except for a sworn member of an opposing Order inside a [war zone](/docs/mechanics/society/pvp/#war-zone). A fallen priest or Quartermaster comes back an hour later while the temple stands. When the temple is razed, all of its people leave with it.

The **priest** serves the members of the Order. A member clicks the priest and picks a service:

- **Pray** for the Blessing.
- **Buy a blessing**, see [Paid Blessings](#paid-blessings).
- **Fortify** the temple: pay the next step, see [Fortify and Destroy](#fortify-and-destroy).
- **Bind** their respawn point to the temple, for free. After a death the Master gets up in front of the priest. A Base Camp the Master set up still comes first. The binding ends when the temple falls or the Master leaves the Order.
- **Cleanse** harmful spells that can be dispelled, for `500` coins. Honor marks and Blessings stay.
- **Hire a guard**, see below.

The priest also takes the pilgrimage step of the [Novitiate](#the-novitiate): a novice speaks with the priest of the nearest standing temple of the Order, or with an Envoy while the Order has none.

The **Quartermaster** sells to members, at fixed prices. Buying never changes the price, and the Quartermaster buys nothing back.

| Item               | Price | Use                                                         |
| ------------------ | ----: | ----------------------------------------------------------- |
| Rift Salt          |   400 | Used up by Kindle, Temper and Raise a Ward                  |
| Sigil Shard        | 1,500 | Used up by Unbind, Bulwark and the rank-5 skills            |
| Seer's Candle      |   150 | Used up by Read the Flux, Vigil, World Gauge and True Hour  |
| Temple Road Scroll | 2,000 | Recalls the reader to the nearest temple of their Order    |

**Temple guards** are hired at the priest for `20,000` coins each and stay until they are killed. A temple keeps at most `2 + fortification level ÷ 2` guards, twice that at the citadel. A guard's level is `50 + 3 × fortification level`. Guards attack whoever harms the temple, its people or a member near it, the wild that comes close, and every member of an opposing Order inside an open war zone around the temple.

All coins paid to the temple's people go back to the world reserve.

### Paid Blessings

The priest sells two blessings beside the free prayer. Each is paid once, when it is bought. Nothing about them is paid again over time.

| Blessing          | Price | Lasts   | Effect                                          |
| ----------------- | ----: | ------- | ----------------------------------------------- |
| Pilgrim's Insight | 2,500 | 1 hour  | `+10%` EXP gained                               |
| Last Rites        | 4,000 | 2 hours | The next death costs no EXP, then the rites end |

Both are the same at every temple, for every Order. They fit beside the free Blessing and stack with it: the free Blessing strengthens a member in a fight, the paid ones guard and speed up its progress. Buying one again while it lasts starts its time anew; the coins paid for the rest of the old time are gone.

They are rites, not spells: a Dispel does not end them, and the priest's Cleanse leaves them. A member can still drop one from its buff icon.

Prices and durations are server settings.

## Fortify and Destroy

A finished temple has `30,000` HP and `60` defense, like any other structure.

Members can donate coins to it, one step at a time: a member asks the priest, and the client asks whether to pay the next step. A step costs `500` coins times the level it builds toward. Every five steps make a level, up to level `10`. Each level adds `3,000` HP and `10` defense. Health the temple already lost stays lost.

A temple of another Order is a target. A hit by a member of an opposing Order opens a [war zone](#war-zones) around it. A member of another Order who strikes the last blow earns the deed for their own Order. The temple's Order loses the influence its temple deeds gave it in that province, and the townsfolk talk about it.

## The Citadel

Each Order can raise **one citadel**. It can only be started when the Order has **3 finished temples** standing in the world. Then an Envoy gives a **Citadel Cornerstone** to a member of rank 4 or more. It is built like a temple, with three times the materials, `60` hours of work and `90,000` HP.

A standing citadel gives:

- A large influence bonus in its province: `60` points every week. The choice of site is a strategic decision in its own right.
- The World Gauge rank skill.
- The Order's rank-4 skills: they need the citadel standing.
- The Order's weekly temple deeds count **double**.

A citadel can be besieged and destroyed like a temple. While it is in ruins, all of this is lost until it is rebuilt.

## Guild Strongholds

A [Guild Stronghold](/docs/mechanics/society/guild-strongholds/#orders-and-cults) may later hold shrines of its members' Orders, and a guild may attune its Empyrite to one Order. That layer comes after the temples.

# The Covenant

Every Order is set a **Covenant**: a public quota on its own deeds, shown to everyone as a progress bar. Each Order is measured only against its own quota, so all three can succeed or fail in the same week. The competition between them happens in the world they share, not in the scoring formula.

{{< table >}}

| Order    | Covenant        | Main deeds                                                                        |
| -------- | --------------- | --------------------------------------------------------------------------------- |
| Chaos    | **The Flux**    | Rifts kindled, stores broken, Flux Rites                                          |
| Eternity | **The Vigil**   | Rifts sealed, seal stones raised, Quiet Rites                                     |
| Circle   | **Equilibrium** | Hours of Temper, **weighted by how contested the province is**, and Counterweight |

{{< /table >}}

The weighting on the Circle's deeds is the point of the whole design. A balance goal scored on quiet provinces would pay the Circle to sit still and hope for a stalemate. That is a goal you win by things not happening, and it is no fun to play. Weighting by contest inverts it: the Circle earns most where Chaos and Eternity push hardest. So its best play is to walk into the hottest rift in the world and hold it still.

## Covenant Week

The Covenant is checked every **7 real days**, which is 21 [Bestia days](/docs/mechanics/world/environment/#in-game-time). At the end of a week:

1. Each Order's **score** is the sum of its weighted deeds that week.
2. The score is compared with the Order's [quota](#self-tuning-quota). The result gives Advantage Points:

{{< table >}}

| Covenant result | Score              | Advantage Points |
| --------------- | ------------------ | :--------------: |
| Missed          | below the quota    |        1         |
| Met             | at least the quota |        2         |
| Exceeded        | at least `130%`    |        3         |

{{< /table >}}

3. The Order with the highest score compared to its quota is the **leader** of the week.
4. An Order that met or exceeded its Covenant gets global [Ascendancy](#ascendancy) for the next week.
5. Influence in every province decays to `80%`.

## The Reading

Each week the Circle takes a side. For the next Covenant week it **opposes the leader** of Chaos and Eternity: whichever of the two scored higher against its quota. The other one is neither friend nor foe to the Circle for that week. Chaos and Eternity always oppose each other.

Who opposes whom decides the [war zone](/docs/mechanics/society/pvp/#war-zone) rules and which kills count as rival kills.

## The Foothold

The first **2 Covenant weeks** of a new world are the **Foothold**. Deeds and influence count as usual, but no Covenant is scored. Orders spend the time re-establishing themselves: placing Cornerstones, mapping the new world's provinces, swearing in new members. The Foothold also gives the [self-tuning quota](#self-tuning-quota) its first weeks of data.

## Self-Tuning Quota

The quota tunes itself. It grows with the Order's active members, and slightly faster than membership itself:

```text
quota = baseline * active_members * (active_members / average_active_members) ^ 0.4
```

- An **active member** is a Master who did at least one deed for the Order that week. An idle member does not raise the quota.
- `baseline` is the Order's own score per active member, averaged over its last 3 scored weeks, times `1.1`. An Order has to beat its own average a little.
- `average_active_members` is the average over all three Orders.
- The quota has a floor of `20` points, and it can change by at most `25%` from one week to the next. So an Order cannot lower its quota by doing nothing for a while.
- The server can set a fixed quota for an Order instead. This switches the self-tuning off.

The exponent means a large Order has to achieve _more per head_ than a small one. An Order with half the server's population faces a bar about `18%` harder per member than an even split. An Order at half the average size finds it about `24%` easier.

So the underdog is always the attractive Order to join, and population balance corrects itself without a hard cap on recruitment.

# Advantage Points

Every Order pursues the same currency across a world's life: **Advantage Points**. They carry over into the next world and turn into a lasting buff (see [Faction Advantages](#faction-advantages)).

## Earning Advantage Points

Points come from two places:

- The **Covenant**, every week after the Foothold: 1, 2 or 3 points.
- The **world-end tally**, once, when the world's fate is decided.

The Covenant is the rhythm players actually live in. The tally is the climax they build toward.

## The World-End Tally

Let `T` be the percentage of the world's predetermined life span at which the world actually ended. If a doomsday was held off and the world outlived its estimate, `T` is the point it reached. The life span is fixed when the world is generated (see [Doomsday](/docs/mechanics/world/doomsday)).

`T` cannot go past `150`: a world that still stands at one and a half times its life span is [saved](/docs/mechanics/world/doomsday/#saved-the-calling), and a new world begins.

All three Orders are scored from that single number, on three different curves:

{{< table >}}

| Order    | Tally                             | Best case                                                 |
| -------- | --------------------------------- | --------------------------------------------------------- |
| Chaos    | `min(40, max(0, 100 - T))`        | `40` — world destroyed at 60% of its life span or earlier |
| Eternity | `min(40, max(0, T - 100))`        | `40` — world held to 140% of its life span or beyond      |
| Circle   | `max(0, 50 - 2.5 * abs(T - 100))` | `50` — world ends exactly on its predetermined day        |

{{< /table >}}

A world destroyed at `80%` of its life span pays Chaos `20`, Eternity `0`, and the Circle `0`. A world that ends at `104%` pays Chaos `0`, Eternity `4`, and the Circle `40`.

The Circle's ceiling is higher because its window is far narrower. Chaos scores its maximum for _any_ `T` at or below 60, and Eternity for _any_ `T` at or above 140. The Circle scores nothing outside the band from 80 to 120 and has to land near the exact day to be paid well. Precision is the Circle's whole discipline, and this is where it is rewarded.

One measured number drives all three curves, so the state of the race is easy to read: one gauge, public, showing where the world stands against its predicted hour. Reading it accurately is a Circle speciality.

### The Neglect Clause

A world that simply falls over while nobody was paying attention should reward nobody. An Order collects the world-end tally **only if it met or exceeded its Covenant in at least 2 of the last 3 Covenant weeks**.

If no Order qualifies, the world died of neglect and no tally is paid at all. Advantage Points already banked from Covenants are always kept. The clause withholds the climax; it does not take away the weeks of work.

So every Order has a stake in staying engaged right through the endgame, also the ones whose preferred ending is already out of reach.

## The Winner

At the world's end each Order's total is its banked Covenant points plus its tally. Then the [catch-up floor](#faction-advantages) applies. The Order with the highest total wins the world.

If two Orders have the same total, these decide, in this order:

1. The higher world-end tally.
2. More Covenant weeks met or exceeded.
3. Fewer members.
4. A draw from the world's seed.

The world remembers its winner and all three totals. The next world reads them.

# Faction Advantages

When a new world is created, the Advantage Points an Order earned in the previous world become a buff for that Order's members for the whole new world.

The buff **approaches 20% and never reaches it**. Each extra point is worth less than the last:

```text
bonus_percent = 20 * (1 - exp(-AP / 240))
```

There is no hard cutoff. An Order that runs away with a world still gains, but the gain flattens out long before it becomes decisive:

{{< table >}}

| Advantage Points | Bonus | Gain over previous row |
| ---------------- | ----- | ---------------------- |
| 80               | 5.7%  | —                      |
| 160              | 9.7%  | +4.0                   |
| 240              | 12.6% | +2.9                   |
| 320              | 14.7% | +2.1                   |
| 400              | 16.2% | +1.5                   |
| 600              | 18.4% | +2.2 (over 200 points) |
| 800              | 19.3% | +0.9 (over 200 points) |
| 1200             | 19.9% | +0.6 (over 400 points) |

{{< /table >}}

The game rounds the bonus down to a whole percent, so `80` points give `5%`.

A realistic world gives an Order between about `80` and `360` Advantage Points. That puts the practical spread at roughly `6%` to `16%`: a meaningful edge, never a decisive one.

A **catch-up floor** applies on top: the lowest-scoring Order always banks at least **40%** of the highest-scoring Order's total. Together with the curve, this keeps the gap between a faction's best and worst world from growing across incarnations.

## Signature Strengths

Each Order's buff expresses its identity. The three are balanced against each other as offense, endurance and tempo:

{{< table >}}

| Order        | Signature | Advantage Point buff                                                       | Ascendancy buff                        |
| ------------ | --------- | -------------------------------------------------------------------------- | -------------------------------------- |
| Chaos        | Offense   | Damage dealt                                                               | +3% damage dealt                       |
| Eternity     | Endurance | Max HP and Max Mana                                                        | +3% max HP and Max Mana                |
| Circle       | Tempo     | Cooldown recovery and status regeneration                                  | +3% cooldown recovery and regeneration |
| _All Orders_ | —         | EXP gain, on the same curve but toward a ceiling of `10%` instead of `20%` | —                                      |

{{< /table >}}

{{< alert context="warning" text="**Needs tuning.** Cooldown recovery tends to outperform raw damage or health at equal percentages in ability-driven combat. The Circle's ceiling may need to sit below the other two, or split across two weaker effects, once combat numbers exist to test against." />}}

# Order Rank

A member has an **Order rank** from 1 to 5. It comes from the Master's own deed points: every [deed](#deeds) a Master does, and every material they hand over for a temple, adds to them. Rank 2 needs `50` points, rank 3 `200`, rank 4 `600` and rank 5 `1,500`. The thresholds are server settings.

The rank is **permanent**. It stays from world to world. It drops back to zero when the Master [leaves the Order](#switching-an-order).

Each rank unlocks **rank skills**. They come on top of the [Master skill trees](/docs/mechanics/master/basics/#skill-trees) and cost no skill points. No spell, class or craft is locked behind an Order. What the Orders give is rituals, temple services, buffs and their own knowledge.

| Skill            | Order    | Rank | Where             | Effect                                                                                           |
| ---------------- | -------- | :--: | ----------------- | ------------------------------------------------------------------------------------------------ |
| Read the Flux    | all      |  1   | temple, citadel   | Shows the exact mana at the temple                                                               |
| Temple Road      | all      |  2   | anywhere          | Recalls you to the nearest temple of your Order. Cooldown 60 minutes                             |
| Rally            | all      |  3   | anywhere          | Marks your spot on every member's map for one hour, until another member rallies                 |
| World Gauge      | all      |  4   | citadel           | Shows `T` and all three Covenant bars                                                            |
| Kindle           | Chaos    |  1   | rift gate, ritual | Feeds a rift, see [Seal, Kindle and Temper](#seal-kindle-and-temper)                             |
| Flux Rite        | Chaos    |  2   | temple, ritual    | Raises the mana within `1.5 km` of the temple                                                    |
| Scent the Wound  | Chaos    |  3   | anywhere          | Shows every seal stone and rift seed in the province for two minutes                             |
| Unbind           | Chaos    |  4   | anywhere          | Breaks the seal stone or ward it is aimed at. It spills its mana                                 |
| Quicken the Seed | Chaos    |  5   | rift seed, ritual | Tears the rift open now, see [At the Rift Seed](#at-the-rift-seed)                               |
| Raise a Ward     | Eternity |  1   | anywhere          | Raises a ward pillar that soaks up the mana around it, see [Wards](#wards)                       |
| Quiet Rite       | Eternity |  2   | temple, ritual    | Lowers the mana within `1.5 km` of the temple                                                    |
| Vigil            | Eternity |  3   | temple            | Shows the open rifts and rift seeds of the province for two minutes, and how often each rift was kindled |
| Bulwark          | Eternity |  4   | rift gate         | Keeps the seal window open `15` minutes longer, once per window                                  |
| Seal the Seed    | Eternity |  5   | rift seed, ritual | Ends a rift seed in a seal stone                                                                 |
| Temper           | Circle   |  1   | rift gate, ritual | Puts a rift into stasis                                                                          |
| Measure          | Circle   |  2   | anywhere          | Reads the exact mana on the spot, and tells whether a rift seed lies within `300` m              |
| Counterweight    | Circle   |  3   | temple, ritual    | Moves the mana within `1.5 km` of the temple toward the band, `45%` to `55%`                     |
| True Hour        | Circle   |  4   | anywhere          | The World Gauge away from the citadel                                                            |
| Hold the Seed    | Circle   |  5   | rift seed, ritual | Stops a rift seed's clock for 8 real hours                                                       |

Some rank skills use up a reagent from the [Quartermaster](#the-temples-people): Kindle, Temper and Raise a Ward a Rift Salt; Unbind, Bulwark and the three rank-5 skills a Sigil Shard; and Read the Flux, Vigil, World Gauge and True Hour a Seer's Candle.

Every Order gets its own verb at rank 1: Chaos kindles, the Circle tempers and Eternity raises wards. Sealing a rift stays the ritual Dispel, open to everybody. "At a temple" means within `20` m of a temple of your own Order.

The rank-4 and rank-5 skills need the Order's [citadel](#the-citadel) standing. While it stands in ruins, nobody of the Order can cast them.

The skills are also on the [Attack List](/docs/mechanics/combat/attack-database/).

# War Zones

Where the Orders clash, the world opens a **war zone**: a circle with a radius of 1 km in which the honor rules change for sworn members who fight opposing Orders. A war zone opens when two opposing Orders do deeds at the same rift or temple, when a rival Order attacks a temple, or when rivals kill each other often in one area. It closes 30 minutes after the last such deed or kill. The full rules are on the [PvP](/docs/mechanics/society/pvp/#war-zone) page.

A Master who is not sworn gets no special protection in a war zone. Whoever harms them follows the normal honor rules.

# Switching an Order

Leaving an Order is possible, deliberate, and expensive. It is done through the rite [Banished from the Citadel](/docs/mechanics/combat/attack-database/#banished-from-the-citadel), which a Master performs **on themselves**. Nobody can force another player out of their Order.

The rite is a scroll, the **Citadel Banishment Scroll**. Reading it is the rite. It works at once and needs no ritual charge. It requires:

- The scroll itself. It has no level limit, so every sworn Master can read it. Only the [Rift Warden](/docs/mechanics/world/world-events/#rifts), the anchor boss of a rift, drops it, with a chance of `2%`. It cannot be crafted or memorized, and reading it uses it up.
- A {{< item "sigil_of_redemption" >}}, worn by the Master and **destroyed** by the rite. The Sigil is a very costly and rare item.

On completion the Master's ties are cut and they become **unsworn**:

- Their [Order rank](#order-rank) drops to zero.
- The **Unsworn** status halves all six attributes (STR, VIT, INT, DEX, WIL, AGI) for `Lv/2` (rounded up) [Bestia days](/docs/mechanics/world/environment/#in-game-time). One Bestia day is 8 real hours, and the time also counts while the Master is offline. **A level 74 Master is unsworn for 37 Bestia days, 296 real hours.** The status shows a countdown. Nobody can dispel or cancel it.
- While unsworn, a Master gets no Ascendancy, no Faction Advantage buff, and no temple services.

Once the debuff ends, the Master may start the [Novitiate](#the-novitiate) of any Order again, also the one they left.

The consequences are severe by design. Order allegiance is meant to be a real commitment that shapes a player's world, not a loadout to swap when the standings shift.

# Persistent Achievements

{{< alert context="info" text="**Postponed.** Persistent achievements need a general achievement system first. The proposals below stay for later." />}}

Some of what an Order achieves should outlast the world it achieved it in, permanently. The danger is obvious: anything permanent that grants raw power grows forever and in the end decides worlds before they start. So persistent rewards buy **breadth, access and prestige**, never stats.

**Rank breadth** _(recommended)_ — a world victory permanently unlocks extra [rank skills](#order-rank) for the Order. A long-established Order has more ways to play, not more power. Veterans get options; newcomers are not outgunned.

**The Reliquary** _(recommended)_ — the victorious Order carries one artifact out of the dying world and into the next, housed in its new citadel. Relics accumulate as a visible hall, but only a small fixed number can be **attuned** at once. The collection grows; the power does not. Each relic grants a distinctive ritual or a recipe found nowhere else, not a stat line. These Order relics are not the [relics](/docs/mechanics/world/treasure-caches/#relics) players dig up from a world's history, which are gear.

**Founding advantage** — the winning Order begins the next world with a temple already partly raised at a site of its choice. Powerful, but a one-shot head start that does not stack.

**Treasury carryover** — a share of the Order's treasury survives the reset, which makes long-term investment in an Order rational at all. Under the [world treasury system](/docs/server/simulation/economy/) this recirculates money instead of minting it.

**World imprint** — the winning Order names the next world, or a monument, ruin or landmark of its own is placed into the generated terrain. No mechanical power, permanent presence, and nearly free, since the world is generated anyway.

**Chronicles** — titles, banners and citadel architecture tiers that record which Orders won which worlds. Purely cosmetic, and the least likely thing to ever need rebalancing.

# Open Questions

- The world-end tally pays at most `40` or `50`. A world of one to two years banks about 50 to 300 Covenant points. The tally may need to grow so that the climax still matters.
- Vouching: a sworn member speaks for a newcomer, who then skips the proof step of the Novitiate. Left out for now.
- Envoys stand in every larger town. Whether a town's [patron god](/docs/mechanics/world/pantheon/) should decide which Envoys stand there is open.
- A rift that was ever tempered dissolves at its end, also after its stasis ran out. That takes Chaos's collapse bonus away from it. It may be enough that only a rift in stasis at its end dissolves.
- The rank thresholds, the temple distances, the deed points and the material lists are first guesses.
- A ward's size and how much it holds are first guesses too. A ring of wards could keep a whole province below the Event step, and so stop its rifts before they gather. That may be exactly Eternity's job, or it may be too strong.
