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

import contextlib
import io
import json
import os
import re
import sys
import time
import tomllib
import unicodedata
from datetime import datetime
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True

VAULT_FOLDERS = ("product-knowledge", "product-delivery")
HISTORY_FOLDER = "product-delivery/history"
INBOX_FOLDER = "inbox"
ARCHITECTURE_DOCUMENTS = (
    "product-knowledge/architecture/documents"  # free documents: not artefacts, no ID, no frontmatter (D111)
)
DECISIONS_HEADING = "Décisions"
QUESTIONS_HEADING = "Questions ouvertes"
QUESTION_STATES = ("open", "answered", "dropped", "moved")
SLUG_AROUND = 50

NUMBERED = r"(?:opp|kpi|req|jrn|ftr|sty|spk|bug|adr|sc|src)-\d{3,}"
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


INPUT_HELP = "JSON : - (standard input), an inline JSON starting with { or [, or a file path"
NO_INPUT_MESSAGE = "no JSON on standard input: give it in a quoted here-document (… --input - <<'EOF')"


def read_stdin_text() -> str:
    """Standard input read to its end for `--input -`; a terminal is refused at once (exit 2), never waited on.

    A pipe that never closes is the caller's bug: the script reads until the writer is done.
    """
    if sys.stdin.isatty():
        print(json.dumps({"error": NO_INPUT_MESSAGE}, ensure_ascii=False))
        raise SystemExit(2)
    return sys.stdin.read()


def read_input_text(source: str = "-") -> str:
    """The text `--input` names: `-` is standard input, a string starting with `{` or `[` is the JSON itself, anything else a file path."""
    if source == "-":
        return read_stdin_text()
    if source.lstrip().startswith(("{", "[")):
        return source
    try:
        return Path(source).read_text(encoding="utf-8")
    except OSError as error:
        raise VaultError(
            f"input file not found: {source} (--input takes -, an inline JSON starting with {{ or [, or a file path)"
        ) from error


def read_json_batch(source: str = "-") -> tuple[list[dict[str, Any]], bool]:
    """The JSON of `--input` as a list of objects, and whether it was an array (a batch: one result per object)."""
    try:
        data = json.loads(read_input_text(source))
    except json.JSONDecodeError as error:
        raise VaultError(f"input is not valid JSON: {error}") from error
    many = isinstance(data, list)
    items = data if many else [data]
    if not items or not all(isinstance(item, dict) for item in items):
        raise VaultError("input must be a JSON object, or a non-empty array of JSON objects")
    return items, many


def read_json_input(source: str = "-") -> dict[str, Any]:
    """The JSON object a script gets from `--input` (stdin, an inline JSON or a file)."""
    try:
        data = json.loads(read_input_text(source))
    except json.JSONDecodeError as error:
        raise VaultError(f"input is not valid JSON: {error}") from error
    if not isinstance(data, dict):
        raise VaultError("input must be a JSON object")
    return data


def keys_summary(required: tuple[str, ...], optional: tuple[str, ...]) -> str:
    return f"required: {', '.join(required) or 'none'}; optional: {', '.join(optional) or 'none'}"


