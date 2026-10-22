#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""The migration engine `setup.py` runs between two versions of the method (knowledge/scripts.md, row 4, D111).

A migration is a TOML file, `agf-method/migrations/<version>.toml`: a `[migration]` table (`version`, `summary`) and a
list of `[[op]]`, each one a closed kind with a postcondition.
An operation whose postcondition already holds does nothing, so a second run changes nothing; one that fails raises
`MigrationError` and `setup.py` stops the plan there, before the manifest copy.
The engine holds no judgement: it never decides what a value means.
A value it cannot map is written as read and the line is tagged `[hypothèse]`, the origin tag of the conventions.

The kinds: `replace-line`, `mkdir`, `move`, `add-frontmatter`, `set-frontmatter-value`, `list-files`, `split-blocks`,
`split-rows`, `narrow-table`, `cut-section`, `rewrite-citations` and `history-origin` (the parameters of each are in
`OPS`, in `migrations/0.8.0.toml` and in `migrations/0.9.1.toml`).
`setup.py` calls it: the plan shows each operation as it would run on a copy of the vault (`simulate`), `--apply` runs
them on the vault itself, and the manifest, which holds the installed version, is copied last.
"""

from __future__ import annotations

import re
import shutil
import sys
import tempfile
import tomllib
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

import vault as vl

HYPOTHESIS = "[hypothèse]"
NONE_VALUES = {"", "aucun", "aucune", "aucun.", "aucune.", "-", "—", "néant", "sans objet"}
ADR_ID_RE = re.compile(r"^adr-\d{3,}$")
SCREEN_RE = re.compile(r"sc-?(\d+)(?:\s+(?:à|a)\s+sc-?(\d+))?")
RANGE_RE = re.compile(r"(?<![\w-])sc-?\d+\s+(?:à|a)\s+sc-?\d+\b")
BARE_STATE_RE = re.compile(r"(?<![\w#-])st\d+\b")
JOURNEY_RE = re.compile(r"jrn-\d{3,}")
ADR_SECTIONS = ("Porte sur", "Empêche", "Règle", "Pourquoi", "Depuis", "Décidé par")
EXCEPTION_SECTIONS = ("Portée de l'exception", "Risque et parades", "À revoir avant le")
GAPS_HEADING = "Écarts"
GAPS_HEADER = "| adr | Composant | Plan de mise en conformité |\n|---|---|---|"
# Where a new section goes in the architecture: before the first of these headings that exists, else at the end.
GAPS_BEFORE = ("Reporté", "Questions ouvertes")


class MigrationError(Exception):
    """An operation could not reach its postcondition; the plan stops there."""


@dataclass
class OpResult:
    kind: str
    path: str
    changes: bool = False
    created: list[str] = field(default_factory=list)
    changed: list[str] = field(default_factory=list)
    hypotheses: list[dict[str, str]] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)


@dataclass
class Context:
    root: Path
    mover: Callable[[str, str], None] | None = None  # `git mv` aware move, given vault-relative paths
    screens: dict[int, str] = field(default_factory=dict)  # old number -> `sc-nnn`
    states: dict[str, str] = field(default_factory=dict)  # old `st4` -> `sc-006#st1`
    # the package being installed, where `value = "template"` reads a type's current version
    package: Path | None = None
    template_versions: dict[str, int] | None = None  # read from the package at the first use


# --- Files ---------------------------------------------------------------------------------------------------------


def rel(ctx: Context, path: Path) -> str:
    return path.relative_to(ctx.root).as_posix()


def read(path: Path) -> str | None:
    return vl.read_text(path) if path.is_file() else None


def write(ctx: Context, path: Path, text: str, result: OpResult, *, created: bool) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    vl.write_text(path, text if text.endswith("\n") else text + "\n")
    (result.created if created else result.changed).append(rel(ctx, path))
    result.changes = True


def tag(text: str) -> str:
    return f"{text} {HYPOTHESIS}"


def hypothesis(result: OpResult, path: str, text: str) -> None:
    result.hypotheses.append({"path": path, "text": text})


# --- Markdown reading ----------------------------------------------------------------------------------------------


def split_row(line: str) -> list[str]:
    """The cells of a table row, as written; a pipe inside backticks or escaped does not split."""
    body = line.strip()
    body = body.removeprefix("|")
    if body.endswith("|") and not body.endswith("\\|"):
        body = body[:-1]
    cells: list[str] = []
    current, ticks, i = "", False, 0
    while i < len(body):
        char = body[i]
        if char == "\\" and body[i + 1 : i + 2] == "|":
            current += "\\|"
            i += 2
            continue
        if char == "`":
            ticks = not ticks
        if char == "|" and not ticks:
            cells.append(current.strip())
            current = ""
        else:
            current += char
        i += 1
    cells.append(current.strip())
    return cells


def is_separator(cells: list[str]) -> bool:
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", c) for c in cells)


@dataclass
class Table:
    start: int  # index of the header line
    end: int  # index after the last row
    header: list[str]
    rows: list[list[str]]


def find_table(lines: list[str], heading: str) -> Table | None:
    """The first table of the `## heading` section: its header, its data rows and where it sits in `lines`."""
    section = vl.find_section(lines, heading)
    if section is None:
        return None
    i = section[0] + 1
    while i < section[1] and not lines[i].lstrip().startswith("|"):
        i += 1
    if i >= section[1]:
        return None
    start = i
    cells = [split_row(lines[start])]
    i += 1
    while i < section[1] and lines[i].lstrip().startswith("|"):
        cells.append(split_row(lines[i]))
        i += 1
    rows = [row for row in cells[1:] if not is_separator(row)]
    return Table(start, i, cells[0], rows)


def column(table: Table, *names: str) -> int | None:
    """The index of the first column whose header is one of `names`, compared without case, backticks or stars."""
    wanted = {n.casefold() for n in names}
    for i, name in enumerate(table.header):
        if name.strip("`* ").casefold() in wanted:
            return i
    return None


def cell(row: list[str], index: int | None) -> str:
    return row[index].strip() if index is not None and index < len(row) else ""


def plain(value: str) -> str:
    """A table cell without its spaces and the pair of backticks that wraps all of it."""
    return vl.table_cell(value)


def front_value(text: str, key: str) -> str | None:
    """A scalar of the frontmatter, read as written (the engine needs the status and the template version only)."""
    front, _ = vl.split_frontmatter(text)
    match = re.search(rf"^{re.escape(key)}:[ \t]*(.*)$", front or "", re.MULTILINE)
    return match.group(1).split(" #")[0].strip().strip("\"'") if match else None


def yaml_string(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def drop_section(lines: list[str], heading: str) -> list[str]:
    section = vl.find_section(lines, heading)
    if section is None:
        return lines
    return lines[: section[0]] + lines[section[1] :]


def tidy(lines: list[str]) -> str:
    """The lines as text with no blank line at the end and no run of three."""
    text = "\n".join(lines).rstrip("\n")
    return re.sub(r"\n{3,}", "\n\n", text) + "\n"


# --- The operations ------------------------------------------------------------------------------------------------


def op_replace_line(ctx: Context, spec: dict[str, Any]) -> OpResult:
    """A line equal to `from` becomes `to`, everything else in the file is left as it is."""
    result = OpResult("replace-line", spec["path"])
    path = ctx.root / spec["path"]
    text = read(path)
    if text is None:
        return result
    lines = text.split("\n")
    changed = [spec["to"] if line.strip() == spec["from"] else line for line in lines]
    if changed != lines:
        write(ctx, path, "\n".join(changed), result, created=False)
    return result


def op_mkdir(ctx: Context, spec: dict[str, Any]) -> OpResult:
    result = OpResult("mkdir", spec["path"])
    path = ctx.root / spec["path"]
    if not path.is_dir():
        path.mkdir(parents=True)
        result.changes = True
    return result


def op_move(ctx: Context, spec: dict[str, Any]) -> OpResult:
    """A file moves; nothing to do when it is gone from `from` (absent, or moved already)."""
    result = OpResult("move", spec["to"])
    source, target = ctx.root / spec["from"], ctx.root / spec["to"]
    if not source.is_file():
        return result
    if target.exists():
        raise MigrationError(f"{spec['from']} and {spec['to']} both exist: nothing was moved, decide which one stays")
    target.parent.mkdir(parents=True, exist_ok=True)
    if ctx.mover:
        ctx.mover(spec["from"], spec["to"])
    else:
        source.rename(target)
    result.changes = True
    result.created.append(spec["to"])
    return result


def targets(ctx: Context, spec: dict[str, Any]) -> list[str]:
    """The vault-relative paths an operation reads: its `file`, or every artefact file matching its `glob`, kept when
    the frontmatter `type` is `when-type` (if given)."""
    if "file" in spec:
        found = [spec["file"]]
    elif "glob" in spec:
        artefacts = set(vl.artefact_files(ctx.root))
        found = [rel(ctx, p) for p in sorted(ctx.root.glob(spec["glob"])) if p in artefacts]
    else:
        raise MigrationError(f"{spec['kind']}: the parameter 'file' or 'glob' is missing")
    wanted = spec.get("when-type")
    if wanted is None:
        return found
    return [path for path in found if front_value(read(ctx.root / path) or "", "type") == wanted]


def current_template(ctx: Context, kind: str | None) -> int | None:
    """The `template_version` the package gives the artefact type, None when it ships no such type."""
    if ctx.package is None:
        raise MigrationError('value "template" needs the package: the operation was run without it')
    if ctx.template_versions is None:
        ctx.template_versions = {
            name: version
            for name, artefact in vl.load_types(ctx.package).items()
            if isinstance(version := artefact.definition.get("template_version"), int)
        }
    return ctx.template_versions.get(kind or "")


def op_add_frontmatter(ctx: Context, spec: dict[str, Any]) -> OpResult:
    """`key: value` is in the frontmatter of the `file`, or of every file of the `glob` (of the type `when-type`).

    A number already there is raised, never lowered; `value = "template"` is the package's current template version of
    the file's type. Any other value is written only when the key is absent, so a list already there is never cut."""
    result = OpResult("add-frontmatter", spec.get("file") or spec.get("glob", ""))
    key = spec["key"]
    for relative in targets(ctx, spec):
        path = ctx.root / relative
        text = read(path)
        if text is None or not text.startswith("---\n"):
            continue
        front, body = vl.split_frontmatter(text)
        value = spec["value"]
        if value == "template":
            value = current_template(ctx, front_value(text, "type"))
            if value is None:
                continue
        lines = (front or "").split("\n")
        wanted = f"{key}: {value}"
        for i, line in enumerate(lines):
            if re.match(rf"^{re.escape(key)}:", line):
                current = line.partition(":")[2].strip()
                if current == str(value) or not isinstance(value, int):
                    break
                if current.isdigit() and int(current) > value:
                    break
                lines[i] = wanted
                write(ctx, path, f"---\n{chr(10).join(lines)}\n---\n{body}", result, created=False)
                break
        else:
            lines.append(wanted)
            write(ctx, path, f"---\n{chr(10).join(lines)}\n---\n{body}", result, created=False)
    return result


