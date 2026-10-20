#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Liens inverses, résolution d'identifiants et aperçus du vault (knowledge/scripts.md, new 6).

Commandes :
  incoming <id>              les artefacts qui pointent vers <id> par un champ de lien, calculés à la lecture
  resolve <id>[#<entrée>]    le chemin, le type, le titre et le statut, plus la ligne d'une entrée (le chemin et la ligne de l'historique pour une entrée qui a quitté l'artefact)
  criteria <sty-id>          les critères d'acceptation d'un ticket, dans l'ordre de sa section, chacun avec son texte et son étiquette de test (`@req-014-ac2`, `@sty-005-c1`), plus l'étiquette du ticket (`@sty-005`)
  overview                   l'état du vault : comptes par type et statut, opportunities promues (calculé), questions bloquantes ouvertes, features `validated` (en attente de découpage ou d'acceptation) et `ready`, tickets qui peuvent démarrer (`tickets.py next`)
  requirements (--capability <cap-name> | --feature <ftr-id> | --status <statut>)
                             les requirements d'une capability, d'une feature ou d'un statut en un appel : id, titre, statut, nature, capability, énoncé, critères non barrés, features, opportunities ; un requirement `retired` n'est listé que par --status retired
  testids [--screen <scN>]   les identifiants de test (`data-testid`) de l'experience, dans l'ordre de ses lignes : `{"testids": [{screen, element, testid}], "problems": [...]}` ; `problems` liste sans échouer un écran inconnu, un identifiant mal formé et un identifiant en double
  index                      l'aperçu des capabilities en Markdown sur la sortie standard, sans rien écrire dans le vault : par capability sa couverture (décrite ou non, requirements, journey), puis le total du vault

Les liens ne sont stockés que du côté qui dépend ; les liens inverses ne le sont jamais.
Le vault est le plus proche dossier, depuis le dossier courant, qui contient agf-method/ (option --vault pour le forcer).
`incoming`, `resolve`, `criteria`, `overview`, `requirements` et `testids` impriment un objet JSON ; `index` imprime du Markdown, identique pour un même vault.
Code de sortie 0, 1 (identifiant introuvable ou entrée invalide) ou 2 (usage).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import tickets  # pyright: ignore[reportMissingImports]
import vault as vl  # pyright: ignore[reportMissingImports]

sys.dont_write_bytecode = True

NFR = "cap-nfr"


def summary(art: vl.Artefact) -> dict[str, Any]:
    return {"id": art.id, "type": art.type, "title": art.title, "status": art.status, "file": art.rel}


def promoted_ids(vault: vl.Vault) -> set[str]:
    """The opportunities that a requirement which is not `retired` lists in `opportunities`: `promoted` is computed, never stored."""
    out: set[str] = set()
    for req in vault.of_type("requirement"):
        if req.error or req.status == "retired":
            continue
        out |= {vl.parse_ref(str(o))[0] for o in req.frontmatter.get("opportunities") or []}
    return out


def incoming(vault: vl.Vault, ident: str) -> dict[str, Any]:
    target = vl.parse_ref(ident)[0]
    if not vault.resolve(target):
        raise vl.VaultError(f"{target} points to nothing")
    found = []
    for art in vault.artefacts:
        kind = vault.types.get(art.type or "")
        if art.error or kind is None or art.id == target:
            continue
        for field, values in vl.link_fields(kind, art.frontmatter):
            if any(vl.parse_ref(v)[0] == target for v in values):
                found.append({"id": art.id, "type": art.type, "title": art.title, "status": art.status, "field": field})
    found.sort(key=lambda f: (f["id"] or "", f["field"]))
    return {"id": target, "incoming": found}


