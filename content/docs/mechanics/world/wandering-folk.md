---
title: Wandering Folk
weight: 1260
description: "Requirements for hand-written characters and groups who follow their own agenda through the world: a mad professor, a band, a lost knight. What they do, how players meet them, and what the server needs for it."
---

{{< alert context="warning" text="**Requirements draft.** The base and the professor are built, see the build order. Decided points, proposals and open questions are marked as such." />}}

Townsfolk are generated, and world events come from the state of the land. What is missing are **people somebody
wrote**: a mad professor who tells confused stories and asks riddles, a band that plays on market squares, a knight who
looks for a castle that fell 300 years ago. They have a name, a look, a voice and a plan of their own, and they follow
it whether a player watches or not.

# Terms

| Term          | Meaning                                                                                                   |
| ------------- | --------------------------------------------------------------------------------------------------------- |
| **Character** | One hand-written person: name, look, temper, dialog, whether they can be harmed                           |
| **Company**   | One or more characters who travel and act together. A lone professor is a company of one                  |
| **Agenda**    | What a company wants and does: a list of activities with their conditions, places and times               |
| **Activity**  | One reusable building block of an agenda, such as _travel_, _pose a riddle_ or _perform_                  |
| **Stop**      | One activity at one place and time, chosen from the agenda. Only a stop can be announced                  |

The **activity** is the heart of the design. A concert is not a special case, it is one activity among many. A new
character made of known activities needs only data, texts and a look. Only a new kind of activity needs code.

# Activities

| Activity          | What happens                                                                 | What players can do                             | Used by             |
| ----------------- | ---------------------------------------------------------------------------- | ----------------------------------------------- | ------------------- |
| **Travel**        | Walks the roads to the next stop                                             | Meet them, talk, walk along                     | Everyone            |
| **Rest**          | Inn or camp for the night                                                    | Talk; people are more open at a fire            | Everyone            |
| **Tell stories**  | Speaks to whoever stands near, in several parts                              | Listen, ask, find out what is true              | Professor, pilgrims |
| **Pose a riddle** | Offers a riddle in conversation                                              | Answer it, or go and find the answer            | Professor, thief    |
| **Perform**       | A show with music or poses; the crowd gathers                                | Listen and get a small effect                   | Band, cook          |
| **Investigate**   | Goes to a strange place and examines it: a ruin, a rift, a standing stone    | Help, protect, bring samples                    | Professor, hunter   |
| **Ask for help**  | Offers a quest of their own                                                  | Take it                                         | Everyone            |
| **Meet**          | Two companies cross paths and act a scene together                           | Watch, take a side                              | Rivals              |
| **Pursue**        | Hunts or steals, fights, flees and comes back                                | Help, stop them, follow the trail               | Thief, hunter       |

# Ideas for Characters

Each idea is built from the activities above. _Effort_ counts only what the shared base does not already give.