def op_set_frontmatter_value(ctx: Context, spec: dict[str, Any]) -> OpResult:
    """`key: from` becomes `key: to` in the frontmatter of every file of the `glob` (of the type `when-type`)."""
    result = OpResult("set-frontmatter-value", spec["glob"])
    key, old, new = spec["key"], spec["from"], spec["to"]
    for relative in targets(ctx, spec):
        path = ctx.root / relative
        text = read(path)
        if text is None or front_value(text, key) != old:
            continue
        front, body = vl.split_frontmatter(text)
        lines = [
            f"{key}: {new}" if re.match(rf"^{re.escape(key)}:", line) else line for line in (front or "").split("\n")
        ]
        write(ctx, path, f"---\n{chr(10).join(lines)}\n---\n{body}", result, created=False)
    return result


def op_list_files(ctx: Context, spec: dict[str, Any]) -> OpResult:
    """Changes nothing: one note per file of the `glob` (of the type `when-type`), « <path> : <note> », for the user to read."""
    result = OpResult("list-files", spec["glob"])
    result.notes.extend(f"{path} : {spec['note']}" for path in targets(ctx, spec))
    return result


def op_cut_section(ctx: Context, spec: dict[str, Any]) -> OpResult:
    """The `## heading` section is gone from the file."""
    result = OpResult("cut-section", spec["file"])
    path = ctx.root / spec["file"]
    text = read(path)
    if text is None:
        return result
    lines = text.split("\n")
    kept = drop_section(lines, spec["heading"])
    if kept != lines:
        write(ctx, path, tidy(kept), result, created=False)
    return result