def entry_line(vault: vl.Vault, art: vl.Artefact, ident: str, entry: str) -> int | None:
    if ident.startswith("adr-"):
        return next((a.line for a in vl.adrs_of(art.text) if a.id == ident), None)
    if entry[0] == "d":
        return next((e.line for e in vl.decisions_of(art.text) if e.id == entry), None)
    if entry[0] == "q":
        return next((e.line for e in vl.questions_of(art.text) if e.id == entry), None)
    pattern = re.compile(rf"^### {entry} ·" if entry[:2] == "ac" else rf"^\|\s*\*{{0,2}}{entry}\*{{0,2}}\s*\|")
    for number, line in enumerate(vl.mask(art.text).split("\n"), 1):
        if pattern.match(line):
            return number
    return None


def resolve(vault: vl.Vault, ref: str) -> dict[str, Any]:
    ident, entry = vl.parse_ref(ref)
    owners = vault.by_id("architecture") if ident.startswith("adr-") else vault.by_id(ident)
    if len(owners) > 1:
        raise vl.VaultError(f"{ident} is used by several files: {', '.join(a.rel for a in owners)}")
    if not owners or not vault.resolve(ref):
        raise vl.VaultError(f"{ref} points to nothing")
    out = summary(owners[0])
    if owners[0].type == "opportunity":
        out["promoted"] = ident in promoted_ids(vault)
    out["ref"] = ref
    moved = vault.in_history(ident, entry) if entry and entry[0] in "dq" else None
    if moved and entry_line(vault, owners[0], ident, entry or "") is None:
        out.update({"file": moved.file, "line": moved.entry.line, "history": True})
        return out
    if entry or ident.startswith("adr-"):
        out["line"] = entry_line(vault, owners[0], ident, entry or "")
    return out


CITED_RE = re.compile(r"^[-*]\s+`(req-\d+(?:#ac\d+)?)`")
OWN_RE = re.compile(r"^\d+\.\s+\*\*(.+?)\*\*\s+\(`(sty-\d+#c\d+)`\)")


def tag_of(ident: str) -> str:
    return "@" + ident.replace("#", "-")


def section_lines(text: str, heading: str) -> list[str]:
    """The lines of a `## heading` section, template comments removed."""
    lines = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL).split("\n")
    found = vl.find_section(lines, heading)
    return lines[found[0] + 1 : found[1]] if found else []


def statement_lines(text: str) -> list[str]:
    """A requirement's statement: the `## Requirement` section, or `## Exigence` in vaults written before."""
    lines = section_lines(text, "Requirement") or section_lines(text, "Exigence")
    return [line.strip() for line in lines if line.strip()]


def criterion_of(vault: vl.Vault, ref: str) -> dict[str, str]:
    """A requirement's criterion (its heading and Gherkin), or the requirement whole (its title and the sentence of its requirement section)."""
    resolve(vault, ref)
    ident, entry = vl.parse_ref(ref)
    req = vault.by_id(ident)[0]
    if req.type != "requirement":
        raise vl.VaultError(f"{ident} is not a requirement")
    if not entry:
        text = statement_lines(req.text)
        return {"id": ref, "heading": req.title or "", "text": "\n".join(text), "tag": tag_of(ref)}
    lines = section_lines(req.text, "Critères d'acceptation")
    start = next(i for i, line in enumerate(lines) if re.match(rf"^### {entry} ·", line))
    heading = lines[start].split("·", 1)[1].strip()
    gherkin: list[str] = []
    for line in lines[start + 1 :]:
        if line.startswith("### "):
            break
        if line.strip() and not line.startswith(("```", "~~~")):
            gherkin.append(line.strip())
    return {"id": ref, "heading": heading, "text": "\n".join(gherkin), "tag": tag_of(ref)}


def criteria(vault: vl.Vault, ident: str) -> dict[str, Any]:
    """A story's criteria, in the order of its « Critères d'acceptation » section: the requirement criteria it cites and its own checks."""
    owners = vault.by_id(ident)
    if len(owners) != 1 or owners[0].type != "story":
        raise vl.VaultError(f"{ident} is not a story of the vault")
    lines = section_lines(owners[0].text, "Critères d'acceptation")
    items: list[dict[str, str]] = []
    i = 0
    while i < len(lines):
        cited, own = CITED_RE.match(lines[i]), OWN_RE.match(lines[i])
        if cited:
            items.append(criterion_of(vault, cited.group(1)))
        elif own:
            i += 1
            gherkin: list[str] = []
            while i < len(lines) and lines[i].startswith((" ", "\t")) and lines[i].strip():
                gherkin.append(lines[i].strip().replace("**", ""))
                i += 1
            items.append(
                {"id": own.group(2), "heading": own.group(1), "text": "\n".join(gherkin), "tag": tag_of(own.group(2))}
            )
            continue
        i += 1
    return {"story": ident, "story_tag": tag_of(ident), "criteria": items}


