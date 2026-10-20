#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Le dossier inbox du vault (knowledge/scripts.md, new 13).

Commandes :
  list    liste les fichiers déposés dans inbox/ (tous formats, toute arborescence) avec leur taille,
          leur sha256 et l'état de leur résumé : new (aucun résumé), current (le résumé date de ce contenu), stale (le fichier a changé)

Un résumé est un fichier dont le frontmatter contient `digest_of`, où qu'il soit ; il s'appelle comme sa source avec `.md` en plus.
Le script ne lit rien d'autre que les octets à hacher et les premières lignes d'un fichier .md ; lire un document est le travail du modèle.
Le vault est le plus proche dossier, depuis le dossier courant, qui contient agf-method/ (option --vault pour le forcer).
Chaque appel imprime un objet JSON ; code de sortie 0, 1 (vault introuvable) ou 2 (usage).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

import vault as vl

SKIPPED_FOLDERS = {".git", "node_modules"}
SKIPPED_FILES = {".DS_Store", "Thumbs.db", ".gitkeep"}
FRONTMATTER_LINES = 40
CHUNK = 1 << 20


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while chunk := handle.read(CHUNK):
            digest.update(chunk)
    return digest.hexdigest()


def digest_fields(path: Path) -> dict[str, str] | None:
    """The `digest_of` and `source_sha256` of a .md file's frontmatter, or None when it is not a digest."""
    if path.suffix.lower() != ".md":
        return None
    with open(path, encoding="utf-8", errors="replace", newline="") as handle:
        lines = [handle.readline().rstrip("\r\n") for _ in range(FRONTMATTER_LINES)]
    if not lines or lines[0] != "---":
        return None
    fields: dict[str, str] = {}
    for line in lines[1:]:
        if line == "---":
            break
        key, sep, value = line.partition(":")
        if sep and key in ("digest_of", "source_sha256", "digested"):
            fields[key] = value.strip().strip("\"'")
    return fields if fields.get("digest_of") else None


def list_inbox(vault: Path) -> dict[str, object]:
    base = vault / vl.INBOX_FOLDER
    files: list[Path] = []
    skipped: list[dict[str, str]] = []
    if base.is_dir():
        for folder, dirs, names in os.walk(base):
            dirs[:] = sorted(d for d in dirs if d not in SKIPPED_FOLDERS)
            files.extend(Path(folder) / n for n in sorted(names) if n not in SKIPPED_FILES)
    digests: dict[Path, dict[str, str]] = {}
    sources: list[Path] = []
    for path in files:
        try:
            found = digest_fields(path)
        except OSError as error:
            skipped.append({"path": path.relative_to(vault).as_posix(), "reason": f"unreadable: {error.strerror}"})
            continue
        if found:
            digests[path] = found
        else:
            sources.append(path)
    entries = []
    for path in sources:
        rel = path.relative_to(vault).as_posix()
        mine = digests.get(path.with_name(path.name + ".md"))
        try:
            size, sha = path.stat().st_size, sha256_of(path)
        except OSError as error:
            skipped.append({"path": rel, "reason": f"unreadable: {error.strerror}"})
            continue
        state = "new" if mine is None else "current" if mine.get("source_sha256") == sha else "stale"
        entries.append({"path": rel, "size": size, "sha256": sha, "digest": state})
    kept = []
    for path, found in digests.items():
        source = path.with_name(path.name[: -len(".md")])
        kept.append(
            {
                "path": path.relative_to(vault).as_posix(),
                "digest_of": found["digest_of"],
                "source_sha256": found.get("source_sha256", ""),
                "source_present": source in sources or source.is_file(),
            }
        )
    by_path = lambda item: item["path"]
    entries.sort(key=by_path)
    kept.sort(key=by_path)
    skipped.sort(key=by_path)
    counts = {state: sum(1 for e in entries if e["digest"] == state) for state in ("new", "current", "stale")}
    return {
        "inbox": vl.INBOX_FOLDER,
        "count": len(entries),
        "counts": counts,
        "files": entries,
        "digests": kept,
        "skipped": skipped,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", help="racine du vault (par défaut : le dossier courant et ses parents)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    return parser


def main(argv: list[str] | None = None) -> int:
    vl.configure_stdout()
    args = build_parser().parse_args(argv)
    try:
        vault = Path(args.vault).resolve() if args.vault else vl.find_vault(Path.cwd())
        if vault is None:
            raise vl.VaultError("no agf-method/ folder found")
        result, code = list_inbox(vault), 0
    except vl.VaultError as error:
        result, code = {"error": str(error)}, 1
    print(json.dumps(result, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
