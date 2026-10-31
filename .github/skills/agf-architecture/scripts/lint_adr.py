#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""ADR lint: the mechanical half of the review gate for one ADR file (knowledge/scripts.md, row 20).

The ADR half of `lint_architecture.py`, one file at a time since an ADR is an artefact of its own (D111).
The semantic half (is the rule enforceable? does it prevent what it says?) stays with the reviewer.
Placeholders (<…>, TBD, TODO) are checked by agf-method transition, not here; so is the link to the replaced ADR (`supersedes` names an accepted ADR).

Usage: uv run lint_adr.py <adr-nnn-slug.md>
Checks:
  adr_kind        `kind` missing or neither `decision` nor `exception`
  adr_fields      a section of the body that is missing or empty (plus the three exception sections for an exception)
  adr_date        a date that is not `AAAA-MM-JJ` (Depuis, À revoir avant le)
  adr_supersedes  a `supersedes` that is not `null` or an `adr-<nnn>` earlier than this ADR
  adr_id          a frontmatter `id` that is not `adr-<nnn>`, or a heading that does not start with it
Fenced blocks are blanked before scanning so reported line numbers stay right.
Prints one JSON object {ok, file, total_findings, by_severity, findings} (finding texts are French); exit code 0 (nothing to report),
1 (at least one finding, or an unreadable file) or 2 (usage).
"""

from __future__ import annotations

import argparse
import io
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.dont_write_bytecode = True

FENCE = re.compile(r"```.*?```", re.DOTALL)
COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ADR_ID = re.compile(r"^adr-(\d{3,})$")
KEY = re.compile(r"^([a-z_]+):\s*(.*?)\s*$")

SECTIONS = ("Porte sur", "Empêche", "Règle", "Pourquoi", "Depuis", "Décidé par")
EXCEPTION = ("Portée de l'exception", "Risque et parades", "À revoir avant le")
DATES = ("Depuis", "À revoir avant le")
KINDS = ("decision", "exception")


def finding(category: str, severity: str, detail: str, location: str) -> dict:
    return {"category": category, "severity": severity, "detail": detail, "location": location}


def split_frontmatter(text: str) -> tuple[dict[str, str], str, int]:
    """Les clés du frontmatter, le corps et le nombre de lignes avant lui, pour rendre des numéros de ligne absolus."""
    lines = text.split("\n")
    if lines and lines[0] == "---":
        for i in range(1, len(lines)):
            if lines[i] == "---":
                keys = {}
                for raw in lines[1:i]:
                    hit = KEY.match(raw)
                    if hit:
                        keys[hit.group(1)] = hit.group(2).strip("\"'")
                return keys, "\n".join(lines[i + 1 :]), i + 1
    return {}, text, 0


def blank(text: str) -> str:
    """Remplace chaque bloc de code et chaque commentaire par autant de sauts de ligne : le contenu est ignoré, les lignes ne bougent pas."""
    return COMMENT.sub(
        lambda m: "\n" * m.group(0).count("\n"), FENCE.sub(lambda m: "\n" * m.group(0).count("\n"), text)
    )


def sections(body: str) -> dict[str, tuple[int, str]]:
    """Chaque section `## titre` : sa ligne dans le corps et son texte, lignes vides ôtées."""
    found: dict[str, tuple[int, list[str]]] = {}
    current: list[str] | None = None
    for number, raw in enumerate(blank(body).split("\n"), 1):
        if raw.startswith("## "):
            current = found.setdefault(raw[3:].strip(), (number, []))[1]
        elif current is not None and raw.strip():
            current.append(raw.strip())
    return {name: (line, "\n".join(lines)) for name, (line, lines) in found.items()}


def valid_date(value: str) -> bool:
    if not DATE.match(value):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def lint(text: str, name: str = "adr.md") -> dict:
    keys, body, offset = split_frontmatter(text)
    found: list[dict] = []
    own = ADR_ID.match(keys.get("id", ""))
    if not own:
        found.append(finding("adr_id", "high", f"id « {keys.get('id', '')} » n'est pas `adr-<nnn>`", name))
    else:
        heading = next((ln for ln in blank(body).split("\n") if ln.startswith("# ")), "")
        if not heading.startswith(f"# {keys['id']}"):
            found.append(finding("adr_id", "medium", f"le titre ne commence pas par `# {keys['id']} ·`", name))
    ident = keys.get("id", "adr")
    kind = keys.get("kind", "")
    if kind not in KINDS:
        found.append(finding("adr_kind", "high", f"{ident} : kind « {kind} » inconnu (decision ou exception)", name))
    parts = sections(body)
    wanted = [*SECTIONS, *(EXCEPTION if kind == "exception" else ())]
    missing = [label for label in wanted if not parts.get(label, (0, ""))[1]]
    if missing:
        found.append(
            finding("adr_fields", "high", f"{ident} : section(s) manquante(s) ou vide(s) : {', '.join(missing)}", name)
        )
    for label in DATES:
        line, value = parts.get(label, (0, ""))
        if value and not valid_date(value):
            found.append(
                finding(
                    "adr_date",
                    "medium",
                    f"{ident} : {label} « {value} » n'est pas une date AAAA-MM-JJ",
                    f"{name} (ligne {offset + line})",
                )
            )
    old = keys.get("supersedes", "null")
    if old not in ("", "null", "~"):
        target = ADR_ID.match(old)
        if not target:
            found.append(
                finding("adr_supersedes", "high", f"{ident} : supersedes « {old} » n'est ni null ni adr-<nnn>", name)
            )
        elif own and int(target.group(1)) >= int(own.group(1)):
            found.append(
                finding("adr_supersedes", "high", f"{ident} : supersedes {old} ne nomme pas un ADR antérieur", name)
            )
    counts: dict[str, int] = {}
    for item in found:
        counts[item["severity"]] = counts.get(item["severity"], 0) + 1
    return {"ok": not found, "file": name, "total_findings": len(found), "by_severity": counts, "findings": found}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Contrôles mécaniques d'un ADR.")
    parser.add_argument("file", help="le fichier adr-<nnn>-<slug>.md")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exit_:
        return 2 if exit_.code else 0
    path = Path(args.file)
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        print(
            json.dumps(
                {"ok": False, "error": f"lecture impossible de {path} : {error}", "findings": [], "total_findings": 0},
                ensure_ascii=False,
            )
        )
        return 1
    result = lint(text.replace("\r\n", "\n"), path.name)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8")
    sys.exit(main())
