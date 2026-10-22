#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Lit les tickets du vault et dit lesquels peuvent démarrer (knowledge/scripts.md, row 22).

Fork allégé de `tickets.py` de BMAD : `_check_cycles`, `classify`, `longest_remaining_chain` et la sortie JSON de
`next` et `status` sont gardés ; le chargeur lit le frontmatter des stories, spikes et bugs
(`product-delivery/features/ftr-<nnn>-<slug>/` et `product-delivery/backlog/`), sans `tickets.toml`, plans, trackers ni initiatives.

Commandes :
  next   [--feature <id> | --backlog]   les tickets `ready` dont chaque `depends_on` est `done` ou `in-progress` (jamais un ticket `blocked`, qui ne compte pas non plus comme démarré)
  status [--feature <id> | --backlog]   chaque ticket avec son statut, ce qu'il bloque, les comptes par statut et la plus longue chaîne

`next` rend aussi `waiting_on_spikes` : chaque spike pas encore démarré (`draft`, `ready` ou `blocked`) dont dépend directement une story retenue, `{id, status, owner, blocks}` (`owner` est le `role` du spike, sinon le responsable de sa question bloquante ouverte, sinon `null` ; `blocks` liste les stories retenues ; les stories de `blocks` sont toujours `blocked`), `[]` sans spike en attente.
Chaque ticket rend `open_questions` : ses questions ouvertes, bloquantes ou non, `{id, blocking, owner, by}` (`by` est l'auteur de la question, `null` quand le champ manque), `[]` sans question ouverte.
Une story rend aussi `role` et `repositories` tels qu'écrits, `null` quand le champ manque (le workflow s'arrête et demande), jamais un spike ni un bug.
Sans option, les deux commandes portent sur tout le vault, backlog compris.
Les tickets sont classés par dépendances, puis par identifiant.
Un ticket au frontmatter illisible, une dépendance `dropped` (elle bloque pour de bon : corriger `depends_on`), un cycle et un identifiant inconnu sont rendus dans `problems`.
Le vault est le plus proche dossier, depuis le dossier courant, qui contient agf-method/ (option --vault pour le forcer).
Imprime un objet JSON ; code de sortie 0, 1 (au moins un problème ou entrée invalide) ou 2 (usage).
Changer un statut passe par transition.py.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import vault as vl  # pyright: ignore[reportMissingImports]

sys.dont_write_bytecode = True

TICKET_TYPES = ("story", "spike", "bug")
STATUSES = ("draft", "ready", "in-progress", "blocked", "done", "dropped")
BACKLOG = "backlog"
FEATURE_FOLDER_RE = re.compile(r"^product-delivery/features/(ftr-\d+)-[^/]+/")
BACKLOG_RE = re.compile(r"^product-delivery/backlog/")


TICKET_FILE_RE = re.compile(r"^(?:sty|spk|bug)-\d+")


def container_of(rel: str) -> str:
    match = FEATURE_FOLDER_RE.match(rel)
    return match.group(1) if match else BACKLOG if BACKLOG_RE.match(rel) else ""


def unreadable_tickets(vault: vl.Vault) -> list[dict[str, Any]]:
    """Problems for the ticket files whose frontmatter cannot be read, so that they are reported, not skipped."""
    found = []
    for art in vault.artefacts:
        name = art.path.name
        if art.error and TICKET_FILE_RE.match(name) and container_of(art.rel):
            found.append(
                {
                    "rule": "unreadable-ticket",
                    "ticket": TICKET_FILE_RE.match(name).group(0),
                    "file": art.rel,
                    "feature": container_of(art.rel),
                    "message": f"{art.rel} : frontmatter illisible ({art.error}) : le corriger",
                }
            )
    return found


def load_tickets(vault: vl.Vault) -> list[dict[str, Any]]:
    """One row per ticket: its ID, type, title, status, container (a feature ID or `backlog`) and `depends_on` IDs."""
    rows = []
    for art in vault.artefacts:
        if art.error or art.type not in TICKET_TYPES or not art.id:
            continue
        container = container_of(art.rel)
        depends = art.frontmatter.get("depends_on") or []
        depends = depends if isinstance(depends, list) else [depends]
        row = {
            "id": art.id,
            "type": art.type,
            "title": art.title,
            "status": art.status or "",
            "feature": container,
            "file": art.rel,
            "after": [vl.parse_ref(str(d))[0] for d in depends],
            "open_questions": [
                {
                    "id": q.id,
                    "blocking": q.blocking,
                    "owner": q.fields.get("Responsable", ""),
                    "by": q.fields.get("Posée par") or None,
                }
                for q in vl.questions_of(art.text)
                if q.open
            ],
        }
        if art.type == "spike":
            row["role"] = art.frontmatter.get("role")
        if art.type == "story":
            role, repositories = art.frontmatter.get("role"), art.frontmatter.get("repositories")
            row["role"], row["repositories"] = role, repositories
        rows.append(row)
    rows.sort(key=lambda t: t["id"])
    return rows


