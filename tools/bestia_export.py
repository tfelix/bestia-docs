#!/usr/bin/env python3
"""Writes the bestia data of these docs into a bestia-behemoth checkout.

    python3 tools/bestia_export.py skills <bestia-behemoth>
    python3 tools/bestia_export.py mobs <bestia-behemoth>
    python3 tools/bestia_export.py essences <bestia-behemoth>
    python3 tools/bestia_export.py comfort <bestia-behemoth>
    python3 tools/bestia_export.py speeds <bestia-behemoth>
    python3 tools/bestia_export.py gore <bestia-behemoth>

`skills` turns every bestia attack of data/attacks.yaml into a row of zone-server's skills.yml, between the
generated-block markers. The numbers come from the archetypes in data/bestia_blueprint.yaml, so the server
casts what the Bestia Blueprint calculator balanced against. The row's description is the attack's `flavor` in
italics, a blank line, and a technical section generated from the exported row: what the server's script does with
its power, mechanics and status at skill level 1, in BBCode. What the client shows beside the text (mana, cast
time, cooldown, range, area, element) stays out. An attack without `flavor` gets the technical section alone, with
a warning. The attack's own `description` is the docs' summary and is not exported.
It also writes the German of every exported row into the client's skills.csv: `name_de` into the `de` cell of
SKILL_<id>_NAME, and `flavor_de` with the German technical section into that of SKILL_<id>_DESC. The `en` column
is syncSkillDb's, and no other cell is touched.

`mobs` runs the calculator (static/js/bestia-blueprint-core.js, needs node) on every species of
data/bestias.yaml and writes its mob YAML, the GM bestia's learnset, and the placeholder look into the client's
bestia .tres. Run `./gradlew :zone-server:syncBestiaDb` before it, so every .tres exists.

`essences` writes only the `essence:` line of every mob YAML, without the calculator. Boss essences are hand-made
text in data/bestias.yaml and are not exported yet.

`comfort` writes only the `comfort-min`/`comfort-max` and `weather:` lines of every mob YAML, without the calculator.

`speeds` writes only the `move-speed:` line of every mob YAML, without the calculator.

`gore` writes only the `gore:` and `gore-colour:` lines of every mob YAML, without the calculator.

The commands that write single lines leave out a species that has no mob YAML yet, and name it.
"""
import csv
import io
import json
import math
import re
import subprocess
import sys
from functools import cache
from pathlib import Path

import yaml

DOCS = Path(__file__).resolve().parent.parent
SKILLS_YML = "servers/zone-server/src/main/resources/skills.yml"
SKILLS_CSV = "clients/godot/src/Localization/skills.csv"
BEGIN = "  # BEGIN generated from bestia-docs data/attacks.yaml by tools/bestia_export.py - do not edit by hand\n"
END = "  # END generated bestia skills\n"

SCRIPT_BY_ARCHETYPE = {
    "strike": "BestiaPhysicalSkill",
    "power_strike": "BestiaPhysicalSkill",
    "shot": "BestiaPhysicalSkill",
    "bolt": "BestiaMagicSkill",
    "ultimate": "BestiaAreaSkill",
    "aoe": "BestiaAreaSkill",
    "dot": "BestiaDotSkill",
    "heal": "BestiaHealSkill",
    "buff": "BestiaBuffSkill",
    "debuff": "BestiaDebuffSkill",
}
TARGET_BY_KIND = {"heal": "FRIENDLY", "buff": "FRIENDLY"}
AOE_RADIUS = {"aoe": 2.0, "dot": 1.0, "ultimate": 2.0}
# A utility skill aimed at the ground reaches as far as a bolt; one aimed at a friend as far as a heal would.
UTILITY_RANGE = {"GROUND": 6, "FRIENDLY": 5}


def load(name):
    with open(DOCS / "data" / name, encoding="utf-8") as f:
        return yaml.safe_load(f)


def plain_text(markdown):
    """skills.yml text ends up in the client, which knows no markdown links or code spans."""
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", markdown)
    return text.replace("`", "").strip()


def attack_row(attack, archetypes):
    """An attack's skills.yml row: its archetype's numbers, unless the attack names its own."""
    archetype = archetypes[attack["archetype"]]
    default_target = "AOE_GROUND" if attack["archetype"] in AOE_RADIUS else TARGET_BY_KIND.get(archetype["kind"], "ENEMY")
    target = attack.get("targetType", default_target)
    reach = attack.get("range", archetype["range"])
    row = {
        "id": attack["skillId"],
        "identifier": attack["skill"],
        "name": attack["name"],
        "script": attack.get("script", SCRIPT_BY_ARCHETYPE[attack["archetype"]]),
        "archetype": attack["archetype"].upper(),
        "element": attack["element"],
        "power": attack.get("coef", archetype.get("coef", 1.0)),
        "cooldown": attack.get("cooldown", archetype["cooldown"]),
        "castTime": attack.get("castTime", archetype["castTime"]),
        "targetType": target,
        "range": reach,
        "needsLineOfSight": reach > 1,
        "manaCost": attack["mana"],
    }
    if target == "AOE_GROUND":
        row["aoeRadius"] = attack.get("aoeRadius", AOE_RADIUS.get(attack["archetype"], 1.0))
    if "status" in attack:
        row["status"] = attack["status"]
    if "mechanics" in attack:
        row["mechanics"] = mechanics_of(attack)
    return row


def utility_row(attack):
    target = attack.get("target", "FRIENDLY")
    row = {
        "id": attack["skillId"],
        "identifier": attack["skill"],
        "name": attack["name"],
        "script": attack["script"],
        "archetype": "UTILITY",
        "cooldown": attack["cooldown"],
        "targetType": target,
        "range": UTILITY_RANGE[target],
        "manaCost": attack["mana"],
    }
    if "status" in attack:
        row["status"] = attack["status"]
    if "yields" in attack:
        row["yields"] = attack["yields"]
    if "lines" in attack:
        row["lines"] = attack["lines"]
    if "mechanics" in attack:
        row["mechanics"] = mechanics_of(attack)
    return row


def mechanics_of(attack):
    """The attack's mechanics as the server reads them: a single `reagent` goes into the `reagents` list."""
    mechanics = dict(attack["mechanics"])
    if "reagent" in mechanics:
        mechanics["reagents"] = [mechanics.pop("reagent")]
    return mechanics


def exported_attacks():
    """Every attack that gets a skills.yml row, with that row, by skill id."""
    archetypes = {a["id"]: a for a in load("bestia_blueprint.yaml")["archetypes"]}
    pairs = []
    for attack in load("attacks.yaml"):
        # Ember keeps its own hand-written row and script.
        if attack.get("bestia") is False or attack["id"] == "ember":
            continue
        # Designed here before the game has it: there is no skills.yml row to write or to learn until it has an id.
        if "skillId" not in attack:
            print(f"  {attack['id']}: no skillId yet, not exported")
            continue
        row = utility_row(attack) if attack["archetype"] == "utility" else attack_row(attack, archetypes)
        row["description"] = with_flavor(attack.get("flavor"), technical(row, de=False))
        pairs.append((attack, row))
    return sorted(pairs, key=lambda pair: pair[1]["id"])


def skill_rows():
    return [row for _, row in exported_attacks()]


# A number and its unit (`1,5 s`, `30 %`) must not be split over two lines in the narrow skill pane.
UNIT_SPACE = re.compile(r"(\d) (%|min|s|m|h)(?!\w)")


def with_flavor(flavor, technical_text):
    """The shape of every skill description: the flavor in italics, a blank line, the technical section."""
    technical_text = UNIT_SPACE.sub("\\1\u00a0\\2", technical_text or "")
    if not flavor:
        return technical_text
    if not technical_text:
        return f"[i]{plain_text(flavor)}[/i]"
    return f"[i]{plain_text(flavor)}[/i]\n\n{technical_text}"


class BlockDumper(yaml.SafeDumper):
    """Writes a text of several lines as a `|` block, like the hand-written rows of skills.yml."""


BlockDumper.add_representer(
    str, lambda dumper, text: dumper.represent_scalar("tag:yaml.org,2002:str", text, style="|" if "\n" in text else None)
)


def render_row(row):
    text = yaml.dump([row], Dumper=BlockDumper, sort_keys=False, allow_unicode=True, width=110, default_style=None)
    return "".join(("  " + line if line else "") + "\n" for line in text.splitlines()) + "\n"


def write_block(path, rows):
    content = path.read_text(encoding="utf-8")
    block = BEGIN + "".join(render_row(r) for r in rows) + END
    if BEGIN in content:
        start = content.index(BEGIN)
        end = content.index(END) + len(END)
        content = content[:start] + block + content[end:]
    else:
        # First run: right before the guild skills, after the hand-written bestia rows.
        anchor = "\n# GUILD SKILLS"
        at = content.index(anchor)
        content = content[:at] + "\n" + block + content[at:]
    path.write_text(content, encoding="utf-8")


def write_german(path, pairs):
    """The `de` cells of every exported row's SKILL_<id>_NAME and _DESC; every other byte of skills.csv stays."""
    rows = list(csv.reader(io.StringIO(path.read_bytes().decode("utf-8"), newline="")))
    header = rows[0]
    de_column = header.index("de")
    for attack, row in pairs:
        cells = {f"SKILL_{row['id']}_DESC": with_flavor(attack.get("flavor_de"), technical(row, de=True))}
        if attack.get("name_de"):
            cells[f"SKILL_{row['id']}_NAME"] = attack["name_de"].strip()
        for key, text in cells.items():
            line = csv_row(rows, key, len(header))
            line[de_column] = text
    out = io.StringIO(newline="")
    csv.writer(out, lineterminator="\n").writerows(rows)
    path.write_bytes(out.getvalue().encode("utf-8"))


