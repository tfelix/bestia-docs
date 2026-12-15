---
weight: 200
draft: false
title: "Quickstart"
icon: "rocket_launch"
description: "Set up a local development environment: the three servers, the Godot client, the web client and these docs, step by step, with the ports, resets and fixes for the usual problems."
toc: true
---

This page takes you from a fresh clone to a Master walking around a locally generated world. It covers every piece
of the stack, but only the first four steps are needed to play: the zone-server, the login-server, the api-server
and the client. The web client, the docs and the metrics are optional.

Everything runs on your own machine. The servers start in their `dev` profile by default, which carries public,
committed secrets and makes every new account a game master. That is fine on a developer machine and never meant for
a server reachable by others: see [Releases and Deployment](/docs/server/services/releases/) for that.

# What runs where

```mermaid
graph LR
  subgraph Docker
    ZDB[(MariaDB<br/>bestia_zone :3306)]
    LDB[(MariaDB<br/>bestia_login :3307)]
    ADB[(MariaDB<br/>bestia_api :3308)]
    V[(Valkey :6379)]
  end

  Z[zone-server<br/>game socket :8090] --> ZDB
  Z --> V
  L[login-server<br/>:8080] --> LDB
  L -- kicks --> V
  A[api-server<br/>:8095] --> ADB
  A -- asks the zone --> V

  C[Godot client] -- passkey login --> L
  C -- TCP game socket --> Z
  C -- map tiles --> A
  P[web client<br/>:5173] --> A
  P -- sign in --> L
```

The three servers share no database. Each has its own MariaDB in a Docker container, defined in the server's own
`compose.yaml`. Valkey, the bus between the servers, belongs to the zone (`servers/zone-server/compose.yaml`). This is why
the **zone-server has to start first**: the login-server and the api-server connect to its Valkey when they boot.

You do not have to start a container by hand. Each server uses `spring-boot-docker-compose` under `bootRun`, so
`./gradlew :<server>:bootRun` starts that server's containers, points the datasource at them, and stops them again
when the server exits. Docker only has to be running.

# Prerequisites

