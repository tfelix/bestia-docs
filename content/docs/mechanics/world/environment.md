---
title: Environment
description: "Overview of Bestia's dynamic environment, temperature, weather, and in-game time system, including real-time to Bestia time conversions."
weight: 1200
---

Bestia uses a sophisticated temperature and environment system to drive weather simulation and the overall effects on the player's environment.

These simulations should be based on certain basic values that are determined location-dependently during world creation in so-called biomes, but can be changed by interaction with the players later during the game. However, biomes can change. If local player interactions lead to a temperature increase, the rain amount can be reduced and a forest biome can turn into a desert, for example. The client must be informed about adjusted environment areas and update its visuals accordingly.

Bestia Masters enter the current world from another, not further specified, dimension. During each incarnation a name for this world is generated, and in each cycle all Bestia Masters entering the game will have this world name persisted in their account data to keep a permanent record.

# Temperature

Each Bestia species has its own comfort window of tolerable temperature, taken from the biomes it lives in. A Bestia
Master always has the window -6 °C to 34 °C. `Vitality`, `Willpower`, skills and status effects widen the window. How
the window works and what happens outside of it is described in [Weather and Bestia](/docs/mechanics/bestias/weather-and-bestia/).

For items and structures this calculation is a bit different. Usually these items have some threshold above or below which they will start to malfunction (or perhaps even catch fire!).

# Weather

The weather system in Bestia plays a crucial role. It also affects visibility as well as the behavior of NPCs and mobs. Depending on the weather, the NPCs and the player character will need improved shelter or equipment to avoid a loss of stamina.

The weather also influences the temperature, which will in turn decide if and how much stamina an entity regenerates or loses. See [Weather and Bestia](/docs/mechanics/bestias/weather-and-bestia/).

The weather will also play a role in which crops and plants grow. If the player decides to plant salad in the desert, this won't work quite well.

## Rain