def csv_row(rows, key, width):
    """The row of [key], made with an empty `en` when missing: NAME before its DESC, DESC after its NAME."""
    keys = [r[0] for r in rows]
    if key in keys:
        line = rows[keys.index(key)]
        line.extend([""] * (width - len(line)))
        return line
    line = [key] + [""] * (width - 1)
    prefix, kind = key.rsplit("_", 1)
    sibling = f"{prefix}_{'DESC' if kind == 'NAME' else 'NAME'}"
    if sibling in keys:
        rows.insert(keys.index(sibling) + (0 if kind == "NAME" else 1), line)
    else:
        rows.append(line)
    return line


def export_skills(game):
    pairs = exported_attacks()
    write_block(game / SKILLS_YML, [row for _, row in pairs])
    print(f"wrote {len(pairs)} skills")
    for field in ("flavor", "flavor_de", "name_de"):
        missing = [attack["id"] for attack, _ in pairs if not attack.get(field)]
        if missing:
            shown = ", ".join(missing[:8]) + (", ..." if len(missing) > 8 else "")
            print(f"  warning: {len(missing)} attacks have no {field} yet ({shown})")
    for _, row in pairs:
        for warning in technical_warnings(row):
            print(f"  warning: {row['identifier']}: {warning}")
    csv_path = game / SKILLS_CSV
    if csv_path.exists():
        write_german(csv_path, pairs)
        print(f"wrote the German of {len(pairs)} skills into {SKILLS_CSV}")
    else:
        print(f"  no {SKILLS_CSV}, German not written")


# The technical section of a bestia skill's description: what its script does with the row, at the level a bestia
# casts at. Every number below is the zone-server's (casting/scripts/bestia, casting/scripts/utility and the status
# effect scripts); change it here when the server changes.

SKILL_LEVEL = 1

# What each script reads of `mechanics`, beside the channel and the reagents every cast honours.
AFTER_HIT = {"onHit", "interruptChance", "knockback", "gearWearPercent", "lifesteal", "manaDrainPercent"}
AREA = {"onHit", "zoneStatus", "manaPercentPerTick", "knockback", "affectsKinds", "affectsElements", "drift", "selfCentred",
        "lifesteal"}
EVERY_CAST = {"channelSeconds", "channelInterval", "reagents"}
MECHANICS_READ_BY = {
    "BestiaPhysicalSkill": AFTER_HIT | {"hitsMin", "hitsMax", "ignoreDefense", "critBonus", "dash", "dashBonusPerTile",
                                        "leap", "landingRadius", "weightScaling"},
    "BestiaMagicSkill": AFTER_HIT | {"hitsMin", "hitsMax", "ignoreDefense", "chainTargets", "chainHop"},
    "TurnUndead": AFTER_HIT | {"hitsMin", "hitsMax", "ignoreDefense", "chainTargets", "chainHop"},
    "BestiaAreaSkill": AREA | {"areaSeconds", "hitPerLevel", "igniteChance", "pillars"},
    "BestiaDotSkill": AREA,
    "BestiaAreaHealSkill": AREA | {"areaSeconds"},
    "BestiaZoneSkill": AREA | {"areaSeconds"},
    "BestiaBuffSkill": {"selfCentred", "reach"},
    "BestiaDebuffSkill": {"selfCentred", "reach", "onHit"},
    "ApplyStatus": {"onHit"},
}
# Only this script acts on its channel ticks; for any other a channel just holds the caster still.
CHANNELLING_SCRIPTS = {"BestiaAreaSkill"}

ELEMENTS = {
    "NORMAL": ("Neutral", "Neutral"), "FIRE": ("Fire", "Feuer"), "WATER": ("Water", "Wasser"), "WIND": ("Wind", "Wind"),
    "EARTH": ("Earth", "Erde"), "POISON": ("Poison", "Gift"), "HOLY": ("Holy", "Heilig"),
    "SHADOW": ("Shadow", "Schatten"), "GHOST": ("Ghost", "Geist"), "UNDEAD": ("Undead", "Untot"),
}
KINDS = {"UNDEAD": ("Undead", "Untot"), "DEMON": ("Demon", "Dämon")}

# Status id: English and German name as the client shows them (general.csv STATUS_EFFECT_<id>, glossary in the
# game's skill-system SKILL.md), its duration by level, and what it does by level and element when a skill is
# about that status. None where its name says enough.
STATUSES = {
    "STUN": ("Stunned", "Betäubt", lambda lv: 2, None),
    "FROZEN": ("Frozen", "Gefroren", lambda lv: 4, None),
    "STONING": ("Stoning", "Versteinernd", lambda lv: 10, lambda lv, el: (
        "if it runs out uncured, Stone follows for 30 s (no acting, counts as Earth, DEF +90%)",
        "läuft er ungeheilt ab, folgt 30 s lang Versteinert (keine Handlung, zählt als Erde, DEF +90 %)")),
    "IMMOBILIZED": ("Immobilized", "Festgehalten", lambda lv: 3, None),
    "SLOWED": ("Slowed", "Verlangsamt", lambda lv: 3, lambda lv, el: (
        f"movement speed -{min(10 * lv, 90)}%", f"Laufgeschwindigkeit -{min(10 * lv, 90)} %")),
    "CONFUSED": ("Confused", "Verwirrt", lambda lv: 5, None),
    "FEARED": ("Feared", "Verängstigt", lambda lv: 3, None),
    "BLIND": ("Blind", "Geblendet", lambda lv: 10, lambda lv, el: ("HIT -25%", "HIT -25 %")),
    "POISON": ("Poisoned", "Vergiftet", lambda lv: 30, lambda lv, el: (
        "loses 1% of max HP every 2 s but never the last HP, DEF -25%, no HP regeneration",
        "verliert alle 2 s 1 % der max. HP, aber nie den letzten, DEF -25 %, keine HP-Regeneration")),
    "BLEEDING": ("Bleeding", "Blutend", lambda lv: 30, None),
    "BURNING": ("Burning", "Brennend", lambda lv: 8, None),
    "SICK": ("Sick", "Krank", lambda lv: 20, lambda lv, el: ("heals restore only half", "Heilung wirkt nur zur Hälfte")),
    "WITHERED": ("Withered", "Verdorrt", lambda lv: 30, lambda lv, el: (
        "VIT -20%, max HP -20% (masters and owned bestias only), HP regeneration -50%",
        "VIT -20 %, max. HP -20 % (nur Meister und eigene Bestien), HP-Regeneration -50 %")),
    "REGENERATING": ("Regenerating", "Regeneration", lambda lv: 10, lambda lv, el: (
        "heals 3% of max HP every 2 s", "heilt alle 2 s 3 % der max. HP")),
    "LIFESTEAL": ("Lifesteal", "Lebensraub", lambda lv: 10, lambda lv, el: (
        "its blows heal it for 50% of the damage they deal", "seine Treffer heilen es um 50 % des verursachten Schadens")),
    "ENRAGED": ("Enraged", "Wütend", lambda lv: 15, lambda lv, el: (
        "ATK, MATK and DEF +25%, then Fatigued for 8 s (ATK, MATK and DEF -20%, ASPD -20%)",
        "ATK, MATK und DEF +25 %, danach 8 s lang Erschöpft (ATK, MATK und DEF -20 %, ASPD -20 %)")),
    "BERSERK": ("Berserk", "Berserker", lambda lv: 15, lambda lv, el: (
        "ATK and MATK +60%, ASPD +30%, no DEF at all", "ATK und MATK +60 %, ASPD +30 %, keinerlei DEF")),
    "TAILWIND": ("Tailwind", "Rückenwind", lambda lv: 30, lambda lv, el: (
        "ASPD +20%, movement speed +25%", "ASPD +20 %, Laufgeschwindigkeit +25 %")),
    "ENDOWED": ("Endowed weapon", "Verzauberte Waffe", lambda lv: 180, lambda lv, el: (
        f"plain blows hit as {ELEMENTS[el][0]}", f"normale Angriffe treffen als {ELEMENTS[el][1]}")),
    "ARMOR_ENDOWED": ("Elemental coat", "Elementarmantel", lambda lv: 180, lambda lv, el: (
        f"counts as {ELEMENTS[el][0]} against hits", f"zählt bei Treffern als {ELEMENTS[el][1]}")),
    "HIT_DOWN": ("Off balance", "Aus dem Gleichgewicht", lambda lv: 10, lambda lv, el: ("HIT -25%", "HIT -25 %")),
    "ASPD_DOWN": ("Hamstrung", "Lahmend", lambda lv: 10, lambda lv, el: ("ASPD -40%", "ASPD -40 %")),
    "QUAGMIRED": ("Quagmire", "Morast", lambda lv: 2, lambda lv, el: (
        "DEX and AGI halved, movement speed -30%, ends Swiftness and Tailwind",
        "DEX und AGI halbiert, Laufgeschwindigkeit -30 %, beendet Eile und Rückenwind")),
    "SHELTERED": ("Sheltered", "Abgeschirmt", lambda lv: 2, lambda lv, el: (
        "every ranged physical hit on it misses", "jeder physische Fernkampftreffer verfehlt es")),
    "REFLECT": ("Mirror veil", "Spiegelschleier", lambda lv: 30, lambda lv, el: (
        "the next single-target skill that hits it turns back on its caster",
        "die nächste Einzelziel-Fertigkeit, die es trifft, fällt auf ihren Wirker zurück") if lv == 1 else (
        f"the next {lv} single-target skills that hit it turn back on their casters",
        f"die nächsten {lv} Einzelziel-Fertigkeiten, die es treffen, fallen auf ihre Wirker zurück")),
    "BARRIER": ("Barrier", "Barriere", lambda lv: 120, lambda lv, el: (
        f"soaks up to {15 + 2 * lv}% of max HP in damage, over at most {3 + lv // 2} hits",
        f"fängt bis zu {15 + 2 * lv} % der max. HP an Schaden ab, höchstens {3 + lv // 2} Treffer lang")),
    "CORROSIVE": ("Corrosive", "Ätzend", lambda lv: 60, lambda lv, el: (
        "every melee blow on it costs the weapon 2 durability", "jeder Nahkampftreffer darauf kostet die Waffe 2 Haltbarkeit")),
    "HIDDEN": ("Hidden", "Verborgen", lambda lv: 60, lambda lv, el: (
        "other players cannot see it, it cannot move, and area attacks pass over it. It costs 1% of max mana a "
        "second, and attacking, casting or using an item ends it",
        "andere Spieler sehen es nicht, es kann sich nicht bewegen, und Flächenangriffe gehen darüber hinweg. Es "
        "kostet 1 % des max. Manas pro Sekunde, und Angreifen, Wirken oder ein Gegenstand beenden es")),
    "CLOAKED": ("Cloaked", "Getarnt", lambda lv: 60, lambda lv, el: (
        "other players cannot see it, movement speed -30%. It costs 1% of max mana a second, and attacking, "
        "casting, using an item or being hit ends it",
        "andere Spieler sehen es nicht, Laufgeschwindigkeit -30 %. Es kostet 1 % des max. Manas pro Sekunde, und "
        "Angreifen, Wirken, ein Gegenstand oder ein Treffer beenden es")),
    "KEEPSAKE_WARD": ("Keepsake Ward", "Andenkenschutz", lambda lv: math.inf, lambda lv, el: (
        "if it falls, its bag drops as one warded bundle that goes to its master by post unless someone breaks the ward",
        "fällt es, fällt seine Tasche als ein geschütztes Bündel, das per Post zu seinem Meister geht, wenn niemand "
        "den Schutz bricht")),
    "BLESSING": ("Blessing", "Segen", lambda lv: 40 + 40 * lv, lambda lv, el: (
        f"STR, DEX and INT +{2 * lv}, HIT +{4 * lv}, ATK and MATK +{3 * lv}. An Undead-element or Demon target "
        "has its DEX and INT halved instead",
        f"STR, DEX und INT +{2 * lv}, HIT +{4 * lv}, ATK und MATK +{3 * lv}. Einem Ziel mit Element Untot oder der "
        "Art Dämon halbiert er stattdessen DEX und INT")),
    "SWIFTNESS": ("Swiftness", "Eile", lambda lv: 30 + 5 * (lv - 1), lambda lv, el: (
        f"movement speed +{10 * lv}%", f"Laufgeschwindigkeit +{10 * lv} %")),
    "EMPOWERED": ("Empowered", "Gestärkt", lambda lv: 15, lambda lv, el: ("STR, DEX and INT +25%", "STR, DEX und INT +25 %")),
    "WEAKENED": ("Weakened", "Geschwächt", lambda lv: 10, lambda lv, el: ("ATK and MATK -20%", "ATK und MATK -20 %")),
    "WARMED": ("Warmed", "Gewärmt", lambda lv: 300 + 60 * lv, lambda lv, el: (
        "its comfort window reaches 15 °C further into the cold", "sein Wohlfühlbereich reicht 15 °C weiter in die Kälte")),
    "COOLED": ("Cooled", "Gekühlt", lambda lv: 300 + 60 * lv, lambda lv, el: (
        "its comfort window reaches 15 °C further into the heat, and it ends Burning",
        "sein Wohlfühlbereich reicht 15 °C weiter in die Hitze, und er beendet Brennend")),
}
CLEANSED = ["POISON", "BLEEDING", "BURNING", "SICK", "BLIND", "CONFUSED", "STONING"]