def op_narrow_table(ctx: Context, spec: dict[str, Any]) -> OpResult:
    """The first table of the section keeps the columns named in `keep`, in that order."""
    result = OpResult("narrow-table", spec["file"])
    path = ctx.root / spec["file"]
    text = read(path)
    if text is None:
        return result
    lines = text.split("\n")
    table = find_table(lines, spec["heading"])
    keep = spec["keep"]
    if table is None or [h.strip("`* ").casefold() for h in table.header] == [k.casefold() for k in keep]:
        return result
    indexes = [column(table, k) for k in keep]
    if any(i is None for i in indexes):
        raise MigrationError(f"{spec['file']}: the table of « {spec['heading']} » has no column {', '.join(keep)}")
    rebuilt = [
        "| " + " | ".join(keep) + " |",
        "|" + "---|" * len(keep),
        *["| " + " | ".join(cell(row, i) for i in indexes) + " |" for row in table.rows],
    ]
    write(ctx, path, tidy(lines[: table.start] + rebuilt + lines[table.end :]), result, created=False)
    return result


# ADR blocks ---------------------------------------------------------------------------------------------------


@dataclass
class Block:
    id: str
    title: str
    fields: dict[str, str]


def parse_blocks(lines: list[str], pattern: re.Pattern[str]) -> tuple[list[Block], list[str]]:
    """The blocks of a section (a heading line, then `- **Label :** value` bullets) and the lines before the first one."""
    blocks: list[Block] = []
    before: list[str] = []
    current: Block | None = None
    label = ""
    for line in lines:
        head = pattern.match(line)
        if head:
            current = Block(head.group("id"), head.group("title").strip(), {})
            blocks.append(current)
            label = ""
        elif current is None:
            before.append(line)
        elif field_match := vl.ADR_FIELD_RE.match(line):
            label = field_match.group(1)
            current.fields[label] = field_match.group(2).strip()
        elif label and line.strip():
            current.fields[label] += "\n" + line.rstrip()
    return blocks, before