A rain effect, controllable in strength, should overlay the entire viewport. The rain's blowing direction should correlate
with the wind direction (which will be more or less random). During rain the ground will show a wet effect and view distance is
reduced, see [Fog and Sight](#fog-and-sight). It also reduces the effectiveness of fires and might extinguish them.

### Wet

Rain soaks everyone who stands in the open: masters, their Bestias and wild Bestias alike. Rain, heavy rain, a
thunderstorm and a tornado count; snow and fog do not. Deep water soaks a body in any weather. A soaked body is
**Wet**, and stays Wet for 30 s after it leaves the rain or the water.

A hit on a Wet target is weighed like this, next to the element table in the
[damage calculation](/docs/server/gameplay/battle/#physical-attacks):

| Attack element | Damage on a Wet target |
| -------------- | ---------------------- |
| Fire, Earth    | 75 %                   |
| Water, Wind    | 125 %                  |
| Any other      | 100 %                  |

- It counts for weapon hits, spells and ground patches alike. Only the target's wetness counts, not the attacker's.
- Getting Wet puts out Burning, and a Wet body does not catch fire.
- A roof or a good Base Camp keeps the rain off.
- A Water element body never gets Wet.

## Fog and Sight

Fog, rain, snow and storms make it harder to see, for the player and for AI creatures alike. The weather is the same
across a whole weather region of about 16 km, so fog covers the land around you and does not drift in banks.

**The player** sees a thicker haze. Even in a whiteout about 20 m stay visible.

**AI creatures** see less far too: wild Bestias, your own Bestias and guild watchers. A creature keeps this share of the
sight its kind has on a clear day:

```text
sight share = 0.35 + 0.65 × visibility
```

Visibility is the same number the client uses for the haze. For a creature that sees 8 m on a clear day:

| Weather                   | Visibility, light to heavy | Sight     |
| ------------------------- | -------------------------- | --------- |
| Clear, cloudy             | 1.0                        | 8 m       |
| Rain                      | 0.9 to 0.6                 | 7 to 6 m  |
| Heavy rain, thunderstorm  | 0.7 to 0.35                | 6 to 5 m  |
| Snow                      | 0.8 to 0.5                 | 7 to 5 m  |
| Fog                       | 0.45 to 0.07               | 5 to 3 m  |
| Blizzard, sandstorm       | 0.4 to 0.08                | 5 to 3 m  |
| Mana storm, tornado       | 0.85 to 0.25               | 7 to 4 m  |

- A species that likes the weather keeps its full sight, see
  [Weather Likes and Dislikes](/docs/mechanics/bestias/weather-and-bestia/#weather-likes-and-dislikes). Wisps and
  kelpies like fog, so fog near a swamp or a lake is no cover.
- Under a roof or in a cave the weather does not reach, so sight is full. A mana storm ignores shelter.
- A creature still fights back against whoever hits it, even one it cannot see.
- A blind creature sees 2 m in any weather. The weather never takes sight below that.

## Night

During night time the player will need light sources in order to improve the visibility of enemies or terrain. There will be certain items (e.g. torches, candles etc.) as well as spells to make light.

### Light Sources

A master has a special **light source** equipment slot next to the regular gear. A torch or lamp worn there lights itself
as soon as it gets dark and goes out again at dawn. No click is needed. "Dark" means less than half of the daylight is
left, so the light already burns through late dusk and early dawn, not only in full night.

- The light is cast around the master and every player nearby sees it.
- The server decides when the light burns, because it is also the one that burns the item down.
- A torch burns for about one real hour. It does not burn during the day.
- When the worn torch burns out, the next torch from the bag is lit at once: a partly burnt one first, then a fresh one
  from the pile. When none is left, the player is told so.
- Every new master starts with 5 torches in the bag. One has to be put into the slot once, after that the slot refills
  itself.

How a torch can be stackable and still burn down is explained in
[stackable gear](/docs/mechanics/items-crafting/items/#stackable-gear).

## Sky and Moon

The sky follows the time of day and the weather. Clouds cover as much of the sky as the weather says. Storms
turn them into a dark, heavy deck. They drift with the wind, together with their shadows on the ground.

The moon goes through one full cycle of phases per Bestia month. The server's calendar sets the month length;
today that is 30 Bestia days, about 10 real days. A full moon rises at sunset. A new moon stands next to the sun
and cannot be seen. How bright the night is depends on the phase and on how high the moon is. Even on a
moonless night, 40% of the full-moon light remains, so the terrain stays readable.

The sky can also take on a mood that tints the sky and its light. This is meant for
[doomsday](/docs/mechanics/world/doomsday) events, for example a red sky when the end of the world approaches.

# Mana Concentration

{{< alert context="warning" text="**Partly built.** Today the game only has the fixed map from world generation, and it still reads it as the density. The start density, its changes and their effects are designed on [World Events](/docs/mechanics/world/world-events/)." />}}

Mana has two sides:

- **Mana potential** is where the rock holds mana. World generation sets it once, and it never changes. It decides
  where mana herbs and crystals grow and where the Wounds are. It is a rank: `0.75` means "more than three quarters
  of this world's land".
- **Mana density** is how much mana is in the air right now. Magic, mana storms, omens and rifts follow the density.

A new world starts with a **low density** almost everywhere. Only the land with the highest potential starts high:

```text
start density = 0.10 + 0.55 × potential⁴
```

| Potential | Start density | Share of the land           |
| --------- | ------------- | --------------------------- |
| 0.50      | 0.13          | half the land is below this |
| 0.75      | 0.27          |                             |
| 0.90      | 0.46          | the top tenth               |
| 0.99      | 0.63          | the cores around the Wounds |

From then on the density changes only when something changes it: the Wounds, spells, kills, rituals, harvesters,
wards and rifts. Left alone, it stays where players left it and only sinks back to its start value over months. The
land around the start towns slowly draws mana away. What a rising density does, step by step, and where mana comes
from and goes is described on [World Events](/docs/mechanics/world/world-events/).

High density makes Bestia Masters ill, while bestia are unaffected, as they are born from it.

# In-Game Time

The time in the Bestia game is faster than the real-world time. When we refer to the faster in-game time we will call it **Bestia time**, if we refer to the normal time we call it **real-time**.

Changing seasons should lead to an impression of the changeability of the world. You have to adapt to a periodically
changing environment. Things that work in summer may not be possible in winter. But so that the players don't have
to wait for a real year, time in Bestia flies faster.

The Bestia-Time starts at the creation of the Bestia world. It is basically three times faster than the usual time.
This means that the normal bestia day has 8 hours in real-time.

It also means that a bestia year is 4 months in real time.

- Bestia year: 4 months
- Bestia season: spring, summer, fall, winter: each 1 month
- Bestia day: 8 hours (2 hours night, 6 hours daytime)

The asymmetric day-night cycle allows the player to be more productive during the day while still getting a decent amount
of night time in which, for example, special bestias can be hunted. It also allows the player to experience multiple day-night cycles within a single real-time day.

{{< alert context="info" text="If it turns out that the night period is too annoying for the players because of the limited amount of gameplay then the night might get shortened." />}}

This calculation results in the following example timespans:

{{< table >}}

| Real Time | Bestia Time    |
| --------- | -------------- |
| 1 hour    | 3 Bestia hours |
| 1 day     | 3 Bestia days  |
| 1 week    | 21 Bestia days |
| 1 month   | 84 Bestia days |
| 4 months  | 1 Bestia year  |

{{< /table >}}

## Bestia Time Converter

A small helper tool to quickly convert between real time values and bestia time.

<div class="g-3">
  <form class="row row-cols-lg-auto align-items-center">
    <div class="col-12">
      <label class="visually-hidden" for="realTimeValue">Real Time Value</label>
      <div class="input-group">
        <div class="input-group-text">Enter Value</div>
        <input type="number" class="form-control" id="realTimeValue" min="0" value="1">
      </div>
    </div>
    <div class="col-12">
      <label class="visually-hidden" for="realTimeUnit">Time Unit in Real Time</label>
      <select class="form-select" id="realTimeUnit">
        <option value="hours">Hours</option>
        <option value="days">Days</option>
        <option value="weeks">Weeks</option>
        <option value="months">Months</option>
      </select>
    </div>
    <div class="col-12">
      <button type="button" class="btn btn-primary" onclick="convertBestiaTime()">Convert</button>
    </div>
  </form>
  <div class="row mt-2">
    <div id="bestiaTimeResult" class="col fw-bold"></div>
  </div>
</div>

<script>
   function convertBestiaTime() {
      const value = parseFloat(document.getElementById('realTimeValue').value);
      const unit = document.getElementById('realTimeUnit').value;
      let result = '';
      if (isNaN(value) || value < 0) {
         document.getElementById('bestiaTimeResult').innerText = 'Please enter a valid number.';
         return;
      }
      switch(unit) {
         case 'hours':
            result = `${value} hour(s) real time = ${value * 3} Bestia hour(s)`;
            break;
         case 'days':
            result = `${value} day(s) real time = ${value * 3} Bestia day(s)`;
            break;
         case 'weeks':
            result = `${value} week(s) real time = ${value * 21} Bestia day(s)`;
            break;
         case 'months':
            const bestiaDays = value * 84;
            const bestiaYears = Math.floor(value / 4);
            const remainingMonths = value % 4;
            let details = [];
            if (bestiaYears > 0) details.push(`${bestiaYears} Bestia year(s)`);
            if (remainingMonths > 0) details.push(`${remainingMonths} month(s) worth ${remainingMonths * 84} Bestia days`);
            if (details.length === 0) details.push('0 Bestia years');
            result = `${value} month(s) real time = ${details.join(' and ')}`;
            break;
      }
      document.getElementById('bestiaTimeResult').innerText = result;
   }
</script>