def say(de, english, german):
    return german if de else english


def num(value, de):
    text = f"{round(value, 2):g}"
    return text.replace(".", ",") if de else text


def pct(value, de):
    return f"{num(value, de)} %" if de else f"{num(value, de)}%"


def secs(seconds, de):
    if seconds < 120:
        return f"{num(seconds, de)} s"
    minutes, rest = divmod(seconds, 60)
    return f"{num(minutes, de)} min" + (f" {num(rest, de)} s" if rest else "")


def every(seconds, de):
    if seconds == 1:
        return say(de, "every second", "jede Sekunde")
    return say(de, f"every {secs(seconds, de)}", f"alle {secs(seconds, de)}")


def tiles(count, de, dative=False):
    if count == 1:
        return say(de, "1 tile", "1 Feld")
    return say(de, f"{num(count, de)} tiles", f"{num(count, de)} Felder{'n' if dative else ''}")


def times(count, de):
    return say(de, "once" if count == 1 else f"{count} times", f"{count}-mal")


def coefficient(value, de):
    return "" if value == 1 else f" × {num(value, de)}"


def listing(words, de, conjunction=("and", "und")):
    if len(words) == 1:
        return words[0]
    return ", ".join(words[:-1]) + f" {say(de, *conjunction)} " + words[-1]


def article(number):
    """`an 80% chance`, `a 30% chance`: the English article as the number is spoken."""
    spoken = num(number, False)
    return "an" if spoken.startswith("8") or spoken.split(".")[0] in ("11", "18") else "a"


def cap(text):
    return text[:1].upper() + text[1:]


def name_of(table, key, de):
    return table[key][1 if de else 0] if key in table else key.replace("_", " ").title()


def status_seconds(status, level, seconds=0):
    if seconds:
        return seconds
    return STATUSES[status][2](level) if status in STATUSES else None


def status_effect(status, level, element, de):
    effect = STATUSES.get(status, (None, None, None, None))[3]
    return effect(level, element)[1 if de else 0] if effect else None


@cache
def item_names():
    return {item["id"]: item["name"] for item in load("items.yaml")}


def mechanics(row):
    return row.get("mechanics", {})


def friend_or_self(de, dative=False):
    return say(de, "the friend it is cast on, or itself,",
               f"{'dem' if dative else 'den'} Verbündeten, auf den sie gewirkt wird, oder sich selbst")


def rider(hit, subject, de, element=None):
    """A status a landed hit may leave: `The hit has a 30% chance to inflict Stunned for 1.5 s.`"""
    level = hit.get("level") or SKILL_LEVEL
    status, chance = hit["status"], hit.get("chance", 100)
    seconds = status_seconds(status, level, hit.get("durationSeconds", 0))
    name = name_of(STATUSES, status, de)
    # The status's strength is only news when the row sets its level.
    effect = status_effect(status, level, element, de) if hit.get("level") else None
    lasting = f" {say(de, 'for', 'für')} {secs(seconds, de)}" if seconds else ""
    extra = f" ({effect})" if effect else ""
    if chance >= 100:
        return say(de, f"{subject[0]} inflicts {name}{lasting}{extra}.",
                   f"{subject[1]} verursacht den Zustand {name}{lasting}{extra}.")
    return say(de, f"{subject[0]} has {article(chance)} {pct(chance, de)} chance to inflict {name}{lasting}{extra}.",
               f"{subject[1]} hat {pct(chance, de)} Chance auf den Zustand {name}{lasting}{extra}.")


def inflicts(status, who, de, chance=100, seconds=0, level=SKILL_LEVEL, element=None):
    """A status a skill is about, put on others: `60% chance to inflict Stoning on the target for 10 s: ...`"""
    seconds = status_seconds(status, level, seconds)
    name = name_of(STATUSES, status, de)
    effect = status_effect(status, level, element, de)
    tail = f": {effect}." if effect else "."
    if chance >= 100:
        text = say(de, f"Inflicts {name} on {who[0]}", f"Belegt {who[1]}")
    else:
        text = say(de, f"{pct(chance, de)} chance to inflict {name} on {who[0]}", f"{pct(chance, de)} Chance, {who[1]}")
    if seconds:
        text += say(de, f" for {secs(seconds, de)}", f" {secs(seconds, de)} lang")
    text += say(de, "", f" mit dem Zustand {name}" + ("" if chance >= 100 else " zu belegen"))
    return text + tail


def gives(status, who, de, level=SKILL_LEVEL, element=None):
    """A status a skill grants: `Gives the friend it is cast on, or itself, Empowered for 15 s: ...`"""
    seconds = status_seconds(status, level)
    name = name_of(STATUSES, status, de)
    effect = status_effect(status, level, element, de)
    tail = f": {effect}." if effect else "."
    if seconds is None:
        lasting = ("", "")
    elif math.isinf(seconds):
        lasting = (" with no time limit", " ohne Zeitlimit")
    else:
        lasting = (f" for {secs(seconds, de)}", f" {secs(seconds, de)} lang")
    return say(de, f"Gives {who[0]} {name}{lasting[0]}", f"Verleiht {who[1]}{lasting[1]} den Zustand {name}") + tail


