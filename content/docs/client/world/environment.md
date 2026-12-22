---
weight: 250
title: Environment
description: The sky, the sun and the moon, weather and precipitation, lightning, cloud shadows and wind, and how the client turns the server's clock and weather into them.
---

The environment is everything above and around the world that is not a chunk or an entity: the light, the sky,
the weather and its sounds. The server sends two things for it, the world clock and the weather where the player
stands. Everything else is the client's own work.

All of it is a visual layer. A client that has not yet heard the time or the weather still plays, under the light
the scene was authored with.

# The world clock

`WorldInfoSMSG` arrives on authentication and says how old the world is in Bestia seconds and how fast Bestia time
runs. `Game/World/WorldClock.cs` adds the frame time to that at the server's rate, so the clock runs smoothly off one
message per connection and never reads the player's own computer clock. The shape of the calendar (hours per day,
days per month, months per year) also comes from the server rather than from constants in the client.

`Game/World/DayCycle.cs` is the server's curve of one day: full night, dawn, full day, dusk. It is a plain value
type, so a test can check that client and server agree on where the light is at every hour.

`Game/World/MoonCycle.cs` is client-only: one lunar cycle per Bestia month, derived from the clock rather than sent.
The moon trails the sun by its phase, so a full moon rises as the sun sets.

# Sun, moon, sky and fog

`Game/Environment/Environment.tscn` holds the sun and moon lights and the `WorldEnvironment`, and
`environment.gd` drives them every ten seconds from the clock and the weather:

- The sun's elevation and azimuth follow the hour, between a minimum and a peak elevation set in the inspector.
- Every colour (sky top, horizon, ground, fog, cloud light and shadow) has a day, a twilight and a night value. The
  weather acts first: overcast greys the day and darkens the night. Then the hour blends between them.
- A **sky mood** (`Sky/sky_mood.gd`, `Sky/moods/*.tres`) grades the whole sky on top, keeping each part's brightness.
  Thick mana tints it violet (`Game/World/ManaLook.cs`), a doomsday colours it by its kind and level
  (`Game/World/DoomLook.cs`).

The sky itself is a shader (`Sky/sky.gdshader`). `Sky/sky_clouds.gd` moves its clouds with the wind and sets the cloud
cover every frame, because those change much faster than the hour.

The sun's shadow cascade splits are tuned so the whole camera orbit falls inside the first cascade.
`environment.gd` explains the numbers.

# Weather

`WeatherSMSG` describes the weather where the player stands: its kind, intensity, cloud cover, wind, temperature,
how wet the ground is, the snow line, the mana there, and the doomsday. It is sent on login, when the player
crosses into another weather region, when the weather changes noticeably, and on a heartbeat.

The kinds are clear, cloudy, fog, rain, heavy rain, thunderstorm, snow, blizzard, sandstorm, mana storm and tornado.
A region's boundaries are never sent: they would be a free map of where the weather changes, which is what the
`WEATHER_SENSE` skill sells. The skill's forecast and a tornado's position arrive in the same message when they apply.

Three classes turn a message into what is drawn:

- `Game/World/WeatherLook.cs` decides what each kind looks like: the numbers, with no engine in them, pinned by
  `WeatherLookTest`.
- `Game/World/WeatherState.cs` eases toward those numbers. Ground does not dry the moment rain stops and snow does
  not vanish when it stops falling, so wetness and snow are integrated over time, each with its own rates. It
  publishes them as global shader parameters (`weather_wetness`, `weather_snow`, `weather_rain`,
  `weather_overcast`, `weather_wind` and more) that the terrain, water, props and entities all read.
- `Game/World/WindSmoothing.cs` moves the wind toward the new value: its strength within seconds, its bearing slowly.
  The two are separate because a gust is an event and a wind turning round is weather.

`Game/World/WeatherOverlay.cs` lays `weather_overlay.gdshader` over everything that is not terrain, but only while the
ground is wet or snow is falling or lying. In dry weather the overlay is removed, so it costs no extra draw.
Entities do not need it: their own material reads the same parameters (see
[Entity Effects](/docs/client/world/entity-effects/)).

## Precipitation

`Precipitation/precipitation.gd` runs three particle emitters (rain, snow and blown dust), at most one at a time,
around the camera. They follow the camera without being its children, so they neither lag behind it nor die with it
on logout. Wind tilts the fall direction. A fourth emitter, mana motes, drifts where the mana is thick and may run
beside any weather.

## Lightning

During a thunderstorm `environment.gd` schedules strikes itself; the server sends none. Each strike flashes the sky,
and `Lightning/lightning_bolt.gd` draws a jagged ribbon from the cloud base to the ground, usually with a second
stroke down the same channel a moment later. The ground height comes from the streamed chunks.
`lightning_struck` tells the weather audio where the bolt landed.

## Cloud shadows

`CloudShadows/cloud_shadows.gd` drifts a grid of decals that project a noise mask straight down, wrapping around the
camera and scrolling with the wind. Decals darken terrain, props, water and entities alike without any of their
shaders knowing. The script records why a light cookie or a shadow-casting cloud plane did not work.

## Sound

`WeatherAudio/weather_audio.gd` plays rain and wind loops that follow the sky, and thunder after each strike, delayed by
its distance. Every stream is an export and may stay empty. All of it plays on the Ambience bus (see
[Audio](/docs/client/architecture/audio/)).

# Trying it without a server

`Dev/SkyHarness` renders the sky at fixed hours and weathers, and `Dev/WaterHarness` a pond under fixed weathers. See
[Development Scenes](/docs/client/architecture/dev-scenes/).
