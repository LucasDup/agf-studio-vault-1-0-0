#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Journal de session : la mémoire de travail d'un travail en cours (knowledge/scripts.md, row 8), forké du memlog de BMAD.

Un session log est la trace chronologique et dense de ce qui a compté dans un travail : une ligne par entrée, ajoutée à la fin,
jamais modifiée ni supprimée. Il permet de reprendre le travail ; ce n'est pas un livrable (les artefacts s'en déduisent).
Les journaux sont personnels et ignorés par git : `agf-method/sessions/<nom>.memlog.md`.

Le nom est l'identifiant de l'artefact visé (`ftr-012`, `opp-007`, `prd`, `architecture`), pour que le retour au travail reprenne
la même session ; sinon `<AAAA-MM-JJ>-<slug>`.

Invariants (ceux du memlog de BMAD) :
  1. Ajout seul, chronologique : aucune commande ne modifie ni ne supprime une entrée, et rien n'est jamais supprimé.
  2. Écriture à l'aveugle : chaque commande écrit sans relire et rend l'état en un objet JSON ; `append` ajoute sa ligne par une
     seule écriture en ajout, donc des ajouts parallèles ne se perdent pas.
  3. Pas de statut : « terminé » est un fait, donc une entrée. Les événements de clôture sont `captured` (tout ce qui comptait est
     dans un artefact ou mis de côté, REQ-16.8) et `abandoned` ; une entrée ajoutée après eux rouvre la session.

Écritures atomiques : `init` et `set` écrivent un fichier temporaire, le synchronisent, puis le renomment sur la cible.

Forme du fichier :

    ---
    topic: Relances automatiques
    goal: cadrer la feature
    updated: 2026-10-07T14:22
    ---

    - 2026-10-07 (idea) relancer 7 jours après l'échéance
    - 2026-10-07 (decision) une seule relance en v0
    - 2026-10-08 (event) captured

