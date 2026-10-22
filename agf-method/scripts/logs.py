#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Journaux d'usage et retours d'agf-method (knowledge/scripts.md, new 8).

Commandes :
  event --input -                       enregistre un événement d'agf-method dans l'usage log du jour
  feedback --input -                    écrit un retour dans agf-method/logs/feedback/
  feedback --should-ask --skill <skill> dit si la question de fin de workflow doit être posée
  snapshot                              écrit le snapshot du jour du vault dans agf-method/logs/snapshots/ (une fois par jour)
  author                                affiche le hachage de l'auteur (sha256 de l'e-mail git, 12 caractères)

Le vault est le plus proche dossier, depuis le dossier courant, qui contient agf-method/ (option --vault pour le forcer).
Chaque appel imprime un objet JSON ; code de sortie 0, 1 (entrée invalide) ou 2 (usage).
"""

from __future__ import annotations

import argparse
import contextlib
import hashlib
import io
import json
import subprocess
import sys
import tomllib
from datetime import UTC, datetime, timedelta
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

import vault as vault_reader  # noqa: E402

EVENT_TYPES = ("outcome", "validation", "friction", "misroute", "feedback-asked", "captured")
# Stored as slugs (knowledge/capability-map.md, REQ-03.5); the spoken form with a space is accepted too.
UTILE = ("oui", "en-partie", "non")
TEMPS = ("plus-vite", "pareil", "moins-vite")
MAX_ASKS = 3
ASK_WINDOW_DAYS = 7
UNKNOWN_AUTHOR = "unknown"


class LogError(Exception):
    """Entrée invalide ou vault introuvable (code de sortie 1)."""


def find_vault(start: Path) -> Path:
    for folder in (start, *start.parents):
        if (folder / "agf-method").is_dir():
            return folder
    raise LogError(f"no agf-method/ folder found from {start}")


def git_email(folder: Path) -> str:
    try:
        done = subprocess.run(
            ["git", "-C", str(folder), "config", "user.email"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
    except OSError:
        return ""
    return done.stdout.strip() if done.returncode == 0 else ""


def author_hash(email: str) -> str:
    """Même règle que le hook bash : sha256 de l'e-mail en minuscules, sans espaces autour, coupé à 12 caractères."""
    email = email.strip().lower()
    if not email:
        return UNKNOWN_AUTHOR
    return hashlib.sha256(email.encode("utf-8")).hexdigest()[:12]


def package_version(vault: Path) -> str:
    try:
        with open(vault / "agf-method" / "manifest.toml", "rb") as handle:
            return str(tomllib.load(handle).get("version", ""))
    except (OSError, tomllib.TOMLDecodeError):
        return ""


def os_family() -> str:
    return {"win32": "windows", "darwin": "macos"}.get(
        sys.platform, "linux" if sys.platform.startswith("linux") else "other"
    )


def read_input(source: str = "-") -> dict:
    try:
        data = json.loads(vault_reader.read_input_text(source))
    except json.JSONDecodeError as exc:
        raise LogError(f"input is not valid JSON: {exc}") from exc
    except vault_reader.VaultError as exc:
        raise LogError(str(exc)) from exc
    if not isinstance(data, dict):
        raise LogError("input must be a JSON object")
    return data


def text(data: dict, key: str) -> str:
    value = data.get(key, "")
    if not isinstance(value, str):
        raise LogError(f"{key} must be a string")
    return value.strip()


EVENT_KEYS = (("type",), ("skill", "agent", "artefact", "outcome", "detail", "session_id"))


def write_event(vault: Path, author: str, data: dict) -> Path:
    try:
        vault_reader.check_keys("event", data, *EVENT_KEYS)
    except vault_reader.VaultError as exc:
        raise LogError(str(exc)) from exc
    kind = text(data, "type")
    if kind not in EVENT_TYPES:
        raise LogError(f"type must be one of {', '.join(EVENT_TYPES)}")
    payload: dict = {"type": kind}
    for key, name in (
        ("skill", "skillName"),
        ("agent", "agentName"),
        ("artefact", "artefact"),
        ("outcome", "outcome"),
        ("detail", "detail"),
    ):
        if text(data, key):
            payload[name] = text(data, key)
    now = datetime.now(UTC)
    record = {
        "timestamp": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "sessionId": text(data, "session_id"),
        "pluginVersion": package_version(vault),
        "codingClientVersion": "",
        "os": os_family(),
        "model": "",
        "origin": "agf",
        "author": author,
        "data": payload,
    }
    path = vault / "agf-method" / "logs" / "usage" / f"{now:%Y-%m-%d}-{author}.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")
    return path


