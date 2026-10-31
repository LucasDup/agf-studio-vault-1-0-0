#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Architecture lint: the mechanical half of the review gate (knowledge/scripts.md, row 20).

Forked from BMAD's lint_spine.py: a script counts IDs and spots missing fields better than a prompt;
the semantic half (is a rule enforceable? does the boundary make sense?) stays with the reviewer.
Placeholders (<…>, TBD, TODO) and size are checked by agf-method transition, not here.

Usage: uv run lint_architecture.py <ARCHITECTURE.md>
The decisions are ADR files of their own (D111), linted one at a time by `lint_adr.py`.
Checks:
  version_pin  a « Pile technique » row with no version
  diagram      an empty Mermaid diagram, or none in « Paradigme » (in « Décisions » for a one-file architecture of template version 4)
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
from pathlib import Path

sys.dont_write_bytecode = True

HEADING = re.compile(r"^#{1,6}\s", re.MULTILINE)
FENCE = re.compile(r"```.*?```", re.DOTALL)
MERMAID = re.compile(r"^```mermaid[ \t]*\n(.*?)^```", re.DOTALL | re.MULTILINE)
TOKEN = re.compile(r"<[^<>\n]+>")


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
    # the dependency diagram is a rule and lives with the paradigm; a one-file architecture of template version 4 (it holds `### adr-` blocks) keeps it in « Décisions »
    legacy = re.search(r"^#{2,4}\s*adr-\d+", "\n".join(lines), re.MULTILINE) is not None
    for heading in ("Paradigme", "Décisions") if legacy else ("Paradigme",):
        start = next((i for i, ln in enumerate(lines) if re.match(rf"^##\s+{heading}\b", ln)), None)
        if start is None:
            continue
        end = next((i for i in range(start + 1, len(lines)) if re.match(r"^#{1,2}\s", lines[i])), len(lines))
        section = "\n".join(body.split("\n")[start:end])
        if not MERMAID.search(section + "\n"):
            found.append(
                finding(
                    "diagram",
                    "high",
                    f"aucun schéma Mermaid des directions de dépendance dans « {heading} »",
                    f"{name} (ligne {offset + start + 1})",
                )
            )
        break
    return found


def lint(text: str, name: str = "ARCHITECTURE.md") -> dict:
    body, offset = split_frontmatter(text)
    found = find_unpinned_stack(body, offset, name) + find_diagram_issues(body, offset, name)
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
