#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Architecture lint: the mechanical half of the review gate (knowledge/scripts.md, row 20).

Forked from BMAD's lint_spine.py: a script counts IDs and spots missing fields better than a prompt;
the semantic half (is a rule enforceable? does the boundary make sense?) stays with the reviewer.
Placeholders (<…>, TBD, TODO) and size are checked by transition.py, not here.

Usage: uv run lint_architecture.py <ARCHITECTURE.md>
Checks:
  adr_id       `adr-<nnn>` headings duplicated or not ascending
  adr_fields   a decision's missing or empty field (plus the exception fields for an exception); unknown type
  adr_date     a date that is not `AAAA-MM-JJ` (Depuis, À revoir avant le)
  adr_replace  a `Remplace` that does not name an earlier decision of the file
  version_pin  a « Pile technique » row with no version
  diagram      an empty Mermaid diagram, or none in « Décisions »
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

ADR_HEADING = re.compile(r"^#{2,4}\s*adr-(\d+)\b(.*)$", re.MULTILINE)
HEADING = re.compile(r"^#{1,6}\s", re.MULTILINE)
FIELD = re.compile(r"^- \*\*(.+?) :\*\* ?(.*)$")
FENCE = re.compile(r"```.*?```", re.DOTALL)
MERMAID = re.compile(r"^```mermaid[ \t]*\n(.*?)^```", re.DOTALL | re.MULTILINE)
TOKEN = re.compile(r"<[^<>\n]+>")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ADR_REF = re.compile(r"adr-(\d+)")

REQUIRED = ("Type", "Porte sur", "Empêche", "Règle", "Pourquoi", "Depuis", "Décidé par", "Remplace")
EXCEPTION = ("Portée de l'exception", "Risque et parades", "À revoir avant le")
DATES = ("Depuis", "À revoir avant le")
KINDS = ("decision", "exception")


def split_frontmatter(text: str) -> tuple[str, int]:
    """Le corps et le nombre de lignes avant lui, pour rendre des numéros de ligne absolus."""
    lines = text.split("\n")
    if lines and lines[0] == "---":
        for i in range(1, len(lines)):
            if lines[i] == "---":
                return "\n".join(lines[i + 1 :]), i + 1
    return text, 0


def blank_fences(text: str) -> str:
    """Remplace chaque bloc de code par autant de sauts de ligne : le contenu est ignoré, les lignes ne bougent pas."""
    return FENCE.sub(lambda m: "\n" * m.group(0).count("\n"), text)


def line_of(text: str, index: int) -> int:
    return text.count("\n", 0, index) + 1


def finding(category: str, severity: str, detail: str, location: str) -> dict:
    return {"category": category, "severity": severity, "detail": detail, "location": location}


def valid_date(value: str) -> bool:
    if not DATE.match(value):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def find_adr_issues(body: str, offset: int, name: str) -> list[dict]:
    found: list[dict] = []
    scan = blank_fences(body)  # une décision montrée dans un bloc de code n'est pas une décision
    matches = list(ADR_HEADING.finditer(scan))
    numbers = {int(m.group(1)) for m in matches}
    seen: dict[int, int] = {}
    previous: int | None = None
    for m in matches:
        number = int(m.group(1))
        ident = f"adr-{number:03d}"
        line = offset + line_of(scan, m.start())
        where = f"{name} {ident} (ligne {line})"
        if number in seen:
            found.append(finding("adr_id", "high", f"{ident} réutilisé (déjà à la ligne {seen[number]})", where))
        else:
            seen[number] = line
        if previous is not None and number <= previous:
            found.append(
                finding(
                    "adr_id",
                    "high",
                    f"{ident} n'est pas croissant (après adr-{previous:03d}) : un identifiant ne se réutilise ni ne se renumérote",
                    where,
                )
            )
        previous = number if previous is None else max(previous, number)

        end = HEADING.search(scan, m.end())
        block = scan[m.end() : end.start() if end else len(scan)]
        fields: dict[str, str] = {}
        for raw in block.split("\n"):
            hit = FIELD.match(raw)
            if hit:
                fields[hit.group(1)] = hit.group(2).strip()
        kind = fields.get("Type", "")
        wanted: list[str] = [*REQUIRED]
        if kind == "exception":
            wanted.extend(EXCEPTION)
        elif kind and kind not in KINDS:
            found.append(
                finding("adr_fields", "high", f"{ident} : Type « {kind} » inconnu (decision ou exception)", where)
            )
        missing = [label for label in wanted if not fields.get(label)]
        if missing:
            found.append(
                finding(
                    "adr_fields", "high", f"{ident} : champ(s) manquant(s) ou vide(s) : {', '.join(missing)}", where
                )
            )
        for label in DATES:
            value = fields.get(label)
            if value and not valid_date(value):
                found.append(
                    finding("adr_date", "medium", f"{ident} : {label} « {value} » n'est pas une date AAAA-MM-JJ", where)
                )
        replaced = fields.get("Remplace", "")
        if replaced and replaced.lower() not in ("aucune", "aucun"):
            for ref in ADR_REF.finditer(replaced):
                target = int(ref.group(1))
                if target not in numbers or target >= number:
                    found.append(
                        finding(
                            "adr_replace",
                            "high",
                            f"{ident} : Remplace adr-{target:03d} ne nomme pas une décision antérieure du fichier",
                            where,
                        )
                    )
            if not ADR_REF.search(replaced):
                found.append(
                    finding(
                        "adr_replace",
                        "high",
                        f"{ident} : Remplace « {replaced} » ne nomme aucune décision (adr-<nnn> ou aucune)",
                        where,
                    )
                )
    return found