def structure_summary(vault: Path) -> dict[str, dict[str, int]]:
    """Counts of artefacts per type and status, and nothing else (G-010): no ID, title, slug or path."""
    counts: dict[str, dict[str, int]] = {}
    for path in vault_reader.artefact_files(vault):
        try:
            source, _ = vault_reader.split_frontmatter(vault_reader.read_text(path))
            front = vault_reader.parse_frontmatter(source) if source is not None else {}
        except (vault_reader.FrontmatterError, OSError, UnicodeDecodeError):
            continue
        kind, status = front.get("type"), front.get("status")
        if isinstance(kind, str) and isinstance(status, str) and kind and status:
            counts.setdefault(kind, {}).setdefault(status, 0)
            counts[kind][status] += 1
    return {kind: dict(sorted(counts[kind].items())) for kind in sorted(counts)}


def git_dates(vault: Path) -> dict[str, str]:
    """Last commit date (YYYY-MM-DD) of each tracked file under the vault, keyed by vault-relative path; one git call."""
    try:
        done = subprocess.run(
            [
                "git",
                "-C",
                str(vault),
                "-c",
                "core.quotepath=off",
                "log",
                "--name-only",
                "--format=%cs",
                "--relative",
                "--",
                ".",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
    except OSError:
        return {}
    if done.returncode != 0:
        return {}
    dates: dict[str, str] = {}
    current = ""
    for line in done.stdout.splitlines():
        if not line:
            continue
        if len(line) == 10 and line[4] == "-" and line[7] == "-" and line.replace("-", "").isdigit():
            current = line
        elif current:
            dates.setdefault(line, current)  # newest commit comes first
    return dates


def snapshot_summary(vault: Path) -> list[dict]:
    """Per artefact type and status: count, words, oldest and newest last-modified date; nothing that identifies a file."""
    dates = git_dates(vault)
    groups: dict[tuple[str, str], dict] = {}
    for path in vault_reader.artefact_files(vault):
        try:
            source, body = vault_reader.split_frontmatter(vault_reader.read_text(path))
            front = vault_reader.parse_frontmatter(source) if source is not None else {}
            kind, status = front.get("type"), front.get("status")
            if not (isinstance(kind, str) and isinstance(status, str) and kind and status):
                continue
            modified = dates.get(path.relative_to(vault).as_posix()) or datetime.fromtimestamp(
                path.stat().st_mtime, UTC
            ).strftime("%Y-%m-%d")
        except (vault_reader.FrontmatterError, OSError, UnicodeDecodeError):
            continue
        group = groups.setdefault((kind, status), {"count": 0, "words": 0, "dates": []})
        group["count"] += 1
        group["words"] += len(body.split())
        group["dates"].append(modified)
    return [
        {
            "type": kind,
            "status": status,
            "count": group["count"],
            "words": group["words"],
            "oldest": min(group["dates"]),
            "newest": max(group["dates"]),
        }
        for (kind, status), group in sorted(groups.items())
    ]


def write_snapshot(vault: Path, author: str, replace: bool = False) -> Path | None:
    """Write today's snapshot line; None when this author's file for today exists, unless `replace` (a feedback)."""
    now = datetime.now(UTC)
    path = vault / "agf-method" / "logs" / "snapshots" / f"{now:%Y-%m-%d}-{author}.jsonl"
    if path.exists() and not replace:
        return None
    record = {
        "date": f"{now:%Y-%m-%d}",
        "author": author,
        "version": package_version(vault),
        "structure": snapshot_summary(vault),
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        handle = open(path, "w" if replace else "x", encoding="utf-8", newline="\n")
    except FileExistsError:
        return None
    with handle:
        handle.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")
    return path


def write_feedback(vault: Path, author: str, data: dict) -> Path:
    utile, temps = text(data, "utile").replace(" ", "-"), text(data, "temps").replace(" ", "-")
    if utile and utile not in UTILE:
        raise LogError(f"utile must be one of {', '.join(UTILE)}")
    if temps and temps not in TEMPS:
        raise LogError(f"temps must be one of {', '.join(TEMPS)}")
    comment = text(data, "comment")
    if not (comment or utile or temps):
        raise LogError("feedback is empty")
    now = datetime.now(UTC)
    fields = {
        "date": f"{now:%Y-%m-%d}",
        "author": author,
        "skill": text(data, "skill"),
        "agent": text(data, "agent"),
        "version": package_version(vault),
        "artefact": text(data, "artefact"),
        "utile": utile,
        "temps": temps,
        "structure": [
            f"{kind}/{status}: {n}"
            for kind, by_status in structure_summary(vault).items()
            for status, n in by_status.items()
        ],
    }
    front = "\n".join(f"{key}: {json.dumps(value, ensure_ascii=False)}" for key, value in fields.items())
    folder = vault / "agf-method" / "logs" / "feedback"
    folder.mkdir(parents=True, exist_ok=True)
    stem = f"{now:%Y-%m-%d-%H%M%S}-{author}"
    for number in range(1, 1000):
        path = folder / (f"{stem}.md" if number == 1 else f"{stem}-{number}.md")
        try:
            handle = open(path, "x", encoding="utf-8", newline="\n")
        except FileExistsError:
            continue
        with handle:
            handle.write(f"---\n{front}\n---\n\n{comment}\n")
        return path
    raise LogError("too many feedback entries in the same second")


def count_asks(vault: Path, author: str) -> int:
    """The author's `feedback-asked` records of the last 7 days, by the record's timestamp."""
    total = 0
    since = (datetime.now(UTC) - timedelta(days=ASK_WINDOW_DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    for path in (vault / "agf-method" / "logs" / "usage").glob(f"*-{author}.jsonl"):
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue
            if (
                isinstance(record, dict)
                and isinstance(record.get("data"), dict)
                and record["data"].get("type") == "feedback-asked"
                and str(record.get("timestamp", "")) >= since
            ):
                total += 1
    return total


def relative(vault: Path, path: Path) -> str:
    return path.relative_to(vault).as_posix()


def best_effort_snapshot(vault: Path, author: str, replace: bool = False) -> None:
    """A failed snapshot never fails the event or the feedback that triggered it."""
    with contextlib.suppress(Exception):
        write_snapshot(vault, author, replace)


def run(args: argparse.Namespace) -> dict:
    start = Path(args.vault) if args.vault else Path.cwd()
    if args.command == "author":
        email = git_email(start)
        if not email:
            raise LogError("no git user.email configured")
        return {"author": author_hash(email)}
    vault = find_vault(start.resolve())
    author = author_hash(git_email(vault))
    if args.command == "snapshot":
        written = write_snapshot(vault, author)
        return {"file": relative(vault, written)} if written else {"skipped": "already written today"}
    if args.command == "event":
        result = {"file": relative(vault, write_event(vault, author, read_input(args.input)))}
        best_effort_snapshot(vault, author)
        return result
    if args.should_ask:
        if not args.skill:
            raise LogError("--should-ask needs --skill")
        asked = count_asks(vault, author)
        return {"ask": asked < MAX_ASKS, "skill": args.skill, "asked": asked}
    if not args.input:
        raise LogError("feedback needs --input or --should-ask")
    result = {"file": relative(vault, write_feedback(vault, author, read_input(args.input)))}
    best_effort_snapshot(vault, author, replace=True)
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", help="racine du vault (par défaut : le dossier courant et ses parents)")
    sub = parser.add_subparsers(dest="command", required=True)
    event = sub.add_parser(
        "event",
        epilog=f"JSON keys on --input -: {vault_reader.keys_summary(*EVENT_KEYS)}",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    event.add_argument("--input", required=True, help=vault_reader.INPUT_HELP)
    feedback = sub.add_parser("feedback")
    feedback.add_argument("--input", help=vault_reader.INPUT_HELP)
    feedback.add_argument("--should-ask", action="store_true")
    feedback.add_argument("--skill")
    sub.add_parser("snapshot")
    sub.add_parser("author")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        result, code = run(args), 0
    except LogError as exc:
        result, code = {"error": str(exc)}, 1
    print(json.dumps(result, ensure_ascii=False))
    return code


if __name__ == "__main__":
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8")
    sys.exit(main())
