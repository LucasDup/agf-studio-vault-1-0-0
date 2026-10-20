#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Strict TOML loading and the schema-driven merge of an override onto shipped defaults.

Forked from BMAD's config_utils.py (knowledge/scripts.md, row 1): `load_toml` is kept, and `structural_merge`
applies the rule each attribute declares in the shipped schemas (`replace`, `append`, `locked`) instead of
the rule BMAD infers from the value's shape.
"""

from __future__ import annotations

import glob
import tomllib
from pathlib import Path
from typing import Any

MERGE_RULES = ("replace", "append", "locked")


class ConfigError(ValueError):
    """Raised when a configuration layer cannot be used safely."""


def load_toml(path: Path, *, required: bool = False) -> dict[str, Any]:
    """Load a TOML table, allowing absence only for optional layers."""
    if not path.exists():
        if required:
            raise ConfigError(f"required TOML file not found: {path}")
        return {}
    if not path.is_file():
        raise ConfigError(f"TOML layer is not a file: {path}")
    try:
        with path.open("rb") as stream:
            parsed = tomllib.load(stream)
    except tomllib.TOMLDecodeError as error:
        raise ConfigError(f"failed to parse {path}: {error}") from error
    except OSError as error:
        raise ConfigError(f"failed to read {path}: {error}") from error
    return parsed


def structural_merge(base: dict[str, Any], override: dict[str, Any], attributes: dict[str, Any]) -> dict[str, Any]:
    """Merge an override table onto a defaults table, key by key, by the rule of each key's schema entry.

    `replace`: the override wins. `append`: the override's items follow the shipped ones.
    `locked`, or a key with no schema entry: refused, never half-applied.
    """
    result = dict(base)
    for key, value in override.items():
        entry = attributes.get(key)
        if entry is None:
            raise ConfigError(f"`{key}` has no entry in the schema")
        rule = entry["merge"]
        if rule not in MERGE_RULES:
            raise ConfigError(f"`{key}` declares an unknown merge rule `{rule}`")
        if rule == "locked":
            raise ConfigError(f"`{key}` is locked: only the package defines it")
        if rule == "append":
            shipped = base.get(key, [])
            if not isinstance(shipped, list) or not isinstance(value, list):
                raise ConfigError(f"`{key}` is merged by append and must be an array")
            result[key] = list(shipped) + list(value)
        else:
            result[key] = value
    return result


# ---------------------------------------------------------------------------------------------------------------
# Checks: every invalid override is reported as {file, key, reason, fix}, never half-applied (REQ-02.13).
# ---------------------------------------------------------------------------------------------------------------

TYPE_CHECKS = {
    "string": lambda v: isinstance(v, str),
    "boolean": lambda v: isinstance(v, bool),
    "array of strings": lambda v: isinstance(v, list) and all(isinstance(i, str) for i in v),
    "array of tables": lambda v: isinstance(v, list) and all(isinstance(i, dict) for i in v),
    "table of arrays of strings": lambda v: (
        isinstance(v, dict) and all(isinstance(a, list) and all(isinstance(i, str) for i in a) for a in v.values())
    ),
}


def problem(file: str, key: str, reason: str, fix: str) -> dict[str, str]:
    return {"file": file, "key": key, "reason": reason, "fix": fix}


def _type_name(value: Any) -> str:
    return type(value).__name__


def file_reference_problems(file: str, key: str, entries: list[Any], vault: Path) -> list[dict[str, str]]:
    """`file:` entries (globs included) must match at least one file; `{project-root}` is the vault."""
    problems = []
    for index, entry in enumerate(entries):
        if not isinstance(entry, str) or not entry.startswith("file:"):
            continue
        pattern = entry[len("file:") :].strip().replace("{project-root}", vault.as_posix())
        anchored = Path(pattern) if Path(pattern).is_absolute() else vault / pattern
        if not glob.glob(str(anchored), recursive=True):
            problems.append(
                problem(
                    file,
                    f"{key}[{index}]",
                    f"the file reference `{entry}` matches no file",
                    "fix the path or the glob, or remove the entry",
                )
            )
    return problems


def _item_problems(
    file: str, key: str, items: list[Any], fields: dict[str, Any], shipped_items: list[Any]
) -> list[dict[str, str]]:
    problems = []
    taken = {item["code"] for item in shipped_items if isinstance(item, dict) and isinstance(item.get("code"), str)}
    for index, item in enumerate(items):
        where = f"{key}[{index}]"
        for name, value in item.items():
            if name not in fields:
                problems.append(
                    problem(file, f"{where}.{name}", f"`{name}` is not a field of {key} items", "remove the field")
                )
            elif not isinstance(value, str):
                problems.append(
                    problem(
                        file,
                        f"{where}.{name}",
                        f"`{name}` must be a string, got {_type_name(value)}",
                        "write the value as a string",
                    )
                )
        if "skill" in fields and "prompt" in fields and ("skill" in item) == ("prompt" in item):
            problems.append(
                problem(file, where, "an item needs exactly one of `skill` or `prompt`", "keep only one of them")
            )
        code = item.get("code")
        if "code" in fields:
            if not isinstance(code, str) or not code:
                if "code" not in item:
                    problems.append(problem(file, where, "an item needs a `code`", "add a new, unique `code`"))
            elif code in taken:
                problems.append(
                    problem(
                        file,
                        f"{where}.code",
                        f"the code `{code}` is already used in this menu: a shipped item cannot be replaced",
                        "choose a new code",
                    )
                )
            else:
                taken.add(code)
    return problems


def check_table(
    file: str,
    prefix: str,
    table: dict[str, Any],
    schema: dict[str, Any],
    offered: dict[str, Any],
    vault: Path,
) -> list[dict[str, str]]:
    """Check one override table (`[workflow]`, `[agent]`, `[artefacts.<type>]`) against its schema.

    `offered` is the shipped defaults table: the attributes it holds are the ones the skill offers.
    """
    problems = []
    attributes = schema["attributes"]
    for key, value in table.items():
        path = f"{prefix}.{key}"
        if key in schema.get("dropped", []):
            problems.append(problem(file, path, "dropped in agf-method", "remove the key"))
        elif key in schema.get("deferred", []):
            problems.append(problem(file, path, "deferred: not available in this version", "remove the key"))
        elif key not in attributes:
            problems.append(problem(file, path, "unknown key", "check the spelling, or remove the key"))
        elif attributes[key]["merge"] == "locked":
            problems.append(problem(file, path, "locked: only the package defines it", "remove the key"))
        elif key not in offered:
            problems.append(problem(file, path, "this skill does not offer this attribute", "remove the key"))
        else:
            problems += _value_problems(file, path, key, value, attributes[key], offered[key], vault)
    return problems


def _value_problems(
    file: str, path: str, key: str, value: Any, entry: dict[str, Any], shipped: Any, vault: Path
) -> list[dict[str, str]]:
    expected = entry["type"]
    if not TYPE_CHECKS[expected](value):
        return [
            problem(
                file,
                path,
                f"wrong type: expected {expected}, got {_type_name(value)}",
                f"write the value as {expected}",
            )
        ]
    if expected == "array of tables" and "fields" in entry:
        return _item_problems(file, path, value, entry["fields"], shipped if isinstance(shipped, list) else [])
    if expected == "array of strings":
        return file_reference_problems(file, path, value, vault)
    return []


def check_config(file: str, table: dict[str, Any], schema: dict[str, Any]) -> list[dict[str, str]]:
    """Check agf-method/config.toml against schemas/config.toml: unknown keys, missing answers, types, values."""
    problems = []
    attributes = schema["attributes"]
    for key, entry in attributes.items():
        if entry.get("required") and key not in table:
            problems.append(problem(file, key, "missing answer", "run agf-setup, which asks for it"))
    for key, value in table.items():
        entry = attributes.get(key)
        if entry is None:
            problems.append(problem(file, key, "unknown key", "check the spelling, or remove the key"))
            continue
        if not TYPE_CHECKS[entry["type"]](value):
            problems.append(
                problem(file, key, f"wrong type: expected {entry['type']}, got {_type_name(value)}", "fix the value")
            )
            continue
        if "values" in entry and value not in entry["values"]:
            allowed = ", ".join(entry["values"])
            problems.append(problem(file, key, f"`{value}` is not allowed", f"use one of: {allowed}"))
        if entry["type"] == "array of tables" and "fields" in entry:
            problems += _config_items(file, key, value, entry["fields"])
    return problems


def _config_items(file: str, key: str, items: list[Any], fields: dict[str, Any]) -> list[dict[str, str]]:
    problems = []
    for index, item in enumerate(items):
        where = f"{key}[{index}]"
        for name in item:
            if name not in fields:
                problems.append(problem(file, f"{where}.{name}", "unknown key", "remove the key"))
        for name, field in fields.items():
            if field.get("required") and name not in item:
                problems.append(problem(file, f"{where}.{name}", "missing answer", "run agf-setup, which asks for it"))
            elif name in item and not TYPE_CHECKS[field["type"]](item[name]):
                problems.append(problem(file, f"{where}.{name}", f"expected {field['type']}", "fix the value"))
    return problems