def overview(vault: vl.Vault) -> dict[str, Any]:
    counts: dict[str, dict[str, int]] = {}
    blocking = []
    ready = []
    validated = []
    promoted = promoted_ids(vault)
    for art in vault.artefacts:
        if art.error or art.type not in vault.types:
            continue
        per_type = counts.setdefault(art.type, {})
        per_type[art.status or ""] = per_type.get(art.status or "", 0) + 1
        for q in vl.questions_of(art.text):
            if q.open and q.blocking:
                blocking.append(
                    {"artefact": art.id, "id": f"{art.id}#{q.id}", "file": art.rel, "line": q.line, "text": q.text}
                )
        if art.type == "feature" and art.status == "ready":
            ready.append(summary(art))
        if art.type == "feature" and art.status == "validated":
            validated.append(summary(art))
    sort = lambda items: sorted(items, key=lambda i: i.get("id") or "")
    return {
        "counts": {t: dict(sorted(c.items())) for t, c in sorted(counts.items())},
        "blocking_questions": sort(blocking),
        "validated_features": sort(validated),
        "ready_features": sort(ready),
        "promoted_opportunities": sorted(promoted & {a.id for a in vault.of_type("opportunity") if a.id}),
        "tickets_to_start": [t["id"] for t in tickets.classify(tickets.build_tree(vault, None))["ready_to_start"]],
    }


def cell(text: object) -> str:
    return str(text or "").replace("|", "\\|").replace("\n", " ")


def count(n: int, word: str) -> str:
    return f"{n} {word}{'s' if n > 1 else ''}"


def journeys_of(vault: vl.Vault, cap: vl.Artefact, req_ids: set[str]) -> int:
    """Journeys (not retired) whose `capabilities` cite the capability or whose steps cite it or one of its requirements."""
    own = req_ids | {cap.id or ""}
    total = 0
    for jrn in vault.of_type("journey"):
        if jrn.status == "retired":
            continue
        cited = {vl.parse_ref(str(v))[0] for v in jrn.frontmatter.get("capabilities") or []}
        cited |= {link.id for link in vl.find_links(jrn.body)}
        total += bool(cited & own)
    return total


def index(vault: vl.Vault) -> str:
    capabilities = sorted(vault.of_type("capability"), key=lambda a: (a.id == NFR, a.id or ""))
    lines = ["# Aperçu des capabilities", ""]
    if not capabilities:
        lines += ["Aucune capability.", ""]
    else:
        live = [c for c in capabilities if c.status != "retired"]
        described = sum(c.status == "active" for c in live)
        plural = "s" if described > 1 else ""
        noun = "capabilities" if described > 1 else "capability"
        lines += [f"{described} {noun} décrite{plural} sur {len(live)}", ""]
    for cap in capabilities:
        lines += [f"## {cap.id} · {cap.title} ({cap.status or ''})", ""]
        folder = cap.path.parent
        reqs = sorted((r for r in vault.of_type("requirement") if r.path.parent == folder), key=lambda a: a.id or "")
        state = {"active": "décrite", "retired": "`retired`"}.get(cap.status or "", "à décrire")
        njrn = journeys_of(vault, cap, {r.id or "" for r in reqs})
        lines += [f"Couverture : {state} · {count(len(reqs), 'requirement')} · {count(njrn, 'journey')}", ""]
        if not reqs:
            lines += ["Aucun requirement.", ""]
            continue
        lines += ["| ID | Titre | Nature | Statut | Features |", "|---|---|---|---|---|"]
        for req in reqs:
            features = ", ".join(str(f) for f in req.frontmatter.get("features") or [])
            kind = str(req.frontmatter.get("kind") or "")
            lines.append(f"| {cell(req.id)} | {cell(req.title)} | {kind} | {req.status or ''} | {cell(features)} |")
        lines.append("")
    return "\n".join(lines).rstrip("\n") + "\n"


