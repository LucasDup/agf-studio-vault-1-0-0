#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Catalogue of the agents and skills found in `.github/` (knowledge/scripts.md, new 2).

    catalogue.py agents   # name, file, shipped, supervisor, icon, title, description, problems
    catalogue.py skills   # name, description, user-invocable, shipped

Read-only; scans `.github/` only.
Problems across the catalogue: a user agent or skill named `agf-*` that the package does not ship, and two items with
the same name.
Each call prints one JSON object; exit code 0, 1 (a problem or bad input) or 2 (usage).
"""

from __future__ import annotations

import argparse
import io
import json
import re
import sys
import tomllib
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

from resolve import find_vault_root

PREFIX = "agf-"
SUPERVISOR = "agf-super-agent"
REQUIRED_SECTIONS = ("Persona", "Principes", "Ce que je fais")
HEADING = re.compile(r"^#\s+(\S+)\s+(.+?)\s+·\s+(.+?)\s*$")
MENU_SKILL = re.compile(r"skill `([^`]+)`")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def split_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """The `key: value` lines of the leading `---` block (one-line values) and the rest of the file."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, text
    try:
        end = lines.index("---", 1)
    except ValueError:
        return {}, text
    values = {}
    for line in lines[1:end]:
        key, separator, value = line.partition(":")
        if separator and key.strip() and not key.startswith((" ", "\t")):
            values[key.strip()] = unquote(value.strip())
    return values, "\n".join(lines[end + 1 :])


def unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        try:
            return str(json.loads(value)) if value[0] == '"' else value[1:-1]
        except json.JSONDecodeError:
            return value[1:-1]
    return value


def manifest_skills(vault: Path) -> set[str]:
    try:
        with (vault / "agf-method/manifest.toml").open("rb") as stream:
            return set(tomllib.load(stream).get("skills", []))
    except (OSError, tomllib.TOMLDecodeError):
        return set()


def section(body: str, title: str) -> str | None:
    found = re.search(rf"^## {re.escape(title)}\s*$(.*?)(?=^## |\Z)", body, re.MULTILINE | re.DOTALL)
    return found.group(1) if found else None


def duplicates(items: list[dict[str, Any]], kind: str) -> list[dict[str, str]]:
    seen: dict[str, str] = {}
    found = []
    for item in items:
        if item["name"] in seen:
            reason = f"the name is also used by {seen[item['name']]}"
            found.append({"kind": kind, "name": item["name"], "file": item["file"], "reason": reason})
        else:
            seen[item["name"]] = item["file"]
    return found


def scan_agents(vault: Path) -> dict[str, Any]:
    skills_folder = vault / ".github/skills"
    agents, problems = [], []
    for path in sorted((vault / ".github/agents").glob("*.agent.md")):
        front, body = split_frontmatter(read(path))
        stem = path.name[: -len(".agent.md")]
        name = front.get("name") or stem
        shipped = name.startswith(PREFIX) and (vault / "agf-method/agents" / f"{name}.toml").is_file()
        icon = title = ""
        for line in body.split("\n"):
            heading = HEADING.match(line)
            if heading:
                icon, title = heading.group(1), heading.group(3)
                break
        found = []
        if not front.get("name"):
            found.append("missing name in the frontmatter")
        if not front.get("description"):
            found.append("missing description in the frontmatter")
        if not icon:
            found.append("missing title line `# <icon> <name> · <title>`")
        for title_needed in REQUIRED_SECTIONS:
            if section(body, title_needed) is None:
                found.append(f"missing section `{title_needed}`")
        menu = section(body, "Ce que je fais") or ""
        if section(body, "Ce que je fais") is not None and not MENU_SKILL.search(menu):
            found.append("the menu names no skill")
        for skill in MENU_SKILL.findall(menu):
            if not (skills_folder / skill / "SKILL.md").is_file():
                found.append(f"the menu names the skill `{skill}`, which does not exist")
        if name.startswith(PREFIX) and not shipped:
            problems.append(
                {
                    "kind": "agent",
                    "name": name,
                    "file": rel(vault, path),
                    "reason": "uses the `agf-` prefix but is not shipped",
                }
            )
        agents.append(
            {
                "name": name,
                "file": rel(vault, path),
                "shipped": shipped,
                "supervisor": name == SUPERVISOR,
                "icon": icon,
                "title": title,
                "description": front.get("description", ""),
                "problems": found,
            }
        )
    return {"agents": agents, "problems": problems + duplicates(agents, "agent")}


def scan_skills(vault: Path) -> dict[str, Any]:
    shipped_names = manifest_skills(vault)
    skills, problems = [], []
    for path in sorted((vault / ".github/skills").glob("*/SKILL.md")):
        front, _ = split_frontmatter(read(path))
        name = front.get("name") or path.parent.name
        shipped = name in shipped_names
        if name.startswith(PREFIX) and not shipped:
            problems.append(
                {
                    "kind": "skill",
                    "name": name,
                    "file": rel(vault, path),
                    "reason": "uses the `agf-` prefix but is not in the manifest",
                }
            )
        skills.append(
            {
                "name": name,
                "file": rel(vault, path),
                "description": front.get("description", ""),
                "user-invocable": front.get("user-invocable", "true").lower() != "false",
                "shipped": shipped,
            }
        )
    return {"skills": skills, "problems": problems + duplicates(skills, "skill")}


def rel(vault: Path, path: Path) -> str:
    return path.relative_to(vault).as_posix()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="List the agents and skills found in .github/.")
    parser.add_argument("command", choices=["agents", "skills"])
    parser.add_argument("--vault-root", "-p", help="Vault root (default: nearest folder above here with agf-method/)")
    args = parser.parse_args(argv)
    vault = Path(args.vault_root).resolve() if args.vault_root else find_vault_root(Path.cwd())
    if vault is None:
        output: dict[str, Any] = {
            "error": "no agf-method/ folder found above the working directory: run agf-setup first"
        }
        code = 1
    else:
        output = scan_agents(vault) if args.command == "agents" else scan_skills(vault)
        found = output["problems"] or any(a["problems"] for a in output.get("agents", []))
        code = 1 if found else 0
    sys.stdout.write(json.dumps(output, indent=2, ensure_ascii=False) + "\n")
    return code


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main())
