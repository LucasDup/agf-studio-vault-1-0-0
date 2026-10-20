#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Resolve a skill, an artefact type or the central configuration to JSON.

Forked from BMAD's resolve_customization.py (knowledge/scripts.md, row 2): two layers (shipped, `custom/`), the
vault root found by `agf-method/`, no `setup_check`, no one-run overrides.

    resolve.py --skill agf-prd [--key persistent_facts]
    resolve.py --artefact prd
    resolve.py --config
    resolve.py --all      # check every file in custom/
    resolve.py --list     # the customizable surfaces

An override file with a problem is set aside whole: the shipped defaults are returned with the problems, each
as {file, key, reason, fix} (REQ-02.13).
"""

from __future__ import annotations

import argparse
import io
import json
import sys
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

from config_utils import ConfigError, check_config, check_table, load_toml, problem, structural_merge

_MISSING = object()

SKILL_TABLE = "workflow"
AGENT_TABLE = "agent"
ARTEFACT_TABLE = "artefact"


def find_vault_root(start: Path) -> Path | None:
    """The nearest folder, from `start` upwards, that contains `agf-method/`."""
    current = start.resolve()
    while True:
        if (current / "agf-method").is_dir():
            return current
        if current.parent == current:
            return None
        current = current.parent


def load_schema(vault: Path, kind: str) -> dict[str, Any]:
    return load_toml(vault / "agf-method" / "schemas" / f"{kind}.toml", required=True)


def artefact_definition(vault: Path, artefact_type: str) -> Path | None:
    """The type's definition, in its owning skill: .github/skills/agf-*/artefacts/<type>/artefact.toml."""
    found = sorted((vault / ".github" / "skills").glob(f"agf-*/artefacts/{artefact_type}/artefact.toml"))
    return found[0] if found else None


def extract_key(data: Any, dotted_key: str) -> Any:
    current = data
    for part in dotted_key.split("."):
        if isinstance(current, dict) and part in current:
            current = current[part]
        else:
            return _MISSING
    return current


def rel(vault: Path, path: Path) -> str:
    return path.relative_to(vault).as_posix()


def surface_defaults(kind: str, vault: Path, name: str, *, required: bool = True) -> dict[str, Any]:
    """The shipped values of a skill (`[workflow]`), an agent (`[agent]`) or an artefact type (`[artefact]`)."""
    if kind == "skill":
        return load_toml(vault / ".github/skills" / name / "customize.toml", required=required).get(SKILL_TABLE, {})
    if kind == "agent":
        return load_toml(vault / "agf-method/agents" / f"{name}.toml", required=required).get(AGENT_TABLE, {})
    path = artefact_definition(vault, name)
    if path is None:
        raise ConfigError(f"no artefact type `{name}` is shipped")
    return load_toml(path, required=True).get(ARTEFACT_TABLE, {})


def override_file(kind: str, vault: Path, name: str) -> Path:
    custom = vault / "agf-method/custom"
    return custom / ("artefacts.toml" if kind == "artefact" else f"{name}.toml")


def check_override_file(vault: Path, kind: str, name: str | None = None) -> list[dict[str, str]]:
    """Every problem of one override file; `kind` is skill, agent or artefact (the file artefacts.toml, all types)."""
    path = override_file(kind, vault, name or "")
    file = rel(vault, path)
    if not path.is_file():
        return []
    try:
        document = load_toml(path)
    except ConfigError as error:
        return [problem(file, "", f"the file does not parse: {error}", "fix the TOML syntax")]
    schema = load_schema(vault, kind)
    root = "artefacts" if kind == "artefact" else (SKILL_TABLE if kind == "skill" else AGENT_TABLE)
    problems = [problem(file, key, "unknown key", f"keep only the [{root}] table") for key in document if key != root]
    table = document.get(root)
    if table is None:
        return problems
    if not isinstance(table, dict):
        return problems + [problem(file, root, "must be a table", f"write [{root}]")]
    if kind != "artefact":
        offered = surface_defaults(kind, vault, name or "", required=False)
        return problems + check_table(file, root, table, schema, offered, vault)
    for artefact_type, values in table.items():
        key = f"{root}.{artefact_type}"
        if artefact_definition(vault, artefact_type) is None:
            problems.append(problem(file, key, f"no shipped artefact type `{artefact_type}`", "check the type name"))
        elif not isinstance(values, dict):
            problems.append(problem(file, key, "must be a table", f"write [{key}]"))
        else:
            offered = surface_defaults("artefact", vault, artefact_type)
            problems += check_table(file, key, values, schema, offered, vault)
    return problems


def resolve_surface(kind: str, vault: Path, name: str) -> tuple[dict[str, Any], list[dict[str, str]]]:
    """The merged values of one skill, agent or artefact type, and the problems of its override file.

    A file with a problem is set aside whole: the shipped defaults come back with the problems.
    """
    base = surface_defaults(kind, vault, name)
    problems = check_override_file(vault, kind, name)
    if problems:
        return base, problems
    document = load_toml(override_file(kind, vault, name))
    if kind == "artefact":
        override = document.get("artefacts", {}).get(name, {})
    else:
        override = document.get(SKILL_TABLE if kind == "skill" else AGENT_TABLE, {})
    return structural_merge(base, override, load_schema(vault, kind)["attributes"]), []


def code_roots(vault: Path, config: dict[str, Any]) -> dict[str, str]:
    embedded = config.get("mode") == "embedded"
    return {
        repo["name"]: str(vault if embedded else vault / "repositories" / repo["name"])
        for repo in config.get("repositories", [])
        if isinstance(repo, dict) and isinstance(repo.get("name"), str)
    }