Le texte entre toujours en JSON sur l'entrée standard (`--input -`), jamais en argument ; le nom de session reste un argument.
Commandes (la cible est `--session NOM` dans le vault, ou `--path FICHIER`) :
  init   [--session NOM | --path FICHIER] --input -    {"fields": {"topic": …}, "session": …, "slug": …} crée le session log (erreur s'il existe, sauf avec `--new-round` : le nouveau log s'appelle alors `<nom>-<AAAA-MM-JJ>`, puis `-2`, `-3`…, l'ancien reste tel quel et la sortie nomme le fichier, G-171) ; `session` dans l'entrée vaut `--session` (les deux, différents : erreur) ; sans cible, `slug` donne `<AAAA-MM-JJ>-<slug>` du jour
  append <cible> --input -                             {"text": …, "type": …, "by": …} ajoute une entrée datée à la fin ; type `event` et texte `captured` ou `abandoned` clôt la session
  set    <cible> --input -                             {"key": …, "value": …} fixe ou remplace un champ de l'en-tête
  keep   --session NOM --entry N                       copie l'entrée n du session log (à partir de 1) dans l'historique partagé `product-delivery/history/<NOM>.md` et ajoute l'événement `kept` (REQ-16.8, D73) ; aucun texte en entrée
  show   [--session NOM | --path FICHIER]              imprime le session log en un objet JSON {memlog, header, entries (une chaîne chacune, dans l'ordre), closed} ; session inconnue : erreur, code 1 ; sert à reprendre une session ouverte
  list   [--stale-days N]                              les sessions ouvertes ; périmée après 14 jours sans entrée

Chaque entrée porte la date du jour ; la dernière entrée (à défaut, `updated`) donne l'ancienneté de la session.
Un événement de clôture ferme la session quel qu'en soit l'auteur ; une entrée ajoutée après lui la rouvre.
Le vault est le plus proche dossier, depuis le dossier courant, qui contient agf-method/ (option --vault pour le forcer).
Chaque appel imprime un objet JSON ; code de sortie 0, 1 (entrée invalide) ou 2 (usage).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

import vault as vl  # pyright: ignore[reportMissingImports]

sys.dont_write_bytecode = True

SESSIONS = "agf-method/sessions"
SUFFIX = ".memlog.md"
LIVING_NAMES = ("prd", "architecture", "design", "experience", "product-glossary")
DATED_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*$")
ROUND_RE = re.compile(r"^(.+)-\d{4}-\d{2}-\d{2}(?:-\d+)?$")  # `init --new-round`: <name>-<YYYY-MM-DD>[-<n>]
CLOSING = ("captured", "abandoned")
STALE_DAYS = 14


def now() -> str:
    return datetime.now().strftime("%Y-%m-%dT%H:%M")


def session_name(name: str) -> str:
    if name in LIVING_NAMES or vl.ID_RE.match(name) or DATED_RE.match(name):
        return name
    new_round = ROUND_RE.match(name)
    if new_round and (new_round[1] in LIVING_NAMES or vl.ID_RE.match(new_round[1])):
        return name
    raise vl.VaultError(f"session name {name!r}: use an artefact ID (ftr-012, prd) or <YYYY-MM-DD>-<slug>")


def sessions_dir(args: argparse.Namespace) -> Path:
    root = Path(args.vault) if args.vault else vl.find_vault(Path.cwd())
    if root is None or not (root / "agf-method").is_dir():
        raise vl.VaultError("no agf-method/ folder found above the working directory: run agf-setup first")
    return root / SESSIONS


def resolve(args: argparse.Namespace, data: dict[str, Any] | None = None) -> Path:
    """The memlog file: an explicit --path, or agf-method/sessions/<name>.memlog.md."""
    if args.path:
        return Path(args.path)
    name = args.session
    given = vl.text_field(data or {}, "session")
    if name and given and name != given:
        raise vl.VaultError(f"--session {name!r} and the input's session {given!r} differ: give one")
    name = name or given or None
    if name is None:
        slug = vl.slugify(vl.text_field(data or {}, "slug"))
        if not slug:
            raise vl.VaultError("init needs --session, --path, a session or a slug in the input")
        name = f"{datetime.now().strftime('%Y-%m-%d')}-{slug}"
    return sessions_dir(args) / f"{session_name(name)}{SUFFIX}"


def split(text: str) -> tuple[dict, str]:
    """Return (frontmatter dict in source order, body str). Frontmatter is plain key: value.

    The closing fence is the first line that is *exactly* `---`, so a `---` inside a
    field value (topic/goal are free user text) never truncates the frontmatter.
    """
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        raise vl.VaultError("the session log has no frontmatter")
    end = next((i for i in range(1, len(lines)) if lines[i] == "---"), None)
    if end is None:
        raise vl.VaultError("the session log frontmatter is not terminated")
    meta: dict[str, str] = {}
    for line in lines[1:end]:
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, "\n".join(lines[end + 1 :]).lstrip("\n")


def render(meta: dict, body: str) -> str:
    # Neutralize newlines in values so a multi-line field can't break the fence on re-read.
    fm = "\n".join(f"{k}: {' '.join(str(v).splitlines())}" for k, v in meta.items())
    return "---\n" + fm + "\n---\n\n" + body.rstrip("\n") + "\n"


def touch(meta: dict) -> None:
    """Stamp `updated` and keep it last so the field order stays predictable."""
    meta.pop("updated", None)
    meta["updated"] = now()


def write_atomic(path: Path, text: str) -> None:
    """Temp + flush + fsync + atomic rename, so a crash never half-writes an entry."""
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def append_line(path: Path, text: str) -> None:
    """Add text at end of file in one OS append write, then sync it to disk. Never creates the file."""
    data = text.encode("utf-8")  # always \n line endings
    if sys.platform != "win32":
        fd = os.open(path, os.O_WRONLY | os.O_APPEND)
        try:
            if os.write(fd, data) != len(data):
                raise OSError(f"short write appending to {path}")
            os.fsync(fd)
        finally:
            os.close(fd)
        return
    # The CRT's append mode seeks then writes in two steps; a handle with only
    # FILE_APPEND_DATA access makes Windows itself place every write at end of file.
    import ctypes
    from ctypes import wintypes

    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    k32.CreateFileW.argtypes = [
        wintypes.LPCWSTR,
        wintypes.DWORD,
        wintypes.DWORD,
        ctypes.c_void_p,
        wintypes.DWORD,
        wintypes.DWORD,
        wintypes.HANDLE,
    ]
    k32.CreateFileW.restype = wintypes.HANDLE
    k32.WriteFile.argtypes = [
        wintypes.HANDLE,
        ctypes.c_char_p,
        wintypes.DWORD,
        ctypes.POINTER(wintypes.DWORD),
        ctypes.c_void_p,
    ]
    k32.WriteFile.restype = wintypes.BOOL
    k32.FlushFileBuffers.argtypes = [wintypes.HANDLE]
    k32.FlushFileBuffers.restype = wintypes.BOOL
    k32.CloseHandle.argtypes = [wintypes.HANDLE]
    file_append_data, share_all, open_existing, normal = 0x4, 0x7, 3, 0x80
    handle = k32.CreateFileW(str(path), file_append_data, share_all, None, open_existing, normal, None)
    if handle is None or handle == wintypes.HANDLE(-1).value:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        written = wintypes.DWORD()
        if not k32.WriteFile(handle, data, len(data), ctypes.byref(written), None):
            raise ctypes.WinError(ctypes.get_last_error())
        if written.value != len(data):
            raise OSError(f"short write appending to {path}")
        if not k32.FlushFileBuffers(handle):
            raise ctypes.WinError(ctypes.get_last_error())
    finally:
        k32.CloseHandle(handle)


def entries_of(body: str) -> list[str]:
    return [ln for ln in body.splitlines() if ln.startswith("- ")]


def ack(path: Path, body: str) -> dict[str, Any]:
    """The new state, so the caller never re-reads the file to know where it stands."""
    return {"ok": True, "memlog": str(path), "entries": len(entries_of(body))}


CLOSED_RE = re.compile(rf"^- \d{{4}}-\d{{2}}-\d{{2}} \(event(?: by [^)]*)?\) (?:{'|'.join(CLOSING)})$")
ENTRY_DATE_RE = re.compile(r"^- (\d{4}-\d{2}-\d{2}) ")


def is_closed(body: str) -> bool:
    entries = entries_of(body)
    return bool(entries) and bool(CLOSED_RE.match(entries[-1]))


def idle_days(meta: dict, body: str) -> int:
    """Days since the last entry's date (the header's `updated` for a log with no entry)."""
    entries = entries_of(body)
    match = ENTRY_DATE_RE.match(entries[-1]) if entries else None
    last = datetime.strptime(match.group(1) if match else meta.get("updated", now())[:10], "%Y-%m-%d")
    return max((datetime.now() - last).days, 0)


def read_log(path: Path) -> tuple[str, dict, str]:
    if not path.is_file():
        raise vl.VaultError(f"{path} does not exist: run init first")
    raw = vl.read_text(path)
    meta, body = split(raw)  # a malformed log fails here, before anything is written
    return raw, meta, body


def next_round(path: Path) -> Path:
    """`<name>-<today>`, or `<name>-<today>-2`, `-3`… when that file exists too; the closed log stays as it is."""
    stem = path.name.removesuffix(SUFFIX)
    today = datetime.now().strftime("%Y-%m-%d")
    candidate = path.with_name(f"{stem}-{today}{SUFFIX}")
    number = 2
    while candidate.exists():
        candidate = path.with_name(f"{stem}-{today}-{number}{SUFFIX}")
        number += 1
    return candidate


KEYS: dict[str, tuple[tuple[str, ...], tuple[str, ...]]] = {
    "init": ((), ("fields", "session", "slug")),
    "append": (("text",), ("type", "by")),
    "set": (("key", "value"), ()),
}


def read_keyed(command: str, source: str) -> dict[str, Any]:
    """The JSON on stdin, refused when it holds a key the command does not know."""
    data = vl.read_json_input(source)
    vl.check_keys(command, data, *KEYS[command])
    return data


def cmd_init(args: argparse.Namespace) -> dict[str, Any]:
    data = read_keyed("init", args.input)
    path = resolve(args, data)
    if path.exists() and args.new_round and not args.path:
        path = next_round(path)
    elif path.exists():
        new_round = "--new-round needs --session, not --path" if args.path else "start a new round with --new-round"
        raise vl.VaultError(f"{path} already exists: resume it with append or set, or {new_round}")
    fields = data.get("fields") or {}
    if not isinstance(fields, dict) or not all(isinstance(v, str) for v in fields.values()):
        raise vl.VaultError("fields must be an object of strings")
    meta = {str(k).strip(): v.strip() for k, v in fields.items()}
    touch(meta)
    path.parent.mkdir(parents=True, exist_ok=True)
    write_atomic(path, render(meta, ""))
    return ack(path, "")


def cmd_append(args: argparse.Namespace) -> dict[str, Any]:
    data = read_keyed("append", args.input)
    text = " ".join(vl.text_field(data, "text", required=True).split())  # one-line entry, no prose bloat
    label = vl.text_field(data, "type")
    if vl.text_field(data, "by"):
        label = f"{label} by {vl.text_field(data, 'by')}".strip()  # attribution: "(idea by user)" / "(by coach)"
    tag = f"({label}) " if label else ""
    path = resolve(args)
    raw, _meta, _body = read_log(path)
    append_line(path, ("" if raw.endswith("\n") else "\n") + f"- {datetime.now().strftime('%Y-%m-%d')} {tag}{text}\n")
    return ack(path, split(vl.read_text(path))[1])


ENTRY_RE = re.compile(r"^- (\d{4}-\d{2}-\d{2}) (?:\((?P<label>[^)]*)\) )?(?P<text>.*)$")


def cmd_keep(args: argparse.Namespace) -> dict[str, Any]:
    """Audit outcome « kept in the history »: the entry goes to the shared history, the log keeps it and records `kept`."""
    path = resolve(args)
    _raw, _meta, body = read_log(path)
    entries = entries_of(body)
    if not 1 <= args.entry <= len(entries):
        raise vl.VaultError(f"{path.name} has {len(entries)} entries: --entry {args.entry} does not exist")
    found = ENTRY_RE.match(entries[args.entry - 1])
    if found is None:  # unreachable: every entry the log writes has a date
        raise vl.VaultError(f"entry {args.entry} has no date")
    label = found.group("label") or ""
    by = label.partition(" by ")[2] or "session"
    root = path.parent.parent.parent
    number = vl.Vault(root).next_number(args.session, "decision")
    block = [
        f"- **d{number}** · {found.group(1)} · {found.group('text')}",
        "  - Raison : retenu du session log",
        f"  - Décidé par : {by}",
    ]
    history = vl.append_history(root, args.session, "decision", args.session, "kept", block)
    append_line(path, f"- {datetime.now().strftime('%Y-%m-%d')} (event) kept {args.entry}\n")
    return {**ack(path, split(vl.read_text(path))[1]), "history": history, "entry": f"d{number}"}


def cmd_set(args: argparse.Namespace) -> dict[str, Any]:
    data = read_keyed("set", args.input)
    key, value = vl.text_field(data, "key", required=True), vl.text_field(data, "value", required=True)
    path = resolve(args)
    _raw, meta, body = read_log(path)
    meta[key] = value
    touch(meta)
    write_atomic(path, render(meta, body))
    return ack(path, body)


def cmd_show(args: argparse.Namespace) -> dict[str, Any]:
    if not args.session and not args.path:
        raise vl.VaultError("show needs --session or --path")
    path = resolve(args)
    _raw, meta, body = read_log(path)
    return {"memlog": str(path), "header": meta, "entries": entries_of(body), "closed": is_closed(body)}


def cmd_list(args: argparse.Namespace) -> dict[str, Any]:
    folder = sessions_dir(args)
    found = []
    for path in sorted(folder.glob(f"*{SUFFIX}")) if folder.is_dir() else []:
        try:
            meta, body = split(vl.read_text(path))
        except vl.VaultError:
            continue
        if is_closed(body):
            continue
        idle = idle_days(meta, body)
        found.append(
            {
                "name": path.name[: -len(SUFFIX)],
                "memlog": str(path),
                "topic": meta.get("topic", ""),
                "goal": meta.get("goal", ""),
                "entries": len(entries_of(body)),
                "idle_days": idle,
                "stale": idle >= args.stale_days,
            }
        )
    return {"sessions": found}


def add_target(sp: argparse.ArgumentParser, *, required: bool = True) -> None:
    """Every command addresses the log the same way: a session name in the vault or an explicit path."""
    sp.add_argument(
        "--input", required=True, help="le JSON : - (entrée standard), un JSON en ligne ou un chemin de fichier"
    )
    g = sp.add_mutually_exclusive_group(required=required)
    g.add_argument("--session", help="nom de la session : identifiant d'artefact, ou <AAAA-MM-JJ>-<slug>")
    g.add_argument("--path", help="chemin explicite du session log")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--vault", help="racine du vault (par défaut : le dossier courant et ses parents)")
    sub = p.add_subparsers(dest="cmd", required=True)

    def keyed(name: str, **kwargs: Any) -> argparse.ArgumentParser:
        """A subparser whose `--help` ends with the JSON keys it accepts."""
        return sub.add_parser(
            name,
            epilog=f"JSON keys on --input -: {vl.keys_summary(*KEYS[name])}",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            **kwargs,
        )

    pi = keyed("init", help="crée le session log")
    add_target(pi, required=False)
    pi.add_argument(
        "--new-round",
        action="store_true",
        help="si la session existe, crée `<nom>-<AAAA-MM-JJ>` et laisse l'ancien log",
    )
    pi.set_defaults(func=cmd_init)

    pa = keyed("append", help="ajoute une entrée à la fin")
    add_target(pa)
    pa.set_defaults(func=cmd_append)

    pset = keyed("set", help="fixe un champ de l'en-tête")
    add_target(pset)
    pset.set_defaults(func=cmd_set)

    pk = sub.add_parser("keep", help="garde une entrée dans l'historique partagé")
    pk.add_argument(
        "--session", required=True, help="nom de la session : identifiant d'artefact, ou <AAAA-MM-JJ>-<slug>"
    )
    pk.add_argument("--entry", type=int, required=True, help="numéro de l'entrée du session log, à partir de 1")
    pk.set_defaults(func=cmd_keep, path=None)

    ps = sub.add_parser("show", help="imprime le session log")
    g = ps.add_mutually_exclusive_group()
    g.add_argument("--session", help="nom de la session : identifiant d'artefact, ou <AAAA-MM-JJ>-<slug>")
    g.add_argument("--path", help="chemin explicite du session log")
    ps.set_defaults(func=cmd_show)

    pl = sub.add_parser("list", help="les sessions ouvertes")
    pl.add_argument("--stale-days", type=int, default=STALE_DAYS)
    pl.set_defaults(func=cmd_list)
    return p


def main(argv: list[str] | None = None) -> int:
    vl.configure_stdout()
    args = build_parser().parse_args(argv)
    try:
        result, code = args.func(args), 0
    except vl.VaultError as error:
        result, code = {"error": str(error)}, 1
    print(json.dumps(result, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