| Tool                                                                              | Needed for                   | Notes                                                                                                                                                     |
| --------------------------------------------------------------------------------- | ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Git](https://git-scm.com/)                                                       | everything                   |                                                                                                                                                           |
| JDK 25 (for example [Temurin](https://adoptium.net/))                             | the servers                  | The build asks Gradle for a Java 25 toolchain and does not download one, so it has to be installed. The Gradle wrapper (`gradlew`) is in the repository. |
| [Docker](https://www.docker.com/products/docker-desktop/) with Compose            | the servers                  | Docker Desktop on Windows and macOS. It has to be running before the first `bootRun`.                                                                     |
| [Godot 4.7, .NET build](https://godotengine.org/download)                         | the client                   | The **.NET** download, not the standard one. The stock engine is enough, no custom build or C++ module is needed.                                         |
| [.NET 8 SDK](https://dotnet.microsoft.com/download)                               | the client                   | The version the Godot .NET build asks for. The project targets `net8.0`.                                                                                  |
| A browser with passkey support                                                    | signing in                   | Any current browser, with Windows Hello, Touch ID, a phone or a security key as the authenticator. There are no passwords.                               |
| [Node.js](https://nodejs.org/) 22 or newer                                        | the web client (optional) |                                                                                                                                                           |
| [Hugo](https://gohugo.io/installation/) **extended** and [Go](https://go.dev/dl/) | these docs (optional)        | The theme is pulled in as a Hugo module, which needs Go. The extended edition compiles the theme's SCSS.                                                  |

Clone the monorepo. If you want to work on the docs too, clone them next to it, so that both folders share one
parent:

```bash
git clone https://github.com/tfelix/bestia-behemoth.git
git clone https://github.com/tfelix/bestia-docs.git
cd bestia-behemoth
```

{{< alert context="info" text="On Windows the commands below work as written in Git Bash. In PowerShell, write `.\gradlew` instead of `./gradlew`." />}}

# 1. Start the zone-server

The zone-server is the game itself: the world, the ECS game loop and the game socket the client connects to.

```bash
./gradlew :zone-server:bootRun
```

The first run takes a while, because Gradle downloads its dependencies and builds `worldgen`. Then the zone

1. starts its MariaDB and Valkey containers,
2. creates its schema (the zone uses Hibernate's `ddl-auto: update`, there are no migrations to run),
3. imports the game data from `servers/zone-server/src/main/resources` (items, skills, mobs, recipes, dialogs, ...),
4. generates the world, or loads the one it generated before, and
5. opens the game socket.

It is ready when the log shows `Socket server started on port`. Leave it running in its own terminal.

The world is always the same one. `worldgen.seed` in `servers/zone-server/src/main/resources/application.yml` is fixed in
development, so every developer gets the same planet, and the world's centre, where a new Master appears, is dry
land. A generated world is stored in the zone's database and survives a restart. When a change to the generator
means this build would make a different world, the zone throws the old one away and generates the new one at the
next boot on its own (`worldgen.on-mismatch: REGENERATE`). See [World Generation](/docs/server/world/world-generation/) for
the pipeline itself.

# 2. Start the login-server

The login-server owns the accounts and their passkeys and hands the client a token for the zone.

```bash
./gradlew :login-server:bootRun
```

It starts its own MariaDB, applies the Flyway migrations and serves on `http://localhost:8080`. In the `dev`
profile every account created here is a `SUPER_GM`, so the GM commands in the chat work for you from the start (see
[Chat Commands](/docs/server/gameplay/chat-commands/)).

# 3. Start the api-server

The api-server is the JSON API of the web client, and it also serves the map tiles the client draws its map
from. The client works without it, but its map stays empty.

```bash
./gradlew :api-server:bootRun
```

It starts its own MariaDB and serves on `http://127.0.0.1:8095`.

{{< alert context="info" text="You can run the servers from your IDE as well; their entry points are `ZoneServerApplication`, `LoginServerApplication` and `ApiServerApplication`. If the IDE run does not start the containers, start them once yourself, for example `docker compose -f servers/zone-server/compose.yaml up -d`." />}}

# 4. Build and run the client

The client is a Godot project in `clients/godot/src`, written in GDScript and C#. Build the C# part once before you
open it:

```bash
dotnet build "clients/godot/src/Bestia Behemoth Client.csproj"
```

The GDScript code uses the C# message classes (`MasterSMSG`, `ChatCMSG`, ...) as types, and Godot only learns them
from the built assembly. Without this build every script that touches a message fails with
`Could not find type "…SMSG" in the current scope`. Build again after pulling C# changes; Godot's own **Build**
button does the same.

Then open `clients/godot/src/project.godot` in the Godot editor and press **Run Project** (F5). The client's
default settings (`Settings/default_settings.tres`) already point at the local servers, so there is nothing to
configure.

## Signing in the first time

1. Press **Sign in** in the main menu. The client opens the login-server's page in your system browser and waits
   for it. The browser window may open behind the game.
2. Choose **Create an account**, pick an account name and confirm **Create account and passkey**. Your browser or
   operating system asks where to keep the passkey.
3. The page shows a **recovery code** once. On a dev machine you can tick that it is saved and move on, but it is
   the only way back into the account if the passkey is lost.
4. Press **Continue to the game**. The browser hands a one-time code to the client, and the client connects to the
   zone.
5. On **Master Select**, pick an empty slot and create your Master. You appear at the centre of the world.

The client remembers the session, so later runs sign in without the browser. **Sign out** in the main menu forgets
it. How the passkey, the tokens and the zone's check fit together is described on
[Authentication](/docs/server/services/authentication/).

The client has development scenes too: `clients/godot/src/Dev/` holds harnesses that run without a server, to look
at the terrain shader, the sky, the water or an effect in isolation. See the [Client docs](/docs/client/overview)
for how the client is built.

# 5. The web client (optional)

The web client is a web app (SvelteKit) for looking in on your Masters and Bestias while you are away from the
game. It needs the zone, the login and the api-server running.

```bash
cd web-client
npm install
npm run dev
```

Open `http://localhost:5173` and sign in with the same passkey as in the game. The dev server forwards `/api/v1/auth`
to the login-server and `/v1/web-client` to the api-server. Notifications need a browser that allows them. What the
app is for is on [Web Client](/docs/mechanics/web-client/); how it is served on
[API Server](/docs/server/services/api-server/).

# 6. These docs (optional)

From the `bestia-docs` checkout:

```bash
hugo server -D
```

The docs are then on `http://localhost:1313/` and reload on every save. The first start downloads the theme as a
Hugo module. A few pages are generated: the item, attack and bestia databases render from the files in `data/`,
which the scripts in `tools/` rebuild from the game's own data.

# 7. Metrics (optional)

A Prometheus and a Grafana for the dev machine are in the zone's compose file, behind a profile, so that they keep
running while you restart the servers:

```bash
docker compose -f servers/zone-server/compose.yaml --profile observability up -d prometheus grafana
```

Grafana is on `http://localhost:3000` and opens on the overview dashboard. What is measured is described on
[Metrics and Logs](/docs/server/services/observability/).

# Ports

| Port | What                                         |
| ---- | -------------------------------------------- |
| 8080 | login-server: login page and REST API        |
| 8090 | zone-server: game socket (TCP)               |
| 8092 | zone-server: metrics (`/metrics`)            |
| 8093 | login-server: actuator, `dev` profile only   |
| 8094 | api-server: actuator, `dev` profile only     |
| 8095 | api-server: REST API and map tiles           |
| 3306 | MariaDB of the zone-server (`bestia_zone`)   |
| 3307 | MariaDB of the login-server (`bestia_login`) |
| 3308 | MariaDB of the api-server (`bestia_api`)     |
| 6379 | Valkey, the bus between the servers          |
| 5173 | web client dev server                     |
| 1313 | Hugo docs server                             |
| 9090 | Prometheus                                   |
| 3000 | Grafana                                      |

The containers publish their ports on the loopback address only: their credentials are public, and Docker bypasses
the host firewall.

# Everyday tasks

## Running the tests

`./gradlew :zone-server:test` is the one to run while working. The world generator, the bus, the api-server and the
web client have suites of their own, some of them slow or in need of Docker; `CONTRIBUTING.md` in the monorepo
says which to run for which change.

## After changing a message

The protocol between client and servers lives in `libs/protocol/` as protobuf files. After editing a `.proto` file,
run `./gradlew :protocol:genCSharp` to regenerate the client's C# classes, commit them with the change, and
build the client again. The servers pick the change up on their next build. See
[Networking](/docs/server/architecture/networking/) for how a message travels.

## Starting over

Pick the smallest reset that does what you need. Stop the servers first.

- **A new world, same accounts and Masters:** change `worldgen.seed` in
  `servers/zone-server/src/main/resources/application.yml`. The next boot logs `Discarding world 'Genesis' and regenerating.`,
  builds the new world and moves every Master to a spawn point in it.
- **A clean game:** `docker compose -f servers/zone-server/compose.yaml down -v` drops the zone's database volume. Masters,
  items, parties and the world are gone; the accounts are not, they live in the login-server.
- **Everything:** do the same for `servers/login-server/compose.yaml` and `servers/api-server/compose.yaml`. The zone stores Masters
  under the login-server's account ids, so wipe the zone together with the login-server. Remove the old passkey for
  `localhost` from your browser or operating system as well, or it keeps offering a passkey for an account that no
  longer exists.

# When something goes wrong

| Symptom                                                                                   | Cause and fix                                                                                                                                                                                       |
| ----------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `bootRun` fails while starting Docker Compose                                             | Docker is not running. Start Docker Desktop and try again.                                                                                                                                          |
| A port is already in use (often 3306)                                                     | Another database, or a server from an earlier run, still holds it. A local MySQL or MariaDB installation is the usual one for 3306. Stop it, or find the process that listens on the port.         |
| login-server or api-server cannot reach Valkey                                            | The zone-server is not running yet. Start it first.                                                                                                                                                 |
| Godot reports `Could not find type "…SMSG"`                                               | The C# assembly is missing or outdated. Run the `dotnet build` from step 4 again.                                                                                                                   |
| The browser offers no passkey, or the sign-in fails at once                               | The browser has no authenticator to keep a passkey in. Set up Windows Hello or Touch ID, or use a phone or security key. A sign-in link is valid for five minutes; after that, start again from the game. |
| The client signs in, but the map stays empty                                              | The api-server is not running. The map comes from there, not from the zone.                                                                                                                         |
| The zone refuses to boot with `WORLD_RECORD_INCOMPLETE` or `WORLD_CLIENT_LAYOUT_MISMATCH` | The stored world and this build disagree in a way a regeneration cannot fix. That is a code problem, not a data problem: the zone's log message names the field.                                    |

Questions are welcome on [Discord](https://discord.gg/CJu9xjWy27).
