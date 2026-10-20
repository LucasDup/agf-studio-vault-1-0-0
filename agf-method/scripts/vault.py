#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""La lecture unique du vault (knowledge/scripts.md, « Shared module »).

Module sans commande, importé par ids.py, entries.py, transition.py et, plus tard, check.py et links.py :
les types d'artefact, le frontmatter, les identifiants, les liens, les entrées de décisions et de questions
et les marqueurs de conflit sont lus d'une seule façon, pour que deux scripts ne puissent pas être en désaccord.
"""

from __future__ import annotations

import io
import json
import os
import re
import sys
import tomllib
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True

VAULT_FOLDERS = ("product-knowledge", "product-delivery")
HISTORY_FOLDER = "product-delivery/history"
INBOX_FOLDER = "inbox"
DECISIONS_HEADING = "Décisions"
QUESTIONS_HEADING = "Questions ouvertes"
QUESTION_STATES = ("open", "answered", "dropped", "moved")
SLUG_AROUND = 50

NUMBERED = r"(?:opp|kpi|req|jrn|ftr|sty|spk|bug|adr)-\d{3,}"
CAPABILITY = r"cap-[a-z][a-z0-9]*(?:-[a-z0-9]+)*"
ENTRY = r"(?:d|q|ac|sc|st|cp|s)\d+"
LINK_RE = re.compile(
    rf"(?<![\w/#:.-])(?:(?P<id>{NUMBERED}|{CAPABILITY})(?:#(?P<entry>{ENTRY}))?|(?P<doc>prd|architecture|design|experience)#(?P<docentry>{ENTRY}))(?![\w])"
)
ID_RE = re.compile(rf"^(?:{NUMBERED}|{CAPABILITY})$")
CONFLICT_RE = re.compile(r"^(?:<{7}(?: .*)?|={7}|>{7}(?: .*)?)$")
ENTRY_START_RE = re.compile(r"^- \*\*([dq]\d+)\*\* · ([^\s·]+) · (.*)$")
ENTRY_MALFORMED_RE = re.compile(r"^- \*\*[dq]\d*\*\*")
ENTRY_FIELD_RE = re.compile(r"^ {2}- ([^:]+?) : (.*)$")
ADR_HEADING_RE = re.compile(r"^### (adr-\d{3,}) · (.*)$")
ADR_FIELD_RE = re.compile(r"^- \*\*(.+?) :\*\* (.*)$")


class VaultError(Exception):
    """Entrée ou vault invalide (code de sortie 1)."""


def configure_stdout() -> None:
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8")
    for stream in (sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(newline="\n")


def read_json_input() -> dict[str, Any]:
    """The JSON object a script gets on stdin (`--input -`): text never travels as shell arguments."""
    try:
        data = json.loads(sys.stdin.read())
    except json.JSONDecodeError as error:
        raise VaultError(f"input is not valid JSON: {error}") from error
    if not isinstance(data, dict):
        raise VaultError("input must be a JSON object")
    return data


def text_field(data: dict[str, Any], key: str, *, required: bool = False) -> str:
    value = data.get(key)
    if value is None or value == "":
        if required:
            raise VaultError(f"{key} is required")
        return ""
    if not isinstance(value, str):
        raise VaultError(f"{key} must be a string")
    return value.strip()


def find_vault(start: Path) -> Path | None:
    """Le plus proche dossier, depuis `start` en remontant, qui contient agf-method/."""
    start = start.resolve()
    for folder in (start, *start.parents):
        if (folder / "agf-method").is_dir():
            return folder
    return None


def read_text(path: Path) -> str:
    with open(path, encoding="utf-8", newline="") as handle:
        return handle.read().replace("\r\n", "\n")


def write_text(path: Path, text: str) -> None:
    """Written whole beside the file, then moved over it, so a reader never sees half a file."""
    temp = path.with_name(f".{path.name}.tmp")
    with open(temp, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.replace(temp, path)


# --- Frontmatter -----------------------------------------------------------------------------------------------


class FrontmatterError(VaultError):
    pass


def split_frontmatter(text: str) -> tuple[str | None, str]:
    """(texte du frontmatter, corps) ; le frontmatter est None si le fichier n'en a pas."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 3)
    if end == -1:
        if text.endswith("\n---"):
            return text[4:-4], ""
        return None, text
    return text[4:end], text[end + 5 :]