def diagram_of(lines: list[str]) -> list[str]:
    """The first fenced mermaid block of the lines, fences included, else nothing."""
    for i, line in enumerate(lines):
        if line.strip().startswith("```mermaid"):
            for j in range(i + 1, len(lines)):
                if lines[j].strip() == "```":
                    return lines[i : j + 1]
    return []


def move_diagram(lines: list[str], diagram: list[str], target: str, source: str) -> tuple[list[str], bool]:
    """The diagram of the `## source` section added at the end of the `## target` section, unless the file holds it
    elsewhere; the section is made if absent.

    Returns the lines and whether the diagram was left out because the section already has another one."""
    if not diagram or "\n".join(diagram) in "\n".join(drop_section(lines, source)):
        return lines, False
    section = vl.find_section(lines, target)
    if section is not None and any(line.strip().startswith("```mermaid") for line in lines[section[0] : section[1]]):
        return lines, True
    if section is None:
        decisions = vl.find_section(lines, vl.DECISIONS_HEADING)
        at = decisions[0] if decisions else len(lines)
        return [*lines[:at], f"## {target}", "", *diagram, "", *lines[at:]], False
    end = section[1]
    while end > section[0] + 1 and not lines[end - 1].strip():
        end -= 1
    return [*lines[:end], "", *diagram, "", *lines[section[1] :]], False


def supersedes_of(value: str) -> tuple[str | None, bool]:
    """(the adr named, whether the value is one) for a `Remplace` value: `adr-014`, or none, or prose."""
    text = value.strip().strip("`").rstrip(".").strip().casefold()
    if ADR_ID_RE.match(text):
        return text, True
    return None, text in NONE_VALUES


def is_none(value: str) -> bool:
    """True for « aucun » and « aucune » alone; a remark after it is text the engine cannot read, so the row is kept."""
    return value.strip().strip("`").casefold().rstrip(".") in NONE_VALUES


def gap_rows(lines: list[str]) -> set[str]:
    table = find_table(lines, GAPS_HEADING)
    return {plain(row[0]) for row in table.rows} if table else set()


def add_gap_rows(lines: list[str], rows: list[str]) -> list[str]:
    """The rows added to the `## Écarts` table (made before `## Reporté`, or at the end, when absent)."""
    table = find_table(lines, GAPS_HEADING)
    if table:
        return [*lines[: table.end], *rows, *lines[table.end :]]
    block = ["## " + GAPS_HEADING, "", *GAPS_HEADER.split("\n"), *rows, ""]
    for heading in GAPS_BEFORE:
        section = vl.find_section(lines, heading)
        if section:
            return [*lines[: section[0]], *block, *lines[section[0] :]]
    return [*lines, "", *block]


def adr_file(ctx: Context, spec: dict[str, Any], block: Block, status: str, result: OpResult) -> str:
    kind_raw = block.fields.get("Type", "")
    kind = plain(kind_raw).casefold()
    path = spec["target"].format(id=block.id, slug=vl.slugify(block.title))
    notes = ""
    if kind not in ("decision", "exception"):
        kind = plain(kind_raw) or "decision"
        notes = f" # {HYPOTHESIS} Type lu : « {kind_raw} »" if kind_raw else f" # {HYPOTHESIS} Type absent"
        hypothesis(result, path, f"kind: {kind}{notes}")
    replaced, understood = supersedes_of(block.fields.get("Remplace", ""))
    supersedes = replaced or "null"
    replaces_note = ""
    if replaced is None and not understood:
        quoted = block.fields["Remplace"].replace("\n", " ")
        replaces_note = f" # {HYPOTHESIS} Remplace lu : « {quoted} »"
        hypothesis(result, path, f"supersedes: null{replaces_note}")
    sections = list(ADR_SECTIONS) + (list(EXCEPTION_SECTIONS) if kind == "exception" else [])
    body = "".join(f"## {name}\n\n{block.fields[name]}\n\n" for name in sections if block.fields.get(name))
    return (
        f"---\nid: {block.id}\ntype: adr\ntitle: {yaml_string(block.title)}\nstatus: {status}\n"
        f"template_version: 1\nkind: {kind}{notes}\nsupersedes: {supersedes}{replaces_note}\n---\n\n"
        f"# {block.id} · {block.title}\n\n{body}"
    ).rstrip("\n") + "\n"