def hit_count(m, de):
    low, high = m.get("hitsMin", 1), m.get("hitsMax", 1)
    if low == high:
        return say(de, f"{low} times", f"{low}-mal")
    return say(de, f"{low} to {high} times", f"{low}- bis {high}-mal")


def after_hit(row, de, landing=0):
    """What BestiaSkillMechanics.afterHit does with a landed hit."""
    m = mechanics(row)
    lines = [rider(hit, ("The hit", "Der Treffer"), de, row.get("element")) for hit in m.get("onHit", [])]
    if landing and m.get("onHit"):
        lines.append(say(de, f"The same chance applies to every foe within {tiles(landing, de)} of the landing.",
                         f"Dieselbe Chance gilt für jeden Feind bis {tiles(landing, de)} um die Landestelle."))
    if m.get("interruptChance"):
        lines.append(say(de, f"{pct(m['interruptChance'], de)} chance to interrupt the target's cast.",
                         f"{pct(m['interruptChance'], de)} Chance, das Wirken des Ziels zu unterbrechen."))
    if m.get("knockback"):
        lines.append(say(de, f"Pushes the target up to {tiles(m['knockback'], de)} away.",
                         f"Stößt das Ziel bis zu {tiles(m['knockback'], de)} zurück."))
    if m.get("gearWearPercent"):
        lines.append(say(de, f"The hit wears {pct(m['gearWearPercent'], de)} of the max durability off the target's "
                             "weapon and armor.",
                         f"Der Treffer kostet Waffe und Rüstung des Ziels {pct(m['gearWearPercent'], de)} ihrer "
                         "max. Haltbarkeit."))
    if m.get("lifesteal"):
        lines.append(say(de, f"Heals itself for {pct(m['lifesteal'] * 100, de)} of the damage dealt.",
                         f"Heilt sich selbst um {pct(m['lifesteal'] * 100, de)} des verursachten Schadens."))
    if m.get("manaDrainPercent"):
        lines.append(say(de, f"The hit takes {pct(m['manaDrainPercent'], de)} of the target's current mana.",
                         f"Der Treffer nimmt dem Ziel {pct(m['manaDrainPercent'], de)} seines aktuellen Manas."))
    return lines


def physical_lines(row, de):
    m = mechanics(row)
    lines = []
    dash, leap = m.get("dash", 0), m.get("leap", 0)
    if leap and leap >= dash:
        lines.append(say(de, f"Leaps up to {tiles(leap, de)} to the target first.",
                         f"Springt zuerst bis zu {tiles(leap, de)} auf das Ziel zu."))
    elif dash:
        lines.append(say(de, f"Rushes up to {tiles(dash, de)} to the target first.",
                         f"Stürmt zuerst bis zu {tiles(dash, de)} auf das Ziel zu."))
    atk = f"{pct(row['power'] * 100, de)} ATK"
    if m.get("hitsMax", 1) > 1:
        lines.append(say(de, f"Physical attack that hits {hit_count(m, de)}, each for {atk}.",
                         f"Physischer Angriff, der {hit_count(m, de)} trifft, je mit {atk}."))
    else:
        lines.append(say(de, f"Physical attack for {atk}.", f"Physischer Angriff mit {atk}."))
    if m.get("dashBonusPerTile"):
        lines.append(say(de, f"+{pct(m['dashBonusPerTile'] * 100, de)} damage per tile rushed.",
                         f"+{pct(m['dashBonusPerTile'] * 100, de)} Schaden je gestürmtem Feld."))
    if m.get("weightScaling"):
        lines.append(say(de, "Damage × √((body weight + carried load in kg) / 60), between × 0.5 and × 3.",
                         "Schaden × √((Körpergewicht + Traglast in kg) / 60), zwischen × 0,5 und × 3."))
    if m.get("ignoreDefense"):
        lines.append(say(de, "Ignores DEF.", "Ignoriert DEF."))
    if m.get("critBonus"):
        lines.append(say(de, f"{pct(m['critBonus'], de)} more likely to crit.",
                         f"Kritische Treffer sind {pct(m['critBonus'], de)} wahrscheinlicher."))
    return lines + after_hit(row, de, landing=m.get("landingRadius", 0) if leap else 0)


def magic_attack(row, de):
    """`magic attack for (BaseLv / 4 + INT + MATK) × 2.5, ...`: BestiaSpellPower at skill level 1, by ElementalSpell."""
    m = mechanics(row)
    formula = f"(BaseLv / 4 + INT + MATK){coefficient(row['power'], de)}"
    # How element and MDEF shape magic damage is a rule every player knows; only an exception to it is worth a word.
    defence = say(de, ", ignoring MDEF", ", ohne Abzug von MDEF") if m.get("ignoreDefense") else ""
    if m.get("hitsMax", 1) > 1:
        return say(de, f"magic attack that hits {hit_count(m, de)}, each for {formula}{defence}",
                   f"magischer Angriff, der {hit_count(m, de)} trifft, je für {formula}{defence}")
    return say(de, f"magic attack for {formula}{defence}", f"magischer Angriff für {formula}{defence}")


def chain_lines(row, de):
    m = mechanics(row)
    count, hop = m.get("chainTargets", 0), m.get("chainHop", 0)
    if count <= 0:
        return []
    foes = say(de, "foe" if count == 1 else "foes", "weiteren Feind" if count == 1 else "weitere Feinde")
    return [say(de, f"Then jumps to up to {count} more {foes}, each the nearest one in sight within {tiles(hop, de)} of "
                    "the last, for 80% of the damage before.",
                f"Springt danach auf bis zu {count} {foes} über, jeweils den nächsten sichtbaren bis {tiles(hop, de)} "
                "vom letzten, mit 80 % des vorigen Schadens.")]


def magic_lines(row, de):
    return [cap(magic_attack(row, de)) + "."] + after_hit(row, de) + chain_lines(row, de)


def turn_undead_lines(row, de):
    chance = 8 + SKILL_LEVEL
    return [
        say(de, "Only on the Undead, by kind or element.", "Nur gegen Untote, nach Art oder Element."),
        say(de, f"{pct(chance, de)} chance to destroy a target that is no boss outright, otherwise a "
                f"{magic_attack(row, de)}.",
            f"{pct(chance, de)} Chance, ein Ziel, das kein Boss ist, sofort zu vernichten, sonst ein "
            f"{magic_attack(row, de)}."),
    ] + after_hit(row, de) + chain_lines(row, de)


def centre_line(row, de):
    if not mechanics(row).get("selfCentred"):
        return []
    return [say(de, "Centred on itself.", "Um sich selbst zentriert.")]


def area_lines(row, de, friendly=False, zone_said=False):
    """What BestiaSkillMechanics.areaMechanics adds to an area, on each of its ticks."""
    m = mechanics(row)
    lines = [rider(hit, ("Each hit", "Jeder Treffer"), de, row.get("element")) for hit in m.get("onHit", [])]
    if m.get("zoneStatus") and not zone_said:
        status = m["zoneStatus"]
        who = say(de, "friend" if friendly else "foe", "Verbündeten" if friendly else "Feind")
        effect = status_effect(status, SKILL_LEVEL, row.get("element"), de)
        lines.append(say(de, f"It keeps {name_of(STATUSES, status, de)} on every {who} inside",
                         f"Es hält den Zustand {name_of(STATUSES, status, de)} auf jedem {who} darin")
                     + (f": {effect}." if effect else "."))
    if m.get("manaPercentPerTick"):
        lines.append(say(de, f"Everyone in the area, foe and friend alike, regains {pct(m['manaPercentPerTick'], de)} of "
                             "their max mana each time it strikes.",
                         f"Jeder in der Fläche, Freund wie Feind, erhält bei jedem Schlag {pct(m['manaPercentPerTick'], de)} "
                         "seines max. Manas zurück."))
    if m.get("knockback"):
        lines.append(say(de, f"Each hit pushes the foe up to {tiles(m['knockback'], de)} away from the centre.",
                         f"Jeder Treffer stößt den Feind bis zu {tiles(m['knockback'], de)} von der Mitte weg."))
    kinds = [name_of(KINDS, k, de) for k in m.get("affectsKinds", [])]
    elements = [name_of(ELEMENTS, e, de) for e in m.get("affectsElements", [])]
    if kinds or elements:
        parts = []
        if kinds:
            parts.append(say(de, "creatures of kind ", "Wesen der Art ") + listing(kinds, de, ("or", "oder")))
        if elements:
            parts.append(say(de, "of element ", "mit Element ") + listing(elements, de, ("or", "oder")))
        lines.append(say(de, "It touches only ", "Es trifft nur ") + say(de, ", or ", " oder ").join(parts) + ".")
    if m.get("drift"):
        lines.append(say(de, f"The area drifts away from it at {tiles(m['drift'], de)} per second.",
                         f"Die Fläche treibt mit {tiles(m['drift'], de)} pro Sekunde von ihm weg."))
    if m.get("lifesteal"):
        lines.append(say(de, f"Heals itself for {pct(m['lifesteal'] * 100, de)} of the damage dealt.",
                         f"Heilt sich selbst um {pct(m['lifesteal'] * 100, de)} des verursachten Schadens."))
    return lines


