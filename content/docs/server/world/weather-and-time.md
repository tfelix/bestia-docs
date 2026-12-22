---
weight: 344
title: Weather & World Time
description: The Bestia calendar and clock, the weather as a pure function of seed, region and time, how it reaches each player, the snow and wet it leaves on the ground, and what it does to bodies and creatures.
---

Time and weather are both computed, never stored. The clock is a function of the world's creation instant, and the
weather a function of the world seed, the weather region and the moment. The rules a player sees are on
[Environment](/docs/mechanics/world/environment/); the client side is [Environment](/docs/client/world/environment/).
The code lives in `servers/zone-server/.../world/time/`, `weather/` and `libs/worldgen/.../climate/`.

# The Bestia clock

`BestiaClock` turns real time into a `BestiaDateTime`. The calendar has 24 hours a day, 30 days a month and four
months a year, and runs at three Bestia hours per real hour (`world-time.speed-factor`), so a Bestia day lasts eight
real hours. It counts from the instant the world row was written (`PersistedWorld.createdAt`), so the calendar
survives a restart as the world does; `world-time.world-epoch` pins it to a fixed instant instead.

- **Seasons** (`Season`) last one month each and follow the order of a real year. The code is the source here: an
  older version of the docs listed them in an order no seasonal curve can express.
- **Day parts** (`DayPart`) are cut at the same hours as the sun. **Moon phases** (`MoonPhase`) run one cycle a month.

The client gets the clock once: `WorldInfoSMSG` carries the world's age and the rate, and the client runs it forward
itself. `WorldTimeSMSG` re-anchors it only when the server's clock jumps, which today means a GM's `/date`. It is not
sent on a timer, and must not become one. `WorldInfoSMSG` is not reused for this, because a client that receives it
drops every chunk it holds.

# The weather field

Worldgen splits the world into weather regions, about fifty Poisson cells with a summary of their climate over thirty
years (`WeatherRegion`). `WeatherModel` evaluates the weather of one region at one moment from a smooth noise field:

- **Climate decides, the field says how far from normal.** A region rains when its wetness channel clears a threshold
  set by its own seasonal rainfall, so a desert needs the top two percent of the field and a monsoon region gets half
  its days wet in the wet season.
- **Coherent in time.** Cloud is a lower threshold on the same channel as rain, so the sky climbs through cloudy to
  reach rain and through rain to reach a storm. Clear to tornado to clear cannot happen.
- **Coherent in space.** A front covers several regions and sweeps across the map over days, so the wind a player is
  shown predicts where the weather comes from.
- **Random access.** Any moment can be evaluated directly, so `WEATHER_SENSE` forecasts the actual weather at
  `t + lookahead`, not a probability.

`WeatherService` is the server's entry point. It keeps no table: the weather is a pure function, so a memo for the
life of the process cannot go stale, while a table could.

# Reaching the player

`WeatherPublisher` evaluates the weather where one player stands and sends a `WeatherSMSG` when anything the player
could notice has moved. It has two callers that share one record of what each account was last told:

- `SelectMasterHandler`, once, the moment a master spawns, so the client has a sky before its first frame.
- `WeatherSystem`, every `weather.evaluation-seconds` (10 s) for every online player. It writes nothing, so the
  scheduler may run it beside other systems.

Every channel has a hysteresis band. Without it, a value sitting on a threshold would send a message every interval
and the client would crossfade forever. The message carries the kind, intensity, cloud cover, wind, temperature, the
ground's wetness and snow line, the mana there (`LiveManaReading`) and the doomsday as the sky shows it (`DoomSkies`).
The region's boundaries are never sent; the region id is only a change token. `weather.enabled: false` turns it all
off, and the client keeps a clear sky.

# Snow and wet on the ground

`GroundWeather` says how much snow and wet the weather has left, the same for every player. Each region replays its
last few hours from bare ground, so the answer is again a pure function of region and hour. `GroundBands` derives the
snow line from the temperature at each elevation. Ground fire looks at the rain too: it washes scorch out over time.

# What the weather does

- **Exposure.** `EnvironmentalExposureSystem` drains stamina when the air is outside a body's comfort window
  (`ComfortWindow`), and bites health only once stamina is gone, so a cold pass slows and warns a player instead of
  taxing every trip. Under a roof the temperature is milder (`LocalTemperature`); a mana storm ignores roofs, which
  gives `WEATHER_RESISTANCE` a purpose.
- **Sight.** `WeatherVisibility` says how far one sees in each weather and how much of its sight a creature keeps. The
  numbers match the client's `WeatherLook` table, so creatures lose sight where the player's view fogs over; change
  both together.
- **Creatures.** Each species likes and dislikes some weather (`SpeciesWeatherTaste`), and an owned bestia hides from a
  storm (`StormSky`). See [Weather and Bestia](/docs/mechanics/bestias/weather-and-bestia/).
- **Fishing** reads the weather and the hour for what bites (see [Crafting](/docs/server/gameplay/crafting/#fishing)).