CRITERION_RE = re.compile(r"^### (ac\d+) ·")


def requirements(vault: vl.Vault, capability: str | None, feature: str | None, status: str | None) -> dict[str, Any]:
    """The requirements of a capability, a feature or a status, in one listing: a `retired` one only for `--status retired`."""
    if capability is not None and not any(c.id == capability for c in vault.of_type("capability")):
        raise vl.VaultError(f"{capability} is not a capability of the vault")
    if feature is not None and not any(f.id == feature for f in vault.of_type("feature")):
        raise vl.VaultError(f"{feature} is not a feature of the vault")
    items: list[dict[str, Any]] = []
    for req in sorted(vault.of_type("requirement"), key=lambda a: a.id or ""):
        features = [str(f) for f in req.frontmatter.get("features") or []]
        cap = req.path.parent.name
        if capability is not None and cap != capability:
            continue
        if feature is not None and feature not in features:
            continue
        if status is not None and req.status != status:
            continue
        if status is None and req.status == "retired":
            continue
        statement = statement_lines(req.text)
        found = (CRITERION_RE.match(line) for line in section_lines(req.text, "Critères d'acceptation"))
        items.append(
            {
                "id": req.id,
                "title": req.title,
                "status": req.status,
                "kind": req.frontmatter.get("kind"),
                "capability": cap,
                "statement": " ".join(statement),
                "criteria": [m.group(1) for m in found if m],
                "features": features,
                "opportunities": [str(o) for o in req.frontmatter.get("opportunities") or []],
            }
        )
    return {"requirements": items}


def testids(vault: vl.Vault, screen: str | None) -> dict[str, Any]:
    """The experience's test IDs, in the order of its rows, and the problems found in them; none when there is no table."""
    experiences = [e for e in vault.of_type("experience") if not e.error]
    if not experiences:
        return {"testids": [], "problems": []}
    items, problems = vl.testids_of(experiences[0].text)
    if screen is not None:
        items = [i for i in items if i["screen"] == screen]
    return {"testids": items, "problems": problems}


def run(args: argparse.Namespace) -> tuple[Any, int]:
    root = Path(args.vault) if args.vault else vl.find_vault(Path.cwd())
    if root is None or not (root / "agf-method").is_dir():
        raise vl.VaultError("no agf-method/ folder found above the working directory: run agf-setup first")
    vault = vl.Vault(root)
    if args.command == "incoming":
        return incoming(vault, args.id), 0
    if args.command == "resolve":
        return resolve(vault, args.id), 0
    if args.command == "criteria":
        return criteria(vault, args.id), 0
    if args.command == "overview":
        return overview(vault), 0
    if args.command == "requirements":
        return requirements(vault, args.capability, args.feature, args.status), 0
    if args.command == "testids":
        return testids(vault, args.screen), 0
    return index(vault), 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", help="racine du vault (par défaut : le dossier courant et ses parents)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("incoming").add_argument("id")
    sub.add_parser("resolve").add_argument("id")
    sub.add_parser("criteria").add_argument("id")
    sub.add_parser("overview")
    listing = sub.add_parser("requirements").add_mutually_exclusive_group(required=True)
    listing.add_argument("--capability")
    listing.add_argument("--feature")
    listing.add_argument("--status")
    sub.add_parser("testids").add_argument("--screen")
    sub.add_parser("index")
    return parser


def main(argv: list[str] | None = None) -> int:
    vl.configure_stdout()
    args = build_parser().parse_args(argv)
    try:
        result, code = run(args)
    except vl.VaultError as error:
        result, code = {"error": str(error)}, 1
    if isinstance(result, str):
        sys.stdout.write(result)
    else:
        print(json.dumps(result, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