def op_split_blocks(ctx: Context, spec: dict[str, Any]) -> OpResult:
    """Each block of a section becomes a file of its own; an existing file is left as it is (type `adr`)."""
    result = OpResult("split-blocks", spec["target"].rsplit("/", 1)[0])
    path = ctx.root / spec["source"]
    text = read(path)
    if text is None:
        return result
    lines = text.split("\n")
    section = vl.find_section(lines, spec["heading"])
    if section is None:
        return result
    pattern = re.compile(spec["block"])
    blocks, before = parse_blocks(lines[section[0] + 1 : section[1]], pattern)
    folder = ctx.root / spec["target"].rsplit("/", 1)[0]
    replaced = {}
    for block in blocks:
        named, _ = supersedes_of(block.fields.get("Remplace", ""))
        if named:
            replaced[named] = block.id
    for block in blocks:
        existing = sorted(folder.glob(f"{block.id}-*.md")) if folder.is_dir() else []
        if existing:
            continue
        status = "superseded" if block.id in replaced else spec.get("status", "accepted")
        target = ctx.root / spec["target"].format(id=block.id, slug=vl.slugify(block.title))
        write(ctx, target, adr_file(ctx, spec, block, status, result), result, created=True)
    dropped = [line for line in before if line.strip()]
    diagram = diagram_of(before)
    if diagram:
        dropped = [line for line in dropped if line not in diagram]
    changed, left_out = move_diagram(lines, diagram, spec["diagram_to"], spec["heading"])
    if left_out:
        result.notes.append(f"the dependency diagram is not moved: « {spec['diagram_to']} » already holds a diagram")
    wanted = [b for b in blocks if b.fields.get("Pas encore respectée par") is not None]
    rows = []
    have = gap_rows(changed)
    for block in wanted:
        value = block.fields["Pas encore respectée par"].replace("\n", " ").strip()
        if block.id in have:
            continue
        if is_none(value):
            continue
        rows.append(f"| `{block.id}` | {value.replace('|', chr(92) + '|')} | |")
    if rows:
        changed = add_gap_rows(changed, rows)
    if changed != lines:
        write(ctx, path, tidy(changed), result, created=False)
    if dropped and result.created:
        result.notes.append(f"{len(dropped)} lines of the « {spec['heading']} » introduction are dropped")
    return result


# Repositories and screens ----------------------------------------------------------------------------------------


def repository_file(name: str, role: str, content: str, result: OpResult, path: str) -> str:
    if name.endswith("-acceptance"):
        kind, note = "acceptance", f" # {HYPOTHESIS} lu du nom : « {name} »"
    elif role:
        kind, note = yaml_string(role), f" # {HYPOTHESIS} Rôle lu : « {role} »"
    else:
        kind, note = "null", ""
    if note:
        hypothesis(result, path, f"kind: {kind}{note}")
    body = f"## Contenu\n\n{content}\n" if content else ""
    return (
        f"---\nid: {name}\ntype: repository\ntitle: {yaml_string(name)}\nstatus: active\ntemplate_version: 1\n"
        f"kind: {kind}{note}\n---\n\n# {name} · {name}\n\n{body}"
    ).rstrip("\n") + "\n"


def split_repositories(ctx: Context, spec: dict[str, Any], table: Table, result: OpResult) -> None:
    name_i, role_i, content_i = column(table, "Repository"), column(table, "Rôle"), column(table, "Contenu")
    if name_i is None:
        raise MigrationError(f"{spec['source']}: the table of « {spec['table']} » has no Repository column")
    for row in table.rows:
        name = plain(cell(row, name_i))
        if not name:
            continue
        if not re.fullmatch(r"[A-Za-z0-9][\w.-]*", name):
            result.notes.append(f"« {name} » is not a repository name, no file written")
            continue
        target = ctx.root / spec["target"].format(id=name)
        if target.exists():
            continue
        relative = rel(ctx, target)
        text = repository_file(name, plain(cell(row, role_i)), cell(row, content_i), result, relative)
        write(ctx, target, text, result, created=True)