def _check_cycles(tickets: dict[str, dict[str, Any]]) -> list[list[str]]:
    """The dependency cycles, each as the path that closes it."""
    cycles: list[list[str]] = []
    state: dict[str, str] = {}

    def visit(node: str, path: list[str]) -> None:
        if state.get(node) == "done":
            return
        if state.get(node) == "active":
            cycles.append(path[path.index(node) :] + [node])
            return
        state[node] = "active"
        for b in tickets[node]["after"]:
            if b in tickets:
                visit(b, path + [node])
        state[node] = "done"

    for node in tickets:
        visit(node, [])
    return cycles


def build_tree(vault: vl.Vault, scope: str | None) -> dict[str, Any]:
    rows = load_tickets(vault)
    by_id = {t["id"]: t for t in rows}
    problems: list[dict[str, Any]] = unreadable_tickets(vault)
    for t in rows:
        for b in t["after"]:
            if b not in by_id:
                problems.append(
                    {
                        "rule": "unknown-id",
                        "ticket": t["id"],
                        "depends_on": b,
                        "message": f"{t['id']} dépend de {b}, qui n'existe pas : corriger `depends_on`",
                    }
                )
            elif by_id[b]["status"] == "dropped" and t["status"] != "dropped":
                problems.append(
                    {
                        "rule": "dropped-dependency",
                        "ticket": t["id"],
                        "depends_on": b,
                        "message": f"{t['id']} dépend de {b}, abandonné : il bloque pour de bon, corriger `depends_on`",
                    }
                )
    for cycle in _check_cycles(by_id):
        problems.append(
            {
                "rule": "cycle",
                "ticket": cycle[0],
                "path": cycle,
                "message": "cycle de dépendances : " + " -> ".join(cycle),
            }
        )
    blocks: dict[str, list[str]] = {}
    for t in rows:
        for b in t["after"]:
            blocks.setdefault(b, []).append(t["id"])
    ordered = order(rows)
    return {"scope": scope, "tickets": ordered, "by_id": by_id, "blocks": blocks, "problems": problems}


