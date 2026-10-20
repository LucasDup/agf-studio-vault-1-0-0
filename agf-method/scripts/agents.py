#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Agent generator (knowledge/scripts.md, new 1).

Writes each `.github/agents/agf-<agent>.agent.md` from its source `agf-method/agents/agf-<agent>.toml`, the team's
`agf-method/custom/agf-<agent>.toml` (merged by the resolver's code) and the shared `agent.template.md`.

    agents.py generate [--agent pm] [--apply]   # with --agent the file is written directly, otherwise planned
    agents.py check [--agent pm]                # current, differs or missing, compared on LF-normalised text

An agent whose override is invalid is not regenerated: its current file is kept and the problem reported.
User agents (not `agf-*`) are never touched.
Each call prints one JSON object; exit code 0, 1 (a difference, a problem or bad input) or 2 (usage).
"""

from __future__ import annotations

import argparse
import io
import json
import sys
import tomllib
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

from config_utils import ConfigError
from resolve import find_vault_root, resolve_surface

PREFIX = "agf-"


class AgentError(Exception):
    """Bad input: no vault, unknown agent, unreadable template or manifest (exit code 1)."""


def lf(text: str) -> str:
    return text.replace("\r\n", "\n")


def agent_names(vault: Path) -> list[str]:
    """The shipped agents, by file stem (`agf-pm`)."""
    return sorted(path.stem for path in (vault / "agf-method/agents").glob(f"{PREFIX}*.toml"))


def package_version(vault: Path) -> str:
    try:
        with (vault / "agf-method/manifest.toml").open("rb") as stream:
            return str(tomllib.load(stream)["version"])
    except (OSError, KeyError, tomllib.TOMLDecodeError) as error:
        raise AgentError(f"manifest unreadable: {error}") from error


def target(vault: Path, name: str) -> Path:
    return vault / ".github/agents" / f"{name}.agent.md"


def bullets(items: list[str], empty: str) -> str:
    return "\n".join(f"- {item}" for item in items) if items else empty


def fact_line(fact: str) -> str:
    """A `file:` entry stays an instruction to read the file, not an inlined copy."""
    if fact.startswith("file:"):
        path = fact[len("file:") :].strip().replace("{project-root}/", "")
        return f"Lire le fichier `{path}` avant de répondre."
    return fact


def menu_line(item: dict[str, str]) -> str:
    action = f"skill `{item['skill']}`" if "skill" in item else f"consigne : {item.get('prompt', '')}"
    return f"- `{item['code']}` · {item['description']} → {action}"


def render(vault: Path, name: str, values: dict[str, Any], version: str) -> str:
    try:
        template = (vault / "agf-method/agents/agent.template.md").read_text(encoding="utf-8")
    except OSError as error:
        raise AgentError(f"template unreadable: {error}") from error
    fields = {
        "agent": name,
        "description": values["description"].replace("\\", "\\\\").replace('"', '\\"'),
        "version": version,
        "icone": values["icon"],
        "nom": values["name"],
        "titre": values["title"],
        "role": values["role"],
        "style": values["communication_style"],
        "principes": bullets(values.get("principles", []), "Aucun."),
        "menu": "\n".join(menu_line(item) for item in values.get("menu", [])) or "Aucune entrée.",
        "faits": bullets([fact_line(f) for f in values.get("persistent_facts", [])], "Aucun."),
    }
    text = lf(template)
    for key, value in fields.items():
        text = text.replace("{{" + key + "}}", str(value))
    return text


def expected(vault: Path, name: str, version: str) -> tuple[str | None, list[dict[str, str]]]:
    """What generation would write, or None with the problems when the override is invalid."""
    try:
        values, problems = resolve_surface("agent", vault, name)
    except ConfigError as error:
        raise AgentError(str(error)) from error
    if problems:
        return None, problems
    return render(vault, name, values, version), []


def state(vault: Path, name: str, text: str | None) -> str:
    path = target(vault, name)
    if not path.is_file():
        return "missing"
    if text is None:
        return "current"
    return "current" if lf(path.read_text(encoding="utf-8")) == text else "differs"


def pick(vault: Path, agent: str | None) -> list[str]:
    names = agent_names(vault)
    if agent is None:
        return names
    name = agent if agent.startswith(PREFIX) else PREFIX + agent
    if name not in names:
        raise AgentError(f"no shipped agent `{name}` in agf-method/agents/")
    return [name]


def run(args: argparse.Namespace) -> tuple[int, dict[str, Any]]:
    vault = Path(args.vault_root).resolve() if args.vault_root else find_vault_root(Path.cwd())
    if vault is None:
        raise AgentError("no agf-method/ folder found above the working directory: run agf-setup first")
    version = package_version(vault)
    names = pick(vault, args.agent)
    writing = args.command == "generate" and (args.apply or args.agent is not None)
    entries, problems = [], []
    for name in names:
        text, found = expected(vault, name, version)
        entry = {"agent": name, "file": target(vault, name).relative_to(vault).as_posix()}
        if text is None:
            problems += found
            entry["status"] = "kept" if target(vault, name).is_file() else "missing"
        else:
            entry["status"] = state(vault, name, text)
            if writing and entry["status"] != "current":
                path = target(vault, name)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8", newline="\n")
                entry["status"] = "written"
        entries.append(entry)
    output: dict[str, Any] = {"agents": entries, "problems": problems}
    if args.command == "generate":
        output["applied"] = writing
    pending = [e for e in entries if e["status"] in ("differs", "missing", "kept")]
    failed = bool(problems) or (args.command == "check" and bool(pending))
    return (1 if failed else 0), output


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate or check the shipped agent files.")
    parser.add_argument("command", choices=["generate", "check"])
    parser.add_argument("--agent", "-a", help="One agent, e.g. pm or agf-pm")
    parser.add_argument("--apply", action="store_true", help="Write the files (generate for every agent)")
    parser.add_argument("--vault-root", "-p", help="Vault root (default: nearest folder above here with agf-method/)")
    args = parser.parse_args(argv)
    try:
        code, output = run(args)
    except AgentError as error:
        sys.stdout.write(json.dumps({"error": str(error)}, indent=2, ensure_ascii=False) + "\n")
        return 1
    sys.stdout.write(json.dumps(output, indent=2, ensure_ascii=False) + "\n")
    return code


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main())
