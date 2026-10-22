#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Liens inverses, résolution d'identifiants et aperçus du vault (knowledge/scripts.md, new 6).

Commandes :
  incoming <id>              les artefacts qui pointent vers <id> par un champ de lien, calculés à la lecture ; pour une `source` (`src-<nnn>`), qu'aucun champ de lien ne désigne chez celui qui la cite, les artefacts qui la citent en prose comptent aussi (`field: body`, un par artefact)
  resolve <id>[#<entrée>]    le chemin, le type, le titre et le statut, plus la ligne d'une entrée (le chemin et la ligne de l'historique pour une entrée qui a quitté l'artefact)
  citations <req-nnn#acN>    tout ce qui cite ce critère : les artefacts (texte et liens), `EXPERIENCE.md` et `ARCHITECTURE.md` compris, et les fichiers `contracts/` des features, chacun `{id, file, line, text, recorded}` ; `recorded` est le titre écrit après la citation (`req-014#ac2 « titre »`) quand la ligne le donne, et `changed: true` s'il diffère du titre actuel
  criteria <sty-id>          les critères d'acceptation d'un ticket, dans l'ordre de sa section, chacun avec son texte et son étiquette de test (`@req-014-ac2`, `@sty-005-c1`), plus l'étiquette du ticket (`@sty-005`) ; un critère que le requirement a barré en place (`### ac2 · ~~titre~~`) porte `retired: true`
  overview                  l'état du vault : comptes par type et statut, opportunities promues (calculé), questions bloquantes ouvertes, features `validated` (en attente de découpage ou d'acceptation) et `ready`, requirements `proposed` qu'aucune feature ne groupe encore (`proposed_without_feature`, avec leur capability : le travail prêt à grouper, que les opportunities promues ne montrent plus), tickets qui peuvent démarrer (`tickets.py next`)
  requirements (--capability <cap-name> | --feature <ftr-id> | --status <statut>)
                             les requirements d'une capability, d'une feature ou d'un statut en un appel : id, titre, statut, nature, capability, énoncé, critères non barrés, features, opportunities ; un requirement `retired` n'est listé que par --status retired
  set-features <ftr-id> <req-id>... [--remove]   range la feature dans le champ `features` de chaque requirement (ou l'en retire avec --remove), sans doublon et dans l'ordre ; un identifiant inconnu, un requirement `retired` ou un requirement sans champ `features` refuse tout ; imprime `{feature, changed: [{id, file, features}], unchanged: [id]}` (G-174)
  testids [--screen <sc-nnn>]  les identifiants de test (`data-testid`) des écrans, dans l'ordre des écrans puis de leurs lignes : `{"testids": [{screen, element, testid}], "problems": [...]}` ; `problems` liste sans échouer un identifiant mal formé, en double dans un écran ou porté par deux écrans (une experience en un seul fichier, version 4, est lue tant que le vault n'a aucun fichier d'écran)
  repositories [--name <nom>]  les dépôts déclarés dans `agf-method/config.toml` joints à leur fichier de `architecture/repositories/` : `{"repositories": [{name, remote, branch, readonly, kind, status, file, contenu, stack, contracts, ci, tests}], "problems": [...]}` ; ce qui manque est `null`, un dépôt déclaré sans fichier `active` ou un fichier `active` non déclaré est dans `problems`
  contracts <id>             les évolutions de contrat d'une feature (les lignes de son tableau) ou d'une story (les lignes dont la colonne `Story` est cette story), chacune `{contract, file, nature, story}`, plus `problems` : une ligne dont la story n'existe pas ou n'est pas de la feature
  artefacts                tous les fichiers d'artefact : {id, key, type, title, status, path, error} ; la clé d'un document vivant est son nom de type (`prd`)
  graph                      tous les liens du vault : {source, target, entry, kind, field, line}, `kind` valant `frontmatter` ou `body`
  outgoing <id>              les liens d'un artefact, chacun avec le type, le titre et le statut de sa cible
  governing <cap|req|contrat>  les adrs `accepted` et les features de `validated` à `done` qui citent une capability, un requirement ou un contrat, à lire avant d'écrire un adr d'exception
  index [--json]             l'aperçu des capabilities en Markdown sur la sortie standard, sans rien écrire dans le vault : par capability sa couverture (décrite ou non, requirements, journey ; « sans journey : <raison> » quand la capability n'en attend aucune et porte `without_journey`, aussi donné par `--json`), puis, quand le vault a des fichiers d'ADR, de dépôt ou d'écran, leur total par statut