def area_skill_lines(row, de):
    m = mechanics(row)
    formula = f"(BaseLv / 4 + INT + MATK){coefficient(row['power'], de)}"
    lines = centre_line(row, de)
    seconds = m.get("areaSeconds", 0)
    if seconds > 0:
        interval = min(seconds, 1)
        count = max(1, round(seconds / interval))
        lines.append(say(de, f"Magic damage of {formula} to every foe in the area, {every(interval, de)} for "
                             f"{secs(seconds, de)} ({times(count, de)}).",
                         f"Magischer Schaden von {formula} an jedem Feind in der Fläche, {secs(seconds, de)} lang "
                         f"{every(interval, de)} ({times(count, de)})."))
    else:
        lines.append(say(de, f"Magic damage of {formula} to every foe in the area.",
                         f"Magischer Schaden von {formula} an jedem Feind in der Fläche."))
    channel, interval = m.get("channelSeconds", 0), m.get("channelInterval", 0)
    if channel > 0 and interval > 0:
        count = max(1, round(channel / interval))
        if m.get("pillars"):
            lines.append(say(de, f"Then channels for {secs(channel, de)}, and {every(interval, de)} a strike hits one "
                                 f"random tile of the area ({times(count, de)}).",
                             f"Kanalisiert danach {secs(channel, de)} lang, und {every(interval, de)} trifft ein Schlag "
                             f"ein zufälliges Feld der Fläche ({times(count, de)})."))
        else:
            lines.append(say(de, f"Then channels for {secs(channel, de)} and strikes again {every(interval, de)} "
                                 f"({times(count, de)}).",
                             f"Kanalisiert danach {secs(channel, de)} lang und schlägt {every(interval, de)} erneut zu "
                             f"({times(count, de)})."))
    if m.get("igniteChance"):
        lines.append(say(de, f"{pct(m['igniteChance'], de)} chance to set the ground alight at the centre.",
                         f"{pct(m['igniteChance'], de)} Chance, den Boden in der Mitte in Brand zu setzen."))
    return lines + area_lines(row, de)


def dot_lines(row, de):
    formula = f"(BaseLv / 8 + INT / 2 + MATK / 4){coefficient(row['power'], de)}"
    lines = centre_line(row, de) + [
        say(de, f"Leaves a patch that hits every foe in it every 1.2 s for 9.6 s (8 times), each for {formula} damage.",
            f"Hinterlässt eine Fläche, die jeden Feind darin 9,6 s lang alle 1,2 s trifft (8-mal), je mit {formula} "
            "Schaden."),
    ]
    if row.get("element") == "FIRE":
        lines.append(say(de, "Sets the grass under the patch alight.", "Setzt das Gras unter der Fläche in Brand."))
    return lines + area_lines(row, de)


def heal_amount(row, de):
    return f"(BaseLv + INT) / 8 × {4 + 8 * SKILL_LEVEL}{coefficient(row['power'], de)}"


def heal_lines(row, de):
    return [say(de, f"Heals {friend_or_self(de)} for {heal_amount(row, de)} HP.",
                f"Heilt {friend_or_self(de)} um {heal_amount(row, de)} HP.")]


def cleansing_heal_lines(row, de):
    names = [name_of(STATUSES, s, de) for s in CLEANSED]
    return heal_lines(row, de) + [say(de, f"Also ends {listing(names, de)} on it.",
                                      f"Beendet außerdem die Zustände {listing(names, de)}.")]


def area_heal_lines(row, de):
    seconds = mechanics(row).get("areaSeconds", 0)
    lines = centre_line(row, de)
    if seconds > 0:
        count = max(1, int(seconds / 1))
        lines.append(say(de, f"Heals every friend in the area {every(min(seconds, 1), de)} for {secs(seconds, de)} "
                             f"({times(count, de)}), each time for {heal_amount(row, de)} / {count} HP.",
                         f"Heilt jeden Verbündeten in der Fläche {secs(seconds, de)} lang {every(min(seconds, 1), de)} "
                         f"({times(count, de)}), jedes Mal um {heal_amount(row, de)} / {count} HP."))
    else:
        lines.append(say(de, f"Heals every friend in the area once for {heal_amount(row, de)} HP.",
                         f"Heilt jeden Verbündeten in der Fläche einmal um {heal_amount(row, de)} HP."))
    return lines + area_lines(row, de, friendly=True)


def buff_lines(row, de):
    m = mechanics(row)
    status = row.get("status", "EMPOWERED")
    if m.get("selfCentred") and m.get("reach", 0) > 0:
        who = (f"itself and every friend within {tiles(m['reach'], False)}",
               f"sich selbst und jedem Verbündeten im Umkreis von {tiles(m['reach'], True, dative=True)}")
    else:
        who = (friend_or_self(False), friend_or_self(True, dative=True))
    lines = [gives(status, who, de, element=row.get("element"))]
    if status == "ENRAGED":
        lines.append(say(de, "Cannot be cast while Fatigued.", "Kann nicht gewirkt werden, solange es Erschöpft ist."))
    return lines


def debuff_lines(row, de):
    m = mechanics(row)
    if m.get("selfCentred") and m.get("reach", 0) > 0:
        who = (f"every foe within {tiles(m['reach'], False)}",
               f"jeden Feind im Umkreis von {tiles(m['reach'], True, dative=True)}")
    else:
        who = ("the target", "das Ziel")
    hits = m.get("onHit") or [{"status": "WEAKENED"}]
    return [inflicts(hit["status"], who, de, hit.get("chance", 100), hit.get("durationSeconds", 0),
                     hit.get("level") or SKILL_LEVEL, row.get("element")) for hit in hits]


def zone_lines(row, de):
    m = mechanics(row)
    seconds = m.get("areaSeconds") or 10
    friendly = row["archetype"] in ("HEAL", "BUFF")
    lines = centre_line(row, de)
    status = m.get("zoneStatus")
    if status:
        who = say(de, "friend" if friendly else "foe", "Verbündeten" if friendly else "Feind")
        name = name_of(STATUSES, status, de)
        effect = status_effect(status, SKILL_LEVEL, row.get("element"), de)
        lines.append(say(de, f"Lays a zone for {secs(seconds, de)} that keeps {name} on every {who} inside",
                         f"Legt für {secs(seconds, de)} eine Zone, die jedem {who} darin den Zustand {name} gibt")
                     + (f": {effect}." if effect else "."))
    else:
        lines.append(say(de, f"Lays a zone for {secs(seconds, de)}.", f"Legt für {secs(seconds, de)} eine Zone."))
    return lines + area_lines(row, de, friendly=friendly, zone_said=True)


def apply_status_lines(row, de):
    who = (friend_or_self(False), friend_or_self(True, dative=True))
    granted = ([{"status": row["status"]}] if "status" in row else []) + mechanics(row).get("onHit", [])
    return [gives(hit["status"], who, de, level=hit.get("level") or SKILL_LEVEL, element=row.get("element"))
            for hit in granted]


def gather_lines(row, de):
    finds = [f"{item_names().get(y['item'], y['item'])} {pct(y['chance'] / 100, de)}" for y in row.get("yields", [])]
    return [say(de, f"Each of these lands at its feet by its own chance: {', '.join(finds)}.",
                f"Jeder dieser Funde fällt mit eigener Chance zu seinen Füßen: {', '.join(finds)}.")]


def proclaim_lines(row, de):
    count = len(row.get("lines", []))
    return [say(de, f"Says one of {count} lines at random. Nothing else happens.",
                f"Sagt zufällig eine von {count} Zeilen. Sonst geschieht nichts.")]


def read_tracks_lines(row, de):
    radius = 3 * SKILL_LEVEL
    return [
        say(de, f"Reads the tracks within {tiles(radius, de)} of the aimed spot and tells its player how fresh they "
                "are, how often something passed and how many walked there.",
            f"Liest die Spuren bis {tiles(radius, de)} um die gezielte Stelle und sagt seinem Spieler, wie frisch sie "
            "sind, wie oft etwas vorbeikam und wie viele dort gingen."),
        say(de, "At skill level 1 it names neither the direction nor what left them.",
            "Auf Stufe 1 nennt sie weder die Richtung noch, was sie hinterließ."),
    ]


def detect_lines(row, de):
    return [
        say(de, f"For {secs(30, de)}, marks every master and player bestia within {tiles(15, de)} on its player's map, "
                "hidden ones too, but those only the closer the better they hide.",
            f"Markiert {secs(30, de)} lang jeden Meister und jede Spieler-Bestia im Umkreis von "
            f"{tiles(15, de, dative=True)} auf der Karte seines Spielers, auch verborgene, diese aber nur umso näher, je "
            "besser sie sich verbergen."),
        say(de, "Nothing is revealed in the world.", "In der Welt wird nichts aufgedeckt."),
    ]


def control_undead_lines(row, de):
    seconds = 20 + 2 * SKILL_LEVEL
    return [
        say(de, f"Turns a wild Undead (by kind or element) against its own kind for {secs(seconds, de)}.",
            f"Wendet einen wilden Untoten (nach Art oder Element) {secs(seconds, de)} lang gegen seinesgleichen."),
        say(de, "Not on a boss, nor on a target more than 5 levels above it. The target may resist.",
            "Nicht gegen einen Boss und nicht gegen ein Ziel, das mehr als 5 Stufen über ihm steht. Das Ziel kann "
            "widerstehen."),
    ]


