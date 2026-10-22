#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Le dossier inbox du vault (knowledge/scripts.md, new 13).

Commandes :
  list    liste les fichiers déposés dans inbox/ (tous formats, toute arborescence) avec leur taille,
          leur sha256 et l'état de leur résumé : new (aucun résumé), current (le résumé date de ce contenu), stale (le fichier a changé)
  promote <fichier> [--title …] [--origin …] [--dated AAAA-MM-JJ] [--author "rôle, organisation"] [--check-only]
          copie (jamais ne déplace) un fichier de inbox/ dans un artefact `source` (`src-<nnn>`, product-knowledge/sources/) et remplace par
          son identifiant chaque citation `inbox/<chemin>` des artefacts du vault (G-193) :
          le texte d'un .md ou d'un .txt est copié sous « Texte promu » ; un autre format ne garde que son résumé et son empreinte ;
          le résumé vient du résumé `<fichier>.md` quand il existe (sinon `digest: missing` et un emplacement à remplir) ;
          le même contenu déjà promu ne change rien (`promoted: false`, la source existante est nommée) ; un contenu qui a changé crée une
          nouvelle source qui `replaces` l'ancienne, mise à `retired` ; --check-only imprime ce qui serait fait sans rien écrire

Un résumé est un fichier dont le frontmatter contient `digest_of`, où qu'il soit ; il s'appelle comme sa source avec `.md` en plus.
Le script ne lit rien d'autre que les octets à hacher et les premières lignes d'un fichier .md ; lire un document est le travail du modèle.
Le vault est le plus proche dossier, depuis le dossier courant, qui contient agf-method/ (option --vault pour le forcer).
Chaque appel imprime un objet JSON ; code de sortie 0, 1 (vault introuvable ou entrée invalide) ou 2 (usage).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

import ids
import vault as vl

SKIPPED_FOLDERS = {".git", "node_modules"}
SKIPPED_FILES = {".DS_Store", "Thumbs.db", ".gitkeep"}
FRONTMATTER_LINES = 40
CHUNK = 1 << 20
SOURCE_TYPE = "source"
ORIGINS = ("stakeholder-claim", "document", "measurement", "direct-observation", "inference")
TEXT_SUFFIXES = (".md", ".txt")
# the folders whose artefacts cite the inbox: never `inbox/` itself, nor `agf-method/`, nor the frozen sources
CITING_FOLDERS = ("product-knowledge", "product-delivery", "architecture")
SOURCES_FOLDER = "product-knowledge/sources"
TO_FILL = "à préciser"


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


def resolve_inbox_file(vault: Path, given: str) -> Path:
    """The dropped file `given` names (absolute, relative to the working folder or to the vault); it must be a file under `inbox/`."""
    path = Path(given)
    candidates = [path] if path.is_absolute() else [Path.cwd() / path, vault / path]
    hit = next((c.resolve() for c in candidates if c.is_file()), None)
    if hit is None:
        raise vl.VaultError(f"{given}: file not found")
    if (vault / vl.INBOX_FOLDER).resolve() not in hit.parents:
        raise vl.VaultError(f"{given} is not under {vl.INBOX_FOLDER}/: only a dropped file is promoted")
    if digest_fields(hit):
        raise vl.VaultError(f"{given} is a digest, not a dropped file: promote the file it digests")
    return hit