def screens_of(table: Table) -> list[tuple[int, list[str]]]:
    id_i = column(table, "ID")
    found = []
    for row in table.rows:
        match = re.fullmatch(r"sc-?(\d+)", plain(cell(row, id_i)))
        if match:
            found.append((int(match.group(1)), row))
    return found


def screens_in(value: str, known: list[int], names: dict[str, int]) -> list[int]:
    """The old screen numbers a cell names: `sc2`, `sc2, sc3`, `sc5 à sc9`, or the screens' names (`Factures, Devis`)."""
    numbers: list[int] = []
    for match in SCREEN_RE.finditer(value):
        low = int(match.group(1))
        high = int(match.group(2)) if match.group(2) else low
        numbers += [n for n in range(low, high + 1) if n in known]
    if not numbers:
        for part in re.split(r"\s*(?:,|;| et )\s*", value):
            found = names.get(plain(part).casefold())
            if found is not None:
                numbers.append(found)
    return list(dict.fromkeys(numbers))


def screen_name(n: int) -> str:
    return f"sc-{n:03d}"


def screen_file(
    name: str,
    title: str,
    status: str,
    journeys: list[str],
    role: str,
    access: str,
    states: list[list[str]],
    testids: list[list[str]],
) -> str:
    head = (
        f"---\nid: {name}\ntype: screen\ntitle: {yaml_string(title)}\nstatus: {status}\ntemplate_version: 1\n"
        f"journeys: [{', '.join(journeys)}]\nprototype: null\n---\n\n# {name} · {title}\n"
    )
    parts = [head]
    if role:
        parts.append(f"## Rôle\n\n{role}\n")
    if access:
        parts.append(f"## Accès depuis\n\n{access}\n")
    if states:
        rows = "\n".join(f"| {' | '.join(row)} |" for row in states)
        parts.append(f"## États\n\n| ID | État | Traitement |\n|---|---|---|\n{rows}\n")
    if testids:
        rows = "\n".join(f"| {' | '.join(row)} |" for row in testids)
        parts.append(f"## Éléments et identifiants de test\n\n| Élément | data-testid |\n|---|---|\n{rows}\n")
    return "\n".join(parts)


def split_screens(
    ctx: Context, spec: dict[str, Any], lines: list[str], table: Table, status: str, result: OpResult
) -> None:
    screens = screens_of(table)
    known = [n for n, _ in screens]
    title_i, access_i = column(table, "Écran"), column(table, "Accès depuis")
    role_i, journeys_i = column(table, "Rôle"), column(table, "Journeys", "Parcours")
    names = {plain(cell(row, title_i)).casefold(): n for n, row in screens}
    where = {}
    for n, row in screens:
        ctx.screens[n] = screen_name(n)
        where[n] = spec["target"].format(id=screen_name(n), slug=vl.slugify(plain(cell(row, title_i))))
    states: dict[int, list[list[str]]] = {n: [] for n in known}
    state_table = find_table(lines, spec["states"])
    if state_table and known:
        id_i, screen_i = column(state_table, "ID"), column(state_table, "Écran")
        label_i, treatment_i = column(state_table, "État"), column(state_table, "Traitement")
        for row in state_table.rows:
            old = plain(cell(row, id_i))
            named = screens_in(cell(row, screen_i), known, names)
            first = named[0] if named else known[0]
            local = f"st{len(states[first]) + 1}"
            ctx.states[old] = f"{screen_name(first)}#{local}"
            treatment = cell(row, treatment_i)
            if len(named) != 1:
                origin = ", ".join(screen_name(x) for x in named) or cell(row, screen_i)
                treatment = f"{treatment} (écrans d'origine : {origin}) {HYPOTHESIS}"
                hypothesis(
                    result, where[first], f"{old}: placed on {screen_name(first)}, from « {cell(row, screen_i)} »"
                )
            states[first].append([local, cell(row, label_i), treatment])
    testids: dict[int, list[list[str]]] = {n: [] for n in known}
    testid_table = find_table(lines, spec["testids"])
    if testid_table and known:
        screen_i, element_i = column(testid_table, "Écran"), column(testid_table, "Élément")
        testid_i = column(testid_table, "data-testid")
        for row in testid_table.rows:
            named = screens_in(cell(row, screen_i), known, names)
            first = named[0] if named else known[0]
            element = cell(row, element_i)
            if len(named) != 1:
                element = f"{element} {HYPOTHESIS}"
                hypothesis(result, where[first], f"test id {cell(row, testid_i)}: placed on {screen_name(first)}")
            testids[first].append([element, cell(row, testid_i)])
    folder = ctx.root / spec["target"].rsplit("/", 1)[0]
    for n, row in screens:
        title = plain(cell(row, title_i))
        existing = sorted(folder.glob(f"{screen_name(n)}-*.md")) if folder.is_dir() else []
        if existing:
            continue
        journeys = list(dict.fromkeys(JOURNEY_RE.findall(cell(row, journeys_i))))
        text = screen_file(
            screen_name(n), title, status, journeys, cell(row, role_i), cell(row, access_i), states[n], testids[n]
        )
        target = ctx.root / spec["target"].format(id=screen_name(n), slug=vl.slugify(title))
        write(ctx, target, text, result, created=True)