def dispel_lines(row, de):
    chance = 50 + 10 * SKILL_LEVEL
    return [
        say(de, "Removes every buff a dispel can lift from the target.",
            "Entfernt vom Ziel jede Stärkung, die sich bannen lässt."),
        say(de, f"Aimed at an enchanted item on the ground, it has {article(chance)} {pct(chance, de)} chance to break each enchantment.",
            f"Auf einen verzauberten Gegenstand am Boden gezielt, hat sie {pct(chance, de)} Chance, jede Verzauberung "
            "zu brechen."),
    ]


def disarm_lines(row, de):
    return [
        say(de, f"Moves the target's weapon into the target's bag and inflicts Disarmed on it for {secs(15, de)}: it "
                "cannot take up a weapon.",
            f"Legt die Waffe des Ziels in dessen Tasche und belegt es {secs(15, de)} lang mit dem Zustand Entwaffnet: es "
            "kann keine Waffe aufnehmen."),
        say(de, f"A target with no weapon to take, like a wild bestia, is also Weakened for {secs(10, de)}: ATK and "
                "MATK -20%.",
            f"Ein Ziel ohne Waffe, etwa eine wilde Bestia, erhält zusätzlich {secs(10, de)} lang den Zustand "
            "Geschwächt: ATK und MATK -20 %."),
    ]


def strip_armor_lines(row, de):
    return [say(de, f"Moves the target's armor into the target's bag and inflicts Armor stripped on it for "
                    f"{secs(15, de)}: it cannot put armor on.",
                f"Legt die Rüstung des Ziels in dessen Tasche und belegt es {secs(15, de)} lang mit dem Zustand "
                "Rüstung entrissen: es kann keine Rüstung anlegen.")]


def ultima_lines(row, de):
    return [say(de, f"Takes {pct(25, de)} of the target's max HP, {pct(5, de)} from a boss, whatever its own power or "
                    "the target's defense.",
                f"Nimmt dem Ziel {pct(25, de)} seiner max. HP, einem Boss {pct(5, de)}, ungeachtet der eigenen Stärke "
                "und der Verteidigung des Ziels.")]


def ultima_fist_lines(row, de):
    return [
        say(de, "Only while Berserk and with at least half its mana.",
            "Nur im Zustand Berserker und mit mindestens halbem Mana."),
        say(de, "Spends all its mana on one physical attack for ATK × (4 + mana spent / 10).",
            "Steckt sein ganzes Mana in einen physischen Angriff mit ATK × (4 + verbrauchtes Mana / 10)."),
        say(de, f"Then ends Berserk and inflicts Mana sealed on itself for {secs(300, de)}: no natural mana regeneration.",
            f"Beendet danach Berserker und belegt sich selbst {secs(300, de)} lang mit dem Zustand Mana versiegelt: "
            "keine natürliche Mana-Regeneration."),
    ]


def kindle_lines(row, de):
    return [say(de, "Sets the grass alight where it is aimed. It does no damage of its own.",
                "Setzt das Gras an der gezielten Stelle in Brand. Selbst richtet sie keinen Schaden an.")]


LINES_BY_SCRIPT = {
    "BestiaPhysicalSkill": physical_lines, "BestiaMagicSkill": magic_lines, "TurnUndead": turn_undead_lines,
    "BestiaAreaSkill": area_skill_lines, "BestiaDotSkill": dot_lines, "BestiaHealSkill": heal_lines,
    "BestiaCleansingHeal": cleansing_heal_lines, "BestiaAreaHealSkill": area_heal_lines, "BestiaBuffSkill": buff_lines,
    "BestiaDebuffSkill": debuff_lines, "BestiaZoneSkill": zone_lines, "ApplyStatus": apply_status_lines,
    "Gather": gather_lines, "Proclaim": proclaim_lines, "ReadTracks": read_tracks_lines, "Detect": detect_lines,
    "ControlUndead": control_undead_lines, "Dispel": dispel_lines, "Disarm": disarm_lines,
    "StripArmor": strip_armor_lines, "Ultima": ultima_lines, "UltimaFist": ultima_fist_lines, "Kindle": kindle_lines,
}


def every_cast_lines(row, de):
    """What SkillExecutionService does for any script: hold a channel, take the reagents."""
    m = mechanics(row)
    lines = []
    if m.get("channelSeconds", 0) > 0 and row["script"] not in CHANNELLING_SCRIPTS:
        lines.append(say(de, f"Then stands channelling for {secs(m['channelSeconds'], de)}.",
                         f"Kanalisiert danach {secs(m['channelSeconds'], de)} lang im Stand."))
    if m.get("reagents"):
        items = listing([f"{r.get('amount', 1)} {item_names().get(r['item'], r['item'])}" for r in m["reagents"]], de)
        lines.append(say(de, f"Uses up {items}, but only when a player's bestia casts it.",
                         f"Verbraucht {items}, aber nur bei der Bestia eines Spielers."))
    return lines


def technical(row, de):
    """The technical section of the row's description, in English or German BBCode."""
    describe = LINES_BY_SCRIPT.get(row["script"])
    if describe is None:
        return ""
    return "\n".join(describe(row, de) + every_cast_lines(row, de))


def technical_warnings(row):
    """What the technical section cannot say: a script it does not know, mechanics or statuses the script ignores."""
    if row["script"] not in LINES_BY_SCRIPT:
        return [f"no technical section for script {row['script']}"]
    warnings = []
    ignored = set(mechanics(row)) - MECHANICS_READ_BY.get(row["script"], set()) - EVERY_CAST
    if ignored:
        warnings.append(f"{row['script']} does not read mechanics {', '.join(sorted(ignored))}")
    if mechanics(row).get("channelSeconds", 0) > 0 and row["script"] not in CHANNELLING_SCRIPTS:
        warnings.append(f"{row['script']} does nothing on channel ticks, the channel only holds the caster still")
    statuses = [row.get("status")] + [h["status"] for h in mechanics(row).get("onHit", [])] + [mechanics(row).get("zoneStatus")]
    unknown = [s for s in statuses if s and s not in STATUSES]
    if unknown:
        warnings.append(f"no name or duration for status {', '.join(unknown)}")
    return warnings


MOB_DIR = "servers/zone-server/src/main/resources/mob"
TRES_DIR = "clients/godot/src/Game/Bestia/DB"
CALCULATOR = DOCS / "static" / "js" / "bestia-blueprint-core.js"

# A rough comfort window per biome, in degrees Celsius. A species gets the widest window of its biomes; the
# spawner only thins a den outside it, it never empties one.
BIOME_TEMPERATURE = {
    "OCEAN": (-10, 35), "LAKE": (-10, 35), "ICE_SHEET": (-40, -5), "TUNDRA": (-30, 5), "TAIGA": (-25, 15),
    "COLD_DESERT": (-20, 20), "ALPINE": (-25, 12), "TEMPERATE_FOREST": (-5, 28), "TEMPERATE_RAINFOREST": (-2, 25),
    "GRASSLAND": (-5, 30), "DRYLAND": (0, 38), "DESERT": (8, 48), "TROPICAL_SEASONAL_FOREST": (15, 40),
    "TROPICAL_RAINFOREST": (18, 40), "BOG": (-10, 18), "SWAMP": (10, 38), "RIPARIAN": (-5, 40), "BEACH": (-5, 38),
    "BADLANDS": (0, 42), "VOLCANIC_FIELD": (5, 60), "GEOTHERMAL_BASIN": (0, 50),
}
SHAPE_BY_KIND = {
    "BEAST": "CAPSULE", "BIRD": "PRISM", "REPTILE": "CYLINDER", "AQUATIC": "TORUS", "INSECT": "BOX",
    "PLANT": "CYLINDER", "FORMLESS": "SPHERE", "ELEMENTAL": "BOX", "HUMANOID": "CAPSULE", "UNDEAD": "CAPSULE",
    "DEMON": "PRISM", "DRAGON": "PRISM",
}
# The client's BestiaResource.PlaceholderShape, in order.
SHAPES = ["SPHERE", "CAPSULE", "BOX", "CYLINDER", "PRISM", "TORUS"]
SCALE_BY_SIZE = {"SMALL": 0.6, "MEDIUM": 1.0, "BIG": 1.6}
BOSS_SCALE = 1.5
# Lifts every size tier by the same step, so a small species stays clearly smaller than a medium one at 1.4.
SCALE_LIFT = 0.4
BOSS_GLOW = 0.6
SPAWN_WEIGHT_BY_TIER = {"critter": 100, "normal": 100, "elite": 30, "boss": 100}
# Body weight in kilograms by size, doubled for a boss; a row's own `weight` wins.
WEIGHT_BY_SIZE = {"SMALL": 15, "MEDIUM": 60, "BIG": 250}
# What a boss shrugs off unless its row lists its own `statusImmunities`: crowd control would make it a punching bag.
BOSS_IMMUNITIES = ["STUN", "FROZEN", "STONING", "FEARED", "CONFUSED", "CONTROLLED"]
# Spells have no Normal element, so a Normal species casts in the element of where it lives; a row's own
# `magicElement` wins. The first habitat decides.
MAGIC_ELEMENT_BY_BIOME = {
    "ICE_SHEET": "WATER", "TUNDRA": "WATER", "TAIGA": "WATER", "COLD_DESERT": "WATER", "OCEAN": "WATER",
    "LAKE": "WATER", "RIPARIAN": "WATER", "BEACH": "WATER", "DESERT": "FIRE", "DRYLAND": "FIRE", "BADLANDS": "FIRE",
    "VOLCANIC_FIELD": "FIRE", "GEOTHERMAL_BASIN": "FIRE", "ALPINE": "WIND", "GRASSLAND": "WIND",
}