def order(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Dependencies first, then ID; tickets caught in a cycle come last, by ID."""
    by_id = {t["id"]: t for t in rows}
    waiting = {t["id"]: {b for b in t["after"] if b in by_id} for t in rows}
    out: list[dict[str, Any]] = []
    while waiting:
        free = sorted(i for i, deps in waiting.items() if not deps)
        if not free:
            free = sorted(waiting)
            out += [by_id[i] for i in free]
            break
        out.append(by_id[free[0]])
        del waiting[free[0]]
        for deps in waiting.values():
            deps.discard(free[0])
    return out


def in_scope(tree: dict[str, Any]) -> list[dict[str, Any]]:
    return [t for t in tree["tickets"] if tree["scope"] in (None, t["feature"])]


def classify(tree: dict[str, Any]) -> dict[str, list[dict[str, Any]]]:
    """`ready_to_start`: `ready` and every dependency `done` or `in-progress`; `blocked`: `ready` and some dependency is not (a ticket whose status is `blocked` is in neither group)."""
    by_id = tree["by_id"]
    groups: dict[str, list[dict[str, Any]]] = {"ready_to_start": [], "in_progress": [], "blocked": []}
    for t in in_scope(tree):
        if t["status"] == "in-progress":
            groups["in_progress"].append(t)
        elif t["status"] == "ready":
            met = all(b in by_id and by_id[b]["status"] in ("done", "in-progress") for b in t["after"])
            groups["ready_to_start" if met else "blocked"].append(t)
    return groups


def longest_remaining_chain(tree: dict[str, Any]) -> list[str]:
    remaining = {t["id"]: t for t in tree["tickets"] if t["status"] not in ("done", "dropped")}
    memo: dict[str, list[str]] = {}

    def chain(k: str, seen: tuple[str, ...]) -> list[str]:
        if k in memo:
            return memo[k]
        best: list[str] = []
        for b in remaining[k]["after"]:
            if b in remaining and b not in seen:
                c = chain(b, seen + (k,))
                if len(c) > len(best):
                    best = c
        memo[k] = best + [k]
        return memo[k]

    longest: list[str] = []
    for t in in_scope(tree):
        if t["id"] in remaining:
            c = chain(t["id"], ())
            if len(c) > len(longest):
                longest = c
    return longest


def public(t: dict[str, Any], blocks: dict[str, list[str]] | None = None) -> dict[str, Any]:
    row = {k: t[k] for k in ("id", "type", "title", "status", "feature", "file")}
    row["depends_on"] = t["after"]
    row["open_questions"] = t["open_questions"]
    if t["type"] == "story":
        row["role"], row["repositories"] = t["role"], t["repositories"]
    if blocks is not None:
        row["blocks"] = sorted(blocks.get(t["id"], []))
    return row


def scoped_problems(tree: dict[str, Any]) -> list[dict[str, Any]]:
    ids = {t["id"] for t in in_scope(tree)}
    return [
        p
        for p in tree["problems"]
        if p["ticket"] in ids or (p["rule"] == "unreadable-ticket" and tree["scope"] in (None, p["feature"]))
    ]


def spikes_waited_on(tree: dict[str, Any], held_back: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The spikes not yet started (neither `in-progress` nor `done`, nor `dropped`) that a held-back story depends on,
    each with its owner: the spike's `role`, else the owner of its open blocking question, else `null`."""
    by_id = tree["by_id"]
    waiting: dict[str, list[str]] = {}
    for t in held_back:
        if t["type"] != "story":
            continue
        for b in t["after"]:
            if b in by_id and by_id[b]["type"] == "spike" and by_id[b]["status"] in ("draft", "ready", "blocked"):
                waiting.setdefault(b, []).append(t["id"])
    rows = []
    for ident in sorted(waiting):
        spike = by_id[ident]
        owner = spike.get("role") or next(
            (q["owner"] for q in spike["open_questions"] if q["blocking"] and q["owner"]), None
        )
        rows.append({"id": ident, "status": spike["status"], "owner": owner, "blocks": sorted(waiting[ident])})
    return rows


def cmd_next(tree: dict[str, Any]) -> dict[str, Any]:
    groups = classify(tree)
    return {
        "scope": tree["scope"] or "vault",
        **{k: [public(t) for t in v] for k, v in groups.items()},
        "waiting_on_spikes": spikes_waited_on(tree, groups["blocked"]),
        "problems": scoped_problems(tree),
    }


def cmd_status(tree: dict[str, Any]) -> dict[str, Any]:
    tickets = in_scope(tree)
    counts: dict[str, int] = {}
    for t in tickets:
        counts[t["status"]] = counts.get(t["status"], 0) + 1
    return {
        "scope": tree["scope"] or "vault",
        "tickets": [public(t, tree["blocks"]) for t in tickets],
        "counts": {"total": len(tickets), **dict(sorted(counts.items()))},
        "longest_remaining_chain": longest_remaining_chain(tree),
        "problems": scoped_problems(tree),
    }


def run(args: argparse.Namespace) -> tuple[dict[str, Any], int]:
    root = Path(args.vault) if args.vault else vl.find_vault(Path.cwd())
    if root is None or not (root / "agf-method").is_dir():
        raise vl.VaultError("no agf-method/ folder found above the working directory: run agf-setup first")
    vault = vl.Vault(root)
    scope = BACKLOG if args.backlog else args.feature
    if scope and scope != BACKLOG:
        owner = vault.find(scope)
        if owner is None or owner.type != "feature":
            raise vl.VaultError(f"{scope} is not a feature of this vault")
    tree = build_tree(vault, scope)
    result = cmd_next(tree) if args.command == "next" else cmd_status(tree)
    return result, 1 if result["problems"] else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", help="racine du vault (par défaut : le dossier courant et ses parents)")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("next", "status"):
        one = sub.add_parser(name)
        group = one.add_mutually_exclusive_group()
        group.add_argument("--feature", help="limiter à une feature (ftr-<nnn>)")
        group.add_argument("--backlog", action="store_true", help="limiter au backlog")
    return parser


def main(argv: list[str] | None = None) -> int:
    vl.configure_stdout()
    args = build_parser().parse_args(argv)
    try:
        result, code = run(args)
    except vl.VaultError as error:
        result, code = {"error": str(error)}, 1
    print(json.dumps(result, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