def check_keys(command: str, data: dict[str, Any], required: tuple[str, ...], optional: tuple[str, ...]) -> None:
    """Refuse a JSON key the command does not know, naming it: a misspelt key would otherwise be dropped silently."""
    extra = sorted(set(data) - set(required) - set(optional))
    if extra:
        raise VaultError(f"unknown key for {command}: {', '.join(extra)} ({keys_summary(required, optional)})")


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
    if _journal is not None and path not in _journal:
        _journal[path] = read_text(path) if path.is_file() else None
    temp = path.with_name(f".{path.name}.tmp")
    with open(temp, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.replace(temp, path)


# --- Writers: lock, transaction, reserved numbers ---------------------------------------------------------------

LOCK_FILE = "agf-method/cache/vault.lock"  # `cache/` is gitignored
RESERVED_FILE = "agf-method/cache/reserved-ids.json"
LOCK_TIMEOUT = 10.0  # seconds a writer waits for another one
LOCK_STALE = 30.0  # a lock older than this was left by a writer that died
_journal: dict[Path, str | None] | None = None


@contextlib.contextmanager
def vault_lock(root: Path, *, timeout: float = LOCK_TIMEOUT, stale: float = LOCK_STALE) -> Iterator[None]:
    """One writer at a time: a lock file made with O_EXCL (portable, no `fcntl`), released on exit, stale after a while."""
    path = root / LOCK_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    deadline = time.monotonic() + timeout
    while True:
        try:
            handle = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            try:
                if time.time() - path.stat().st_mtime > stale:
                    path.unlink(missing_ok=True)
                    continue
            except FileNotFoundError:
                continue
            if time.monotonic() >= deadline:
                raise VaultError(
                    f"the vault is locked by another writer ({LOCK_FILE}); retry, or delete the file if none runs"
                ) from None
            time.sleep(0.02)
            continue
        os.close(handle)
        break
    try:
        yield
    finally:
        path.unlink(missing_ok=True)


@contextlib.contextmanager
def transaction() -> Iterator[None]:
    """Every `write_text` inside is undone when the block raises: a batch is all or nothing."""
    global _journal
    outer, _journal = _journal, {}
    mine = _journal
    try:
        yield
    except BaseException:
        for path, before in mine.items():
            if before is None:
                path.unlink(missing_ok=True)
            else:
                write_text_plain(path, before)
        raise
    finally:
        _journal = outer
        if outer is not None:
            for path, before in mine.items():
                outer.setdefault(path, before)


def write_text_plain(path: Path, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def reserved_numbers(root: Path) -> dict[str, int]:
    """The highest number reserved per trigram (`ids.py next --reserve`); empty when none was."""
    try:
        data = json.loads((root / RESERVED_FILE).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return {k: v for k, v in data.items() if isinstance(v, int)} if isinstance(data, dict) else {}


def reserve_number(root: Path, trigram: str, number: int) -> None:
    kept = reserved_numbers(root)
    kept[trigram] = max(kept.get(trigram, 0), number)
    path = root / RESERVED_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    write_text(path, json.dumps(kept, sort_keys=True) + "\n")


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

    @property
    def author(self) -> str | None:
        """Who decided (« Décidé par ») or asked (« Posée par »), `None` when the entry has neither or it is empty."""
        return self.fields.get("Décidé par") or self.fields.get("Posée par") or None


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


def table_cell(cell: str) -> str:
    """A table cell without its spaces and without one pair of backticks wrapping all of it."""
    cell = cell.strip()
    if len(cell) >= 2 and cell[0] == cell[-1] == "`":
        cell = cell[1:-1].strip()
    return cell


def table_rows(text: str, heading: str) -> list[tuple[int, list[str]]]:
    """(1-based line, cells) of each data row of the first table in the `## heading` section."""
    lines = mask(text).split("\n")
    section = find_section(lines, heading)
    if section is None:
        return []
    rows = []
    for i in range(section[0] + 1, section[1]):
        line = lines[i].strip()
        if not line.startswith("|"):
            continue
        cells = [table_cell(c) for c in line.strip("|").split("|")]
        if all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
            continue
        rows.append((i + 1, cells))
    return rows[1:]  # the first row is the header


SEPARATOR_CELL_RE = re.compile(r":?-{3,}:?")


def table_shape_problems(text: str) -> list[tuple[int, str]]:
    """(1-based line, problem) for each table of the text that does not keep its shape: a block of `|` lines whose second line is not a separator row, or a row whose cell count differs from the header's.

    A table split by a blank line or a stray line gives a block with no header: the lines after the break are reported once, on their first line.
    """
    problems: list[tuple[int, str]] = []
    block: list[tuple[int, list[str]]] = []

    def close() -> None:
        if not block:
            return
        first, header = block[0]
        if len(block) < 2 or not all(SEPARATOR_CELL_RE.fullmatch(c) for c in block[1][1]):
            problems.append((first, "le tableau n'a pas de ligne de séparation `|---|---|` sous son en-tête"))
            return
        if len(block[1][1]) != len(header):
            problems.append(
                (block[1][0], f"la ligne de séparation a {len(block[1][1])} colonnes, l'en-tête en a {len(header)}")
            )
        for number, cells in block[2:]:
            if len(cells) != len(header):
                problems.append((number, f"{len(cells)} colonnes, l'en-tête en a {len(header)}"))

    for number, line in enumerate(mask(text).split("\n"), 1):
        line = line.strip()
        if line.startswith("|"):
            body = line[1:-1] if line.endswith("|") and not line.endswith("\\|") else line[1:]
            block.append((number, [table_cell(c) for c in re.split(r"(?<!\\)\|", body)]))
        else:
            close()
            block = []
    close()
    return problems


CRITERION_HEADING_RE = re.compile(r"^### (ac\d+) ·(.*)$", re.MULTILINE)
LEGACY_CRITERION_HEADING_RE = re.compile(r"^### ~~ac\d+\b.*$", re.MULTILINE)


def criteria_of(text: str) -> list[tuple[str, bool]]:
    """(local ID, retired) of each acceptance criterion heading of a requirement, in order.

    A retired criterion is struck out in place: `### ac3 · ~~title~~`, then one sentence saying why (G-200).
    """
    return [
        (m.group(1), len(title := m.group(2).strip()) > 4 and title.startswith("~~") and title.endswith("~~"))
        for m in CRITERION_HEADING_RE.finditer(mask(text))
    ]


def criterion_titles(text: str) -> dict[str, str]:
    """The title of each acceptance criterion heading of a requirement by local ID, struck-out marks removed."""
    return {
        m.group(1): m.group(2).strip().removeprefix("~~").removesuffix("~~").strip()
        for m in CRITERION_HEADING_RE.finditer(mask(text))
    }


# A citation of a criterion in text, with the title recorded at citation time when the citing line gives it: `req-014#ac2 « titre »` (G-169).
CITATION_RE = re.compile(r"(?<![\w/#:.-])(req-\d{3,})#(ac\d+)(?!\w)`?(?:[ \t]*«[ \t]*([^»\n]*?)[ \t]*»)?")


@dataclass(frozen=True)
class Citation:
    id: str  # `req-014`
    entry: str  # `ac2`
    line: int  # 1-based
    recorded: str | None  # the title written after the citation, `None` when the line gives none
    text: str  # the citing line, stripped

    @property
    def ref(self) -> str:
        return f"{self.id}#{self.entry}"


def find_citations(text: str, first_line: int = 1) -> list[Citation]:
    """Each `req-nnn#acN` in the text (fenced code and comments left out), with the title recorded after it when there is one."""
    lines = text.split("\n")
    found: list[Citation] = []
    for number, line in enumerate(mask(text).split("\n"), first_line):
        for match in CITATION_RE.finditer(line):
            recorded = match.group(3)
            found.append(Citation(match.group(1), match.group(2), number, recorded, lines[number - first_line].strip()))
    return found


def contract_files(root: Path) -> list[Path]:
    """The files of the features' `contracts/` folders, in path order: they are no artefacts, in the contract's own format."""
    base = root / "product-delivery/features"
    return sorted(p for p in base.glob("*/contracts/*") if p.is_file()) if base.is_dir() else []


def contracts_of(text: str) -> list[dict[str, Any]]:
    """The rows of a feature's « Évolutions de contrat » table, in order: `{line, contract, file, nature, story}`.

    `story` is empty for a row with no `Story` cell (a table written before the column existed) or an empty one.
    """
    return [
        {"line": line, "contract": c[0], "file": c[1], "nature": c[2], "story": c[3] if len(c) > 3 else ""}
        for line, c in table_rows(text, "Évolutions de contrat")
        if len(c) >= 3
    ]


TESTID_RE = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")


def testids_of(text: str) -> tuple[list[dict[str, Any]], list[str]]:
    """The rows of an experience's « Identifiants de test » table, in order, and the problems found in them.

    A problem is a screen that is not an ID of « Architecture de l'information », a test ID that is not lowercase words and dashes, or one used twice.
    """

    def rows(heading: str) -> list[list[str]]:
        return [cells for _line, cells in table_rows(text, heading)]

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
    end: int = 0  # 1-based line after the block's last line


def adrs_of(text: str) -> list[Adr]:
    lines = mask(text).split("\n")
    section = find_section(lines, DECISIONS_HEADING)
    if section is None:
        return []
    found: list[Adr] = []
    for i in range(section[0] + 1, section[1]):
        heading = ADR_HEADING_RE.match(lines[i])
        if heading or lines[i].startswith("### "):
            if found and not found[-1].end:
                found[-1].end = i + 1
        if heading:
            found.append(Adr(heading.group(1), heading.group(2).strip(), {}, i + 1))
        elif found and not found[-1].end:
            sub = ADR_FIELD_RE.match(lines[i])
            if sub:
                found[-1].fields[sub.group(1)] = sub.group(2).strip()
    if found and not found[-1].end:
        found[-1].end = section[1] + 1
    return found


def adr_replacements(text: str) -> dict[str, str]:
    """Each replaced ADR of an architecture, mapped to the ADR that replaces it: read from the `Remplace` lines, never stored."""
    replaced: dict[str, str] = {}
    for adr in adrs_of(text):
        for old in re.findall(r"adr-\d{3,}", adr.fields.get("Remplace", "")):
            replaced.setdefault(old, adr.id)
    return replaced


PLACEHOLDER_RE = re.compile(r"<[A-Za-zÀ-ÿ…][^<>\n]{0,80}>|<…>")
TODO_RE = re.compile(r"\b(?:TBD|TODO)\b")


def placeholders_of(text: str) -> list[tuple[int, str, str]]:
    """Each template leftover of a document as (1-based line, rule, message): `placeholder` (`<x>`, TBD, TODO) or `template-comment`.

    The one reading of « No placeholder or template comment is left »: `transition.py` gates on it, `check.py` reports the leftovers inside ADR blocks.
    """
    found: list[tuple[int, str, str]] = []
    for number, line in enumerate(mask(text, comments=False, inline_code=True).split("\n"), 1):
        if "<!--" in line:
            found.append((number, "template-comment", "a template comment is left: remove it"))
        for match in PLACEHOLDER_RE.finditer(re.sub(r"<!--.*?-->|<!--.*$|^.*-->", "", line)):
            found.append((number, "placeholder", f"placeholder left: {match.group(0)}"))
        if TODO_RE.search(line):
            found.append((number, "placeholder", "TBD or TODO left"))
    return found


def adr_placeholders(text: str) -> tuple[list[tuple[Adr, int, str]], list[tuple[int, str, str]]]:
    """The placeholders of an architecture, split in two: those inside an ADR block as (ADR, line, message), and the others as `placeholders_of` gives them (template comments stay with the others, wherever they are)."""
    blocks = adrs_of(text)
    inside: list[tuple[Adr, int, str]] = []
    outside: list[tuple[int, str, str]] = []
    for number, rule, message in placeholders_of(text):
        adr = next((a for a in blocks if a.line <= number < a.end), None)
        if adr is not None and rule == "placeholder":
            inside.append((adr, number, message))
        else:
            outside.append((number, rule, message))
    return inside, outside


# --- The three folder types: adr, screen, repository (D111) -------------------------------------------------------------
# An adr, a screen and a repository are artefacts like the others. The readers above (`adrs_of`, `adr_replacements`,
# `adr_placeholders`, `testids_of`) read the one-file layout of template version 4 and are kept only until check.py,
# links.py and the migration stop needing them (brief 83, brief 84).

ADR_SECTIONS = ("Porte sur", "Empêche", "Règle", "Pourquoi", "Depuis", "Décidé par")
ADR_EXCEPTION_SECTIONS = ("Portée de l'exception", "Risque et parades", "À revoir avant le")
ADR_DATE_SECTIONS = ("Depuis", "À revoir avant le")
ADR_KINDS = ("decision", "exception")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
STATE_ID_RE = re.compile(r"^st\d+$")
REPOSITORY_NAME_RE = re.compile(r"^[a-z0-9]+(?:[-_.][a-z0-9]+)*$")


def sections_of(body: str) -> dict[str, str]:
    """The `## heading` sections of a body, each as its text with comments and fenced code removed, blank lines dropped."""
    found: dict[str, list[str]] = {}
    current: list[str] | None = None
    for line in mask(body).split("\n"):
        if line.startswith("## "):
            current = found.setdefault(line[3:].strip(), [])
        elif current is not None and line.strip():
            current.append(line.strip())
    return {name: "\n".join(lines) for name, lines in found.items()}


def adr_problems(art: Artefact) -> list[str]:
    """What stops an adr from being `accepted`, besides placeholders: its kind, the sections its kind needs and the dates in them."""
    problems: list[str] = []
    kind = art.frontmatter.get("kind")
    if kind not in ADR_KINDS:
        problems.append(f"kind is {kind!r}: it must be `decision` or `exception`")
    sections = sections_of(art.body)
    for name in ADR_SECTIONS + (ADR_EXCEPTION_SECTIONS if kind == "exception" else ()):
        if not sections.get(name):
            problems.append(f"section « {name} » is missing or empty")
    for name in ADR_DATE_SECTIONS:
        value = sections.get(name)
        if value and not DATE_RE.match(value):
            problems.append(f"section « {name} » is not a date AAAA-MM-JJ: {value}")
    return problems


def _table(art: Artefact, heading: str) -> list[list[str]]:
    return [cells for _line, cells in table_rows(art.body, heading)]


def screen_states(art: Artefact) -> list[dict[str, str]]:
    """The rows of a screen's `## États` table, in order: `{id, state, treatment}`."""
    return [{"id": c[0], "state": c[1], "treatment": c[2]} for c in _table(art, "États") if len(c) >= 3]


def screen_testids(art: Artefact) -> list[dict[str, str]]:
    """The rows of a screen's `## Éléments et identifiants de test` table, in order: `{screen, element, testid}`."""
    return [
        {"screen": art.id or "", "element": c[0], "testid": c[1]}
        for c in _table(art, "Éléments et identifiants de test")
        if len(c) >= 2
    ]


def screen_problems(art: Artefact) -> list[str]:
    """What is wrong in one screen file: a state ID that is not `st<n>` or is used twice, a test ID that is not lowercase words and dashes or is used twice."""
    problems: list[str] = []
    seen: set[str] = set()
    for row in screen_states(art):
        if not STATE_ID_RE.match(row["id"]):
            problems.append(f"{art.id}: state ID {row['id']!r} is not `st<n>`")
        if row["id"] in seen:
            problems.append(f"{art.id}: state ID {row['id']} is used twice")
        seen.add(row["id"])
    seen = set()
    for row in screen_testids(art):
        if not TESTID_RE.fullmatch(row["testid"]):
            problems.append(f"{row['testid']}: not lowercase words separated by dashes")
        if row["testid"] in seen:
            problems.append(f"{row['testid']}: used twice in {art.id}")
        seen.add(row["testid"])
    return problems


def declared_repositories(root: Path) -> list[dict[str, Any]]:
    """The `[[repositories]]` of `agf-method/config.toml` as they are written, `[]` when the file or the key is missing."""
    try:
        config = tomllib.loads((root / "agf-method" / "config.toml").read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError):
        return []
    return [r for r in config.get("repositories", []) if isinstance(r, dict) and isinstance(r.get("name"), str)]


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
    def id_rule(self) -> str:
        """`numbered` (`<trigram>-<nnn>`), `declared-name` (a repository: the ID is its declared name) or `living` (no ID)."""
        return str(self.definition.get("id_rule") or ("numbered" if self.trigram else "living"))

    @property
    def living(self) -> bool:
        return self.id_rule == "living"

    @property
    def declared_name(self) -> bool:
        return self.id_rule == "declared-name"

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

# `Origine : <artefact> · <reason> · <date of the move> · <role> · r<n>`: the date and role of the move (`-` when unknown,
# as on a line written before 0.9.0) and the revision `r<n>` of the entry's ID in this file, so `<file>#<entry>@r<n>`
# is unique (G-146). A line from before 0.9.0 has the first two fields only.
ORIGIN_RE = re.compile(r"^Origine : (\S+) · (\S+)(?: · (\S+) · ([^·]+?) · r(\d+))?$")
SUPERSEDED = "corrected"  # the earlier text of a corrected entry: its ID is still in force in the artefact


@dataclass
class HistoryEntry:
    entry: Entry
    origin: str  # the artefact ID the entry left, or the session name for a kept memlog entry
    reason: str  # answered, dropped, replaced, moved, corrected, kept
    file: str  # path relative to the vault
    date: str = ""  # the move's date, `-` or empty when unknown
    by: str = ""  # the role that caused the move, `-` or empty when unknown
    revision: int = 0  # the n-th time this entry ID was written in this file (1 for the first), 0 before 0.9.0


def in_history(root: Path, path: Path) -> bool:
    return (root / HISTORY_FOLDER) in path.parents


def in_inbox(root: Path, path: Path) -> bool:
    """The inbox holds what the team dropped and its digests: not artefacts, and no check reads them (D79)."""
    return (root / INBOX_FOLDER) in path.parents


def in_documents(root: Path, path: Path) -> bool:
    """The free documents of the architecture are not artefacts: no ID, no frontmatter, no check reads them (D111)."""
    return (root / ARCHITECTURE_DOCUMENTS) in path.parents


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


def origin_line(origin: str, reason: str, date: str, by: str, revision: int) -> str:
    return f"Origine : {origin} · {reason} · {date or '-'} · {by or '-'} · r{revision}"


def append_history(
    root: Path, name: str, kind: str, origin: str, reason: str, block: list[str], *, date: str = "", by: str = ""
) -> str:
    """Add an entry, preceded by its origin line, at the end of the history's section; returns the history's path.

    The origin line carries the date and role of the move and the entry's revision in this file (G-146)."""
    path = history_path(root, name)
    text = read_text(path) if path.is_file() else history_text(name)
    first = ENTRY_START_RE.match(block[0]) if block else None
    revision = 1 + sum(1 for h in history_entries(root, name) if first and h.entry.id == first.group(1))
    date = date or datetime.now().astimezone().date().isoformat()
    lines = text.split("\n")
    section = find_section(mask(text).split("\n"), DECISIONS_HEADING if kind == "decision" else QUESTIONS_HEADING)
    if section is None:
        raise VaultError(f"{path.relative_to(root).as_posix()} has no section for the {kind}s")
    last = section[1]
    while last > section[0] + 1 and not lines[last - 1].strip():
        last -= 1
    lines[last:last] = ["", origin_line(origin, reason, date, by, revision), *block]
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
        found.append(
            HistoryEntry(
                entry,
                before.group(1) if before else "",
                before.group(2) if before else "",
                rel,
                before.group(3) or "" if before else "",
                before.group(4) or "" if before else "",
                int(before.group(5) or 0) if before else 0,
            )
        )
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
                    p
                    for p in base.rglob("*.md")
                    if p.is_file()
                    and not in_history(vault, p)
                    and not in_inbox(vault, p)
                    and not in_documents(vault, p)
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
        found = self.find(ident)  # a repository, whose ID is its declared name
        return self.types.get(found.type or "") if found else None

    def target_type(self, ident: str) -> str | None:
        """The type name of what an ID points to: the artefact's own, or `adr` for a block of a one-file architecture."""
        found = self.find(ident)
        if found is not None:
            return found.type
        return "adr" if self.legacy_adr(ident) else None

    def legacy_adr(self, ident: str) -> bool:
        """An `adr-<nnn>` that lives as a block of a one-file ARCHITECTURE.md (template version 4): read until the migration moves it to its own file."""
        return ident.startswith("adr-") and any(a.id == ident for a in self.legacy_adrs())

    def legacy_adrs(self) -> list[Adr]:
        """The `### adr-<nnn>` blocks of a one-file ARCHITECTURE.md (template version 4); empty once the migration has given each its own file."""
        architecture = self.find("architecture")
        return adrs_of(architecture.text) if architecture else []

    def adr_supersessions(self, *, accepted_only: bool = False) -> dict[str, str]:
        """Each adr that another adr supersedes, mapped to the one that supersedes it: read from the `supersedes` field, never stored on the old one."""
        found: dict[str, str] = {}
        for art in self.of_type("adr"):
            if accepted_only and art.status != "accepted":
                continue
            old = art.frontmatter.get("supersedes")
            if art.id and isinstance(old, str) and old:
                found.setdefault(old, art.id)
        return found

    def testids(self) -> tuple[list[dict[str, str]], list[str]]:
        """Every test ID of every screen, in screen order, and the problems found in them (one screen's, or an ID used by two screens)."""
        items: list[dict[str, str]] = []
        problems: list[str] = []
        owner: dict[str, str] = {}
        for screen in sorted(self.of_type("screen"), key=lambda a: a.id or ""):
            if screen.error:
                continue
            problems += screen_problems(screen)
            for row in screen_testids(screen):
                items.append(row)
                first = owner.setdefault(row["testid"], row["screen"])
                if first != row["screen"]:
                    problems.append(f"{row['testid']}: used by {first} and {row['screen']}")
        return items, problems

    def declared_repositories(self) -> list[dict[str, Any]]:
        return declared_repositories(self.root)

    def highest(self, type_name: str) -> int:
        """The highest number issued for a type: files are never deleted, so it is the highest ever issued, or reserved.

        A number whose artefact folder was removed but whose `history/<id>.md` survives still counts (G-147).
        """
        kind = self.types[type_name]
        best = 0
        pattern = re.compile(rf"^{kind.trigram}-(\d+)(?:-|\.md$|$)")
        for candidate in [c for art in self.artefacts for c in (art.id or "", art.path.name)] + history_names(
            self.root
        ):
            match = pattern.match(candidate)
            if match:
                best = max(best, int(match.group(1)))
        return max(best, reserved_numbers(self.root).get(kind.trigram, 0))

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
        target = self.find(ident)
        if target is None:
            return entry is None and self.legacy_adr(ident)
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