def quoted(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def read_digest(path: Path) -> tuple[str, str] | None:
    """(title, summary) of the digest `<file>.md` next to a dropped file, or None.

    The summary is the digest's sections under `## Résumé`, at one level lower, without its `## Source` section (the frontmatter holds it).
    """
    digest = path.with_name(path.name + ".md")
    if not digest.is_file():
        return None
    _front, body = vl.split_frontmatter(vl.read_text(digest))
    title, kept, skip = "", [], False
    for line in body.split("\n"):
        if not title and line.startswith("# "):
            title = line[2:].strip()
            continue
        if line.startswith("## "):
            skip = line[3:].strip() == "Source"
            if skip:
                continue
            line = "#" + line
        if not skip and title:
            kept.append(line)
    return title, "\n".join(kept).strip("\n")


def fence_for(text: str) -> str:
    """A fence the text does not contain, so that the frozen text stays whole inside it."""
    for fence in ("```", "~~~"):
        if not re.search(rf"^{fence}", text, re.MULTILINE):
            return fence
    return "`" * (max(len(m) for m in re.findall(r"`+", text)) + 1)


def source_text(front: dict[str, str], title: str, summary: str | None, text: str | None, ident: str) -> str:
    keys = (
        "id",
        "type",
        "title",
        "status",
        "template_version",
        "origin",
        "dated",
        "from",
        "sha256",
        "author",
        "replaces",
    )
    lines = ["---"] + [f"{k}: {front[k]}" for k in keys] + ["---", "", f"# {ident} · {title}", "", "## Résumé", ""]
    lines.append(
        summary
        if summary
        else f"### Ce que dit le document\n\n- {TO_FILL}\n\n### Pistes\n\n- {TO_FILL}\n\n### Questions ouvertes\n\n- {TO_FILL}"
    )
    if text is not None:
        fence = fence_for(text)
        lines += ["", "## Texte promu", "", f"{fence}text", text.rstrip("\n"), fence]
    return "\n".join(lines) + "\n"


def read_promoted_text(path: Path) -> str | None:
    """The text of a `.md` or `.txt` file; None for any other format, or a file that is not UTF-8 text."""
    if path.suffix.lower() not in TEXT_SUFFIXES:
        return None
    try:
        return vl.read_text(path)
    except (OSError, UnicodeDecodeError):
        return None


def citing_files(vault: Path) -> list[Path]:
    found: list[Path] = []
    for name in CITING_FOLDERS:
        base = vault / name
        if base.is_dir():
            found += sorted(p for p in base.rglob("*.md") if p.is_file() and (vault / SOURCES_FOLDER) not in p.parents)
    return found


def citation_regex(rel: str) -> re.Pattern[str]:
    """`inbox/<rel>` as a whole path: not the end of a longer path (`…/x.md.md`, `…/x.mdx`, `…-2`) and not the end of another folder's name."""
    return re.compile(rf"(?<![\w/.-]){re.escape(rel)}(?![\w-]|\.\w)")


def rewrite_citations(vault: Path, rel: str, ident: str, apply: bool) -> list[dict[str, Any]]:
    """Every citation of `rel` (and of its digest `rel.md`, longer, first) in the artefacts becomes `ident`; the files changed, with their counts."""
    patterns = [citation_regex(rel + ".md"), citation_regex(rel)]
    changed: list[dict[str, Any]] = []
    for path in citing_files(vault):
        text = vl.read_text(path)
        total = 0
        for pattern in patterns:
            text, count = pattern.subn(ident, text)
            total += count
        if total:
            changed.append({"file": path.relative_to(vault).as_posix(), "citations": total})
            if apply:
                vl.write_text(path, text)
    return changed


def retire(path: Path) -> None:
    text = vl.read_text(path)
    front, _body = vl.split_frontmatter(text)
    if front is None or not re.search(r"^status: active$", front, re.MULTILINE):
        raise vl.VaultError(f"{path.name}: no `status: active` to retire in its frontmatter")
    vl.write_text(path, text.replace("\nstatus: active\n", "\nstatus: retired\n", 1))


def promote(vault_root: Path, args: argparse.Namespace) -> dict[str, Any]:
    if args.origin not in ORIGINS:
        raise vl.VaultError(f"origin {args.origin!r} is not one of: {', '.join(ORIGINS)}")
    if args.dated and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.dated):
        raise vl.VaultError(f"dated {args.dated!r} is not a date (YYYY-MM-DD)")
    path = resolve_inbox_file(vault_root, args.file)
    rel = path.relative_to(vault_root.resolve()).as_posix()
    digest = sha256_of(path)
    with vl.vault_lock(vault_root):
        vault = vl.Vault(vault_root)
        kind = vault.types.get(SOURCE_TYPE)
        if kind is None:
            raise vl.VaultError("this vault has no `source` artefact type: update the installation")
        earlier = [a for a in vault.of_type(SOURCE_TYPE) if not a.error and a.frontmatter.get("from") == rel]
        active = [a for a in earlier if a.status == "active"]
        for same in active:
            if same.frontmatter.get("sha256") == digest:
                return {
                    "command": "promote",
                    "applied": False,
                    "promoted": False,
                    "reason": "same hash: already promoted",
                    "id": same.id,
                    "path": same.rel,
                    "from": rel,
                    "sha256": digest,
                }
        replaced = active[-1] if active else None
        read = read_digest(path)
        title = args.title or (read[0] if read and read[0] else path.stem)
        found = ids.next_numbered(vault, kind, {"title": title}, None)
        text = read_promoted_text(path)
        front = {
            "id": found["id"],
            "type": SOURCE_TYPE,
            "title": quoted(title),
            "status": "active",
            "template_version": str(kind.definition.get("template_version", 1)),
            "origin": args.origin,
            "dated": args.dated or quoted(TO_FILL),
            "from": quoted(rel),
            "sha256": quoted(digest),
            "author": quoted(args.author or TO_FILL),
            "replaces": replaced.id if replaced and replaced.id else "null",
        }
        missing = [k for k, v in (("dated", args.dated), ("author", args.author)) if not v]
        if not read:
            missing.append("digest")
        result: dict[str, Any] = {
            "command": "promote",
            "applied": not args.check_only,
            "promoted": True,
            "id": found["id"],
            "path": found["path"],
            "from": rel,
            "sha256": digest,
            "text": text is not None,
            "digest": "present" if read else "missing",
            "replaces": replaced.id if replaced else None,
            "retired": [replaced.id] if replaced else [],
            "missing": missing,
        }
        with vl.transaction():
            if not args.check_only:
                target = vault_root / found["path"]
                target.parent.mkdir(parents=True, exist_ok=True)
                vl.write_text(target, source_text(front, title, read[1] if read else None, text, found["id"]))
                if replaced:
                    retire(replaced.path)
            result["rewritten"] = rewrite_citations(vault_root, rel, found["id"], not args.check_only)
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", help="racine du vault (par défaut : le dossier courant et ses parents)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    pro = sub.add_parser("promote")
    pro.add_argument("file", help="un fichier de inbox/ (chemin absolu, relatif au dossier courant ou au vault)")
    pro.add_argument("--title", help="titre de la source (par défaut : le titre du résumé, sinon le nom du fichier)")
    pro.add_argument(
        "--origin",
        default="document",
        help=f"origine de la preuve, l'une de : {', '.join(ORIGINS)} (par défaut : document)",
    )
    pro.add_argument("--dated", help=f"date propre du document, AAAA-MM-JJ (sinon « {TO_FILL} », à compléter)")
    pro.add_argument(
        "--author", help=f"auteur du document, un rôle et une organisation, jamais un nom (sinon « {TO_FILL} »)"
    )
    pro.add_argument("--check-only", action="store_true", help="imprime ce qui serait fait, n'écrit rien")
    return parser


def main(argv: list[str] | None = None) -> int:
    vl.configure_stdout()
    args = build_parser().parse_args(argv)
    try:
        vault = Path(args.vault).resolve() if args.vault else vl.find_vault(Path.cwd())
        if vault is None:
            raise vl.VaultError("no agf-method/ folder found")
        result, code = (list_inbox(vault) if args.command == "list" else promote(vault, args)), 0
    except vl.VaultError as error:
        result, code = {"error": str(error)}, 1
    print(json.dumps(result, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