NODE_BRIDGE = """
const core = require(process.argv[1]);
const { data, inputs } = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const out = inputs.map((input) => {
  const bp = core.build(data, input);
  return {
    identifier: input.identifier, level: bp.level, elementLevel: bp.elementLevel, hp: bp.hp, mana: bp.mana,
    attributes: bp.attributes, attackPower: bp.attackPower, experience: bp.exp.experience,
    defaultAttack: bp.defaultAttack, warnings: bp.warnings,
    learnset: bp.learnset.map((a) => ({ slot: a.slot, level: a.level, skill: a.identifier, archetype: a.archetype })),
    active: bp.active.map((a) => a.slot),
  };
});
process.stdout.write(JSON.stringify(out));
"""


def calculator_data():
    data = load("bestia_blueprint.yaml")
    data["attacks"] = load("attacks.yaml")
    data["items"] = load("items.yaml")
    return data


def run_calculator(data, inputs):
    payload = json.dumps({"data": data, "inputs": inputs})
    result = subprocess.run(["node", "-e", NODE_BRIDGE, str(CALCULATOR)], input=payload, capture_output=True,
                            text=True, check=True)
    return {bp["identifier"]: bp for bp in json.loads(result.stdout)}


def temperature_of(habitat):
    if not habitat:
        return None
    lows, highs = zip(*(BIOME_TEMPERATURE[b] for b in habitat))
    return min(lows), max(highs)


def level_range(species):
    low, high = species["levelRange"]
    if not 1 <= low <= high:
        sys.exit(f"{species['identifier']}: levelRange {low}..{high} is not 1 <= min <= max")
    return low, high


def reference_level(species):
    """The level the numbers are fitted for: the middle of the range, rounded down like the server does."""
    low, high = level_range(species)
    return (low + high) // 2


def calculator_input(species, presets, active_slots=None):
    preset = presets[species["kind"]]
    temperature = temperature_of(species["habitat"])
    return {
        "identifier": species["identifier"], "name": species["name"], "description": species["description"],
        "kind": species["kind"], "level": reference_level(species), "tier": species["tier"], "role": species["role"],
        "element": species["element"], "size": species["size"], "ai": species["ai"],
        "habitat": species["habitat"], "equipSlots": preset["slots"], "armorTypes": preset["armorTypes"],
        "temperatureMin": temperature[0] if temperature else None,
        "temperatureMax": temperature[1] if temperature else None,
        "loot": species.get("loot", []), "activeSlots": active_slots,
        "magicElement": magic_element_of(species),
    }


def magic_element_of(species):
    if "magicElement" in species:
        return species["magicElement"]
    first = (species.get("habitat") or [None])[0]
    return MAGIC_ELEMENT_BY_BIOME.get(first, "EARTH")


def weight_of(species):
    if "weight" in species:
        return species["weight"]
    return WEIGHT_BY_SIZE[species["size"]] * (2 if species["tier"] == "boss" else 1)


def immunities_of(species):
    if "statusImmunities" in species:
        return species["statusImmunities"]
    return BOSS_IMMUNITIES if species["tier"] == "boss" else []


def edited_learnset(species, bp):
    """The role's learnset with this species' own changes. Slots in the YAML count from 1, the calculator's from 0."""
    edits = species.get("learnset", {})
    slot_levels = load("bestia_blueprint.yaml")["learnset"]["levels"]
    by_slot = {a["slot"]: dict(a) for a in bp["learnset"]}
    for slot in edits.get("drop", []):
        by_slot.pop(slot - 1, None)
    for change in edits.get("replace", []):
        slot = change["slot"] - 1
        by_slot[slot] = {"slot": slot, "level": slot_levels[slot], "skill": change["skill"], "archetype": "utility"}
    learned = sorted(by_slot.values(), key=lambda a: (a["level"], a["slot"]))
    for added in edits.get("add", []):
        learned.append({"slot": None, "level": added["level"], "skill": added["skill"], "archetype": "utility"})
    # A replacement may name a skill the role already picks for another slot; a species learns it once, earliest.
    seen = set()
    unique = []
    for attack in sorted(learned, key=lambda a: a["level"]):
        if attack["skill"] not in seen:
            seen.add(attack["skill"])
            unique.append(attack)
    return unique


def active_slots(species, learned, tiers):
    """The docs rule (defaultActiveSlots): the newest known attack of each archetype, as many as the tier allows."""
    count = tiers[species["tier"]]["activeAttacks"]
    picked = []
    for attack in reversed([a for a in learned if a["level"] <= reference_level(species) and a["archetype"] != "utility"]):
        if len(picked) >= count:
            break
        if all(p["archetype"] != attack["archetype"] for p in picked):
            picked.append(attack)
    return sorted(a["slot"] for a in picked)


def element_name(element, level):
    return element if level == 1 else f"{element}_{level}"


def mob_yaml(species, bp, learned, active):
    i = species
    a = bp["attributes"]
    temperature = temperature_of(i["habitat"])
    low, high = level_range(i)
    presets = {p["kind"]: p for p in load("bestia_blueprint.yaml")["equipment"]["presets"]}
    lines = [
        "# Generated from bestia-docs data/bestias.yaml by tools/bestia_export.py. Change it there.",
        f"id: {i['id']}",
        f"identifier: {i['identifier']}",
        f"level-min: {low}",
        f"level-max: {high}",
        f"name: {json.dumps(i['name'])}",
        "description: >-",
        *("  " + line for line in wrap(i["description"])),
        f"kind: {i['kind']}",
        *gore_lines(i),
        f"element: {element_name(i['element'], bp['elementLevel'])}",
        f"size: {i['size']}",
        *([essence_line(i)] if essence_line(i) else []),
        f"default-attack: {bp['defaultAttack']['kind'].upper()}",
        f"aspd: {bp['defaultAttack']['aspd']}",
        speed_line(i),
        f"ai: {i['ai']}",
        *([jobs_line(i)] if i.get("jobs") else []),
        f"attack-power: {bp['attackPower']}",
        f"weight: {weight_of(i)}",
        f"health: {bp['hp']}",
        f"mana: {bp['mana']}",
        f"experience: {bp['experience']}",
        "attributes: { strength: %d, intelligence: %d, vitality: %d, dexterity: %d, willpower: %d, agility: %d }"
        % (a["str"], a["int"], a["vit"], a["dex"], a["wil"], a["agi"]),
        "learnset:",
        *learnset_lines(learned, active),
        f"habitat: [{', '.join(i['habitat'])}]",
    ]
    if temperature:
        lines += [f"temperature-min: {temperature[0]}", f"temperature-max: {temperature[1]}"]
    lines += comfort_lines(i)
    lines.append(f"spawn-weight: {SPAWN_WEIGHT_BY_TIER[i['tier']]}")
    if i["tier"] == "boss":
        lines.append("boss: true")
    if i.get("worldBoss"):
        lines.append("world-boss: true")
    if i.get("battlefield"):
        lines.append("battlefield: true")
    if immunities_of(i):
        lines.append(f"status-immunities: [{', '.join(immunities_of(i))}]")
    if i.get("eventOnly"):
        lines.append("event-only: true")
    if i.get("corruptedOnly"):
        lines.append("corrupted-only: true")
    preset = presets[i["kind"]]
    lines += [f"equip-slots: [{', '.join(preset['slots'])}]", f"armor-types: [{', '.join(preset['armorTypes'])}]"]
    lines.append("loot:")
    lines += [f"  - {{ item: {row['item']}, chance: {max(1, round(row['chance'] * 100))} }}" for row in i["loot"]]
    return "\n".join(lines) + "\n"


ATTRIBUTE_NAMES = {"str": "STR", "vit": "VIT", "int": "INT", "agi": "AGI", "dex": "DEX", "wil": "WIL"}


def essence_line(species):
    """The species' essence for the zone, or None for a species without one."""
    essence = species.get("essence")
    if not essence:
        return None
    if "effect" not in essence:
        return boss_essence_line(essence)
    fields = [f"group: {essence['group'].upper()}", f"effect: {essence['effect'].upper()}"]
    target = essence.get("target") or attribute_pair_of(species, essence)
    if target:
        fields.append(f"target: {target}")
    if essence.get("drawback"):
        fields.append(f"drawback: {essence['drawback'].upper()}")
    return "essence: { " + ", ".join(fields) + " }"


def boss_essence_line(essence):
    """A boss's hand-made essence: the zone's BossEssence named after it, "Titan's Stride" as TITANS_STRIDE."""
    name = re.sub(r"[^A-Za-z ]", "", essence["name"]).strip().upper().replace(" ", "_")
    return f"essence: {{ group: {essence['group'].upper()}, effect: BOSS, target: {name} }}"


def attribute_pair_of(species, essence):
    """Attribute Pair raises the two attributes the species' role weighs most, as STR_VIT."""
    if essence["effect"] != "attribute_pair":
        return None
    weights = {r["id"]: r["weights"] for r in load("bestia_blueprint.yaml")["roles"]}[species["role"]]
    first, second = sorted(weights, key=lambda a: -weights[a])[:2]
    return f"{ATTRIBUTE_NAMES[first]}_{ATTRIBUTE_NAMES[second]}"