def _strip_comment(value: str) -> str:
    quote = ""
    for i, char in enumerate(value):
        if quote:
            if char == quote:
                quote = ""
        elif char in "\"'":
            quote = char
        elif char == "#" and (i == 0 or value[i - 1] in " \t"):
            return value[:i].rstrip()
    return value.rstrip()


def _scalar(raw: str) -> Any:
    raw = raw.strip()
    if raw in ("", "null", "~"):
        return None
    if raw in ("true", "false"):
        return raw == "true"
    if raw[0] == '"' and raw[-1] == '"' and len(raw) >= 2:
        return raw[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    if raw[0] == "'" and raw[-1] == "'" and len(raw) >= 2:
        return raw[1:-1].replace("''", "'")
    if re.fullmatch(r"-?\d+", raw):
        return int(raw)
    if raw[0] in "[{" or raw[0] in "\"'":
        if raw[0] == "[":
            return _inline_list(raw)
        raise FrontmatterError(f"unsupported value: {raw}")
    return raw


def _inline_list(raw: str) -> list[Any]:
    if not raw.endswith("]"):
        raise FrontmatterError(f"unterminated list: {raw}")
    inner = raw[1:-1].strip()
    items: list[str] = []
    current, quote = "", ""
    for char in inner:
        if quote:
            current += char
            if char == quote:
                quote = ""
        elif char in "\"'":
            quote = char
            current += char
        elif char == ",":
            items.append(current)
            current = ""
        else:
            current += char
    if current.strip():
        items.append(current)
    return [_scalar(item) for item in items]


def parse_frontmatter(source: str) -> dict[str, Any]:
    """The YAML subset the templates use: scalars, null, inline and block lists, one nested mapping."""
    lines = [line for line in source.split("\n")]
    result: dict[str, Any] = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = re.match(r"^([A-Za-z_][\w-]*):(?:\s+(.*))?$", line)
        if not match:
            raise FrontmatterError(f"cannot read frontmatter line: {line}")
        key, rest = match.group(1), _strip_comment(match.group(2) or "")
        if key in result:
            raise FrontmatterError(f"duplicate key: {key}")
        if rest:
            result[key] = _scalar(rest)
            continue
        block: list[str] = []
        while i < len(lines) and (not lines[i].strip() or lines[i][0] in " \t" or lines[i].startswith("- ")):
            block.append(lines[i])
            i += 1
        block = [_strip_comment(b) for b in block if b.strip() and not b.strip().startswith("#")]
        if not block:
            result[key] = None
        elif block[0].lstrip().startswith("- "):
            result[key] = [_scalar(b.lstrip()[2:]) for b in block if b.lstrip().startswith("- ")]
        else:
            nested: dict[str, Any] = {}
            for b in block:
                sub = re.match(r"^\s+([A-Za-z_][\w-]*):(?:\s+(.*))?$", b)
                if not sub:
                    raise FrontmatterError(f"cannot read nested line: {b}")
                nested[sub.group(1)] = _scalar(sub.group(2) or "")
            result[key] = nested
    return result


# --- Masking -----------------------------------------------------------------------------------------------------


def mask(text: str, *, comments: bool = True, inline_code: bool = False) -> str:
    """The text with fenced code, and optionally HTML comments and inline code, blanked; newlines are kept."""

    def blank(match: re.Match[str]) -> str:
        return re.sub(r"[^\n]", " ", match.group(0))

    text = re.sub(r"^(```|~~~).*?^\1[^\n]*$", blank, text, flags=re.DOTALL | re.MULTILINE)
    if comments:
        text = re.sub(r"<!--.*?-->", blank, text, flags=re.DOTALL)
    if inline_code:
        text = re.sub(r"`[^`\n]*`", blank, text)
    return text


# --- Links and IDs -------------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Link:
    id: str  # `req-014`, `adr-003`, `prd`
    entry: str | None  # `ac2`, `d3`
    line: int  # 1-based, 0 for a frontmatter link
    where: str  # `frontmatter` or `body`

    @property
    def ref(self) -> str:
        return f"{self.id}#{self.entry}" if self.entry else self.id


def find_links(text: str, first_line: int = 1, where: str = "body") -> list[Link]:
    text = re.sub(r"ck:\S+", lambda m: " " * len(m.group(0)), mask(text))
    found: list[Link] = []
    for number, line in enumerate(text.split("\n"), first_line):
        for match in LINK_RE.finditer(line):
            ident = match.group("id") or match.group("doc")
            entry = match.group("entry") or match.group("docentry")
            found.append(Link(ident, entry, number, where))
    return found


def parse_ref(ref: str) -> tuple[str, str | None]:
    """`ftr-002#d3` → (`ftr-002`, `d3`); `adr-003` → (`adr-003`, None)."""
    ident, _, entry = ref.partition("#")
    return ident, entry or None


def slugify(title: str, around: int = SLUG_AROUND) -> str:
    """Lowercase ASCII, accents removed, cut after the first whole word that starts before `around` characters."""
    folded = title.replace("œ", "oe").replace("Œ", "OE").replace("æ", "ae").replace("Æ", "AE")
    folded = unicodedata.normalize("NFKD", folded).encode("ascii", "ignore").decode("ascii").lower()
    words = [w for w in re.split(r"[^a-z0-9]+", folded) if w]
    kept: list[str] = []
    length = 0
    for word in words:
        if kept and length >= around:
            break
        kept.append(word)
        length += len(word) + (1 if len(kept) > 1 else 0)
    return "-".join(kept)


# --- Conflict markers -----------------------------------------------------------------------------------------------


def find_conflict_markers(text: str) -> list[int]:
    return [n for n, line in enumerate(text.split("\n"), 1) if CONFLICT_RE.match(line)]


# --- Decision and question entries ----------------------------------------------------------------------------------


@dataclass
class Entry:
    id: str  # `d1`, `q2`
    kind: str  # `decision` or `question`
    date: str
    state: str | None  # questions only: one of QUESTION_STATES
    text: str
    fields: dict[str, str]
    line: int  # 1-based line of the entry's first line
    end: int  # 1-based line after its last line
    malformed: bool = False

    @property
    def number(self) -> int:
        return int(self.id[1:])

    @property
    def open(self) -> bool:
        return self.kind == "question" and self.state == "open"

    @property
    def blocking(self) -> bool:
        return self.fields.get("Bloquante", "").strip().lower() == "oui"


def find_section(lines: list[str], heading: str) -> tuple[int, int] | None:
    """(index of the heading line, index after the section's last line), 0-based, for a `## heading`."""
    start = None
    for i, line in enumerate(lines):
        if start is None:
            if line.rstrip() == f"## {heading}":
                start = i
        elif line.startswith("## "):
            return start, i
    return (start, len(lines)) if start is not None else None


TESTID_RE = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")


def testids_of(text: str) -> tuple[list[dict[str, Any]], list[str]]:
    """The rows of an experience's « Identifiants de test » table, in order, and the problems found in them.

    A problem is a screen that is not an ID of « Architecture de l'information », a test ID that is not lowercase words and dashes, or one used twice.
    """

    def rows(heading: str) -> list[list[str]]:
        lines = mask(text).split("\n")
        section = find_section(lines, heading)
        found = []
        for line in lines[section[0] + 1 : section[1]] if section else []:
            if line.strip().startswith("|"):
                cells = [c.strip().strip("`").strip() for c in line.strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                    found.append(cells)
        return found[1:]  # the first row is the header

    screens = {r[0] for r in rows("Architecture de l'information") if r}
    items: list[dict[str, Any]] = []
    problems: list[str] = []
    seen: set[str] = set()
    for cells in rows("Identifiants de test"):
        if len(cells) < 3:
            continue
        screen, element, testid = cells[:3]
        items.append({"screen": screen, "element": element, "testid": testid})
        if screen not in screens:
            problems.append(f"{testid}: screen {screen!r} is not a screen ID of « Architecture de l'information »")
        if not TESTID_RE.fullmatch(testid):
            problems.append(f"{testid}: not lowercase words separated by dashes")
        if testid in seen:
            problems.append(f"{testid}: used twice")
        seen.add(testid)
    return items, problems


def parse_entries(text: str, heading: str, kind: str) -> list[Entry]:
    lines = mask(text).split("\n")
    section = find_section(lines, heading)
    if section is None:
        return []
    entries: list[Entry] = []
    i, stop = section[0] + 1, section[1]
    while i < stop:
        line = lines[i]
        start = ENTRY_START_RE.match(line)
        if not start and not ENTRY_MALFORMED_RE.match(line):
            i += 1
            continue
        first = i
        i += 1
        fields: dict[str, str] = {}
        while i < stop and (lines[i].startswith("  ") or not lines[i].strip()):
            sub = ENTRY_FIELD_RE.match(lines[i])
            if sub:
                fields[sub.group(1)] = sub.group(2).strip()
            elif lines[i].strip() and not lines[i].startswith("    "):
                break
            i += 1
        end = i
        while end > first + 1 and not lines[end - 1].strip():
            end -= 1
        if not start or start.group(1)[0] != kind[0]:
            entries.append(
                Entry(
                    line.split("**")[1] if "**" in line else "?", kind, "", None, line, fields, first + 1, end + 1, True
                )
            )
            continue
        date, rest = start.group(2), start.group(3)
        state = None
        if kind == "question":
            label, _, tail = rest.partition(" · ")
            if label not in QUESTION_STATES or not tail:
                entries.append(Entry(start.group(1), kind, date, None, rest, fields, first + 1, end + 1, True))
                continue
            state, rest = label, tail
        entries.append(Entry(start.group(1), kind, date, state, rest, fields, first + 1, end + 1))
    return entries


def decisions_of(text: str) -> list[Entry]:
    return parse_entries(text, DECISIONS_HEADING, "decision")


def questions_of(text: str) -> list[Entry]:
    return parse_entries(text, QUESTIONS_HEADING, "question")


@dataclass
class Adr:
    id: str
    title: str
    fields: dict[str, str]
    line: int  # 1-based line of the heading


def adrs_of(text: str) -> list[Adr]:
    lines = mask(text).split("\n")
    section = find_section(lines, DECISIONS_HEADING)
    if section is None:
        return []
    found: list[Adr] = []
    for i in range(section[0] + 1, section[1]):
        heading = ADR_HEADING_RE.match(lines[i])
        if heading:
            found.append(Adr(heading.group(1), heading.group(2).strip(), {}, i + 1))
        elif found:
            sub = ADR_FIELD_RE.match(lines[i])
            if sub:
                found[-1].fields[sub.group(1)] = sub.group(2).strip()
    return found


# --- Artefact types and artefacts -------------------------------------------------------------------------------------


@dataclass
class ArtefactType:
    name: str
    trigram: str
    owner: str
    skill: str
    path: str
    definition: dict[str, Any]
    folder: Path  # .github/skills/<skill>/artefacts/<type>

    @property
    def skill_dir(self) -> Path:
        return self.folder.parent.parent

    @property
    def living(self) -> bool:
        return not self.trigram

    @property
    def statuses(self) -> list[str]:
        return list(self.definition.get("statuses", []))

    @property
    def transitions(self) -> dict[str, list[str]]:
        return dict(self.definition.get("transitions", {}))

    @property
    def required(self) -> list[str]:
        return list(self.definition.get("frontmatter", {}).get("required", []))

    @property
    def links(self) -> list[dict[str, Any]]:
        return list(self.definition.get("links", []))

    @property
    def gates(self) -> dict[str, list[str]]:
        return dict(self.definition.get("gates", {}))

    GATE_TAG_RE = re.compile(r"^\[(script|review)\] (.+)$")

    def tagged_gates(self) -> dict[str, list[tuple[str, str]]]:
        """The gate lines as (tag, text) pairs; a line with no `[script]` or `[review]` tag is an error."""
        tagged: dict[str, list[tuple[str, str]]] = {}
        for status, lines in self.gates.items():
            for line in lines:
                match = self.GATE_TAG_RE.match(line)
                if not match:
                    raise VaultError(f"{self.name} gate of {status} has no [script] or [review] tag: {line}")
                tagged.setdefault(status, []).append((match.group(1), match.group(2)))
        return tagged

    def gate_text_fr(self, status: str, line: str) -> str:
        """The French text of a gate line (its English text, tag removed) of a status; the English line when the type has none."""
        english = [text for _tag, text in self.tagged_gates().get(status, [])]
        french = dict(self.definition.get("gates_fr", {})).get(status, [])
        if line in english and len(french) == len(english):
            return str(french[english.index(line)])
        return line

    @property
    def validators(self) -> list[str]:
        return list(self.definition.get("validators", []))

    def render_path(self, **parts: str) -> str:
        """The type's `path` with `<nnn>`, `<slug>` and `<name>` filled; a part left unset is an error."""
        path = self.path
        for key, value in parts.items():
            path = path.replace(f"<{key}>", value)
        if "<" in path:
            raise VaultError(f"the path of type {self.name} needs more parts: {path}")
        return path


def load_types(vault: Path) -> dict[str, ArtefactType]:
    types: dict[str, ArtefactType] = {}
    for toml_path in sorted(vault.glob(".github/skills/agf-*/artefacts/*/artefact.toml")):
        with open(toml_path, "rb") as handle:
            try:
                data = tomllib.load(handle).get("artefact", {})
            except tomllib.TOMLDecodeError as error:
                raise VaultError(f"{toml_path}: {error}") from error
        name = data.get("type") or toml_path.parent.name
        types[name] = ArtefactType(
            name,
            data.get("trigram", ""),
            data.get("owner", ""),
            data.get("skill", ""),
            data.get("path", ""),
            data,
            toml_path.parent,
        )
    return types


@dataclass
class Artefact:
    path: Path
    rel: str
    text: str
    frontmatter: dict[str, Any]
    body: str
    error: str | None = None
    _id: str | None = field(default=None, repr=False)

    @property
    def type(self) -> str | None:
        value = self.frontmatter.get("type")
        return value if isinstance(value, str) else None

    @property
    def status(self) -> str | None:
        value = self.frontmatter.get("status")
        return value if isinstance(value, str) else None

    @property
    def id(self) -> str | None:
        """The frontmatter `id`; a living document, which has none, is known by its type name (`prd#d1`)."""
        value = self.frontmatter.get("id")
        return value if isinstance(value, str) else self._id

    @property
    def title(self) -> str:
        return str(self.frontmatter.get("title") or "")

    @property
    def conflict_lines(self) -> list[int]:
        return find_conflict_markers(self.text)


def read_artefact(path: Path, root: Path, types: dict[str, ArtefactType] | None = None) -> Artefact:
    text = read_text(path)
    source, body = split_frontmatter(text)
    error = None
    front: dict[str, Any] = {}
    if source is None:
        error = "no frontmatter"
    else:
        try:
            front = parse_frontmatter(source)
        except FrontmatterError as problem:
            error = str(problem)
    art = Artefact(path, path.relative_to(root).as_posix(), text, front, body, error)
    if types and art.type in types and types[art.type].living and "id" not in front:
        art._id = art.type
    return art


# --- The shared history of decisions and questions -------------------------------------------------------------------
# `product-delivery/history/<name>.md`: not an artefact (no type, no ID), written only by scripts (D73, REQ-16.7).
# Same entry format as an artefact's `## Décisions` and `## Questions ouvertes`, each entry preceded by its origin line.

ORIGIN_RE = re.compile(r"^Origine : (\S+) · (\S+)$")
SUPERSEDED = "corrected"  # the earlier text of a corrected entry: its ID is still in force in the artefact


@dataclass
class HistoryEntry:
    entry: Entry
    origin: str  # the artefact ID the entry left, or the session name for a kept memlog entry
    reason: str  # answered, dropped, replaced, moved, corrected, kept
    file: str  # path relative to the vault


def in_history(root: Path, path: Path) -> bool:
    return (root / HISTORY_FOLDER) in path.parents


def in_inbox(root: Path, path: Path) -> bool:
    """The inbox holds what the team dropped and its digests: not artefacts, and no check reads them (D79)."""
    return (root / INBOX_FOLDER) in path.parents


def history_path(root: Path, name: str) -> Path:
    return root / HISTORY_FOLDER / f"{name}.md"


def history_text(name: str) -> str:
    return (
        f"# Historique : {name}\n\n"
        "Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, "
        "corrigées ou jugées utiles à tous.\n"
        "Ce fichier est écrit par les scripts, jamais à la main.\n\n"
        f"## {DECISIONS_HEADING}\n\n## {QUESTIONS_HEADING}\n"
    )


def append_history(root: Path, name: str, kind: str, origin: str, reason: str, block: list[str]) -> str:
    """Add an entry, preceded by its origin line, at the end of the history's section; returns the history's path."""
    path = history_path(root, name)
    text = read_text(path) if path.is_file() else history_text(name)
    lines = text.split("\n")
    section = find_section(mask(text).split("\n"), DECISIONS_HEADING if kind == "decision" else QUESTIONS_HEADING)
    if section is None:
        raise VaultError(f"{path.relative_to(root).as_posix()} has no section for the {kind}s")
    last = section[1]
    while last > section[0] + 1 and not lines[last - 1].strip():
        last -= 1
    lines[last:last] = ["", f"Origine : {origin} · {reason}", *block]
    path.parent.mkdir(parents=True, exist_ok=True)
    write_text(path, "\n".join(lines).rstrip("\n") + "\n")
    return path.relative_to(root).as_posix()


def history_entries(root: Path, name: str) -> list[HistoryEntry]:
    """Every entry of `product-delivery/history/<name>.md`, decisions then questions, with its origin and reason."""
    path = history_path(root, name)
    if not path.is_file():
        return []
    text = read_text(path)
    lines = text.split("\n")
    rel = path.relative_to(root).as_posix()
    found = []
    for entry in decisions_of(text) + questions_of(text):
        before = ORIGIN_RE.match(lines[entry.line - 2]) if entry.line >= 2 else None
        found.append(HistoryEntry(entry, before.group(1) if before else "", before.group(2) if before else "", rel))
    return found


def history_names(root: Path) -> list[str]:
    base = root / HISTORY_FOLDER
    return sorted(p.stem for p in base.glob("*.md")) if base.is_dir() else []


def artefact_files(vault: Path) -> list[Path]:
    files: list[Path] = []
    for folder in VAULT_FOLDERS:
        base = vault / folder
        if base.is_dir():
            files.extend(
                sorted(
                    p for p in base.rglob("*.md") if p.is_file() and not in_history(vault, p) and not in_inbox(vault, p)
                )
            )
    return files


class Vault:
    """A vault read once: its types and its artefacts."""

    def __init__(self, root: Path):
        self.root = root
        self.types = load_types(root)
        self.artefacts = [read_artefact(p, root, self.types) for p in artefact_files(root)]

    def by_id(self, ident: str) -> list[Artefact]:
        return [a for a in self.artefacts if a.id == ident]

    def find(self, ident: str) -> Artefact | None:
        found = self.by_id(ident)
        return found[0] if found else None

    def of_type(self, name: str) -> list[Artefact]:
        return [a for a in self.artefacts if a.type == name]

    def type_of_id(self, ident: str) -> ArtefactType | None:
        trigram = ident.split("-", 1)[0]
        for kind in self.types.values():
            if kind.trigram == trigram or (kind.living and kind.name == ident):
                return kind
        return None

    def highest(self, type_name: str) -> int:
        """The highest number issued for a type: files are never deleted, so it is the highest ever issued."""
        kind = self.types[type_name]
        best = 0
        pattern = re.compile(rf"^{kind.trigram}-(\d+)(?:-|\.md$|$)")
        for art in self.artefacts:
            for candidate in (art.id or "", art.path.name):
                match = pattern.match(candidate)
                if match:
                    best = max(best, int(match.group(1)))
        return best

    def next_number(self, name: str, kind: str) -> int:
        """One more than the highest `d`/`q` number of a piece of work, in its artefact and its history: never reused."""
        art = self.find(name)
        own = (decisions_of(art.text) if kind == "decision" else questions_of(art.text)) if art else []
        moved = [h.entry for h in history_entries(self.root, name) if h.entry.kind == kind]
        return max((e.number for e in own + moved if not e.malformed), default=0) + 1

    def in_history(self, ident: str, entry: str) -> HistoryEntry | None:
        """The moved entry `<ident>#<entry>` of the shared history, if it left the artefact."""
        return next(
            (h for h in history_entries(self.root, ident) if h.entry.id == entry and h.reason != SUPERSEDED), None
        )

    def resolve(self, ref: str) -> bool:
        """Does a link (`req-014`, `ftr-002#d3`, `req-014#ac2`, `adr-003`, `prd#d1`) point to something?"""
        ident, entry = parse_ref(ref)
        if ident.startswith("adr-"):
            architecture = self.find("architecture")
            return bool(architecture and any(a.id == ident for a in adrs_of(architecture.text)) and entry is None)
        target = self.find(ident)
        if target is None:
            return False
        if entry is None:
            return True
        if entry[0] in "dq":
            kept = decisions_of(target.text) if entry[0] == "d" else questions_of(target.text)
            return any(e.id == entry for e in kept) or self.in_history(ident, entry) is not None
        if entry[:2] == "ac":
            return bool(re.search(rf"^### {entry} ·", mask(target.text), re.MULTILINE))
        return bool(re.search(rf"^\|\s*\*{{0,2}}{entry}\*{{0,2}}\s*\|", mask(target.text), re.MULTILINE))


def link_fields(kind: ArtefactType, front: dict[str, Any]) -> list[tuple[str, list[str]]]:
    """The values of each link field the type declares, as lists of strings."""
    out: list[tuple[str, list[str]]] = []
    for spec in kind.links:
        value = front.get(spec["field"])
        if value is None:
            values: list[str] = []
        elif isinstance(value, list):
            values = [str(v) for v in value]
        else:
            values = [str(value)]
        out.append((spec["field"], values))
    return out


def frontmatter_links(kind: ArtefactType, front: dict[str, Any]) -> list[Link]:
    """The links stored in the frontmatter, `product` (a KPI's scope) excluded."""
    found: list[Link] = []
    for _field, values in link_fields(kind, front):
        for value in values:
            ident, entry = parse_ref(value)
            if ID_RE.match(ident):
                found.append(Link(ident, entry, 0, "frontmatter"))
    return found


def all_links(art: Artefact, kind: ArtefactType | None) -> list[Link]:
    """Links in the frontmatter and in the body, entry links included."""
    links = frontmatter_links(kind, art.frontmatter) if kind else []
    first_body_line = art.text.count("\n", 0, len(art.text) - len(art.body)) + 1
    return links + find_links(art.body, first_body_line)