| Who                             | What they do                                                                                                                                                                                                    | What makes it fun                                                                                              | Effort |
| ------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- | ------ |
| **The Mad Professor**           | Travels with an absurd device from ruin to ruin. Mixes true history with nonsense and poses riddles. Now and then an experiment goes wrong, with much light and noise                                              | His stories are partly true: who listens well finds a real place. Solved riddles slowly complete his Grand Theory | Small  |
| **The Band**                    | Plays market squares and inns, quarrels on the road, loses an instrument                                                                                                                                         | Known before it arrives. Townsfolk talk about it for days                                                      | Medium |
| **The Lost Knight**             | Politely asks everybody the way to a castle that has been a ruin for centuries                                                                                                                                  | Players may tell him the truth, send him astray or take him there. His story ends one time per world            | Small  |
| **The Great Monster Hunter**    | Boasts in the inn, turns up where an alpha or a rare bestia was seen, and runs as soon as it moves                                                                                                               | A funny pointer to real events. One day he really has to be rescued                                            | Small  |
| **The Rivals**                  | Two swordsmen on opposite rounds. When they meet, they insult each other, duel and both claim the win                                                                                                            | A scene nobody can plan for, only stumble into                                                                 | Medium |
| **The Travelling Cook**         | Puts up a huge pot on the square and asks the whole town for ingredients                                                                                                                                         | Everybody adds something, everybody eats. A bad mix is a bad soup                                              | Medium |
| **The Pilgrims**                | Walk to a town's feast in the days before it, singing and telling the god's stories                                                                                                                              | Makes the existing [feasts](/docs/mechanics/world/history-in-play/#customs-and-festivals) visible on the road  | Small  |
| **The Masked Thief**            | Steals something harmless in town and leaves a riddle card. Three cards lead to the hideout                                                                                                                      | A chase over several towns. Can fight, and can fall for good                                                   | Large  |
| **The Prophet of Doom**         | Preaches the end on market squares. Ignored at first, but the crowd grows with every stage of the [doomsday](/docs/mechanics/world/doomsday/)                                                                    | A running joke that stops being funny                                                                          | Small  |
| **The Hermit**                  | Lives at one lonely spot and speaks only at night or in fog. One question per visit                                                                                                                              | A secret that players tell each other                                                                          | Small  |

Characters can also know each other. The professor owes the cook money, the hunter copies the knight's stories. That
costs only a few lines of dialog and ties single jokes into one world.

# Requirements

**Must** is the first version, **should** comes after it, **could** is an option. _Decided_ was answered by the
designer, _proposed_ still needs a yes.

## Companies and Agendas

| ID  | Requirement                                                                                                                      | Priority | State    |
| --- | -------------------------------------------------------------------------------------------------------------------------------- | -------- | -------- |
| A1  | The system carries any kind of character, not only performers. Activities are reusable blocks                                     | Must     | Decided  |
| A2  | A company is one or more characters; one person is no special case                                                               | Must     | Decided  |
| A3  | Characters, companies and agendas are files in the repository, checked at boot. A broken reference stops the boot                  | Must     | Decided  |
| A4  | A company follows its agenda on its own, with nobody near                                                                        | Must     | Decided  |
| A5  | Places are described, not named, because every world is new: "a market town", "the nearest ruin", "a town that keeps a feast"      | Must     | Proposed |
| A6  | An agenda can react to the world: a rift, a rare bestia, a feast, a doomsday stage                                               | Should   | Proposed |
| A7  | A danger at the target, such as a raid or a fallen town, cancels or moves a stop                                                  | Must     | Proposed |
| A8  | A character has a temper that changes how it does things: how long it stays, whom it talks to, when it runs                       | Should   | Proposed |
| A9  | Two companies can be brought together for a shared scene                                                                          | Could    | Proposed |

## Travel and Presence

| ID  | Requirement                                                                                                                     | Priority | State    |
| --- | ------------------------------------------------------------------------------------------------------------------------------- | -------- | -------- |
| T1  | Far from players a company is only a computed position on its route. Bodies appear when a player comes near                       | Must     | Decided  |
| T2  | It can be met on the road, at the place and time the route says                                                                 | Must     | Decided  |
| T3  | Position, current stop and memory survive a server restart                                                                      | Must     | Proposed |
| T4  | Members walk as a group and wait for each other                                                                                 | Must     | Proposed |
| T6  | A player meets a company at most once in an evening of play. One or two days with no meeting are fine | Must | Decided |
| T5  | Each company and character exists at most once in the world, also with several zone nodes                                        | Must     | Proposed |

## Talk, Stories and Riddles

| ID  | Requirement                                                                                                                       | Priority | State    |
| --- | --------------------------------------------------------------------------------------------------------------------------------- | -------- | -------- |
| D1  | Every character has hand-written dialog of its own, in the same window as townsfolk                                                | Must     | Decided  |
| D2  | Dialog can depend on the agenda ("tomorrow we go to Ashford"), on what happened, and on whether this master was here before          | Must     | Proposed |
| D3  | Stories may be true, distorted or invented. True parts come from this world's history                                              | Should   | Proposed |
| D4  | Riddles with answers to choose from, with one try per Bestia day and master, so nobody clicks through all of them                   | Must     | Proposed |
| D5  | Riddles whose answer lies in the world: go to a place, examine a stone, ask a person, bring a thing                                 | Should   | Proposed |
| D6  | Characters say lines aloud to those near them, in the player's language                                                            | Must     | Proposed |
| D7  | Characters hand out quests of their own                                                                                            | Should   | Decided  |

## Announcements

| ID  | Requirement                                                                                                                        | Priority | State    |
| --- | ---------------------------------------------------------------------------------------------------------------------------------- | -------- | -------- |
| N1  | Townsfolk at the target and around it talk about a coming stop, with who, where and when                                            | Must     | Decided  |
| N2  | The blackboard at the target posts it                                                                                               | Should   | Decided  |
| N3  | Each activity says whether it is announced. A band is, the thief is not, and about the professor there is only confused gossip       | Must     | Proposed |
| N4 | After a stop, townsfolk remember the visit and tell who was here, less and less as the days pass | Must | Decided |
| N5  | A cancelled stop takes its notice and its rumours back                                                                              | Must     | Proposed |

## Harm and Death

| ID  | Requirement                                                                                                            | Priority | State    |
| --- | ---------------------------------------------------------------------------------------------------------------------- | -------- | -------- |
| H1  | Each character says whether it can be harmed                                                                           | Must     | Decided  |
| H2  | A character that can be harmed can die **for good** in this world. A new world has everybody back                        | Must     | Decided  |
| H3  | Only a fight kills for good. Cold, falling or getting stuck never do                                                    | Must     | Proposed |
| H4 | When a member dies for good, the company breaks up. Its members stay until no player is near, then they are gone for this world | Must | Decided |
| H5 | A death is news. Whoever asks a townsperson about the company hears that it broke up after one of them died. Killing one costs honor like killing a townsperson | Must | Decided |

## Looks and Sound

| ID  | Requirement                                                                                                                                    | Priority | State    |
| --- | ---------------------------------------------------------------------------------------------------------------------------------------------- | -------- | -------- |
| V1  | One way to put together the look of **any** NPC in data: a base mesh, body options for that mesh, and ordinary equipment                        | Must     | Decided  |
| V2  | The base mesh may be the master's or another one                                                                                              | Must     | Decided  |
| V3  | Worn and held things are ordinary items, drawn by the same code as a master's                                                                  | Must     | Decided  |
| V4  | Generated townsfolk can use the same looks later. They are plain capsules today                                                                | Should   | Proposed |
| V5  | An activity can play sound from where the character stands: louder when near, the town's music steps back, everybody hears the same moment      | Should   | Proposed |
| V6  | The band plays a placeholder track until its real music is settled                                                                             | Must     | Decided  |

## Rewards

| ID  | Requirement                                                                                                    | Priority | State    |
| --- | -------------------------------------------------------------------------------------------------------------- | -------- | -------- |
| R1  | Listeners of a performance get a small effect for a while, like a Bard's song                                  | Should   | Decided  |
| R2  | No coin out of nothing, the rule [world events](/docs/mechanics/world/world-events/#rewards) follow too         | Must     | Proposed |
| R3  | A riddle pays with knowledge first: a lead to a real place, a page of the professor's theory                    | Should   | Proposed |

## Game Master Control

| ID  | Requirement                                                                                                        | Priority | State    |
| --- | ------------------------------------------------------------------------------------------------------------------ | -------- | -------- |
| G1  | List all companies: where they are, what they do, what comes next                                                  | Must     | Decided  |
| G2  | Call a company, send it elsewhere, pause it, start an activity now, cancel it, send it away                          | Must     | Decided  |
| G3  | Its own authority, and every action is logged                                                                      | Must     | Proposed |
| G4 | Set a stop for a real date and time, such as Friday 20:00. The server converts it to the game's calendar | Must | Decided |
| G5  | Playing a character live as a game master                                                                          | Not now  | Decided  |

## Real People and Borrowed Figures

| ID  | Requirement                                                                                                                               | Priority | State    |
| --- | ----------------------------------------------------------------------------------------------------------------------------------------- | -------- | -------- |
| P1  | A character modelled on a real person needs that person's yes, also to its jokes and to the chance of being killed in the game               | Must     | Proposed |
| P2  | Pop culture only as a nod: no original names, texts or music                                                                               | Must     | Proposed |
| P3 | Friends appear under a game name: anonymous to strangers, clear to those who know | Must | Decided |
| P5  | All texts ship in every language the client supports | Must | Decided |
| P4  | Real music needs the band's permission and an entry in the credits                                                                         | Must     | Proposed |

# How It Fits the Server

## Beside the World Event Director, Not Inside It

The [World Event Director](/docs/server/simulation/world-events/) looks like the natural home, but it answers another
question. It asks every five minutes whether a **province** can afford an event, rolls the dice, and gives the province
a rest afterwards. An event there has one place and an end. A company belongs to no province, never ends and must not be
random. So it gets its own slice with its own planner, and copies the director's good parts: a catalogue in YAML that
names the code that runs an entry, checks at boot, stored state, `JobLeases` for one deciding node, and a game master
command.

Two levels of thinking:

1. The **company planner**, off the tick, picks the next stop from the agenda and computes where the company is.
2. The **members' AI**, on the tick and only while bodies exist, acts out the current activity.

## What Exists and What Is Missing

| Need              | There today                                                                                   | Missing                                                                                                                                |
| ----------------- | --------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| Routes            | `RoutePlanner` and `Journey` over the road graph                                               | A position on the route at a given time, without a body                                                                                |
| Bodies when near  | `TownsfolkResidencySystem` does it for townsfolk                                               | The same for a moving group                                                                                                            |
| AI                | Planner, behaviour trees, pluggable AI domains, `TravelTo`                                     | A domain for the activities                                                                                                            |
| Talk              | Conversation window, topic providers                                                           | `Speaker` is tied to a settlement and household. It must also stand for a written character                                             |
| Riddles           | Answers as conversation options                                                                | What a master already tried. Conversations store nothing                                                                                |
| True or false     | History knowledge and legends with a certainty                                                 | A way for a written story to use them                                                                                                  |
| Rumours           | `RumourService.post` with a reach of up to 18 km                                               | News about the **future**. A rumour gets less important every day, but a coming stop must get more important; it also needs place and day |
| Blackboard        | Notices of running world events                                                                | Notices of stops                                                                                                                       |
| Quests            | `QuestDraft` with objectives such as talk, examine, bring and decide                           | A character as the one who asks and as a target                                                                                        |
| Speaking aloud    | `CreatureSpeech`                                                                               | It sends finished text. Lines must be translation keys                                                                                  |
| Death             | `TownsfolkDeath`, which brings a replacement after some days                                    | Death for good, wiped only with the world                                                                                              |
| Looks             | Master: body, face, hair, worn gear. Townsfolk: a capsule, adult or child                       | One look for every NPC (V1). The largest piece, and useful far beyond this page                                                        |
| Sound in a place  | Music for regions and towns, thunder in 3D                                                     | Music from a spot, in step for all, with the town's music stepping back                                                                |

# Build Order

1. **One walker (built).** Files and boot checks, stored state, computed route, bodies near players, the game master
   command with dates in real time.
2. **The professor speaks (built).** Dialog of his own, stories, riddles to choose from, gossip
   about him. Not built: lines he says aloud to whoever stands near.
3. **NPC looks.** Base mesh, body options and equipment for any NPC. Can be built in parallel to 1 and 2.
4. **Harm and death (built).** A killed member breaks up the company, and people tell of it.
5. **Groups and shows.** Several members, announced stops, blackboard, sound from a spot, listeners' effect: the band.
6. **Quests and reactions to the world.** The knight, the hunter, riddles out in the world.
7. **Scenes and pursuit.** The rivals, the thief.

The professor comes first on purpose. He needs neither a group nor music nor a date, so he proves the base with the
least work, and he keeps the design from growing around a concert.

# The Professor's Voice

He teases. Players make claims, he answers "Ah yes? Is that so?" and takes the claim apart. A wrong answer to a riddle
gets a reply of its own that laughs at the mistake and shows, kindly, why it cannot be right. It never names the right
answer. Under the nonsense there is always something true: the age of a battlefield, or when its dead rise.

# Open Questions

1. Which other character follows the professor?
