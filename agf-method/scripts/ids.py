#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Attribue les identifiants et les noms de fichier des artefacts (knowledge/scripts.md, new 3).

Commandes :
  next <type> --input -      {"title": "…"} donne {id, slug, file, path} ; ne crée rien, l'artefact est écrit juste après
  next <type> [--reserve] --input -   avec un tableau [{"title": "…"}, …], un lot : {"results": [...]} aux numéros qui se suivent (un objet refusé refuse tout) ;
                             --reserve note le dernier numéro rendu (agf-method/cache/, ignoré par git, sous verrou) : un appel parallèle prend le suivant
  next capability --input -  {"name": "…"} donne un cap-<nom> libre (cap-nfr est réservé) ; {"nfr": true} donne cap-nfr, refusé s'il existe déjà
  next <adr|screen> --input -   {"title": "…"} donne adr-<nnn> ou sc-<nnn>, comme pour les autres types numérotés (D111)
  next repository --input -  {"name": "…"} : l'identifiant d'un repository est son nom déclaré dans agf-method/config.toml, sans numéro ; refusé s'il n'est pas déclaré ou s'il existe déjà
  next <story|spike|bug> [--feature ftr-<nnn>] --input -   dans le dossier de la feature, sinon dans product-delivery/backlog/
  next requirement --capability cap-<nom> --input -   le requirement se range dans le dossier de sa capability
  patterns                   lecture seule : l'expression régulière de l'identifiant de chaque type et des identifiants locaux (`#d3`, `#q1`, `#ac2`, `#st1`)
  renumber <fichier> [--base main] [--apply]   après une collision, l'artefact entrant (absent de la branch de base) prend le numéro libre suivant
  rename-capability <ancien> <nouveau> [--apply]   renomme le dossier d'une capability et met à jour ses liens
  rename <id> --input - [--apply]   {"title": "…"} : le fichier (ou le dossier d'une feature) d'un artefact numéroté prend le slug du nouveau titre et son `title` est corrigé ; l'identifiant et les liens ne changent pas (G-148)

L'identifiant est le plus grand numéro du type dans le vault, plus un ; les fichiers ne sont jamais supprimés.
Le vault est le plus proche dossier, depuis le dossier courant, qui contient agf-method/ (option --vault pour le forcer).
Chaque appel imprime un objet JSON ; code de sortie 0, 1 (entrée invalide) ou 2 (usage).
`patterns` ajoute `"version": 1` à son objet.
Sans --apply, renumber, rename-capability et rename impriment seulement le plan ; avec --apply, ils l'exécutent.
Pour renumber, les liens sont mis à jour dans l'artefact entrant et dans les autres fichiers absents de la base ;
un fichier de la base modifié par la branch qui cite l'ancien identifiant est signalé dans `review`, jamais réécrit.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

import vault as vl

sys.dont_write_bytecode = True

RESERVED_CAPABILITY = "cap-nfr"


def capability_id(name: str) -> str:
    slug = vl.slugify(name, around=10**6)
    slug = slug.removeprefix("cap-")
    ident = f"cap-{slug}"
    if not slug or not re.fullmatch(vl.CAPABILITY, ident):
        raise vl.VaultError(
            f"name {name!r} does not give a valid capability ID (a French word, lowercase ASCII, starting with a letter)"
        )
    return ident


PATTERNS_VERSION = 1
LOCAL_IDS = {"decision": "d", "question": "q", "criterion": "ac", "state": "st"}  # the `#<entry>` of a link


def id_pattern(kind: vl.ArtefactType) -> str:
    """The regex a whole ID of the type matches, from the forms `vault.py` reads links with."""
    if kind.living:
        return f"^{kind.name}$"
    if kind.name == "capability":
        return f"^{vl.CAPABILITY}$"
    if kind.declared_name:
        return vl.REPOSITORY_NAME_RE.pattern
    return f"^{kind.trigram}-\\d{{3,}}$"


def patterns(vault: vl.Vault) -> dict[str, Any]:
    """The ID form of each type of the vault and of each local ID: a contract's key pattern is derived from these, never guessed."""
    types = {
        name: {"id_rule": "named" if name == "capability" else kind.id_rule, "pattern": id_pattern(kind)}
        for name, kind in sorted(vault.types.items())
    }
    return {"types": types, "entries": {name: f"^{prefix}\\d+$" for name, prefix in LOCAL_IDS.items()}}


KEYS = {
    "capability": ((), ("name", "nfr")),
    "repository": (("name",), ()),
    "numbered": (("title",), ()),
}


def check_item_keys(kind: vl.ArtefactType, data: dict[str, Any]) -> None:
    group = "capability" if kind.name == "capability" else "repository" if kind.declared_name else "numbered"
    vl.check_keys(f"next {kind.name}", data, *KEYS[group])


def next_capability(vault: vl.Vault, data: dict[str, Any]) -> dict[str, str]:
    if data.get("nfr") is True:
        ident = RESERVED_CAPABILITY
    else:
        ident = capability_id(vl.text_field(data, "name", required=True))
        if ident == RESERVED_CAPABILITY:
            raise vl.VaultError(
                f'{RESERVED_CAPABILITY} is reserved for product-wide non-functional requirements: pass {{"nfr": true}}'
            )
    folder = vault.root / "product-knowledge/capabilities" / ident
    if vault.by_id(ident) or folder.exists():
        raise vl.VaultError(f"{ident} already exists")
    kind = vault.types["capability"]
    path = kind.render_path(name=ident[4:])
    return {"id": ident, "slug": ident[4:], "file": Path(path).name, "path": path}


def next_repository(vault: vl.Vault, kind: vl.ArtefactType, data: dict[str, Any]) -> dict[str, str]:
    """A repository takes its declared name: no number, the file is `<name>.md` (D111)."""
    name = vl.text_field(data, "name", required=True)
    if not vl.REPOSITORY_NAME_RE.match(name):
        raise vl.VaultError(f"name {name!r} is not a valid repository name (lowercase letters, digits and dashes)")
    declared = [r["name"] for r in vault.declared_repositories()]
    if declared and name not in declared:
        raise vl.VaultError(
            f"{name} is not declared in agf-method/config.toml (declared: {', '.join(declared)}): declare it first"
        )
    path = kind.render_path(name=name)
    if vault.by_id(name) or (vault.root / path).exists():
        raise vl.VaultError(f"{name} already exists")
    return {"id": name, "slug": name, "file": Path(path).name, "path": path}


def next_numbered(
    vault: vl.Vault,
    kind: vl.ArtefactType,
    data: dict[str, Any],
    capability: str | None,
    feature: str | None = None,
    offset: int = 0,
) -> dict[str, str]:
    standalone = kind.definition.get("standalone_path")
    if feature and not standalone:
        raise vl.VaultError(f"--feature applies only to tickets (story, spike, bug), not to a {kind.name}")
    title = vl.text_field(data, "title", required=True)
    slug = vl.slugify(title)
    if not slug:
        raise vl.VaultError("title gives an empty slug")
    ident = f"{kind.trigram}-{vault.highest(kind.name) + 1 + offset:03d}"  # offset: the earlier items of a batch
    parts = {"nnn": ident.split("-", 1)[1], "slug": slug}
    if "<name>" in kind.path:
        if not capability:
            raise vl.VaultError(f"a {kind.name} belongs to a capability: pass --capability cap-<name>")
        owner = vault.find(capability)
        if owner is None or owner.type != "capability":
            raise vl.VaultError(f"{capability} is not a capability of this vault")
        parts["name"] = capability[4:]
    if standalone:
        if feature:
            owner = vault.find(feature)
            if owner is None or owner.type != "feature":
                raise vl.VaultError(f"{feature} is not a feature of this vault")
            path = f"{owner.rel.rsplit('/', 1)[0]}/{ident}-{slug}.md"
        else:
            path = standalone.replace("<nnn>", parts["nnn"]).replace("<slug>", slug)
    else:
        path = kind.render_path(**parts)
    return {"id": ident, "slug": slug, "file": Path(path).name, "path": path}


def relink(text: str, old: str, new: str) -> tuple[str, int]:
    """The text with every link to `old` (entries kept: `old#d3`) pointing to `new`, and how many were changed."""
    masked = re.sub(r"ck:\S+", lambda m: " " * len(m.group(0)), vl.mask(text))
    out, last, count = [], 0, 0
    for match in vl.LINK_RE.finditer(masked):
        if match.group("id") == old:
            out += [text[last : match.start("id")], new]
            last, count = match.end("id"), count + 1
    out.append(text[last:])
    return "".join(out), count


def renamed_part(rel: str, old: str, new: str, *, folder: bool) -> tuple[str, str]:
    """(path up to the part that carries `old`, the same path with that part renamed): what to move.

    The part is `old-slug` or `old.md` (a file or a feature folder), or the folder `old` itself.
    """
    parts = rel.split("/")
    for i, part in enumerate(parts):
        if part == old if folder else (part.startswith(f"{old}-") or part == f"{old}.md"):
            before = "/".join(parts[:i])
            prefix = f"{before}/" if before else ""
            return f"{prefix}{part}", f"{prefix}{new}{part[len(old) :]}"
    raise vl.VaultError(f"{rel}: no part of the path carries {old}")


def git(root: Path, *argv: str) -> str:
    try:
        done = subprocess.run(["git", *argv], cwd=root, capture_output=True, text=True, encoding="utf-8", check=False)
    except OSError as error:
        raise vl.VaultError(f"git is not available: {error}") from error
    if done.returncode != 0:
        raise vl.VaultError(f"git {' '.join(argv)} failed: {done.stderr.strip()}")
    return done.stdout


def move(root: Path, source: str, target: str) -> None:
    (root / target).parent.mkdir(parents=True, exist_ok=True)
    os.rename(root / source, root / target)


def apply_plan(root: Path, updates: dict[str, str], moves: list[tuple[str, str]]) -> None:
    for rel, text in updates.items():
        vl.write_text(root / rel, text)
    for source, target in moves:
        move(root, source, target)


def plan_result(
    command: str,
    old: str,
    new: str,
    applied: bool,
    counts: dict[str, int],
    moves: list[tuple[str, str]],
    review: list[str],
) -> dict[str, Any]:
    return {
        "command": command,
        "applied": applied,
        "id": {"from": old, "to": new},
        "renames": [{"from": a, "to": b} for a, b in moves],
        "updates": [{"file": f, "links": n} for f, n in sorted(counts.items())],
        "review": review,
    }


def renumber(root: Path, vault: vl.Vault, given: str, base: str, apply: bool) -> dict[str, Any]:
    path = Path(given)
    hit = next(
        (c.resolve() for c in ([path] if path.is_absolute() else [Path.cwd() / path, root / path]) if c.is_file()), None
    )
    art = next((a for a in vault.artefacts if hit is not None and a.path.resolve() == hit), None)
    if art is None:
        raise vl.VaultError(f"{given}: not an artefact of the vault (product-knowledge/ or product-delivery/)")
    kind = vault.types.get(art.type or "")
    if (
        kind is None
        or kind.living
        or kind.name == "capability"
        or not art.id
        or not art.id.startswith(f"{kind.trigram}-")
    ):
        raise vl.VaultError(
            f"{art.rel}: only a numbered artefact can be renumbered (not a living document, a capability or a repository)"
        )
    on_base = set(git(root, "ls-tree", "-r", "--name-only", base, "--", ".").split("\n"))
    if art.rel in on_base:
        raise vl.VaultError(
            f"{art.rel} exists on {base}: only the incoming artefact, absent from the base, is renumbered"
        )
    old = art.id
    new = f"{kind.trigram}-{vault.highest(kind.name) + 1:03d}"
    changed = set(git(root, "diff", "--name-only", "--relative", base, "--", ".").split("\n"))
    updates: dict[str, str] = {}
    counts: dict[str, int] = {}
    review: list[str] = []
    for other in vault.artefacts:
        if other.rel in on_base:
            if other.rel in changed and any(link.id == old for link in vl.find_links(other.text)):
                review.append(other.rel)
            continue
        text, count = relink(other.text, old, new)
        if count:
            updates[other.rel], counts[other.rel] = text, count
    moves = [renamed_part(art.rel, old, new, folder=False)]
    return finish("renumber", root, old, new, updates, counts, moves, review, apply)


def finish(
    command: str,
    root: Path,
    old: str,
    new: str,
    updates: dict[str, str],
    counts: dict[str, int],
    moves: list[tuple[str, str]],
    review: list[str],
    apply: bool,
) -> dict[str, Any]:
    if apply:
        apply_plan(root, updates, moves)
    return plan_result(command, old, new, apply, counts, moves, review)


def rename_capability(root: Path, vault: vl.Vault, old: str, new: str, apply: bool) -> dict[str, Any]:
    for ident in (old, new):
        if not re.fullmatch(vl.CAPABILITY, ident):
            raise vl.VaultError(f"{ident!r} is not a capability ID (cap-<name>)")
    if RESERVED_CAPABILITY in (old, new):
        raise vl.VaultError(f"{RESERVED_CAPABILITY} is reserved: it cannot be renamed or taken")
    owner = vault.find(old)
    if owner is None or owner.type != "capability":
        raise vl.VaultError(f"{old} is not a capability of this vault")
    if vault.by_id(new) or (root / "product-knowledge/capabilities" / new).exists():
        raise vl.VaultError(f"{new} already exists")
    updates: dict[str, str] = {}
    counts: dict[str, int] = {}
    for art in vault.artefacts:
        text, count = relink(art.text, old, new)
        if count:
            updates[art.rel], counts[art.rel] = text, count
    return finish(
        "rename-capability",
        root,
        old,
        new,
        updates,
        counts,
        [renamed_part(owner.rel, old, new, folder=True)],
        [],
        apply,
    )


def retitled(text: str, title: str) -> str:
    """The text with the frontmatter `title` set to `title` (quoted when YAML would read it otherwise)."""
    source, _body = vl.split_frontmatter(text)
    head = text[: 4 + len(source or "")]
    value = json.dumps(title, ensure_ascii=False) if re.search(r"[:#]|^[-'\"\[{&*!|>%@`]", title) else title
    new_head, count = re.subn(r"^title:[^\n]*$", lambda _m: f"title: {value}", head, count=1, flags=re.MULTILINE)
    if count != 1:
        raise vl.VaultError("no title line in the frontmatter")
    return new_head + text[len(head) :]


def rename(root: Path, vault: vl.Vault, ident: str, data: dict[str, Any], apply: bool) -> dict[str, Any]:
    """Give a numbered artefact the file name of a corrected title: the ID stays, so no link changes (G-148)."""
    vl.check_keys("rename", data, ("title",), ())
    art = vault.find(ident)
    kind = vault.types.get(art.type or "") if art else None
    if art is None or kind is None:
        raise vl.VaultError(f"{ident} is not an artefact of this vault")
    if kind.name == "capability":
        raise vl.VaultError(f"{ident} is a capability: its name is its folder, use rename-capability")
    if kind.living or kind.declared_name:
        raise vl.VaultError(f"{ident}: only a numbered artefact can be renamed (not a living document or a repository)")
    title = vl.text_field(data, "title", required=True)
    slug = vl.slugify(title)
    if not slug:
        raise vl.VaultError("title gives an empty slug")
    parts = art.rel.split("/")
    at = max(i for i, part in enumerate(parts) if part.startswith(f"{ident}-") or part == f"{ident}.md")
    suffix = ".md" if parts[at].endswith(".md") else ""
    parts[at] = f"{ident}-{slug}{suffix}"
    moves: list[tuple[str, str]] = []
    source = "/".join(art.rel.split("/")[: at + 1])
    target = "/".join(parts[: at + 1])
    if source != target:
        if (root / target).exists():
            raise vl.VaultError(f"{target} already exists")
        moves.append((source, target))
    updates = {art.rel: retitled(art.text, title)} if title != art.title else {}
    return finish("rename", root, ident, ident, updates, {art.rel: 0} if updates else {}, moves, [], apply)


def run(args: argparse.Namespace) -> dict[str, Any]:
    root = Path(args.vault) if args.vault else vl.find_vault(Path.cwd())
    if root is None or not (root / "agf-method").is_dir():
        raise vl.VaultError("no agf-method/ folder found above the working directory: run agf-setup first")
    root = root.resolve()
    vault = vl.Vault(root)
    if args.command == "patterns":
        return {"version": PATTERNS_VERSION, **patterns(vault)}
    if args.command == "renumber":
        return renumber(root, vault, args.file, args.base, args.apply)
    if args.command == "rename-capability":
        return rename_capability(root, vault, args.old, args.new, args.apply)
    if args.command == "rename":
        return rename(root, vault, args.id, vl.read_json_input(args.input), args.apply)
    kind = vault.types.get(args.type)
    if kind is None:
        raise vl.VaultError(f"unknown artefact type {args.type!r}; known: {', '.join(sorted(vault.types))}")
    if kind.living:
        raise vl.VaultError(f"{kind.name} is a living document: it has no ID and a fixed name ({kind.path})")
    items, many = vl.read_json_batch(args.input)
    numbered = kind.name != "capability" and not kind.declared_name
    if args.reserve and not numbered:
        raise vl.VaultError(f"--reserve applies to numbered types, not to a {kind.name}")
    if args.reserve:  # the lock is taken before the numbers are read, so two reservations never get the same one
        with vl.vault_lock(root):
            return issue(root, kind, items, many, args, reserve=True)
    return issue(root, kind, items, many, args, reserve=False)


def issue(
    root: Path,
    kind: vl.ArtefactType,
    items: list[dict[str, Any]],
    many: bool,
    args: argparse.Namespace,
    *,
    reserve: bool,
) -> dict[str, Any]:
    vault = vl.Vault(root)
    results: list[dict[str, str]] = []
    for data in items:
        check_item_keys(kind, data)
        if kind.name == "capability":
            found = next_capability(vault, data)
        elif kind.declared_name:
            found = next_repository(vault, kind, data)
        else:
            found = next_numbered(vault, kind, data, args.capability, args.feature, offset=len(results))
        if any(found["id"] == earlier["id"] for earlier in results):
            raise vl.VaultError(f"{found['id']} comes twice in the batch")
        results.append(found)
    if reserve:
        vl.reserve_number(root, kind.trigram, int(results[-1]["id"].rsplit("-", 1)[1]))
    return {"results": results} if many else results[0]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", help="racine du vault (par défaut : le dossier courant et ses parents)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("patterns")
    num = sub.add_parser("renumber")
    num.add_argument("file")
    num.add_argument("--base", default="main", help="branch de base (par défaut : main)")
    num.add_argument("--apply", action="store_true")
    cap = sub.add_parser("rename-capability")
    cap.add_argument("old")
    cap.add_argument("new")
    cap.add_argument("--apply", action="store_true")
    ren = sub.add_parser("rename")
    ren.add_argument("id")
    ren.add_argument("--input", required=True, help=vl.INPUT_HELP)
    ren.add_argument("--apply", action="store_true")
    nxt = sub.add_parser(
        "next",
        epilog="JSON keys on --input -: "
        + "; ".join(f"{name}: {vl.keys_summary(*keys)}" for name, keys in KEYS.items()),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    nxt.add_argument("type")
    nxt.add_argument("--input", required=True, help=vl.INPUT_HELP)
    nxt.add_argument(
        "--feature", help="feature du ticket (ftr-<nnn>) ; sans elle, le ticket va dans product-delivery/backlog/"
    )
    nxt.add_argument("--capability", help="capability du requirement (cap-<nom>)")
    nxt.add_argument(
        "--reserve",
        action="store_true",
        help="note le dernier numéro rendu dans agf-method/cache/ : un autre appel, même en parallèle, ne le rend plus",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    vl.configure_stdout()
    args = build_parser().parse_args(argv)
    try:
        result, code = run(args), 0
    except vl.VaultError as error:
        result, code = {"error": str(error)}, 1
    print(json.dumps(result, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