def op_split_rows(ctx: Context, spec: dict[str, Any]) -> OpResult:
    """Each row of a table becomes a file of its own (type `repository`, or `screen` with the rows that name it)."""
    result = OpResult("split-rows", spec["target"].rsplit("/", 1)[0])
    path = ctx.root / spec["source"]
    text = read(path)
    if text is None:
        return result
    lines = text.split("\n")
    table = find_table(lines, spec["table"])
    if table is None:
        return result
    if spec["type"] == "repository":
        split_repositories(ctx, spec, table, result)
    else:
        status = "active" if front_value(text, "status") == "active" else "draft"
        split_screens(ctx, spec, lines, table, status, result)
    return result


# Citations ----------------------------------------------------------------------------------------------------


def op_rewrite_citations(ctx: Context, spec: dict[str, Any]) -> OpResult:
    """`sc<n>`, `experience#sc<n>`, `experience#st<n>` and the old file names become the new forms, in `scope` only."""
    result = OpResult("rewrite-citations", ", ".join(spec["scope"]))
    unmapped: set[str] = set()
    left: list[str] = []

    def state(match: re.Match[str]) -> str:
        new = ctx.states.get(f"st{match.group(1)}")
        if new is None:
            unmapped.add(match.group(0))
        return new or match.group(0)

    for folder in spec["scope"]:
        for path in sorted((ctx.root / folder).rglob("*.md")):
            text = read(path)
            if text is None:
                continue
            for found in RANGE_RE.finditer(text):
                left.append(
                    f"{path.relative_to(ctx.root).as_posix()}: « {found.group(0)} » (a range names only its ends)"
                )
            for found in BARE_STATE_RE.finditer(text):
                left.append(f"{path.relative_to(ctx.root).as_posix()}: « {found.group(0)} » (a bare state number)")
            new = re.sub(r"(?<![\w-])experience#st(\d+)\b", state, text)
            new = re.sub(r"(?<![\w-])experience#sc(\d+)\b", lambda m: screen_name(int(m.group(1))), new)
            for old_name, new_name in spec.get("files", []):
                new = new.replace(old_name, new_name)
            new = re.sub(r"(?<![\w-])sc(\d+)\b", lambda m: screen_name(int(m.group(1))), new)
            if new != text:
                write(ctx, path, new, result, created=False)
    if unmapped:
        result.notes.append(f"{len(unmapped)} state citations name no state of the experience, left as they are")
    if left:
        result.notes.append(
            "old numbering the engine could not map, to reword by hand: " + "; ".join(dict.fromkeys(left))
        )
    return result


# The shared history ---------------------------------------------------------------------------------------------


OLD_ORIGIN_RE = re.compile(r"^Origine : (\S+) · (\S+)$")


def replacements_of(root: Path) -> dict[str, str]:
    """`<artefact>#d<n>` that a later decision names in `Remplace`, to the ref of that decision (any file, history too)."""
    found: dict[str, str] = {}
    vault = vl.Vault(root)
    sources = [(a.id or "", a.text) for a in vault.artefacts]
    sources += [(name, vl.read_text(vl.history_path(root, name))) for name in vl.history_names(root)]
    for ident, text in sources:
        for entry in vl.decisions_of(text):
            replaced = entry.fields.get("Remplace", "")
            if replaced and not entry.malformed:
                found.setdefault(replaced, f"{ident}#{entry.id}")
    return found


