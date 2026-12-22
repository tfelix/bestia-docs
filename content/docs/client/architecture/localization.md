---
weight: 150
title: Localization
description: The CSV translation tables in Localization/, the .translation files Godot builds from them, and the Gradle tasks that keep the English column in step with the server's content.
---

All player-facing text in the client is looked up by key. The tables live in `clients/godot/src/Localization/` as
Godot CSV translation sources; the server sends keys and ids, never text.

# The tables

| File           | Keys                                             | Filled by                          |
| -------------- | ------------------------------------------------ | ---------------------------------- |
| `items.csv`    | `<IDENTIFIER>`, `<IDENTIFIER>_DESC`              | `syncItemDb` (descriptions), by hand (names) |
| `skills.csv`   | `SKILL_<id>_NAME`, `SKILL_<id>_DESC`             | `syncSkillDb`                      |
| `bestias.csv`  | `BESTIA_<IDENT>`, `BESTIA_<IDENT>_DESC`          | `syncBestiaDb`                     |
| `dialogs.csv`  | `DIALOG_<id>_TEXT`, `DIALOG_<id>_TITLE`          | `syncDialogDb` (stubs), by hand    |
| `general.csv`  | UI strings, error messages such as `ERROR_...`   | By hand                            |
| `tutorial.csv` | The [tutorial hints](/docs/client/ui/tutorial-hints/) | By hand                       |

Each file has a header `keys,en[,de,...]` and one row per key. Today only `skills.csv` has a second language
(German); every other table is English only.

# Godot builds `.translation` files

Godot's CSV importer turns each table into one binary `.translation` file per language, for example
`skills.en.translation` and `skills.de.translation`. The list of loaded translations is in `project.godot` under
`[internationalization] locale/translations`; a new table or a new language has to be added there.

The `.translation` files are generated, but they are **committed** with their CSV: an exported build and a fresh
checkout need them before the editor has re-imported anything. Commit a changed CSV and its `.translation` files
together.

The client does not set a locale itself, so Godot uses the operating system's language and falls back to English.

# The server's content feeds the English column

Items, skills, bestias and dialogs are defined on the server, and the Gradle tasks that keep the client's databases in
step also write the **`en` column** of their table. They never touch any other column, which is translated by hand.

| Check                          | Fix                          | Source on the server                                  |
| ------------------------------ | ---------------------------- | ----------------------------------------------------- |
| `:zone-server:checkItemDb`     | `:zone-server:syncItemDb`    | `items.yml` (`description`)                           |
| `:zone-server:checkSkillDb`    | `:zone-server:syncSkillDb`   | `skills.yml` (`description`), the Attack DB's `name`  |
| `:zone-server:checkBestiaDb`   | `:zone-server:syncBestiaDb`  | `mob/*.yml` (`name`, `description`)                   |
| `:zone-server:checkDialogDb`   | `:zone-server:syncDialogDb`  | `dialogs.yml` (ids only; the text is the client's)    |

Only `checkBestiaDb` is part of `:zone-server:check`; CI runs none of them, so run the check after changing the
server's content. `checkSkillDb` also reports a skill key with an empty cell in any translated column, so no skill ships half
translated. The CSV handling is shared in `buildSrc/src/main/kotlin/LocalizationCsv.kt`, which keeps unknown columns
and untouched rows exactly as they were.

On Windows the check tasks can report "stale `_DESC`" lines that are only a CRLF difference in the working tree, not
real drift.

# Writing new text

- Give it a key and put the English text in the right table; do not hard-code it in a script or scene.
- Build whole sentences as one translated template with `{placeholders}`, as `DialogText` does (see
  [Dialogs & Conversations](/docs/client/ui/dialogs/)). A translated word glued into an English sentence cannot be
  translated as a whole.
- For text the server defines (an item, a skill, a species), edit the server's YAML and run the matching `sync` task
  instead of editing the `en` cell.