def table_cells(row: str) -> list[str]:
    cells = row.strip()
    cells = cells.removeprefix("|")
    cells = cells.removesuffix("|")
    return [c.strip() for c in cells.split("|")]


def find_unpinned_stack(body: str, offset: int, name: str) -> list[dict]:
    found: list[dict] = []
    in_stack = False
    header_seen = False
    name_at, version_at = 0, 1
    for i, raw in enumerate(blank_fences(body).split("\n")):
        if HEADING.match(raw):
            in_stack = re.match(r"^##\s+Pile technique\b", raw) is not None
            header_seen = False
            name_at, version_at = 0, 1
            continue
        if not in_stack or not raw.lstrip().startswith("|") or set(raw.strip()) <= set("|-: "):
            continue
        cells = table_cells(raw)
        if not header_seen:
            header_seen = True
            for j, cell in enumerate(cells):
                if cell.lower() == "nom":
                    name_at = j
                elif cell.lower() == "version":
                    version_at = j
            continue
        tech = cells[name_at] if len(cells) > name_at else ""
        version = cells[version_at] if len(cells) > version_at else ""
        if not tech or TOKEN.search(tech):
            continue  # une ligne encore à remplir relève du contrôle des marqueurs
        if not version or TOKEN.search(version):
            found.append(
                finding(
                    "version_pin",
                    "medium",
                    f"Pile technique : « {tech} » n'a pas de version",
                    f"{name} (ligne {offset + i + 1})",
                )
            )
    return found


def find_diagram_issues(body: str, offset: int, name: str) -> list[dict]:
    found: list[dict] = []
    for m in MERMAID.finditer(body):
        content = [ln for ln in m.group(1).split("\n") if ln.strip() and not ln.strip().startswith("%%")]
        if len(content) < 2:  # rien, ou seulement l'en-tête du schéma
            found.append(
                finding("diagram", "high", "schéma Mermaid vide", f"{name} (ligne {offset + line_of(body, m.start())})")
            )
    lines = blank_fences(body).split("\n")
    start = next((i for i, ln in enumerate(lines) if re.match(r"^##\s+Décisions\b", ln)), None)
    if start is not None:
        end = next((i for i in range(start + 1, len(lines)) if re.match(r"^#{1,2}\s", lines[i])), len(lines))
        section = "\n".join(body.split("\n")[start:end])
        if not MERMAID.search(section + "\n"):
            found.append(
                finding(
                    "diagram",
                    "high",
                    "aucun schéma Mermaid des directions de dépendance dans « Décisions »",
                    f"{name} (ligne {offset + start + 1})",
                )
            )
    return found


def lint(text: str, name: str = "ARCHITECTURE.md") -> dict:
    body, offset = split_frontmatter(text)
    found = (
        find_adr_issues(body, offset, name)
        + find_unpinned_stack(body, offset, name)
        + find_diagram_issues(body, offset, name)
    )
    counts: dict[str, int] = {}
    for item in found:
        counts[item["severity"]] = counts.get(item["severity"], 0) + 1
    return {"ok": not found, "file": name, "total_findings": len(found), "by_severity": counts, "findings": found}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Contrôles mécaniques de l'architecture.")
    parser.add_argument("file", help="le fichier ARCHITECTURE.md")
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