def op_history_origin(ctx: Context, spec: dict[str, Any]) -> OpResult:
    """Every history entry carries `Origine : <id> · <reason> · <date> · <role> · r<n>`, and a replaced decision the
    `Remplacée par` that replaced it when the vault says which (G-146).

    A line from before has no move date and no role, written `-`: the move was not recorded. Nothing to do on a line
    already in the new form, so a second run changes nothing."""
    result = OpResult("history-origin", vl.HISTORY_FOLDER)
    replaced_by = replacements_of(ctx.root)
    for name in vl.history_names(ctx.root):
        path = vl.history_path(ctx.root, name)
        text = vl.read_text(path)
        lines = text.split("\n")
        entries = vl.decisions_of(text) + vl.questions_of(text)
        seen: dict[str, int] = {}
        edits: list[tuple[int, int, list[str]]] = []  # (origin line index, block end index, new lines), file order
        for entry in sorted(entries, key=lambda e: e.line):
            seen[entry.id] = seen.get(entry.id, 0) + 1
            at = entry.line - 2
            old = OLD_ORIGIN_RE.match(lines[at]) if at >= 0 else None
            if old is None or entry.malformed:
                continue
            block = lines[entry.line - 1 : entry.end - 1]
            ref = replaced_by.get(f"{old.group(1)}#{entry.id}")
            if old.group(2) == "replaced" and ref and "Remplacée par" not in entry.fields:
                block = [*block, f"  - Remplacée par : {ref}"]
            edits.append(
                (at, entry.end - 1, [vl.origin_line(old.group(1), old.group(2), "", "", seen[entry.id]), *block])
            )
        if not edits:
            continue
        for at, end, new in reversed(edits):
            lines[at:end] = new
        write(ctx, path, "\n".join(lines), result, created=False)
    return result


OPS: dict[str, Callable[[Context, dict[str, Any]], OpResult]] = {
    "replace-line": op_replace_line,
    "mkdir": op_mkdir,
    "move": op_move,
    "add-frontmatter": op_add_frontmatter,
    "set-frontmatter-value": op_set_frontmatter_value,
    "list-files": op_list_files,
    "split-blocks": op_split_blocks,
    "split-rows": op_split_rows,
    "narrow-table": op_narrow_table,
    "cut-section": op_cut_section,
    "rewrite-citations": op_rewrite_citations,
    "history-origin": op_history_origin,
}


# --- The files and the runs ----------------------------------------------------------------------------------------


def parse_version(text: str) -> tuple[int, ...] | None:
    match = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", text.strip())
    return tuple(int(x) for x in match.groups()) if match else None


def load_migrations(package: Path) -> list[dict[str, Any]]:
    """Every migration the package ships, by version: `{"version", "summary", "ops", "file"}`. Raises on a bad file."""
    folder = package / "agf-method" / "migrations"
    found = []
    for path in sorted(folder.glob("*.toml")) if folder.is_dir() else []:
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
        except (OSError, tomllib.TOMLDecodeError) as error:
            raise MigrationError(f"{path.name} cannot be read: {error}") from error
        head = data.get("migration", {})
        version = str(head.get("version", ""))
        if version != path.stem or parse_version(version) is None:
            raise MigrationError(f"{path.name}: [migration] version must be {path.stem}")
        ops = data.get("op", [])
        for number, op in enumerate(ops, 1):
            if op.get("kind") not in OPS:
                raise MigrationError(f"{path.name}, op {number}: unknown kind {op.get('kind')!r}")
        found.append({"version": version, "summary": list(head.get("summary", [])), "ops": ops, "file": path.name})
    return sorted(found, key=lambda m: parse_version(m["version"]) or ())


def pending(package: Path, installed: str | None, target: str | None) -> list[dict[str, Any]]:
    """The migrations above the installed version and up to the package's, in version order; none on a fresh install."""
    low, high = parse_version(installed or ""), parse_version(target or "")
    if low is None or high is None:
        return []
    return [m for m in load_migrations(package) if low < (parse_version(m["version"]) or ()) <= high]


def run_op(ctx: Context, spec: dict[str, Any]) -> OpResult:
    try:
        return OPS[spec["kind"]](ctx, spec)
    except KeyError as error:
        raise MigrationError(f"{spec['kind']}: the parameter {error} is missing") from error
    except (OSError, vl.VaultError) as error:
        raise MigrationError(f"{spec['kind']}: {error}") from error


def simulate(
    vault: Path, migrations: list[dict[str, Any]], renames: list[tuple[str, str]], package: Path | None = None
) -> list[list[OpResult]]:
    """What each operation would do, run on a copy of the vault's two folders and `.gitignore`; the vault is untouched."""
    with tempfile.TemporaryDirectory(prefix="agf-migration-") as scratch:
        copy = Path(scratch)
        for name in (*vl.VAULT_FOLDERS, ".gitignore"):
            source = vault / name
            if source.is_dir():
                shutil.copytree(source, copy / name)
            elif source.is_file():
                shutil.copyfile(source, copy / name)
        for old, new in renames:
            if (copy / old).is_file():
                (copy / old).rename(copy / new)
        ctx = Context(copy, package=package)
        results = []
        for migration in migrations:
            results.append([run_op(ctx, spec) for spec in migration["ops"]])
        return results