def resolve_config(vault: Path) -> tuple[dict[str, Any], list[dict[str, str]]]:
    path = vault / "agf-method/config.toml"
    file = rel(vault, path)
    if not path.is_file():
        return {"vault_root": str(vault), "code_roots": {}}, [
            problem(file, "", "the file is missing", "run agf-setup, which writes it")
        ]
    try:
        config = load_toml(path)
    except ConfigError as error:
        return {"vault_root": str(vault), "code_roots": {}}, [
            problem(file, "", f"the file does not parse: {error}", "fix the TOML syntax")
        ]
    problems = check_config(file, config, load_schema(vault, "config"))
    if problems:
        return {"vault_root": str(vault), "code_roots": {}}, problems
    return {**config, "vault_root": str(vault), "code_roots": code_roots(vault, config)}, []


def classify(vault: Path, stem: str) -> tuple[str, str | None]:
    """What a file of custom/ is aimed at: (kind, name), or ("user", None) / ("none", None)."""
    if stem == "artefacts":
        return "artefact", None
    if stem.startswith("agf-") and (vault / "agf-method/agents" / f"{stem}.toml").is_file():
        return "agent", stem
    if stem.startswith("agf-") and (vault / ".github/skills" / stem).is_dir():
        return "skill", stem
    if (vault / ".github/skills" / stem).is_dir() or (vault / ".github/agents" / f"{stem}.agent.md").is_file():
        return "user", None
    return "none", None


def check_all(vault: Path) -> dict[str, Any]:
    """Check every override file in custom/ and report which ones would be set aside."""
    files, problems = [], []
    for path in sorted((vault / "agf-method/custom").glob("*.toml")):
        file = rel(vault, path)
        kind, name = classify(vault, path.stem)
        if kind == "user":
            found = [
                problem(
                    file,
                    "",
                    "the file is aimed at a user skill or agent, which agf-method does not customize",
                    "edit the skill or the agent directly, and remove this file",
                )
            ]
        elif kind == "none":
            found = [
                problem(
                    file,
                    "",
                    "the file matches no shipped skill, agent or artefact definition",
                    "check the name (a typo such as agf-pmm.toml), or remove the file",
                )
            ]
        else:
            found = check_override_file(vault, kind, name)
        files.append({"file": file, "status": "set-aside" if found else "ok"})
        problems += found
    return {"files": files, "problems": problems}


def surfaces(vault: Path) -> dict[str, Any]:
    """The customizable agents, skills and artefact types, with what a team may override."""
    listed = []

    def add(kind: str, name: str, offered: dict[str, Any], has_custom: bool) -> None:
        schema = load_schema(vault, kind)["attributes"]
        overridable = [
            {"name": key, "merge": entry["merge"], "description": entry["description"]}
            for key, entry in schema.items()
            if entry["state"] == "keep" and key in offered
        ]
        listed.append({"kind": kind, "name": name, "has_custom": has_custom, "overridable": overridable})

    for path in sorted((vault / "agf-method/agents").glob("agf-*.toml")):
        add(
            "agent",
            path.stem,
            surface_defaults("agent", vault, path.stem),
            override_file("agent", vault, path.stem).is_file(),
        )
    for path in sorted((vault / ".github/skills").glob("agf-*/customize.toml")):
        name = path.parent.name
        add("skill", name, surface_defaults("skill", vault, name), override_file("skill", vault, name).is_file())
    custom_types: dict[str, Any] = {}
    try:
        custom_types = load_toml(override_file("artefact", vault, "")).get("artefacts", {})
    except ConfigError:
        pass
    for path in sorted((vault / ".github/skills").glob("agf-*/artefacts/*/artefact.toml")):
        name = path.parent.name
        add("artefact", name, surface_defaults("artefact", vault, name), name in custom_types)
    return {"surfaces": listed}


def write_json(output: Any) -> None:
    sys.stdout.write(json.dumps(output, indent=2, ensure_ascii=False) + "\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Resolve a skill, an artefact type or the configuration to JSON.")
    surface = parser.add_mutually_exclusive_group(required=True)
    surface.add_argument("--skill", "-s", help="Name of a skill, e.g. agf-prd")
    surface.add_argument("--artefact", "-a", help="Artefact type, e.g. prd")
    surface.add_argument("--config", action="store_true", help="The central configuration")
    surface.add_argument("--all", action="store_true", help="Check every file in custom/")
    surface.add_argument("--list", action="store_true", help="List the customizable surfaces")
    parser.add_argument("--vault-root", "-p", help="Vault root (default: nearest folder above here with agf-method/)")
    parser.add_argument("--key", "-k", action="append", default=[], help="Dotted key to return (repeatable)")
    args = parser.parse_args(argv)

    vault = Path(args.vault_root).resolve() if args.vault_root else find_vault_root(Path.cwd())
    if vault is None or not (vault / "agf-method").is_dir():
        write_json({"error": "no agf-method/ folder found above the working directory: run agf-setup first"})
        return 1

    try:
        if args.list:
            write_json(surfaces(vault))
            return 0
        if args.all:
            report = check_all(vault)
            write_json(report)
            return 1 if report["problems"] else 0
        if args.config:
            values, problems = resolve_config(vault)
        elif args.skill:
            values, problems = resolve_surface("skill", vault, args.skill)
        else:
            values, problems = resolve_surface("artefact", vault, args.artefact)
    except ConfigError as error:
        write_json({"error": str(error)})
        return 1

    if args.key:
        values = {key: found for key in args.key if (found := extract_key(values, key)) is not _MISSING}
    write_json({"values": values, "problems": problems})
    return 1 if problems else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main())