def replace_essence(path, species):
    """Writes the essence line after `size:`, in place of the old one."""
    content = re.sub(r"(?m)^essence: .*\n", "", path.read_text())
    line = essence_line(species)
    if line:
        content = re.sub(r"(?m)^(size: .*\n)", lambda m: m.group(1) + line + "\n", content, count=1)
    path.write_text(content)


def comfort_lines(species):
    """The comfort window and the liked and disliked weather: how a species bears the weather."""
    lines = []
    comfort = species.get("comfort")
    if comfort:
        lines += [f"comfort-min: {comfort[0]}", f"comfort-max: {comfort[1]}"]
    weather = species.get("weather")
    if weather:
        parts = [f"{key}: [{', '.join(weather[key])}]" for key in ("likes", "dislikes") if weather.get(key)]
        lines.append(f"weather: {{ {', '.join(parts)} }}")
    return lines


def replace_comfort(path, species):
    """Writes the comfort lines after the spawn window, or after `habitat:` without one, in place of the old ones."""
    content = re.sub(r"(?m)^(comfort-m(in|ax)|weather): .*\n", "", path.read_text())
    lines = "".join(line + "\n" for line in comfort_lines(species))
    if lines:
        anchor = r"(?m)^(temperature-max: .*\n)" if re.search(r"(?m)^temperature-max: ", content) else r"(?m)^(habitat: .*\n)"
        content = re.sub(anchor, lambda m: m.group(1) + lines, content, count=1)
    path.write_text(content)


def speed_line(species):
    return f"move-speed: {species['moveSpeed']}"


def replace_speed(path, species):
    """Writes the speed line after `aspd:`, or after `size:` without one, in place of the old one."""
    content = re.sub(r"(?m)^move-speed: .*\n", "", path.read_text())
    anchor = r"(?m)^(aspd: .*\n)" if re.search(r"(?m)^aspd: ", content) else r"(?m)^(size: .*\n)"
    path.write_text(re.sub(anchor, lambda m: m.group(1) + speed_line(species) + "\n", content, count=1))


def gore_lines(species):
    """How the body comes apart at a violent death."""
    colour = species.get("goreColour")
    return [f"gore: {species['gore']}", *([f'gore-colour: "{colour}"'] if colour else [])]


def replace_gore(path, species):
    """Writes the gore lines after `kind:`, in place of the old ones."""
    content = re.sub(r"(?m)^gore(-colour)?: .*\n", "", path.read_text())
    lines = "".join(line + "\n" for line in gore_lines(species))
    path.write_text(re.sub(r"(?m)^(kind: .*\n)", lambda m: m.group(1) + lines, content, count=1))


def jobs_line(species):
    return f"jobs: [{', '.join(species['jobs'])}]"


def replace_jobs(path, species):
    """Writes the jobs line after `ai:`, in place of the old one."""
    content = re.sub(r"(?m)^jobs: .*\n", "", path.read_text())
    if species.get("jobs"):
        content = re.sub(r"(?m)^(ai: .*\n)", lambda m: m.group(1) + jobs_line(species) + "\n", content, count=1)
    path.write_text(content)


def learnset_lines(learned, active):
    lines = []
    for attack in learned:
        flag = ", active: true" if attack["slot"] in active and attack["archetype"] != "utility" else ""
        lines.append(f"  - {{ skill: {attack['skill']}, level: {attack['level']}{flag} }}")
    return lines


def wrap(text, width=110):
    words, lines, line = text.split(), [], ""
    for word in words:
        if line and len(line) + len(word) + 1 > width:
            lines.append(line)
            line = word
        else:
            line = f"{line} {word}" if line else word
    return lines + ([line] if line else [])


def replace_levels(path, species):
    """A hand-tuned mob keeps its numbers; only its level range is written, in place of `level` or the old range."""
    low, high = level_range(species)
    content = path.read_text()
    content = re.sub(
        r"(?m)^(?:level|level-min): .*\n(?:level-max: .*\n)?", f"level-min: {low}\nlevel-max: {high}\n", content
    )
    path.write_text(content)


def replace_learnset(path, learned):
    """A hand-tuned mob keeps its numbers; only its learnset block is written."""
    content = path.read_text()
    block = "learnset:\n" + "\n".join(learnset_lines(learned, active=[])) + "\n"
    if re.search(r"(?m)^learnset:", content):
        content = re.sub(r"(?m)^learnset:\n(?:  .*\n)*", block, content)
    else:
        content = content.replace("\nhabitat:", "\n" + block + "habitat:", 1)
    path.write_text(content)


def write_gm_learnset(game, skills):
    """The GM bestia knows every bestia skill, so a GM can try any of them (GmBestiaSpeciesTest)."""
    path = game / MOB_DIR / "gm-bestia.yml"
    learned = [{"slot": None, "level": 1, "skill": skill, "archetype": "utility"} for skill in skills]
    replace_learnset(path, learned)


def write_look(game, species):
    tres = next((game / TRES_DIR).glob(f"{species['id']}_*.tres"), None)
    if tres is None:
        print(f"  no .tres for {species['identifier']}; run syncBestiaDb first")
        return
    look = species["look"]
    boss = species["tier"] == "boss"
    shape = look.get("shape", SHAPE_BY_KIND[species["kind"]])
    scale = SCALE_BY_SIZE[species["size"]] * (BOSS_SCALE if boss else 1) + SCALE_LIFT
    glow = look.get("glow", BOSS_GLOW if boss else 0.0)
    r, g, b = (int(look["colour"][k:k + 2], 16) / 255 for k in (1, 3, 5))
    fields = {
        "placeholder_shape": str(SHAPES.index(shape)),
        "placeholder_colour": f"Color({r:.4g}, {g:.4g}, {b:.4g}, 1)",
        "placeholder_scale": f"{scale:.4g}",
        "placeholder_glow": f"{glow:.4g}",
    }
    # In place where syncBestiaDb put them, so an unchanged look leaves the file unchanged.
    content = tres.read_text()
    for key, value in fields.items():
        line = f"{key} = {value}\n"
        content, found = re.subn(rf"(?m)^{key} = .*\n", lambda _: line, content)
        if not found:
            content = content.rstrip("\n") + "\n" + line
    tres.write_text(content)


def export_mobs(game):
    blueprint = load("bestia_blueprint.yaml")
    presets = {p["kind"]: p for p in blueprint["equipment"]["presets"]}
    tiers = {t["id"]: t for t in blueprint["tiers"]}
    species = load("bestias.yaml")
    data = calculator_data()

    first = run_calculator(data, [calculator_input(s, presets) for s in species])
    learned = {s["identifier"]: edited_learnset(s, first[s["identifier"]]) for s in species}
    active = {s["identifier"]: active_slots(s, learned[s["identifier"]], tiers) for s in species}
    # Again with the active attacks that are left, so the fit counts what the AI will really use.
    final = run_calculator(data, [calculator_input(s, presets, active[s["identifier"]]) for s in species])

    for s in species:
        ident = s["identifier"]
        path = mob_yaml_path(game, s)
        if s.get("handTuned"):
            replace_levels(path, s)
            if not s.get("keepLearnset"):
                replace_learnset(path, learned[ident])
            replace_essence(path, s)
            replace_jobs(path, s)
            replace_speed(path, s)
        else:
            path.write_text(mob_yaml(s, final[ident], learned[ident], active[ident]))
        for warning in final[ident]["warnings"]:
            print(f"  {ident}: {warning}")
        if s["identifier"] != "deathbringer_of_doom" and "look" in s:
            write_look(game, s)

    write_gm_learnset(game, ["ember"] + [row["identifier"] for row in skill_rows()])
    print(f"wrote {len(species)} species")


def mob_yaml_path(game, species):
    return game / MOB_DIR / f"{species['identifier'].replace('_', '-')}.yml"


def species_in(game):
    """The species that have a mob YAML in the game. Names the others, which only `mobs` can write."""
    species = load("bestias.yaml")
    missing = [s["identifier"] for s in species if not mob_yaml_path(game, s).exists()]
    if missing:
        print(f"  warning: no mob YAML for {', '.join(missing)}")
    return [s for s in species if s["identifier"] not in missing]


def export_essences(game):
    species = species_in(game)
    for s in species:
        replace_essence(mob_yaml_path(game, s), s)
    print(f"wrote {sum(1 for s in species if essence_line(s))} essences")


def export_comfort(game):
    species = species_in(game)
    for s in species:
        replace_comfort(mob_yaml_path(game, s), s)
    print(f"wrote {sum(1 for s in species if s.get('comfort'))} comfort windows, {sum(1 for s in species if s.get('weather'))} weather likes")


def export_speeds(game):
    species = species_in(game)
    for s in species:
        replace_speed(mob_yaml_path(game, s), s)
    print(f"wrote {len(species)} move speeds")


def export_gore(game):
    species = species_in(game)
    for s in species:
        replace_gore(mob_yaml_path(game, s), s)
    print(f"wrote {len(species)} gore styles")


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("skills", "mobs", "essences", "comfort", "speeds", "gore"):
        sys.exit(__doc__)
    game = Path(sys.argv[2])
    if sys.argv[1] == "essences":
        export_essences(game)
    elif sys.argv[1] == "comfort":
        export_comfort(game)
    elif sys.argv[1] == "speeds":
        export_speeds(game)
    elif sys.argv[1] == "gore":
        export_gore(game)
    elif sys.argv[1] == "skills":
        export_skills(game)
    else:
        export_mobs(game)


if __name__ == "__main__":
    main()