Les liens ne sont stockés que du côté qui dépend ; les liens inverses ne le sont jamais.
`set-features` est la seule commande qui écrit : le champ `features` d'un requirement, jamais le corps.
Le vault est le plus proche dossier, depuis le dossier courant, qui contient agf-method/ (option --vault pour le forcer).
Toutes les commandes impriment un objet JSON qui commence par `"version": 1` (une clé s'ajoute à une forme, jamais ne se renomme ni ne disparaît) ; `index` imprime du Markdown, identique pour un même vault, sauf avec `--json`.
Code de sortie 0, 1 (identifiant introuvable ou entrée invalide, `{"error": …}`) ou 2 (usage).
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
JSON_VERSION = 1
GOVERNING_FEATURE_STATUSES = {"validated", "ready", "in-progress", "done"}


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
    prose = (
        vault.target_type(target) == "source"
    )  # a source is cited in prose: no link field holds it on the citing side
    for art in vault.artefacts:
        kind = vault.types.get(art.type or "")
        if art.error or kind is None or art.id == target:
            continue
        for field, values in vl.link_fields(kind, art.frontmatter):
            if any(vl.parse_ref(v)[0] == target for v in values):
                found.append({"id": art.id, "type": art.type, "title": art.title, "status": art.status, "field": field})
        if prose and any(link.id == target for link in vl.find_links(art.body)):
            found.append({"id": art.id, "type": art.type, "title": art.title, "status": art.status, "field": "body"})
    found.sort(key=lambda f: (f["id"] or "", f["field"]))
    out: dict[str, Any] = {"id": target, "incoming": found}
    owners = vault.by_id(target)
    if owners and owners[0].type == "requirement":
        counts = {vl.parse_ref(ref)[1] or "": len(items) for ref, items in citation_index(vault, target).items()}
        out["criteria"] = dict(sorted(counts.items(), key=lambda kv: int(kv[0][2:])))
    return out


def citation_index(vault: vl.Vault, only: str | None = None) -> dict[str, list[dict[str, Any]]]:
    """Every citation `req-nnn#acN` of the vault by reference: in the artefacts (frontmatter and body, `EXPERIENCE.md` and `ARCHITECTURE.md` among them) and in the features' `contracts/` files (G-169).

    The requirement's own file is left out. `only` keeps the citations of one requirement.
    """
    index: dict[str, list[dict[str, Any]]] = {}

    def add(owner: str | None, file: str, text: str, own: str | None) -> None:
        for cite in vl.find_citations(text):
            if own == cite.id or (only and cite.id != only):
                continue
            item = {"id": owner, "file": file, "line": cite.line, "text": cite.text, "recorded": cite.recorded}
            index.setdefault(cite.ref, []).append(item)

    for art in vault.artefacts:
        if not art.error:
            add(art.id, art.rel, art.text, art.id)
    for path in vl.contract_files(vault.root):
        add(None, path.relative_to(vault.root).as_posix(), vl.read_text(path), None)
    for ref, items in index.items():
        title = current_title(vault, ref)
        for item in items:
            item["changed"] = item["recorded"] is not None and title is not None and item["recorded"] != title
    return index


def current_title(vault: vl.Vault, ref: str) -> str | None:
    """The heading title of a criterion now, struck-out marks removed; `None` when the requirement or the criterion is gone."""
    ident, entry = vl.parse_ref(ref)
    owners = [a for a in vault.by_id(ident) if a.type == "requirement" and not a.error]
    return vl.criterion_titles(owners[0].text).get(entry or "") if owners else None


def citations(vault: vl.Vault, ref: str) -> dict[str, Any]:
    """Who cites a criterion, to read before it is struck out or reworded."""
    ident, entry = vl.parse_ref(ref)
    if not entry or entry[:2] != "ac":
        raise vl.VaultError(f"{ref} is not a criterion: give req-<nnn>#ac<n>")
    resolve(vault, ref)
    items = []
    for item in citation_index(vault, ident).get(ref, []):
        out = {k: item[k] for k in ("id", "file", "line", "text")}
        if item["recorded"] is not None:
            out["recorded"] = item["recorded"]
        if item["changed"]:
            out["changed"] = True
        items.append(out)
    items.sort(key=lambda i: (i["file"], i["line"]))
    return {"criterion": ref, "title": current_title(vault, ref), "citations": items}


def entry_line(vault: vl.Vault, art: vl.Artefact, ident: str, entry: str) -> int | None:
    if not entry:  # a block of a one-file architecture (template version 4), the only `adr-` that is not a file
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
    owners = vault.by_id(ident) or (vault.by_id("architecture") if vault.legacy_adr(ident) else [])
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
    if entry or owners[0].id != ident:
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


def criterion_of(vault: vl.Vault, ref: str) -> dict[str, Any]:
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
    item = {"id": ref, "heading": heading, "text": "\n".join(gherkin), "tag": tag_of(ref)}
    if dict(vl.criteria_of(req.text)).get(entry):
        item["retired"] = True  # struck out in place (G-200): the story cites a criterion that no longer counts
    return item


def criteria(vault: vl.Vault, ident: str) -> dict[str, Any]:
    """A story's criteria, in the order of its « Critères d'acceptation » section: the requirement criteria it cites and its own checks."""
    owners = vault.by_id(ident)
    if len(owners) != 1 or owners[0].type != "story":
        raise vl.VaultError(f"{ident} is not a story of the vault")
    lines = section_lines(owners[0].text, "Critères d'acceptation")
    items: list[dict[str, Any]] = []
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
    ungrouped = []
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
        if art.type == "requirement" and art.status == "proposed" and not art.frontmatter.get("features"):
            ungrouped.append({**summary(art), "capability": art.path.parent.name})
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
        "proposed_without_feature": sort(ungrouped),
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


def index_data(vault: vl.Vault) -> dict[str, Any]:
    """The capabilities overview as data: what `index` prints as Markdown and `index --json` prints as is."""
    capabilities = sorted(vault.of_type("capability"), key=lambda a: (a.id == NFR, a.id or ""))
    live = [c for c in capabilities if c.status != "retired"]
    items = []
    for cap in capabilities:
        folder = cap.path.parent
        reqs = sorted((r for r in vault.of_type("requirement") if r.path.parent == folder), key=lambda a: a.id or "")
        items.append(
            {
                "id": cap.id,
                "title": cap.title,
                "status": cap.status or "",
                "coverage": COVERAGE.get(cap.status or "", "to-describe"),
                "journeys": journeys_of(vault, cap, {r.id or "" for r in reqs}),
                "without_journey": str(cap.frontmatter.get("without_journey") or ""),
                "requirements": [
                    {
                        "id": req.id,
                        "title": req.title,
                        "kind": str(req.frontmatter.get("kind") or ""),
                        "status": req.status or "",
                        "features": [str(f) for f in req.frontmatter.get("features") or []],
                    }
                    for req in reqs
                ],
            }
        )
    return {
        "described": sum(c.status == "active" for c in live),
        "live": len(live),
        "capabilities": items,
        **folders_data(vault),
    }


COVERAGE = {"active": "described", "retired": "retired"}
COVERAGE_FR = {"described": "décrite", "retired": "`retired`", "to-describe": "à décrire"}


def render_index(data: dict[str, Any]) -> str:
    lines = ["# Aperçu des capabilities", ""]
    if not data["capabilities"]:
        lines += ["Aucune capability.", ""]
    else:
        described = data["described"]
        plural = "s" if described > 1 else ""
        noun = "capabilities" if described > 1 else "capability"
        lines += [f"{described} {noun} décrite{plural} sur {data['live']}", ""]
    for cap in data["capabilities"]:
        lines += [f"## {cap['id']} · {cap['title']} ({cap['status']})", ""]
        reqs = cap["requirements"]
        state = COVERAGE_FR[cap["coverage"]]
        reason = cap["without_journey"]
        journeys = f"sans journey : {reason}" if reason and not cap["journeys"] else count(cap["journeys"], "journey")
        lines += [f"Couverture : {state} · {count(len(reqs), 'requirement')} · {journeys}", ""]
        if not reqs:
            lines += ["Aucun requirement.", ""]
            continue
        lines += ["| ID | Titre | Nature | Statut | Features |", "|---|---|---|---|---|"]
        for req in reqs:
            lines.append(
                f"| {cell(req['id'])} | {cell(req['title'])} | {req['kind']} | {req['status']} | {cell(', '.join(req['features']))} |"
            )
        lines.append("")
    lines += render_folders(data["folders"])
    return "\n".join(lines).rstrip("\n") + "\n"


def index(vault: vl.Vault) -> str:
    return render_index(index_data(vault))


FEATURES_LINE_RE = re.compile(r"^features:[^\n]*(?:\n[ \t]+-[^\n]*)*", re.MULTILINE)


def set_features(vault: vl.Vault, feature: str, req_ids: list[str], remove: bool) -> dict[str, Any]:
    """Add `feature` to (or remove it from) the `features` of each requirement: one write per file, all or none."""
    if not any(f.id == feature for f in vault.of_type("feature")):
        raise vl.VaultError(f"{feature} is not a feature of the vault")
    plan: list[tuple[vl.Artefact, list[str]]] = []
    unchanged: list[str] = []
    for ident in dict.fromkeys(req_ids):
        req = next((r for r in vault.of_type("requirement") if r.id == ident), None)
        if req is None or req.error:
            raise vl.VaultError(f"{ident} is not a requirement of the vault")
        if req.status == "retired" and not remove:
            raise vl.VaultError(f"{ident} is retired: a feature cannot group it")
        current = [str(f) for f in req.frontmatter.get("features") or []]
        if "features" not in req.frontmatter:
            raise vl.VaultError(f"{req.rel} has no `features` field in its frontmatter")
        wanted = [f for f in current if f != feature] if remove else current + ([] if feature in current else [feature])
        if wanted == current:
            unchanged.append(ident)
        else:
            plan.append((req, wanted))
    changed = []
    for req, wanted in plan:
        source, _body = vl.split_frontmatter(req.text)
        head = text_head = req.text[: 4 + len(source or "")]
        line = f"features: [{', '.join(wanted)}]"
        head = FEATURES_LINE_RE.sub(lambda _m: line, head, count=1)
        vl.write_text(req.path, head + req.text[len(text_head) :])
        changed.append({"id": req.id, "file": req.rel, "features": wanted})
    return {"feature": feature, "changed": changed, "unchanged": unchanged}


FOLDER_TYPES = (("adr", "ADR"), ("repository", "Repositories"), ("screen", "Écrans"))


def folders_data(vault: vl.Vault) -> dict[str, Any]:
    """The adrs, repositories and screens by status, only when the vault has such files (D111): a one-file vault lists none."""
    rows = []
    for name, label in FOLDER_TYPES:
        arts = [a for a in vault.of_type(name) if not a.error]
        if arts:
            by_status: dict[str, int] = {}
            for art in arts:
                by_status[art.status or ""] = by_status.get(art.status or "", 0) + 1
            rows.append({"type": name, "label": label, "total": len(arts), "statuses": dict(sorted(by_status.items()))})
    return {"folders": rows}


def render_folders(rows: list[dict[str, Any]]) -> list[str]:
    table = [
        f"| {r['label']} | {r['total']} | {', '.join(f'{n} {s}' for s, n in r['statuses'].items())} |" for r in rows
    ]
    return (
        ["## Architecture et experience", "", "| Type | Total | Statuts |", "|---|---|---|", *table, ""] if rows else []
    )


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
        items.append(
            {
                "id": req.id,
                "title": req.title,
                "status": req.status,
                "kind": req.frontmatter.get("kind"),
                "capability": cap,
                "statement": " ".join(statement),
                "criteria": [ac for ac, retired in vl.criteria_of(req.text) if not retired],
                "features": features,
                "opportunities": [str(o) for o in req.frontmatter.get("opportunities") or []],
            }
        )
    return {"requirements": items}


def testids(vault: vl.Vault, screen: str | None) -> dict[str, Any]:
    """The test IDs of the screens, in screen order then row order, and the problems found in them; the one-file experience's table only while the vault has no screen file."""
    if vault.of_type("screen"):
        items, problems = vault.testids()
    else:
        experiences = [e for e in vault.of_type("experience") if not e.error]
        if not experiences:
            return {"testids": [], "problems": []}
        items, problems = vl.testids_of(experiences[0].text)
    if screen is not None:
        items = [i for i in items if i["screen"] == screen]
    return {"testids": items, "problems": problems}


def section_items(sections: dict[str, str], name: str) -> list[str]:
    """The bullets of a section, or its lines when it has no bullet."""
    lines = sections.get(name, "").split("\n") if sections.get(name) else []
    bullets = [line[2:].strip() for line in lines if line.startswith("- ")]
    return bullets or lines


def repositories(vault: vl.Vault, name: str | None) -> dict[str, Any]:
    """The declared repositories joined with their files: the connection from `config.toml`, the rest from `architecture/repositories/<name>.md`.

    A repository that is declared with no file, or that has an `active` file but no declaration (when any is declared), is listed with `null` for what it lacks and named in `problems`.
    """
    declared = {r["name"]: r for r in vault.declared_repositories()}
    files = {a.id: a for a in vault.of_type("repository") if not a.error and a.id}
    names = sorted(declared.keys() | files.keys())
    if name is not None and name not in names:
        raise vl.VaultError(f"{name} is neither declared in agf-method/config.toml nor a repository file")
    items: list[dict[str, Any]] = []
    problems: list[str] = []
    for each in names if name is None else [name]:
        conn, art = declared.get(each), files.get(each)
        sections = vl.sections_of(art.body) if art else {}
        items.append(
            {
                "name": each,
                "remote": conn.get("remote") if conn else None,
                "branch": conn.get("branch") if conn else None,
                "readonly": conn.get("readonly") is True if conn else None,
                "kind": art.frontmatter.get("kind") if art else None,
                "status": art.status if art else None,
                "file": art.rel if art else None,
                "contenu": " ".join(section_items(sections, "Contenu")),
                "stack": section_items(sections, "Pile"),
                "contracts": section_items(sections, "Contrats"),
                "ci": section_items(sections, "Intégration continue"),
                "tests": section_items(sections, "Tests"),
            }
        )
        if conn is not None and (art is None or art.status != "active"):
            problems.append(f"{each}: declared in agf-method/config.toml with no `active` repository file")
        if conn is None and declared and art is not None and art.status == "active":
            problems.append(f"{each}: an `active` repository file that agf-method/config.toml does not declare")
    return {"repositories": items, "problems": problems}


def contracts(vault: vl.Vault, ident: str) -> dict[str, Any]:
    """The contract changes of a feature (all its rows) or of a story (the rows naming it), and the problems of the table.

    A problem is a row whose story is not a ticket of the vault or not a ticket of this feature's folder; the table is the story's feature's.
    """
    owners = vault.by_id(ident)
    if len(owners) != 1 or owners[0].type not in ("feature", "story"):
        raise vl.VaultError(f"{ident} is not a feature or a story of the vault")
    owner = owners[0]
    feature_id = owner.id if owner.type == "feature" else tickets.container_of(owner.rel)
    feature = vault.find(feature_id) if feature_id.startswith("ftr-") else None
    if feature is None:
        return {"id": ident, "contracts": [], "problems": []}
    rows = vl.contracts_of(feature.text)
    problems = []
    for row in rows:
        story = row["story"]
        if not story:
            continue
        found = vault.by_id(story)
        if len(found) != 1 or found[0].type not in tickets.TICKET_TYPES:
            problems.append(f"{row['contract']}: story {story!r} is not a ticket of the vault")
        elif tickets.container_of(found[0].rel) != feature.id:
            problems.append(f"{row['contract']}: story {story!r} is not a ticket of {feature.id}")
    items = [
        {k: row[k] for k in ("contract", "file", "nature", "story")}
        for row in rows
        if owner.type == "feature" or row["story"] == ident
    ]
    return {"id": ident, "contracts": items, "problems": problems}


def artefacts(vault: vl.Vault) -> dict[str, Any]:
    """Every artefact file with its id, type, title, status and path; `key` is the id (a living document's is its type name), else the path."""
    items = [
        {
            "id": art.id,
            "key": art.id or art.rel,
            "type": art.type,
            "title": art.title,
            "status": art.status,
            "path": art.rel,
            "error": art.error,
        }
        for art in vault.artefacts
    ]
    return {"artefacts": sorted(items, key=lambda i: (i["key"], i["path"]))}


def edges_of(vault: vl.Vault) -> list[dict[str, Any]]:
    """Every link of every artefact, one edge per source, target, entry, kind and field, with the line of its first occurrence."""
    found: dict[tuple[str, str, str, str, str], dict[str, Any]] = {}

    def add(source: str, target: str, entry: str | None, kind: str, field: str | None, line: int | None) -> None:
        key = (source, target, entry or "", kind, field or "")
        found.setdefault(
            key, {"source": source, "target": target, "entry": entry, "kind": kind, "field": field, "line": line}
        )

    for art in vault.artefacts:
        if art.error or not art.id:
            continue
        kind = vault.types.get(art.type or "")
        for field, values in vl.link_fields(kind, art.frontmatter) if kind else []:
            for value in values:
                target, entry = vl.parse_ref(value)
                if vl.ID_RE.match(target) and target != art.id:
                    add(art.id, target, entry, "frontmatter", field, None)
        first_body_line = art.text.count("\n", 0, len(art.text) - len(art.body)) + 1
        for link in vl.find_links(art.body, first_body_line):
            if link.id != art.id:
                add(art.id, link.id, link.entry, "body", None, link.line)
    return [found[key] for key in sorted(found)]


def graph(vault: vl.Vault) -> dict[str, Any]:
    return {"links": edges_of(vault)}


def outgoing(vault: vl.Vault, ident: str) -> dict[str, Any]:
    """The links an artefact stores or writes, each with the type, title and status of its target (`null` when it points to nothing)."""
    source = vl.parse_ref(ident)[0]
    if not vault.find(source):
        raise vl.VaultError(f"{source} points to nothing")
    out = []
    for edge in edges_of(vault):
        if edge["source"] != source:
            continue
        target = vault.find(edge["target"])
        out.append(
            {
                **{k: v for k, v in edge.items() if k != "source"},
                "type": target.type if target else vault.target_type(edge["target"]),
                "title": target.title if target else None,
                "status": target.status if target else None,
            }
        )
    return {"id": source, "outgoing": out}


def contract_names(vault: vl.Vault) -> set[str]:
    """The contracts the architecture lists in `## Contrats` and the features' « Évolutions de contrat » tables name."""
    names = {cells[0] for art in vault.of_type("architecture") for _line, cells in vl.table_rows(art.text, "Contrats")}
    for feature in vault.of_type("feature"):
        names |= {row["contract"] for row in vl.contracts_of(feature.text)}
    return names


def governing(vault: vl.Vault, ident: str) -> dict[str, Any]:
    """The accepted adrs and the features from `validated` onward that cite a capability, a requirement or a contract, to read before an exception adr is written.

    A capability is cited through itself or one of its requirements; a requirement lists the features it names in `features`.
    A contract is a name, not an ID: a feature holds it in its « Évolutions de contrat » table, an adr writes it between backticks.
    """
    owner = vault.find(ident)
    via: dict[str, set[str]] = {}
    if owner is not None and owner.type in ("capability", "requirement"):
        kind = owner.type
        scope = {ident}
        if kind == "capability":
            scope |= {r.id for r in vault.of_type("requirement") if r.path.parent == owner.path.parent and r.id}
        for edge in edges_of(vault):
            if edge["target"] in scope:
                via.setdefault(edge["source"], set()).add(edge["target"])
            elif edge["source"] in scope and edge["field"] == "features":
                via.setdefault(edge["target"], set()).add(edge["source"])
    elif owner is None and ident in contract_names(vault):
        kind = "contract"
        mark = re.compile(f"`{re.escape(ident)}`")
        for art in vault.artefacts:
            if art.error or not art.id:
                continue
            if art.type == "feature" and any(row["contract"] == ident for row in vl.contracts_of(art.text)):
                via.setdefault(art.id, set()).add(ident)
            elif art.type == "adr" and mark.search(vl.mask(art.body)):
                via.setdefault(art.id, set()).add(ident)
    else:
        raise vl.VaultError(f"{ident} is neither a capability, a requirement nor a contract of the vault")
    groups: dict[str, list[dict[str, Any]]] = {"adrs": [], "features": []}
    for art in vault.artefacts:
        if art.type == "adr" and art.status == "accepted":
            group = "adrs"
        elif art.type == "feature" and art.status in GOVERNING_FEATURE_STATUSES:
            group = "features"
        else:
            group = None
        if group and art.id in via and art.id != ident:
            groups[group].append({**summary(art), "via": sorted(via[art.id])})
    return {"id": ident, "kind": kind, **{k: sorted(v, key=lambda i: i["id"] or "") for k, v in groups.items()}}


def run(args: argparse.Namespace) -> tuple[Any, int]:
    root = Path(args.vault) if args.vault else vl.find_vault(Path.cwd())
    if root is None or not (root / "agf-method").is_dir():
        raise vl.VaultError("no agf-method/ folder found above the working directory: run agf-setup first")
    vault = vl.Vault(root)
    if args.command == "incoming":
        return incoming(vault, args.id), 0
    if args.command == "resolve":
        return resolve(vault, args.id), 0
    if args.command == "citations":
        return citations(vault, args.id), 0
    if args.command == "criteria":
        return criteria(vault, args.id), 0
    if args.command == "overview":
        return overview(vault), 0
    if args.command == "requirements":
        return requirements(vault, args.capability, args.feature, args.status), 0
    if args.command == "set-features":
        return set_features(vault, args.feature, args.requirements, args.remove), 0
    if args.command == "testids":
        return testids(vault, args.screen), 0
    if args.command == "contracts":
        return contracts(vault, args.id), 0
    if args.command == "repositories":
        return repositories(vault, args.name), 0
    if args.command == "artefacts":
        return artefacts(vault), 0
    if args.command == "graph":
        return graph(vault), 0
    if args.command == "outgoing":
        return outgoing(vault, args.id), 0
    if args.command == "governing":
        return governing(vault, args.id), 0
    return (index_data(vault) if args.json else index(vault)), 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", help="racine du vault (par défaut : le dossier courant et ses parents)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("incoming").add_argument("id")
    sub.add_parser("resolve").add_argument("id")
    sub.add_parser("citations").add_argument("id")
    sub.add_parser("criteria").add_argument("id")
    sub.add_parser("overview")
    listing = sub.add_parser("requirements").add_mutually_exclusive_group(required=True)
    listing.add_argument("--capability")
    listing.add_argument("--feature")
    listing.add_argument("--status")
    grouping = sub.add_parser("set-features")
    grouping.add_argument("feature")
    grouping.add_argument("requirements", nargs="+")
    grouping.add_argument("--remove", action="store_true")
    sub.add_parser("testids").add_argument("--screen")
    sub.add_parser("contracts").add_argument("id")
    sub.add_parser("repositories").add_argument("--name")
    sub.add_parser("artefacts")
    sub.add_parser("graph")
    sub.add_parser("outgoing").add_argument("id")
    sub.add_parser("governing").add_argument("id")
    sub.add_parser("index").add_argument(
        "--json", action="store_true", help="les mêmes données en JSON, au lieu du Markdown"
    )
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
        if code == 0:  # the shape of every JSON answer is versioned; a key is added, never renamed or removed
            result = {"version": JSON_VERSION, **result}
        print(json.dumps(result, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
