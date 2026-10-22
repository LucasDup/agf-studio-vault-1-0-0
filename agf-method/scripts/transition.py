#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Change le statut d'un artefact après les contrôles mécaniques (knowledge/scripts.md, new 7).

Commande :
  set <id> <statut> [--check-only]   n'écrit le nouveau statut que si aucun contrôle ne bloque
  stories <ftr-id> ready [--check-only] [--confirm -]   met `ready` toutes les stories `draft` d'une feature, d'un bloc :
      les contrôles de chaque story sont lancés, les lignes `review` sont rendues une fois (`to_confirm`, les mêmes pour chaque
      story) ; une ligne `script` en échec bloque l'ensemble (rien n'est écrit, la story et la ligne sont nommées) ;
      avec `--confirm -` (même entrée que `set`), chaque story dont toutes les lignes sont confirmées passe `ready` (`ready`) et reçoit une seule décision
      qui liste les lignes confirmées et nomme la feature (G-076) ; les autres restent `draft` et sont nommées (`pending`, G-139)

Contrôles tirés de artefact.toml : transition permise, frontmatter requis, cardinalité et résolution des liens,
état des `depends_on`, aucune question bloquante ouverte pour `validated` et `active`, aucune question ouverte pour `ready` d'un ticket (une hypothèse gardée est une décision étiquetée `[hypothèse]`, D110) ni pour `done`,
une question ouverte et bloquante pour qu'un ticket passe `blocked` (D108).
Contrôles communs : marqueurs de conflit, texte à remplir (<…>, TBD, TODO), commentaires de template, taille (avertissement).
Les validateurs `script:<chemin>` du type (relatifs à son skill) sont lancés avec le fichier en argument : succès = code 0.
Chaque ligne de porte porte une étiquette : `[script]` (décidée ici, rendue dans `script_passed` ou, si elle échoue, dans
`script_failed` avec l'erreur qui bloque) ou `[review]` (un jugement, rendue dans `to_confirm`). Les validateurs sans script
sont rendus dans `validator_review` (information, rien à confirmer).
`--confirm -` lit en JSON {confirmed: [<ligne>...], by: <rôle>} : quand chaque ligne `review` est confirmée, le statut est écrit et
chaque confirmation est inscrite comme décision (entries.py). Dans un vault `factory = true`, `by: "reviewer"` n'est accepté
que si l'artefact porte déjà une décision du rôle reviewer qui cite la ligne, ou, pour une story, un verdict du reviewer
`Verdict global : passable` ou mieux, qui confirme toutes les lignes `review` de la story (`faible` n'en confirme aucune, G-139) ; une personne confirme dans tous les vaults.
Contrôles des types dossier (D111) : un adr ne devient `accepted` que si son `kind`, ses sections et ses dates sont valides et si `supersedes` est vide ou nomme un adr `accepted` ;
dans le même appel, l'adr nommé par `supersedes` passe `superseded` (seule sa ligne `status` est écrite, jamais le reste du fichier) ; un adr ne devient `superseded` que si un adr `accepted` le nomme ;
une architecture ne devient `active` que si un adr `accepted` existe ; un repository ne devient `retired` que si son nom n'est plus déclaré dans `agf-method/config.toml` ;
un écran ne devient `active` que si ses états ont un identifiant `st<n>` unique dans le fichier et ses éléments testables un `data-testid` unique dans tous les écrans ;
une experience ne devient `active` que si chaque journey qui n'est pas `retired` est nommée par un écran.
Une feature `ready` revient `draft` avec `--confirm -` et {reason, by} : la raison est inscrite comme décision de la feature, ses tickets `ready` repassent `draft`, aucune porte n'est rejouée ;
un ticket du dossier `in-progress`, `blocked` ou `done` refuse le retour (G-209).
Une opportunity passe `parked` ou `dropped` avec `--confirm -` et {reason, by, revisit (optionnel, `parked`)} : le script écrit la section Disposition (« Mise en pause le <date> : … À revoir : … » ou « Abandonnée le <date> : … ») et la consigne comme décision, la porte `review` est alors satisfaite (G-172) ;
sans `--confirm -`, le résultat porte `"disposition": null`.
Contrôles ajoutés : une feature ne devient `validated` que si un requirement la nomme, et `ready` que si sa couverture est complète et que sa décision en vigueur porte `Verdict : acceptée` ; un requirement ne devient `active` que si chacun de ses critères est cité par un ticket `done` (hors `cap-nfr`) ;
un ticket ne devient `ready` que si les requirements qu'il cite n'ont pas une provenance non vérifiée ;
une story d'une feature ne devient `ready` que si la feature est `ready` ou `in-progress` et que sa décision en vigueur porte `Verdict : acceptée` (D76, D88).
Lignes de porte décidées ici : un décompte, une section ou un lien (3 à 6 « Terminé quand », une entrée « Hors périmètre », une décision avant `dropped`,
les contrôles de retrait d'une capability, aucun ticket `done` ne cite un requirement `active` qui revient à `proposed`) ; une ligne `review` qui ne vaut que pour certains artefacts (revue de l'architecte, confirmations de contrat) n'est pas demandée quand elle ne s'applique pas (G-149).
Un requirement ou une feature peut porter un `slice` (G-202) : la couverture d'une feature ignore un requirement dont le `slice` diffère du sien (les deux doivent en porter un).
Pour `set <ftr> ready`, la clé `gained_criteria` liste, pour chaque requirement `proposed` que la feature partage avec une autre feature de la même tranche, les critères gagnés depuis le dernier contrôle de cette autre feature (sa dernière décision « Passage au statut ready confirmé », au jour près, relue dans l'historique git du vault ; `criteria: null` quand git ne peut pas le dire).
Les suites (requirements à activer ou retirer, tickets ouverts qui citent un requirement remplacé) sont rendues dans `follow_ups`, jamais appliquées.
Le vault est le plus proche dossier, depuis le dossier courant, qui contient agf-method/ (option --vault pour le forcer).
Chaque appel imprime un objet JSON ; code de sortie 0, 1 (contrôle bloquant ou entrée invalide) ou 2 (usage).
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any

import config_utils as cu  # pyright: ignore[reportMissingImports]
import entries  # pyright: ignore[reportMissingImports]
import vault as vl  # pyright: ignore[reportMissingImports]

sys.dont_write_bytecode = True

SIZE_CAP = {"prd": 300, "architecture": 300, "design": 300, "experience": 300}
CARDINALITY_RE = re.compile(r"^(\d+)\.\.(\d+|n)$")
VALIDATOR_TIMEOUT = 120
FEATURE_FOLDER_RE = re.compile(r"^product-delivery/features/(ftr-\d+)-[^/]+/")
TICKET_TYPES = ("story", "spike", "bug")
OPEN_TICKET_STATUSES = ("draft", "ready", "in-progress", "blocked")
NFR = "cap-nfr"
# The check behind each `[script]` gate line: a pattern on the line text -> the finding rules that decide it.
# A `[script]` line matching no pattern is not decided here and is returned to be confirmed (tests/.../test_transition_gates.py).
SCRIPT_GATES: tuple[tuple[re.Pattern[str], tuple[str, ...]], ...] = (
    (
        re.compile(r"^For a story in a feature, the feature is `ready` or `in-progress` and its decision"),
        ("feature-not-accepted",),
    ),
    (re.compile(r"^The feature's decision in force carries"), ("feature-not-accepted",)),
    (re.compile(r"^No (?:blocking )?question is open\.$"), ("open-question",)),
    (
        re.compile(r"^No question is open and every reference resolves\.$"),
        ("open-question", "link-unresolved", "link-type"),
    ),
    (re.compile(r"^3 to 6 'done when' checks"), ("done-when",)),
    (re.compile(r"^Scope has at least one entry under 'out'"), ("scope-out",)),
    (re.compile(r"^A decision records why the (?:feature|ticket) is dropped"), ("drop-decision",)),
    (re.compile(r"^No requirement in the folder is `proposed` or `active`"), ("capability-requirements",)),
    (
        re.compile(r"^No feature that is `draft`, `validated`, `ready` or `in-progress` has requirements"),
        ("capability-features",),
    ),
    (re.compile(r"^No `active` KPI or live opportunity still names"), ("capability-links",)),
    (re.compile(r"^`cap-nfr` can never be retired"), ("capability-nfr",)),
    (re.compile(r"^No `done` ticket cites the requirement"), ("demotion",)),
    (re.compile(r"^No placeholder or template comment is left\.$"), ("placeholder", "template-comment")),
    (re.compile(r"^At least one `accepted` adr exists\.$"), ("no-accepted-adr",)),
    (re.compile(r"^`kind` is `decision` or `exception`, and `supersedes`"), ("adr-kind", "supersedes")),
    (re.compile(r"^Porte sur, Empêche, Règle, Pourquoi, Depuis and Décidé par are present"), ("adr-fields",)),
    (re.compile(r"^An `accepted` adr names this one in `supersedes`\.$"), ("superseded-by",)),
    # no transition enters a repository's `active` (it starts there): check.py decides this line
    (re.compile(r"^`id` is the file name and a `\[\[repositories\]\]` name"), ("repository-name",)),
    (re.compile(r"^The name is no longer declared in"), ("repository-declared",)),
    (re.compile(r"^Each state has an ID `st<n>` unique in the file"), ("screen-ids",)),
    (re.compile(r"^Every journey that is not `retired` is named by a screen\.$"), ("journey-without-screen",)),
    (re.compile(r"every ticket in `depends_on` is"), ("depends-on",)),
    (re.compile(r"^Coverage: "), ("coverage",)),
    (re.compile(r"^At least one requirement names this feature"), ("no-requirement",)),
    (re.compile(r"^Every adr this feature cites is `accepted`"), ("adr-not-reviewed",)),
    (re.compile(r"^Every acceptance criterion \(a non-functional requirement counts"), ("activation",)),
    (re.compile(r"^In `cap-nfr`, a product-wide requirement may instead"), ("activation",)),
    (re.compile(r"^No requirement the ticket cites has `provenance.verified` false"), ("unverified-requirement",)),
    (re.compile(r"^The ticket has an open blocking question"), ("no-blocking-question",)),
    (re.compile(r"^At least one story or spike of the feature is `in-progress` or `done`"), ("no-started-ticket",)),
    (re.compile(r"^Every story, spike and bug in the feature folder is `done` or dropped"), ("ticket-not-done",)),
)
PROPOSED_REVIEW = re.compile(r"^(?:`kind` is `functional` or|Functional: one EARS|The requirement checklist passes)")
# `[review]` lines that apply only to some artefacts: a pattern on the line text -> the test of the artefact it applies to.
# A line that does not apply is not asked for confirmation (G-149).
REVIEW_APPLIES: tuple[tuple[re.Pattern[str], Callable[[vl.Vault, vl.Artefact], bool]], ...] = (
    (re.compile(r"^The architect has also reviewed the feature"), lambda v, a: architecture_impact(v, a)),
    (re.compile(r"^Each contract change in "), lambda v, a: bool(vl.contracts_of(a.text))),
    # a requirement coming back from `active` passed these lines when it was written
    (PROPOSED_REVIEW, lambda v, a: a.status != "active"),
    (
        re.compile(r"^Each breaking change has a decision"),
        lambda v, a: any(c["nature"] == "cassant" for c in vl.contracts_of(a.text)),
    ),
)
LIVE_OPPORTUNITIES = ("new", "exploring")


DISPOSITION_STATUSES = ("parked", "dropped")
DISPOSITION_HEADING = "Disposition"


def finding(rule: str, message: str, severity: str = "error", line: int | None = None) -> dict[str, Any]:
    out: dict[str, Any] = {"rule": rule, "severity": severity, "message": message}
    if line:
        out["line"] = line
    return out


def shared_checks(art: vl.Artefact, kind: vl.ArtefactType, target: str) -> list[dict[str, Any]]:
    found: list[dict[str, Any]] = []
    for line in art.conflict_lines:
        found.append(finding("conflict-marker", "git conflict marker: resolve the conflict first", line=line))
    if target not in ("retired", "dropped"):
        # inside an ADR block a placeholder is a finding on that ADR (check.py `adr-placeholder`), not a gate (G-121)
        leftovers = vl.adr_placeholders(art.text)[1] if kind.name == "architecture" else vl.placeholders_of(art.text)
        for number, rule, message in leftovers:
            found.append(finding(rule, message, line=number))
    cap = SIZE_CAP.get(kind.name)
    lines = art.text.count("\n") + 1
    if cap and lines > cap:
        found.append(finding("size", f"{lines} lines, above the {cap} lines a {kind.name} should keep to", "warning"))
    return found


def cardinality_check(field: str, count: int, spec: str) -> str | None:
    match = CARDINALITY_RE.match(spec)
    if not match:
        return None
    low, high = int(match.group(1)), match.group(2)
    if count < low:
        return f"{field} needs at least {low} link(s), has {count}"
    if high != "n" and count > int(high):
        return f"{field} takes at most {high} link(s), has {count}"
    return None


def generic_checks(vault: vl.Vault, art: vl.Artefact, kind: vl.ArtefactType, target: str) -> list[dict[str, Any]]:
    found: list[dict[str, Any]] = []
    current = art.status
    if target not in kind.statuses:
        return [finding("unknown-status", f"{target} is not a status of {kind.name}: {', '.join(kind.statuses)}")]
    if current not in kind.transitions or target not in kind.transitions[current]:
        allowed = ", ".join(kind.transitions.get(current or "", [])) or "none"
        return [finding("transition", f"{current} → {target} is not allowed; from {current}: {allowed}")]
    for key in kind.required:
        if key not in art.frontmatter:
            found.append(finding("frontmatter", f"required frontmatter key missing: {key}"))
    for spec, (field, values) in zip(kind.links, vl.link_fields(kind, art.frontmatter), strict=True):
        problem = cardinality_check(field, len(values), str(spec.get("cardinality", "")))
        if problem:
            found.append(finding("link-cardinality", problem))
        targets = spec.get("targets", [])
        for value in values:
            if value in targets:
                continue
            ident, _entry = vl.parse_ref(value)
            if not vault.resolve(value):
                found.append(finding("link-unresolved", f"{field}: {value} points to nothing"))
                continue
            owner_type = vault.target_type(ident)
            if owner_type is not None and owner_type not in targets:
                found.append(
                    finding("link-type", f"{field}: {value} is a {owner_type}, expected {' or '.join(targets)}")
                )
    if target in ("in-progress", "done"):
        for ref in art.frontmatter.get("depends_on") or []:
            dep = vault.find(vl.parse_ref(str(ref))[0])
            if dep is None:
                found.append(finding("depends-on", f"depends_on: {ref} points to nothing"))
            elif dep.status != "done" and not (
                art.type in TICKET_TYPES and target == "in-progress" and dep.status == "in-progress"
            ):
                found.append(finding("depends-on", f"depends_on: {ref} is {dep.status}, it must be done first"))
    if art.type == "feature" and target == "validated" and not grouped_requirements(vault, art):
        found.append(finding("no-requirement", f"no requirement names {art.id} in its `features`: group at least one"))
    if art.type == "feature" and target == "validated":
        found += cited_adr_findings(vault, art, kind)
    if art.type == "feature" and target == "ready":
        found += coverage_findings(vault, art)
        found += verdict_findings(art)
    if art.type == "feature" and target in ("in-progress", "done"):
        found += feature_tickets_findings(vault, art, target)
    if art.type == "feature" and target == "draft" and current == "ready":
        found += started_ticket_findings(vault, art)
    if art.type == "requirement" and target == "active":
        found += activation_findings(vault, art)
    found += folder_type_findings(vault, art, target)
    found += structural_findings(vault, art, target)
    if art.type in TICKET_TYPES and target == "ready":
        found += unverified_findings(vault, art)
        found += acceptance_findings(vault, art)
    questions = vl.questions_of(art.text)
    leaves_blocked = art.type in TICKET_TYPES and target == "in-progress" and art.status == "blocked"
    if target in ("ready", "active") or leaves_blocked or (art.type == "feature" and target == "validated"):
        for q in questions:
            if art.type in TICKET_TYPES and target == "ready" and q.open:
                found.append(
                    finding(
                        "open-question",
                        f"question {art.id}#{q.id} is open: answer or drop it before `ready`; "
                        "a hypothesis the analyst keeps is a decision tagged `[hypothèse]`, not a question (D110)",
                        line=q.line,
                    )
                )
            elif q.open and q.blocking:
                found.append(finding("open-question", f"blocking question {art.id}#{q.id} is open", line=q.line))
    if art.type in TICKET_TYPES and target == "blocked" and not any(q.open and q.blocking for q in questions):
        found.append(
            finding(
                "no-blocking-question", f"{art.id} has no open blocking question: write one that names what blocks it"
            )
        )
    if target == "done":
        for q in questions:
            if q.open:
                found.append(finding("open-question", f"question {art.id}#{q.id} is open", line=q.line))
    return found


def folder_type_findings(vault: vl.Vault, art: vl.Artefact, target: str) -> list[dict[str, Any]]:
    """The `[script]` gate lines of the types that came with the architecture and experience folders (D111)."""
    found: list[dict[str, Any]] = []
    if art.type == "adr" and target == "accepted":
        problems = vl.adr_problems(art)
        found += [finding("adr-kind", p) for p in problems if p.startswith("kind ")]
        found += [finding("adr-fields", p) for p in problems if not p.startswith("kind ")]
        old = art.frontmatter.get("supersedes")
        if isinstance(old, str) and old:
            target_adr = vault.find(old)
            if target_adr is not None and (target_adr.type != "adr" or target_adr.status != "accepted"):
                found.append(
                    finding("supersedes", f"supersedes: {old} is {target_adr.status}, it must be an `accepted` adr")
                )
    if art.type == "adr" and target == "superseded" and art.id not in vault.adr_supersessions(accepted_only=True):
        found.append(
            finding("superseded-by", f"no adr names {art.id} in `supersedes`: accept the adr that replaces it")
        )
    if art.type == "architecture" and target == "active":
        accepted = [a for a in vault.of_type("adr") if a.status == "accepted"]
        if not accepted and not vault.legacy_adrs():
            found.append(finding("no-accepted-adr", "no adr is `accepted`: write one and accept it"))
    if art.type == "repository" and target == "retired":
        if art.id in {r["name"] for r in vault.declared_repositories()}:
            found.append(
                finding("repository-declared", f"{art.id} is still declared in agf-method/config.toml: remove it first")
            )
    if art.type == "screen" and target == "active":
        problems = vl.screen_problems(art)
        problems += [p for p in vault.testids()[1] if art.id and art.id in p and p not in problems]
        found += [finding("screen-ids", p) for p in problems]
    if art.type == "experience" and target == "active" and (art.frontmatter.get("template_version") or 5) >= 5:
        named = {
            j
            for screen in vault.of_type("screen")
            for j in dict(vl.link_fields(vault.types["screen"], screen.frontmatter)).get("journeys", [])
        }
        found += [
            finding("journey-without-screen", f"{j.id} is named by no screen: write the screen it lands on")
            for j in sorted(vault.of_type("journey"), key=lambda a: a.id or "")
            if j.status != "retired" and j.id not in named
        ]
    return found


def section_text(text: str, heading: str) -> list[str]:
    """The lines of a `## heading` section of a body, template comments blanked."""
    lines = vl.mask(text).split("\n")
    found = vl.find_section(lines, heading)
    return lines[found[0] + 1 : found[1]] if found else []


def scope_out_entries(text: str) -> int:
    """The bullets under « Hors périmètre » in a feature's « Périmètre »."""
    count, inside = 0, False
    for line in section_text(text, "Périmètre"):
        if line.startswith("**"):
            inside = line.strip().strip("*").strip() == "Hors périmètre"
        elif inside and re.match(r"^[-*]\s+\S", line):
            count += 1
    return count


def architecture_impact(vault: vl.Vault, feature: vl.Artefact) -> bool:
    """A feature touches the architecture when it changes a contract, or it or a requirement naming it cites an adr."""
    kind = vault.types.get("feature")
    cited = [link.id for link in vl.all_links(feature, kind)] if kind else []
    cited += [str(a) for r in grouped_requirements(vault, feature) for a in r.frontmatter.get("adrs") or []]
    return bool(vl.contracts_of(feature.text)) or any(re.fullmatch(r"adr-\d+", vl.parse_ref(i)[0]) for i in cited)


def structural_findings(vault: vl.Vault, art: vl.Artefact, target: str) -> list[dict[str, Any]]:
    """The `[script]` gate lines a count, a section or a link decides (G-149)."""
    found: list[dict[str, Any]] = []
    if art.type == "feature" and target == "validated":
        checks = sum(1 for line in section_text(art.text, "Terminé quand") if re.match(r"^\d+\.\s+\S", line))
        if not 3 <= checks <= 6:
            found.append(finding("done-when", f"« Terminé quand » holds {checks} check(s), it needs 3 to 6"))
        if not scope_out_entries(art.text):
            found.append(
                finding("scope-out", "« Périmètre » has no entry under « Hors périmètre »: write at least one")
            )
    if target == "dropped" and (art.type == "feature" or art.type in TICKET_TYPES) and not vl.decisions_of(art.text):
        found.append(
            finding(
                "drop-decision", f"{art.id} holds no decision: record why it is dropped (entries.py decision) first"
            )
        )
    if art.type == "capability" and target == "retired":
        found += capability_retirement_findings(vault, art)
    if art.type == "requirement" and art.status == "active" and target == "proposed":
        found += [
            finding(
                "demotion", f"{t.id} is done and cites {art.id}: an active requirement a done ticket cites stays active"
            )
            for t in done_tickets(vault)
            if any(link.id == art.id for link in vl.all_links(t, vault.types.get(t.type or "")))
        ]
    return found


def capability_retirement_findings(vault: vl.Vault, cap: vl.Artefact) -> list[dict[str, Any]]:
    """Retiring a capability: its folder, the features that use it and the KPIs and opportunities that name it hold nothing live."""
    found: list[dict[str, Any]] = []
    if cap.id == NFR:
        found.append(finding("capability-nfr", f"{NFR} can never be retired"))
    folder = cap.path.parent
    reqs = [r for r in vault.of_type("requirement") if r.path.parent == folder]
    live = [r.id or "" for r in reqs if r.status in ("proposed", "active")]
    if live:
        found.append(finding("capability-requirements", f"{cap.id} still holds {', '.join(live)}: retire them first"))
    features = sorted(
        {
            vl.parse_ref(str(f))[0]
            for r in reqs
            for f in r.frontmatter.get("features") or []
            if (o := vault.find(vl.parse_ref(str(f))[0])) is not None
            and o.status in ("draft", "validated", "ready", "in-progress")
        }
    )
    if features:
        found.append(
            finding(
                "capability-features", f"{', '.join(features)} still has requirements in {cap.id}: move or drop them"
            )
        )
    named = [
        a.id or ""
        for kind, field, statuses in (
            ("kpi", "scope", ("active",)),
            ("opportunity", "capabilities", LIVE_OPPORTUNITIES),
        )
        for a in vault.of_type(kind)
        if not a.error
        and a.status in statuses
        and cap.id in [vl.parse_ref(str(x))[0] for x in a.frontmatter.get(field) or []]
    ]
    if named:
        found.append(finding("capability-links", f"{', '.join(sorted(named))} still names {cap.id}: re-point it first"))
    return found


def grouped_requirements(vault: vl.Vault, feature: vl.Artefact) -> list[vl.Artefact]:
    """The requirements that name the feature in their `features`."""
    return [
        r
        for r in vault.of_type("requirement")
        if not r.error and feature.id in [vl.parse_ref(str(f))[0] for f in r.frontmatter.get("features") or []]
    ]


def cited_adr_findings(vault: vl.Vault, feature: vl.Artefact, kind: vl.ArtefactType) -> list[dict[str, Any]]:
    """Each adr the feature cites that is neither `accepted` nor `proposed` with a recorded reviewer verdict (G-207).
    A `superseded` adr is followed along its replacements and holds when the chain ends on one that holds."""
    architecture = vault.find("architecture")
    replaced_by = vault.adr_supersessions()

    def holds(adr: vl.Artefact) -> bool:
        return adr.status == "accepted" or (
            adr.status == "proposed" and architecture is not None and reviewer_verdict(architecture, adr.id or "")
        )

    found: list[dict[str, Any]] = []
    for ident in dict.fromkeys(link.id for link in vl.all_links(feature, kind)):
        adr = vault.find(ident)
        if adr is None or adr.type != "adr" or holds(adr):
            continue
        reason = ""
        if adr.status == "superseded":
            seen = [ident]
            end: vl.Artefact | None = adr
            while end is not None and end.status == "superseded" and not reason:
                nxt = replaced_by.get(end.id or "")
                if nxt is None:
                    reason = "no adr replaces it"
                elif nxt in seen or len(seen) > 20:
                    reason = "its replacement chain loops or runs past 20 adrs: " + " > ".join(seen + [nxt])
                else:
                    seen.append(nxt)
                    end = vault.find(nxt)
            if not reason and end is not None and holds(end):
                continue
            reason = reason or f"its replacement {seen[-1]} is {end.status if end else 'missing'}"
            reason += ": cite an adr that is accepted"
        else:
            reason = "accept it, or record the reviewer's verdict on it in the architecture"
        found.append(finding("adr-not-reviewed", f"{feature.id} cites {ident}, {adr.status}: {reason}"))
    return found


def missing_refs(req: vl.Artefact, cited: set[tuple[str, str | None]]) -> list[str]:
    """What `cited` leaves out of a requirement: each acceptance criterion that is not struck out (G-200), or the requirement
    as a whole when it is non-functional or has no criterion."""
    criteria = [ac for ac, retired in vl.criteria_of(req.text) if not retired]
    if req.frontmatter.get("kind") == "non-functional" or not criteria:
        return [] if any(ident == req.id for ident, _entry in cited) else [req.id or ""]
    return [f"{req.id}#{ac}" for ac in criteria if (req.id, ac) not in cited]


def citations(vault: vl.Vault, tickets: list[vl.Artefact]) -> set[tuple[str, str | None]]:
    cited: set[tuple[str, str | None]] = set()
    for ticket in tickets:
        cited |= {(link.id, link.entry) for link in vl.all_links(ticket, vault.types.get(ticket.type or ""))}
    return cited


def slice_of(art: vl.Artefact) -> str | None:
    """The optional `slice` of a requirement or a feature (G-202), `None` when unset."""
    value = art.frontmatter.get("slice")
    return str(value) if value else None


def other_slice(req: vl.Artefact, feature: vl.Artefact) -> bool:
    """True when both name a slice and the slices differ: the requirement is another slice's work (G-202)."""
    mine, theirs = slice_of(feature), slice_of(req)
    return bool(mine and theirs and mine != theirs)


def uncovered(vault: vl.Vault, feature: vl.Artefact) -> list[str]:
    """What the feature's stories do not cite: each acceptance criterion of its `proposed` functional requirements, and each
    `proposed` non-functional requirement (or a functional one that has no criterion) as a whole; a requirement of another slice is skipped."""
    folder = str(feature.path.parent.relative_to(vault.root).as_posix()) + "/"
    cited = citations(vault, [s for s in vault.of_type("story") if not s.error and s.rel.startswith(folder)])
    missing: list[str] = []
    for req in sorted(vault.of_type("requirement"), key=lambda a: a.id or ""):
        features = [vl.parse_ref(str(f))[0] for f in req.frontmatter.get("features") or []]
        if feature.id not in features or req.status != "proposed" or not req.id or other_slice(req, feature):
            continue
        missing += missing_refs(req, cited)
    return missing


READY_DECISION = "Passage au statut ready confirmé"


def last_check(vault: vl.Vault, feature: vl.Artefact) -> str | None:
    """The date of the feature's last check: its latest decision « Passage au statut ready confirmé : … » (G-202), in force or in the history; `None` when none is recorded."""
    entries_ = list(vl.decisions_of(feature.text)) + [h.entry for h in vl.history_entries(vault.root, feature.id or "")]
    dates = [e.date for e in entries_ if e.kind == "decision" and e.text.startswith(READY_DECISION)]
    return max(dates) if dates else None


def criteria_at(root: Path, rel: str, day: str) -> set[str] | None:
    """The criteria a requirement file held at the end of `day`, from the git history of the vault; an empty set when the file did not exist yet, `None` when git cannot tell."""

    def git(*args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, stdin=subprocess.DEVNULL, check=False
        )

    if git("rev-parse", "--is-inside-work-tree").returncode or git("ls-files", "--error-unmatch", "--", rel).returncode:
        return None
    rev = git("log", "-1", "--format=%H", f"--until={day} 23:59:59", "--", rel).stdout.strip()
    if not rev:
        return set()
    shown = git("show", f"{rev}:./{rel}")
    return (
        {ac for ac, _retired in vl.criteria_of(shown.stdout.replace("\r\n", "\n"))} if shown.returncode == 0 else None
    )


def gained_criteria(vault: vl.Vault, feature: vl.Artefact) -> list[dict[str, Any]]:
    """For each requirement the feature shares with another feature of the same slice: the criteria it gained since that other feature's last check (G-202).

    They count in the other feature's coverage now and nobody has said so; `criteria` is `None` when git cannot tell.
    """
    found: list[dict[str, Any]] = []
    for req in sorted(vault.of_type("requirement"), key=lambda a: a.id or ""):
        names = [vl.parse_ref(str(f))[0] for f in req.frontmatter.get("features") or []]
        if req.error or req.status != "proposed" or feature.id not in names:
            continue
        for other_id in sorted(set(names) - {feature.id}):
            other = vault.find(other_id)
            since = last_check(vault, other) if other is not None and other.type == "feature" else None
            if other is None or since is None or other_slice(req, other):
                continue
            before = criteria_at(vault.root, req.rel, since)
            now = [ac for ac, retired in vl.criteria_of(req.text) if not retired]
            gained = None if before is None else [ac for ac in now if ac not in before]
            if gained != []:
                found.append({"requirement": req.id, "feature": other_id, "since": since, "criteria": gained})
    return found


def done_tickets(vault: vl.Vault, also: str | None = None) -> list[vl.Artefact]:
    """The tickets that are `done`, plus the one named `also` as if it were."""
    return [
        t
        for kind in TICKET_TYPES
        for t in vault.of_type(kind)
        if not t.error and (t.status == "done" or (also and t.id == also))
    ]


def activation_missing(vault: vl.Vault, req: vl.Artefact, also: str | None = None) -> list[str]:
    """The criteria of `req` that no `done` ticket cites; a product-wide `cap-nfr` requirement is active once merged."""
    if req.path.parent.name == NFR:
        return []
    return missing_refs(req, citations(vault, done_tickets(vault, also)))


def activation_findings(vault: vl.Vault, req: vl.Artefact) -> list[dict[str, Any]]:
    return [
        finding("activation", f"{ref} is cited by no `done` ticket: a requirement is active once all its criteria are")
        for ref in activation_missing(vault, req)
    ]


def feature_tickets(vault: vl.Vault, feature: vl.Artefact) -> list[vl.Artefact]:
    """The stories, spikes and bugs in the feature's folder."""
    return sorted(
        (
            t
            for kind in TICKET_TYPES
            for t in vault.of_type(kind)
            if not t.error and (m := FEATURE_FOLDER_RE.match(t.rel)) and m.group(1) == feature.id
        ),
        key=lambda t: t.id or "",
    )


def feature_tickets_findings(vault: vl.Vault, feature: vl.Artefact, target: str) -> list[dict[str, Any]]:
    """A feature starts once a story or spike has, and is done once every ticket of its folder is done or dropped."""
    tickets = feature_tickets(vault, feature)
    if target == "in-progress":
        started = [t for t in tickets if t.type in ("story", "spike") and t.status in ("in-progress", "done")]
        if started:
            return []
        return [finding("no-started-ticket", f"no story or spike of {feature.id} is `in-progress` or `done` yet")]
    return [
        finding("ticket-not-done", f"{t.id} is {t.status}: it must be `done` or `dropped` first")
        for t in tickets
        if t.status not in ("done", "dropped")
    ]


def started_ticket_findings(vault: vl.Vault, feature: vl.Artefact) -> list[dict[str, Any]]:
    """A `ready` feature goes back to `draft` only while none of its tickets has started: they would have nothing to follow."""
    return [
        finding(
            "ticket-started",
            f"{t.id} is {t.status}: a feature goes back to `draft` only while its tickets are `draft` or `ready`",
        )
        for t in feature_tickets(vault, feature)
        if t.status in ("in-progress", "blocked", "done")
    ]


def verdict_findings(feature: vl.Artefact) -> list[dict[str, Any]]:
    """A feature is ready only once its decision in force says `Verdict : acceptée`."""
    verdicts = [e.fields["Verdict"] for e in vl.decisions_of(feature.text) if "Verdict" in e.fields]
    if verdicts and verdicts[-1] == "acceptée":
        return []
    cause = (
        f"the latest verdict of {feature.id} is `refusée`"
        if verdicts
        else f"{feature.id} has no decision with a `Verdict`"
    )
    return [
        finding(
            "feature-not-accepted",
            f"{cause}: record an acceptance (agf-feature, Accept) before {feature.id} is ready",
        )
    ]


def acceptance_findings(vault: vl.Vault, story: vl.Artefact) -> list[dict[str, Any]]:
    """A story in a feature folder is ready only once the feature is `ready` or `in-progress` and its decision in force
    says `Verdict : acceptée`."""
    match = FEATURE_FOLDER_RE.match(story.rel) if story.type == "story" else None
    if match is None:
        return []
    fid = match.group(1)
    feature = vault.find(fid)
    if feature is None:
        cause = f"{fid} has no feature.md"
    elif feature.error:
        cause = f"{fid} cannot be read ({feature.error})"
    elif feature.status not in ("ready", "in-progress"):
        cause = f"{fid} is {feature.status}, not ready"
    else:
        verdicts = [e.fields["Verdict"] for e in vl.decisions_of(feature.text) if "Verdict" in e.fields]
        if verdicts and verdicts[-1] == "acceptée":
            return []
        cause = f"the latest verdict of {fid} is `refusée`" if verdicts else f"{fid} has no decision with a `Verdict`"
    return [
        finding(
            "feature-not-accepted",
            f"{cause}: ask the product manager for an acceptance (agf-feature, Accept) before {story.id} is ready",
        )
    ]


def unverified_findings(vault: vl.Vault, ticket: vl.Artefact) -> list[dict[str, Any]]:
    found = []
    for link in vl.all_links(ticket, vault.types.get(ticket.type or "")):
        req = vault.find(link.id)
        provenance = req.frontmatter.get("provenance") if req is not None and req.type == "requirement" else None
        if isinstance(provenance, dict) and provenance.get("verified") is False:
            found.append(
                finding(
                    "unverified-requirement",
                    f"{link.id} has provenance.verified false: a person must confirm the behaviour before {ticket.id} is ready",
                )
            )
    return list(({f["message"]: f for f in found}).values())


def coverage_findings(vault: vl.Vault, feature: vl.Artefact) -> list[dict[str, Any]]:
    return [
        finding("coverage", f"{ref} is cited by no story of {feature.id}: cut a story for it or cite it in one")
        for ref in uncovered(vault, feature)
    ]


def run_validators(art: vl.Artefact, kind: vl.ArtefactType, vault_root: Path) -> tuple[list[dict[str, Any]], list[str]]:
    found: list[dict[str, Any]] = []
    review: list[str] = []
    for entry in kind.validators:
        if not entry.startswith("script:"):
            review.append(entry)
            continue
        script = kind.skill_dir / entry[len("script:") :]
        if not script.is_file():
            found.append(finding("validator", f"validator not found: {entry}"))
            continue
        try:
            done = subprocess.run(
                [sys.executable, str(script), str(art.path)],
                cwd=vault_root,
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=VALIDATOR_TIMEOUT,
                check=False,
            )
        except subprocess.TimeoutExpired:
            found.append(finding("validator", f"{entry} did not finish in {VALIDATOR_TIMEOUT} s"))
            continue
        if done.returncode != 0:
            detail = (done.stdout.strip() or done.stderr.strip())[:500]
            found.append(finding("validator", f"{entry} failed (exit {done.returncode}): {detail}"))
    return found, review


def open_tickets_citing(vault: vl.Vault, ident: str) -> list[vl.Artefact]:
    out = []
    for kind in TICKET_TYPES:
        for t in vault.of_type(kind):
            if not t.error and t.status in OPEN_TICKET_STATUSES:
                if any(link.id == ident for link in vl.all_links(t, vault.types.get(kind))):
                    out.append(t)
    return sorted(out, key=lambda t: t.id or "")


def replaced_ups(vault: vl.Vault, old: str, new: str) -> list[dict[str, str]]:
    return [
        {"id": t.id or "", "action": "review", "why": f"{t.status} ticket cites {old}, replaced by {new}"}
        for t in open_tickets_citing(vault, old)
    ]


def split_gates(gates: list[tuple[str, str]], findings: list[dict[str, Any]]) -> tuple[list[str], list[str], list[str]]:
    """The gate lines of the target status as (script lines passed, script lines failed, lines to confirm)."""
    failed_rules = {f["rule"] for f in findings if f["severity"] == "error"}
    passed: list[str] = []
    failed: list[str] = []
    to_confirm: list[str] = []
    for tag, text in gates:
        rules = next((r for pattern, r in SCRIPT_GATES if pattern.search(text)), None) if tag == "script" else None
        if rules is None:
            to_confirm.append(text)
        elif failed_rules & set(rules):
            failed.append(text)
        else:
            passed.append(text)
    return passed, failed, to_confirm


def reviewer_cited(art: vl.Artefact, line: str, french: str = "") -> bool:
    """True when the artefact holds a decision by the reviewer role that cites the gate line, in English or in French."""
    cites = [x for x in (line, french) if x]
    return any(
        e.fields.get("Décidé par") == "reviewer" and any(x in e.text or x in e.fields.get("Raison", "") for x in cites)
        for e in vl.decisions_of(art.text)
    )


VERDICT_RE = re.compile(r"\bverdict(?:\s+global)?\s*:?\s*(excellent|bon|passable|faible)\b", re.IGNORECASE)
PASSING_VERDICTS = ("excellent", "bon", "passable")


def reviewer_story_verdict(art: vl.Artefact) -> bool | None:
    """The latest verdict of a decision by the reviewer role (`Verdict global : <excellent|bon|passable|faible>`, or « verdict bon » in a sentence):
    True when `passable` or better, False for `faible`, None when the artefact holds none."""
    found: bool | None = None
    for e in vl.decisions_of(art.text):
        match = VERDICT_RE.search(e.text) if e.fields.get("Décidé par") == "reviewer" else None
        if match:
            found = match.group(1).lower() in PASSING_VERDICTS
    return found


def reviewer_verdict(architecture: vl.Artefact, adr: str) -> bool:
    """True when the architecture holds a decision by the reviewer role that names the adr and accepts it (a text with « accept », never « refus »)."""
    named = re.compile(rf"(?<![\w-]){re.escape(adr)}(?!\w)")
    return any(
        e.fields.get("Décidé par") == "reviewer"
        and named.search(e.text)
        and "accept" in e.text.lower()
        and "refus" not in e.text.lower()
        for e in vl.decisions_of(architecture.text)
    )


def confirmed_lines(
    art: vl.Artefact,
    to_confirm: list[str],
    confirm: dict[str, Any],
    factory: bool,
    status: str = "",
    root: Path | None = None,
) -> tuple[list[str], str]:
    """The lines of `to_confirm` the input confirms, and who confirms; a reviewer in a factory vault needs a recorded verdict."""
    by = vl.text_field(confirm, "by", required=True)
    given = confirm.get("confirmed")
    if not isinstance(given, list) or not all(isinstance(x, str) for x in given):
        raise vl.VaultError("confirmed must be a list of gate lines")
    unknown = [x for x in given if x not in to_confirm]
    if unknown:
        raise vl.VaultError(f"not a line to confirm: {unknown[0]}")
    if factory and by == "reviewer":
        vault = vl.Vault(root) if root else None
        if art.type == "adr":
            # an adr holds no decision: the reviewer's verdict on it is a decision of the architecture (D111)
            architecture = vault.find("architecture") if vault else None
            given = given if architecture is not None and reviewer_verdict(architecture, art.id or "") else []
        else:
            kind = vault.types.get(art.type or "") if vault else None
            verdict = reviewer_story_verdict(art) if art.type == "story" else None
            if verdict is None:
                given = [x for x in given if reviewer_cited(art, x, kind.gate_text_fr(status, x) if kind else "")]
            elif not verdict:
                given = []
    return given, by


def record_confirmations(root: Path, art_id: str, status: str, lines: list[str], by: str, feature: str = "") -> None:
    """One French decision per transition listing the confirmed lines, through entries.py.

    An adr holds no decision, so its decision is recorded on the architecture and names the adr; a repository has none, and records none.
    """
    vault = vl.Vault(root)
    art = vault.find(art_id)
    if not lines or art is None or art.type == "repository":
        return
    kind = vault.types.get(art.type or "")
    holder = vault.find("architecture") if art.type == "adr" else art
    if holder is None:
        return
    order = [text for _tag, text in kind.tagged_gates().get(status, [])] if kind else []
    ordered = sorted(lines, key=lambda x: order.index(x) if x in order else len(order))
    texts = [kind.gate_text_fr(status, x) if kind else x for x in ordered]
    data = {
        "text": f"Passage {'de ' + art_id + ' ' if art.type == 'adr' else ''}au statut {status} confirmé"
        + (f" pour les stories de {feature}" if feature else "")
        + " : "
        + " ; ".join(texts),
        "reason": f"confirmé par {by}",
        "by": by,
    }
    entries.add_decision(vault, holder, data)


def follow_ups(vault: vl.Vault, art: vl.Artefact, target: str) -> list[dict[str, str]]:
    ups: list[dict[str, str]] = []
    if art.type == "feature" and target == "dropped":
        for req in vault.of_type("requirement"):
            features = [str(f) for f in req.frontmatter.get("features") or []]
            if req.status != "proposed" or art.id not in features:
                continue
            states = [target if f == art.id else (o.status if (o := vault.find(f)) else None) for f in features]
            if all(s == "dropped" for s in states):
                ups.append({"id": req.id or "", "set": "retired", "why": "every feature of the requirement is dropped"})
    if art.type in TICKET_TYPES and target == "done":
        cited = {link.id for link in vl.all_links(art, vault.types.get(art.type))}
        for req in sorted(vault.of_type("requirement"), key=lambda a: a.id or ""):
            if req.id in cited and req.status == "proposed" and not activation_missing(vault, req, also=art.id):
                ups.append(
                    {"id": req.id or "", "set": "active", "why": "every acceptance criterion is cited by a done ticket"}
                )
                ups += replaced_follow_ups(vault, req)
    if art.type == "adr" and target == "accepted":
        old = art.frontmatter.get("supersedes")
        if isinstance(old, str) and old:
            ups += replaced_ups(vault, old, art.id or "")
    if art.type == "requirement" and target == "active":
        ups += replaced_follow_ups(vault, art)
    if art.type == "requirement" and target == "retired":
        for new in vault.of_type("requirement"):
            if new.status == "active" and vl.parse_ref(str(new.frontmatter.get("replaces") or ""))[0] == art.id:
                ups += replaced_ups(vault, art.id or "", new.id or "")
    return ups


def replaced_follow_ups(vault: vl.Vault, req: vl.Artefact) -> list[dict[str, str]]:
    replaced = req.frontmatter.get("replaces")
    if not replaced:
        return []
    old = vl.parse_ref(str(replaced))[0]
    return [{"id": str(replaced), "set": "retired", "why": f"replaced by {req.id}"}] + replaced_ups(
        vault, old, req.id or ""
    )


def set_status(text: str, target: str) -> str:
    source, _body = vl.split_frontmatter(text)
    head = text[: 4 + len(source or "")]
    new_head, count = re.subn(r"^status:[^\n]*$", f"status: {target}", head, count=1, flags=re.MULTILINE)
    if count != 1:
        raise vl.VaultError("no status line in the frontmatter")
    return new_head + text[len(head) :]


def applies(vault: vl.Vault, art: vl.Artefact, tag: str, text: str) -> bool:
    """False for a `[review]` line that concerns another kind of artefact than this one (REVIEW_APPLIES)."""
    test = next((t for pattern, t in REVIEW_APPLIES if pattern.search(text)), None) if tag == "review" else None
    return test is None or test(vault, art)


def evaluate(
    vault: vl.Vault, root: Path, art: vl.Artefact, status: str
) -> tuple[vl.ArtefactType, list[dict[str, Any]], list[str], list[tuple[str, str]]]:
    """The type, the findings, the validators to review and the gate lines of `art` going to `status`."""
    kind = vault.types.get(art.type or "")
    if kind is None:
        raise vl.VaultError(f"{art.rel}: unknown artefact type {art.type!r}")
    findings = generic_checks(vault, art, kind, status)
    blocked_early = any(f["rule"] in ("unknown-status", "transition") for f in findings)
    review: list[str] = []
    gates = [] if blocked_early else kind.tagged_gates().get(status, [])
    gates = [(tag, text) for tag, text in gates if applies(vault, art, tag, text)]
    if not blocked_early:
        findings += shared_checks(art, kind, status)
        more, review = run_validators(art, kind, root)
        findings += more
    return kind, findings, review, gates


def find_root(args: argparse.Namespace) -> Path:
    root = Path(args.vault) if args.vault else vl.find_vault(Path.cwd())
    if root is None or not (root / "agf-method").is_dir():
        raise vl.VaultError("no agf-method/ folder found above the working directory: run agf-setup first")
    return root


def run(args: argparse.Namespace) -> tuple[dict[str, Any], int]:
    root = find_root(args)
    vault = vl.Vault(root)
    found = vault.by_id(args.id)
    if not found:
        raise vl.VaultError(f"{args.id} not found in the vault")
    if len(found) > 1:
        raise vl.VaultError(f"{args.id} is used by several files: {', '.join(a.rel for a in found)}")
    art = found[0]
    if art.error:
        raise vl.VaultError(f"{art.rel}: {art.error}")
    kind, findings, review, gates = evaluate(vault, root, art, args.status)
    errors = [f for f in findings if f["severity"] == "error"]
    passed, failed, to_confirm = split_gates(gates, findings)
    confirm = vl.read_json_input(args.confirm) if args.confirm else {}
    by = ""
    back_to_draft = art.type == "feature" and art.status == "ready" and args.status == "draft"
    shelving = art.type == "opportunity" and args.status in DISPOSITION_STATUSES
    line = None
    if shelving and confirm and "reason" in confirm and not errors:
        line = disposition_line(args.status, confirm)
        by = vl.text_field(confirm, "by", required=True)
    if back_to_draft and not errors and not args.check_only:
        reason, by = back_to_draft_input(confirm)
    if line is not None:
        # the script writes the Disposition section itself: that is the line the gate asks a person to confirm
        confirmed = []
        to_confirm = []
    elif confirm and not errors and not back_to_draft:
        factory = bool(cu.load_toml(root / "agf-method/config.toml").get("factory"))
        confirmed, by = confirmed_lines(art, to_confirm, confirm, factory, args.status, root)
        to_confirm = [x for x in to_confirm if x not in confirmed]
    else:
        confirmed = []
    result: dict[str, Any] = {
        "id": args.id,
        "type": kind.name,
        "file": art.rel,
        "from": art.status,
        "to": args.status,
        "written": False,
        "findings": findings,
        "script_passed": passed,
        "script_failed": failed,
        "to_confirm": to_confirm,
        "validator_review": review,
        "follow_ups": [] if errors else follow_ups(vault, art, args.status),
    }
    if art.type == "feature" and args.status == "ready":
        result["gained_criteria"] = gained_criteria(vault, art)
    if shelving:
        result["disposition"] = line
    if not errors and not args.check_only and not to_confirm:
        # the decisions first: a failure leaves the status unwritten
        if back_to_draft:
            result["tickets_reset"] = reset_tickets(vault, art, reason, by)
        current = art
        if line is not None:
            entries.add_decision(vault, art, {"text": line, "reason": confirm["reason"].strip(), "by": by})
            current = vl.Vault(root).find(art.id or "") or art
            current_text = write_disposition(current.text, line)
        else:
            record_confirmations(root, art.id or "", args.status, confirmed, by)
            current = vl.Vault(root).find(art.id or "") or art
            current_text = current.text
        vl.write_text(art.path, set_status(current_text, args.status))
        result["written"] = True
        if art.type == "adr" and args.status == "accepted":
            result["superseded"] = supersede(vault, art)
    return result, 1 if errors else 0


def disposition_line(status: str, confirm: dict[str, Any]) -> str:
    """The French line of the « Disposition » section for a move to `parked` or `dropped`, from the `--confirm -` input."""
    reason = vl.text_field(confirm, "reason", required=True).rstrip(" .")
    date = entries.today()
    if status == "dropped":
        return f"Abandonnée le {date} : {reason}."
    revisit = confirm.get("revisit")
    if revisit is not None and not isinstance(revisit, str):
        raise vl.VaultError("revisit must be a string")
    revisit = (revisit or "").strip().rstrip(" .")
    return f"Mise en pause le {date} : {reason}." + (f" À revoir : {revisit}." if revisit else "")


def write_disposition(text: str, line: str) -> str:
    """Put `line` in `## Disposition`: replace the section's text, or create it after « Pistes et prochaine preuve »."""
    lines = text.split("\n")
    masked = vl.mask(text).split("\n")
    section = vl.find_section(masked, DISPOSITION_HEADING)
    if section is not None:
        start, stop = section
        lines[start + 1 : stop] = ["", line, ""]
        return "\n".join(lines)
    at = len(lines)
    after = vl.find_section(masked, "Pistes et prochaine preuve")
    if after is not None:
        at = after[1]
    else:
        later = [s[0] for h in (vl.DECISIONS_HEADING, "Questions ouvertes") if (s := vl.find_section(masked, h))]
        if later:
            at = min(later)
    while at > 0 and not lines[at - 1].strip():
        at -= 1
    rest = lines[at:]
    while rest and not rest[0].strip():
        rest.pop(0)
    lines[at:] = (
        ["", f"## {DISPOSITION_HEADING}", "", line, "", *rest]
        if rest
        else ["", f"## {DISPOSITION_HEADING}", "", line, ""]
    )
    return "\n".join(lines)


def back_to_draft_input(confirm: dict[str, Any]) -> tuple[str, str]:
    """The reason and the author of a feature's move from `ready` back to `draft`, read from the `--confirm -` input."""
    if not confirm:
        raise vl.VaultError('a feature goes back to `draft` with --confirm - and {"reason": "<why>", "by": "<role>"}')
    return vl.text_field(confirm, "reason", required=True), vl.text_field(confirm, "by", required=True)


def reset_tickets(vault: vl.Vault, feature: vl.Artefact, reason: str, by: str) -> list[str]:
    """Record the reason on the feature and send its `ready` tickets back to `draft`; the ids reset."""
    entries.add_decision(
        vault,
        feature,
        {"text": f"Retour de {feature.id} au statut draft : {reason}", "reason": reason, "by": by},
    )
    reset = [t for t in feature_tickets(vault, feature) if t.status == "ready"]
    for ticket in reset:
        vl.write_text(ticket.path, set_status(ticket.text, "draft"))
    return [t.id or "" for t in reset]


def supersede(vault: vl.Vault, new: vl.Artefact) -> list[str]:
    """Accepting an adr sets the one it supersedes `superseded`, in the same call: only its `status` line is written (D111)."""
    old = new.frontmatter.get("supersedes")
    target = vault.find(old) if isinstance(old, str) and old else None
    if target is None:
        return []
    vl.write_text(target.path, set_status(target.text, "superseded"))
    return [target.id or ""]


def run_stories(args: argparse.Namespace) -> tuple[dict[str, Any], int]:
    """`stories <ftr-id> ready`: every `draft` story of the feature, all or nothing, one confirmation for the set."""
    root = find_root(args)
    vault = vl.Vault(root)
    feature = vault.find(args.id)
    if feature is None or feature.type != "feature":
        raise vl.VaultError(f"{args.id} is not a feature of the vault")
    stories = sorted(
        (
            a
            for a in vault.of_type("story")
            if a.status == "draft" and (m := FEATURE_FOLDER_RE.match(a.rel)) and m.group(1) == args.id
        ),
        key=lambda a: a.id or "",
    )
    if not stories:
        raise vl.VaultError(f"{args.id} has no draft story")
    results: list[dict[str, Any]] = []
    gates_of: dict[str, list[str]] = {}
    to_confirm: list[str] = []
    blocked = False
    for story in stories:
        if story.error:
            raise vl.VaultError(f"{story.rel}: {story.error}")
        _kind, findings, review, gates = evaluate(vault, root, story, args.status)
        passed, failed, lines = split_gates(gates, findings)
        errors = [f for f in findings if f["severity"] == "error"]
        blocked = blocked or bool(errors)
        gates_of[story.id or ""] = lines
        to_confirm += [x for x in lines if x not in to_confirm]
        results.append(
            {
                "id": story.id,
                "file": story.rel,
                "findings": findings,
                "script_passed": passed,
                "script_failed": failed,
                "validator_review": review,
            }
        )
    confirmed_of: dict[str, list[str]] = {s.id or "": [] for s in stories}
    by = ""
    if args.confirm and not blocked:
        factory = bool(cu.load_toml(root / "agf-method/config.toml").get("factory"))
        confirm = vl.read_json_input(args.confirm)
        for story in stories:
            lines, by = confirmed_lines(story, to_confirm, confirm, factory, args.status, root)
            confirmed_of[story.id or ""] = [x for x in lines if x in gates_of[story.id or ""]]
    # a story passes on its own: every line of its gate confirmed
    passing = [s for s in stories if all(x in confirmed_of[s.id or ""] for x in gates_of[s.id or ""])]
    pending = {
        s.id or "": [x for x in gates_of[s.id or ""] if x not in confirmed_of[s.id or ""]]
        for s in stories
        if s not in passing
    }
    remaining = [x for x in to_confirm if any(x in lines for lines in pending.values())]
    result: dict[str, Any] = {
        "id": args.id,
        "to": args.status,
        "written": False,
        "stories": results,
        "to_confirm": remaining,
        "ready": [],
        "pending": [{"id": ident, "to_confirm": lines} for ident, lines in pending.items()],
    }
    if not blocked and not args.check_only and (args.confirm or not remaining):
        for story in passing:
            record_confirmations(root, story.id or "", args.status, confirmed_of[story.id or ""], by, feature=args.id)
        for story in passing:
            current = vl.Vault(root).find(story.id or "") or story
            vl.write_text(story.path, set_status(current.text, args.status))
        result["ready"] = [s.id for s in passing]
        result["written"] = bool(passing)
    return result, 1 if blocked else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", help="racine du vault (par défaut : le dossier courant et ses parents)")
    sub = parser.add_subparsers(dest="command", required=True)
    setter = sub.add_parser("set")
    setter.add_argument("id")
    setter.add_argument("status")
    setter.add_argument("--check-only", action="store_true")
    setter.add_argument(
        "--confirm",
        help="JSON ({confirmed: [...], by: <rôle>}) : - (entrée standard), un JSON en ligne ou un chemin de fichier",
    )
    group = sub.add_parser("stories")
    group.add_argument("id", help="the feature")
    group.add_argument("status", choices=["ready"])
    group.add_argument("--check-only", action="store_true")
    group.add_argument(
        "--confirm",
        help="JSON ({confirmed: [...], by: <rôle>}) : - (entrée standard), un JSON en ligne ou un chemin de fichier",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    vl.configure_stdout()
    args = build_parser().parse_args(argv)
    try:
        result, code = (run_stories if args.command == "stories" else run)(args)
    except vl.VaultError as error:
        result, code = {"error": str(error)}, 1
    print(json.dumps(result, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
