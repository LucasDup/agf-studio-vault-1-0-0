#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Serve the company knowledge shipped in agf-method/company-knowledge/ (read-only).

Usage:
  company_knowledge.py toc [--source <file stem>]
  company_knowledge.py search --input -      (JSON {"query": "...", "limit": 5})
  company_knowledge.py get <id> [--pin <version>] [--no-text]
  company_knowledge.py check

One JSON object on stdout. Exit codes: 0 done, 1 findings or bad input, 2 usage.
Contract: knowledge/company-knowledge.md.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import vault

sys.dont_write_bytecode = True

PROVIDER = "files"
ROOT = Path(__file__).resolve().parent.parent / "company-knowledge"
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")


class Unavailable(Exception):
    pass


def fold(text: str) -> str:
    """Lowercase and strip accents."""
    return "".join(c for c in unicodedata.normalize("NFKD", text.lower()) if not unicodedata.combining(c))


def slug(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", fold(title)).strip("-")


def version(text: str) -> str:
    lines = [line.rstrip() for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n")]
    normal = "\n".join(lines).rstrip() + "\n"
    return hashlib.sha256(normal.encode("utf-8")).hexdigest()[:7]


def read(path: Path) -> str:
    return path.read_bytes().decode("utf-8").replace("\r\n", "\n")


def parse_file(path: Path) -> list[dict]:
    """Sections of one file: the whole file (its stem), then every heading below its title."""
    stem = path.stem
    lines = read(path).split("\n")
    heads: list[tuple[int, int, str]] = []  # (line index, level, title)
    fenced = False
    for i, line in enumerate(lines):
        if FENCE.match(line):
            fenced = not fenced
            continue
        m = None if fenced else HEADING.match(line)
        if m:
            heads.append((i, len(m.group(1)), m.group(2)))
    sections = []
    title = heads[0][2] if heads and heads[0][1] == 1 else stem
    whole = "\n".join(lines).rstrip() + "\n"
    sections.append({"id": stem, "title": title, "level": 1, "source": stem, "text": whole})
    stack: list[tuple[int, str]] = []
    for n, (i, level, head) in enumerate(heads):
        if level == 1 and n == 0:
            continue
        while stack and stack[-1][0] >= level:
            stack.pop()
        stack.append((level, slug(head)))
        end = len(lines)
        for j, lvl, _ in heads[n + 1 :]:
            if lvl <= level:
                end = j
                break
        text = "\n".join(lines[i:end]).rstrip() + "\n"
        sections.append(
            {
                "id": f"{stem}#{'/'.join(s for _, s in stack)}",
                "title": head,
                "level": level,
                "source": stem,
                "text": text,
            }
        )
    return sections


def load() -> list[dict]:
    folder = ROOT / "enterprise-constraints-bpi"
    if not folder.is_dir():
        raise Unavailable(f"Dossier introuvable : {folder}")
    sections: list[dict] = []
    for path in sorted(folder.glob("*.md")):
        if path.name == "index.md":
            continue
        sections.extend(parse_file(path))
    for s in sections:
        s["version"] = version(s["text"])
    return sections


def snippet(s: dict, words: list[str]) -> str:
    for line in s["text"].split("\n"):
        if any(w in fold(line) for w in words):
            return line.strip()[:200]
    return s["title"]


def cmd_toc(args) -> dict:
    sections = load()
    if args.source:
        sections = [s for s in sections if s["source"] == args.source]
    return {
        "provider": PROVIDER,
        "sections": [
            {
                "id": s["id"],
                "title": s["title"],
                "level": s["level"],
                "size": len(s["text"].encode()),
                "version": s["version"],
            }
            for s in sections
        ],
    }


def cmd_search(args) -> dict:
    try:
        text = vault.read_input_text(args.input)
    except vault.VaultError as e:
        raise ValueError(str(e)) from e
    try:
        data = json.loads(text)
        words = fold(str(data["query"])).split()
        limit = int(data.get("limit", 5))
    except (ValueError, KeyError, TypeError):
        raise ValueError('Entrée attendue : {"query": "...", "limit": 5}')
    if not words:
        raise ValueError("La requête est vide.")
    results = []
    for s in load():
        hay = fold(s["title"] + "\n" + s["text"])
        if all(w in hay for w in words):
            results.append({"id": s["id"], "title": s["title"], "version": s["version"], "snippet": snippet(s, words)})
            if len(results) >= limit:
                break
    return {"provider": PROVIDER, "results": results}


def cmd_get(args) -> dict:
    for s in load():
        if s["id"] == args.id:
            out = {
                "provider": PROVIDER,
                "id": s["id"],
                "title": s["title"],
                "version": s["version"],
                "source": s["source"],
            }
            if not args.no_text:
                out["text"] = s["text"]
            if args.pin is not None:
                out["changed"] = args.pin != s["version"]
            return out
    raise LookupError(args.id)


def cmd_check(args) -> dict:
    folder = ROOT / "enterprise-constraints-bpi"
    problems = []
    seen: set[str] = set()
    sections = load()
    for s in sections:
        if s["id"] in seen:
            problems.append(f"Identifiant en double : {s['id']}")
        seen.add(s["id"])
    for path in sorted(folder.glob("*.md")):
        if not read(path).strip():
            problems.append(f"Fichier vide : {path.name}")
    return {"provider": PROVIDER, "ok": not problems, "sections": len(sections), "problems": problems}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Serve the company knowledge (read-only).")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("toc")
    p.add_argument("--source")
    p.set_defaults(fn=cmd_toc)
    p = sub.add_parser("search")
    p.add_argument("--input", required=True, help=vault.INPUT_HELP)
    p.set_defaults(fn=cmd_search)
    p = sub.add_parser("get")
    p.add_argument("id")
    p.add_argument("--pin")
    p.add_argument("--no-text", action="store_true")
    p.set_defaults(fn=cmd_get)
    p = sub.add_parser("check")
    p.set_defaults(fn=cmd_check)
    try:
        args = parser.parse_args(argv)
    except SystemExit as e:
        return 0 if e.code in (0, None) else 2
    try:
        result = args.fn(args)
    except Unavailable as e:
        result = {"error": "unavailable", "message": str(e)}
    except LookupError as e:
        result = {"error": "not-found", "id": str(e), "message": f"Section introuvable : {e}"}
    except ValueError as e:
        result = {"error": "bad-input", "message": str(e)}
    json.dump(result, sys.stdout, ensure_ascii=False)
    sys.stdout.write("\n")
    return 1 if "error" in result or result.get("ok") is False else 0


if __name__ == "__main__":
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if isinstance(stream, io.TextIOWrapper):
            stream.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
