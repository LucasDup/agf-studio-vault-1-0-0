#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Contrôle de cohérence du vault, sans modèle et en lecture seule (knowledge/scripts.md, new 4).

Commande :
  check.py [--paths <chemins>]    contrôle tout le vault, ou seulement les fichiers donnés, ou les artefacts sous un dossier donné, à toute profondeur ; un dossier sans artefact est une erreur (les identifiants restent comparés au vault entier) ; un fichier de l'historique ou de l'inbox est passé sans contrôle, avec une ligne info

Erreurs : liens qui ne mènent à rien ou vers le mauvais type (entrées comprises), identifiants en double, nom ou dossier qui ne
correspond pas au type, frontmatter manquant, type ou statut inconnu, requirement hors d'un dossier de capability, marqueurs de conflit,
entrées mal formées ou à identifiant local en double, statuts incohérents, ticket `ready`, `in-progress` ou `blocked` qui cite un ADR `superseded` (un ticket `done` ou `dropped` est de l'historique, et une citation dans une entrée de ses décisions n'est qu'un avertissement) (`ticket-cites-replaced-adr`, G-120, G-223).
Avertissements : mots que le product glossary donne à éviter (sauf les mots de la méthode, `METHOD_TERMS` : ticket, story, spike, bug, feature, PRD, KPI, opportunity, capability, requirement, journey, architecture… ; un terme composé s'admet par sa propre entrée du glossaire ; le texte entre accents graves, les chemins, les citations et les noms exacts comme `PATCH` ne comptent pas, et l'avertissement porte la ligne dans `context`, G-134), taille dépassée, ticket ouvert qui cite un requirement remplacé, ticket `draft`, ou feature ouverte, qui cite un ADR `superseded` (`ticket-cites-replaced-adr`, G-120, G-173, G-223), feature `ready` sans story dans son dossier ou dont la décision en vigueur ne porte pas `Verdict : acceptée`.
Question d'un ticket `ready` : l'avertissement `ready-open-question` (G-196), une question encore ouverte, datée du 2026-10-21 ou avant (D110).
Dépendance d'une story : l'avertissement `story-depends-on-draft` (G-126), une story `ready` ou `in-progress` dont `depends_on` nomme un ticket `draft`.
Champs d'une story : erreur `story-role` (`role` autre que `builder` ou `devops`), erreur `story-repositories` (`repositories` qui n'est pas une liste de noms, un nom que `agf-method/config.toml` ne déclare pas, ou déclaré `readonly = true`) et l'avertissement `story-repositories` (le dépôt d'acceptation, celui dont le fichier porte `kind: acceptance`, ou à défaut le nom qui finit par `-acceptance`, listé par une story, D106) ; les deux champs sont facultatifs, mais l'avertissement `story-fields-missing` signale une story ni `done` ni `dropped` à laquelle il en manque un (agf-ticket les ajoute).
Contrats d'une feature (dossier `contracts/` et tableau « Évolutions de contrat », sans jamais lire le contenu d'un fichier) : erreur `contract-file` (une ligne dont un fichier n'est pas dans `contracts/`, ou dans celui de la feature citée par `ftr-<nnn>:<fichier>` ; `<dépôt>:<chemin>` et « à décrire » ne sont pas contrôlés), erreur `contract-unknown` (un contrat qui n'est pas une ligne de `## Contrats` de l'architecture, ou une architecture absente ou illisible), avertissement `contract-unlisted` (un fichier de `contracts/` qu'aucune ligne ne nomme), avertissement `contract-without-story` (une ligne d'une feature `ready` ou `in-progress` dont la colonne `Story` est vide), erreur `contract-breaking` (une ligne `cassant` sans décision en vigueur de la feature qui nomme le contrat).
Dossiers d'architecture et d'expérience (D111) : avertissements `repository-file-missing` (un dépôt déclaré sans fichier `active` dans `architecture/repositories/`), `repository-undeclared` (un fichier `active` que la configuration ne déclare pas, quand elle déclare des dépôts), `screen-index` (une ligne de l'index de l'experience sans fichier d'écran, ou un écran non `retired` sans ligne), `testid-invalid` (un état ou un identifiant de test mal formé ou en double dans un écran), `testid-duplicate` (un identifiant de test que deux écrans portent), `journey-without-screen` (une journey non `retired` qu'aucun écran ne nomme) et `citation-outdated` (`experience#sc<n>` ou `experience#st<n>`, devenus `sc-<nnn>` et `sc-<nnn>#st<n>`).
Références de code : l'avertissement `code-ref-unresolved` (G-133), un `provenance.reference` de la forme `<dépôt>:<chemin>` dont le dépôt est déclaré et cloné dans `repositories/<dépôt>/` du vault, mais dont le chemin n'existe pas dans le clone (un suffixe `:<ligne>` ou `#<ancre>` ne compte pas) ; un dépôt déclaré sans clone ne tire que l'information `code-ref-unchecked` (« non vérifié »).
Tableaux : l'avertissement `table-shape` (G-204), dans l'architecture, l'experience, une feature ou un écran, un tableau sans ligne de séparation sous son en-tête (un tableau coupé en deux par une ligne vide) ou une ligne d'une autre largeur que l'en-tête.
Dépôts : l'avertissement `repository-placeholder` (G-180), un texte de template resté dans un fichier de dépôt `active` (un dépôt naît `active` : aucune transition n'évalue cette ligne de sa barrière).
Sources promues (G-193) : `evidence-in-inbox`, un artefact qui cite un chemin sous `inbox/` au lieu de l'identifiant d'une `source` (`inbox.py promote` la crée et réécrit la citation) ; avertissement tant que l'artefact est `draft`, `new`, `exploring`, `proposed`, `parked`, `blocked` ou `not-measurable`, erreur à partir de `validated`, `ready`, `in-progress`, `done`, `active` ou `accepted` (`INBOX_CITATION_SEVERITY`) ; un artefact `dropped`, `retired`, `superseded` ou `rejected` est de l'historique et n'est pas signalé, ni une `source`, dont `from` est le chemin de l'inbox ; une ligne par artefact et par chemin ; et `source-replaced`, l'information d'un artefact qui cite une source `retired` dont une source `active` a pris la suite par `replaces` (la source `active` est nommée).
Critères barrés : l'information `retired-criterion-cited` (G-200), une citation `req-nnn#acN` d'un critère que le requirement a barré (`### ac<n> · ~~titre~~`), qui n'est pas un lien cassé.
Mots de la méthode : l'avertissement `method-word` (G-167), avec la ligne dans `context`, un titre d'agent à éviter ou écrit en minuscules dans une ligne de tableau ou de checklist (« chef de produit », « product manager »), un statut qui n'est pas celui du glossaire de la méthode dans un tableau, une checklist ou une étape Gherkin (« statut actif », « la feature est `active` »).
Après un recut (G-168) : l'information `question-on-dropped` (une question ouverte sur un artefact `dropped` ou `retired`) et l'information `question-answered-by-requirement` (une question ouverte d'une capability qui reprend le titre de l'un de ses requirements).
Disposition (G-172) : l'avertissement `disposition-missing`, avec la ligne dans `context`, une opportunity `parked` ou `dropped` dont la section Disposition est absente ou vide.
Noms de personnes : l'information `person-name` (G-155), avec la ligne dans `context`, un titre de civilité suivi d'un nom (« M. Durand »), une adresse e-mail, « Persona : <Prénom> » ou un prénom et un nom après un rôle (« sponsor Jean Durand ») dans un artefact ou dans un digest de l'inbox passé par `--paths` ; un nom de produit ou de ville sans ces signes ne compte pas.
Critères modifiés : l'avertissement `criterion-text-changed` (G-169), une citation `req-nnn#acN « titre »` (dans un artefact ou un fichier `contracts/` de feature) dont le titre écrit diffère du titre actuel du critère ; une citation sans titre n'est pas comparée.
Nombre d'ADR : l'information `adr-count` (G-203), plus d'adrs `accepted` que 8 par feature plus 10, sur le vault entier.
Informations : `link-pending` (une citation d'une entrée de l'architecture, du design ou de l'experience quand le document n'est pas encore écrit, G-166 ; un lien suivi de `(exemple)` ou `(ancien)` n'est pas un lien cassé), `repository-kind-fallback` (le dépôt d'acceptation reconnu à son seul suffixe, un fichier doit porter `kind: acceptance`), un placeholder resté dans un bloc d'ADR d'une architecture en un fichier (`adr-placeholder`, G-121 ; un fichier d'ADR a sa propre barrière dans `transition.py`), un artefact écrit avec un `template_version` plus ancien que celui de son type (son skill le met à jour au prochain changement), une feature `validated` ou `ready` sans KPI, un standard épinglé (`ck:<id>`) dont la version a changé ou qui est introuvable (`company_knowledge.py get --no-text`), et une note quand le fournisseur est injoignable.
Le vault est le plus proche dossier, depuis le dossier courant, qui contient agf-method/ (option --vault pour le forcer).
Imprime un objet JSON {summary, findings, counts, checked} (`summary`, la ligne de comptes du vault ou, avec --paths, des chemins, vient en premier) ; `--errors-only` ne liste que les erreurs, `counts` garde tout (G-189) ; code de sortie 0, 1 (au moins une erreur ou entrée invalide) ou 2 (usage).
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tomllib
from collections import defaultdict
from pathlib import Path
from typing import Any

import vault as vl  # pyright: ignore[reportMissingImports]

sys.dont_write_bytecode = True

# an `accepted` adr per structural choice, not per parameter (G-203): more than 8 per feature plus 10 draws an info
ADR_PER_FEATURE, ADR_BASE = 8, 10
SIZE_CAP = {"prd": 300, "architecture": 300, "design": 300, "experience": 300}
PLACEHOLDERS = {"nnn": r"\d{3,}", "slug": r"[a-z0-9]+(?:-[a-z0-9]+)*", "name": r"[a-z0-9]+(?:-[a-z0-9]+)*"}
CAPABILITY_FOLDER_RE = re.compile(r"^product-knowledge/capabilities/(cap-[^/]+)/[^/]+\.md$")
CK_SCRIPT = Path(__file__).with_name("company_knowledge.py")
# `ck:` opens a token (after a line start, a space, a backtick, a parenthesis or a quote): the end of `agf-studio-back:ci/contract` is no pin
PIN_RE = re.compile(
    r"(?<![^\s`(\"'])ck:([a-z0-9][a-z0-9#/-]*)(?:@([0-9a-f]{7}))?`?(?:[ \t]*\|[ \t]*`?([0-9a-f]{7})`?[ \t]*\|)?"
)
# the day D110 was decided: a ticket is `ready` with no open question from then on
D110_DATE = "2026-10-21"
OPEN_TICKET_STATUSES = ("draft", "ready", "in-progress", "blocked")
AVOID_RE = re.compile(r"^- \*\*À éviter :\*\*\s*(.*)$")
# the five origin tags of conventions.md; the glossary check does not read them as words
EVIDENCE_TAGS = ("déclaré", "document", "mesure", "observé", "hypothèse")
# the method's own words, never flagged even when a product glossary avoids them (G-081)
METHOD_TERMS = {
    t.casefold()
    for t in (
        "ticket story stories spike bug feature PRD KPI opportunity capability "
        "requirement journey architecture design experience"
    ).split()
    + ["opportunité", "capacité", "exigence", "parcours", "expérience", "glossaire produit", "product glossary"]
}
# a link followed by « (exemple) » or « (ancien) » is an example or an abandoned id, not a broken link (G-166)
MARKED_RE = r"\s*\((?:exemple|ancien)\)"
# the living documents a design-first run cites before it writes them; the PRD comes first, so a missing one stays broken
LIVING_DOCUMENTS = ("architecture", "design", "experience")
EVIDENCE_TAG_RE = re.compile(rf"(?<=\[)(?:{'|'.join(EVIDENCE_TAGS)})(?=\]| :)")


def finding(rule: str, severity: str, file: str, line: int | None, message: str, fix: str) -> dict[str, Any]:
    return {"rule": rule, "severity": severity, "file": file, "line": line or None, "message": message, "fix": fix}


def path_regex(pattern: str) -> re.Pattern[str]:
    parts = re.split(r"<(nnn|slug|name)>", pattern)
    out = "".join(PLACEHOLDERS[p] if i % 2 else re.escape(p) for i, p in enumerate(parts))
    return re.compile(f"^{out}$")


def key_line(art: vl.Artefact, key: str) -> int | None:
    for number, text in enumerate(art.text.split("\n"), 1):
        if text.startswith(f"{key}:"):
            return number
    return None


def check_identity(vault: vl.Vault, art: vl.Artefact) -> tuple[vl.ArtefactType | None, list[dict[str, Any]]]:
    found: list[dict[str, Any]] = []
    rel = art.rel
    for number in art.conflict_lines:
        found.append(
            finding(
                "conflict-marker",
                "error",
                rel,
                number,
                "marqueur de conflit git",
                "résoudre le conflit, puis supprimer les marqueurs",
            )
        )
    if art.error:
        found.append(
            finding(
                "frontmatter",
                "error",
                rel,
                1,
                f"frontmatter illisible : {art.error}",
                "écrire le frontmatter du template de l'artefact",
            )
        )
        return None, found
    kind = vault.types.get(art.type or "")
    if art.type is None:
        found.append(finding("frontmatter", "error", rel, 1, "clé `type` manquante", "ajouter `type:` au frontmatter"))
        return None, found
    if kind is None:
        found.append(
            finding(
                "unknown-type",
                "error",
                rel,
                key_line(art, "type"),
                f"type d'artefact inconnu : {art.type}",
                f"utiliser l'un des types : {', '.join(sorted(vault.types))}",
            )
        )
        return None, found
    for key in kind.required:
        if key not in art.frontmatter:
            found.append(
                finding(
                    "frontmatter",
                    "error",
                    rel,
                    1,
                    f"clé de frontmatter manquante : {key}",
                    f"ajouter `{key}:` (vide si inutilisé)",
                )
            )
    if art.status is not None and art.status not in kind.statuses:
        found.append(
            finding(
                "unknown-status",
                "error",
                rel,
                key_line(art, "status"),
                f"statut inconnu pour {kind.name} : {art.status}",
                f"utiliser l'un des statuts : {', '.join(kind.statuses)}",
            )
        )
    elif art.status is None and "status" in kind.required and "status" in art.frontmatter:
        found.append(
            finding("unknown-status", "error", rel, key_line(art, "status"), "statut vide", "renseigner le statut")
        )
    found += check_location(vault, art, kind)
    return kind, found


def check_location(vault: vl.Vault, art: vl.Artefact, kind: vl.ArtefactType) -> list[dict[str, Any]]:
    rel, ident = art.rel, art.id or ""
    if kind.name == "requirement":
        match = CAPABILITY_FOLDER_RE.match(rel)
        owner = vault.find(match.group(1)) if match else None
        if owner is None or owner.type != "capability":
            return [
                finding(
                    "requirement-location",
                    "error",
                    rel,
                    None,
                    "un requirement se range dans le dossier de sa capability",
                    "déplacer le fichier dans product-knowledge/capabilities/cap-<nom>/ d'une capability existante",
                )
            ]
    patterns = [kind.path] + ([kind.definition["standalone_path"]] if kind.definition.get("standalone_path") else [])
    # until the 0.8.0 migration moves them (D111), a document of template version 4 is still at the root of product-knowledge/
    if kind.name in ("architecture", "experience") and (art.frontmatter.get("template_version") or 5) < 5:
        patterns.append(f"product-knowledge/{kind.name.upper()}.md")
    if not any(path_regex(p).match(rel) for p in patterns):
        return [
            finding(
                "file-name",
                "error",
                rel,
                None,
                f"le nom ou le dossier ne correspond pas au type {kind.name} ({kind.path})",
                "renommer ou déplacer le fichier selon le chemin du type",
            )
        ]
    if kind.living:
        return []
    if kind.declared_name:
        if Path(rel).stem == ident:
            return []
        return [
            finding(
                "file-name",
                "error",
                rel,
                key_line(art, "id"),
                f"le nom du fichier n'est pas l'identifiant `{ident}` du {kind.name}",
                "renommer le fichier d'après son identifiant, le nom déclaré",
            )
        ]
    if not vl.ID_RE.match(ident) or not ident.startswith(f"{kind.trigram}-"):
        return [
            finding(
                "file-name",
                "error",
                rel,
                key_line(art, "id"),
                f"identifiant `{ident}` invalide pour {kind.name}",
                f"utiliser un identifiant `{kind.trigram}-…`",
            )
        ]
    if kind.name == "capability":
        ok = Path(rel).parent.name == ident
    else:
        ok = any(part.startswith(f"{ident}-") or part == f"{ident}.md" for part in Path(rel).parts)
    if not ok:
        return [
            finding(
                "file-name",
                "error",
                rel,
                key_line(art, "id"),
                f"le nom ou le dossier ne porte pas l'identifiant {ident}",
                "renommer le fichier d'après son identifiant",
            )
        ]
    return []


def check_duplicates(vault: vl.Vault) -> list[dict[str, Any]]:
    by_id: dict[str, list[vl.Artefact]] = defaultdict(list)
    for art in vault.artefacts:
        if art.id and not art.error:
            by_id[art.id].append(art)
    found = []
    for ident, arts in sorted(by_id.items()):
        if len(arts) > 1:
            names = ", ".join(a.rel for a in arts)
            for art in arts:
                found.append(
                    finding(
                        "duplicate-id",
                        "error",
                        art.rel,
                        key_line(art, "id"),
                        f"{ident} est porté par plusieurs fichiers : {names}",
                        "renuméroter l'artefact entrant avec `ids.py renumber`",
                    )
                )
    return found


def outdated_experience(vault: vl.Vault) -> bool:
    """Do the screens live in their own files (an experience of template version 5, or a screen file)? Until then `experience#sc<n>` still resolves in the one-file experience."""
    experience = vault.find("experience")
    return bool(vault.of_type("screen")) or (
        experience is not None and (experience.frontmatter.get("template_version") or 5) >= 5
    )


def check_links(vault: vl.Vault, art: vl.Artefact, kind: vl.ArtefactType) -> list[dict[str, Any]]:
    found: list[dict[str, Any]] = []
    seen: set[tuple[str, int | None]] = set()

    def add(rule: str, ref: str, line: int | None, message: str, fix: str) -> None:
        if (ref, line) not in seen:
            seen.add((ref, line))
            found.append(finding(rule, "error", art.rel, line, message, fix))

    for spec, (field, values) in zip(kind.links, vl.link_fields(kind, art.frontmatter), strict=True):
        targets = spec.get("targets", [])
        for value in values:
            if value in targets:
                continue
            line = key_line(art, field)
            if not vault.resolve(value):
                add(
                    "link-unresolved",
                    value,
                    line,
                    f"{field} : {value} ne mène à rien",
                    "corriger l'identifiant ou créer l'artefact visé",
                )
                continue
            ident = vl.parse_ref(value)[0]
            owner_type = vault.target_type(ident)
            if owner_type is not None and owner_type not in targets:
                add(
                    "link-type",
                    value,
                    line,
                    f"{field} : {value} est un(e) {owner_type}, attendu : {' ou '.join(targets)}",
                    "pointer vers un artefact du bon type",
                )
    first_body_line = art.text.count("\n", 0, len(art.text) - len(art.body)) + 1
    body_lines = vl.mask(art.body).split("\n")
    for link in vl.find_links(art.body, first_body_line):
        if vault.resolve(link.ref):
            continue
        if re.search(rf"{re.escape(link.ref)}{MARKED_RE}", body_lines[link.line - first_body_line]):
            continue  # an example or an abandoned id, marked as such (G-166)
        if link.id in LIVING_DOCUMENTS and vault.find(link.id) is None and (link.ref, link.line) not in seen:
            # a living document the same run writes later: design first, then the document (G-166)
            seen.add((link.ref, link.line))
            found.append(
                finding(
                    "link-pending",
                    "info",
                    art.rel,
                    link.line,
                    f"{link.ref} : le document n'est pas encore écrit",
                    "écrire le document, puis relancer le contrôle",
                )
            )
            continue
        if (
            link.id == "experience"
            and link.entry
            and link.entry[:2] in ("sc", "st")
            and outdated_experience(vault)
            and (link.ref, link.line) not in seen
        ):
            # the screens and their states left the experience for the screen files (D111): outdated, not broken
            seen.add((link.ref, link.line))
            found.append(
                finding(
                    "citation-outdated",
                    "warning",
                    art.rel,
                    link.line,
                    f"{link.ref} : les écrans et leurs états ne sont plus dans l'experience",
                    "citer l'écran, `sc-<nnn>`, ou l'un de ses états, `sc-<nnn>#st<n>`",
                )
            )
            continue
        add(
            "link-unresolved",
            link.ref,
            link.line,
            f"{link.ref} ne mène à rien",
            "corriger l'identifiant ou créer l'artefact visé",
        )
    return found


def check_retired_criterion_citations(vault: vl.Vault, art: vl.Artefact, kind: vl.ArtefactType) -> list[dict[str, Any]]:
    """`retired-criterion-cited` (G-200): an info for each citation `req-nnn#acN` of a criterion the requirement struck out in place; the heading still resolves, so it is no broken link."""
    found: list[dict[str, Any]] = []
    seen: set[str] = set()
    for link in vl.all_links(art, kind):
        if not link.entry or link.entry[:2] != "ac" or link.id == art.id or link.ref in seen:
            continue
        target = vault.find(link.id)
        if target is None or target.type != "requirement" or not dict(vl.criteria_of(target.text)).get(link.entry):
            continue
        seen.add(link.ref)
        found.append(
            finding(
                "retired-criterion-cited",
                "info",
                art.rel,
                link.line or key_line(art, "requirements"),
                f"{link.ref} cite un critère barré de {link.id}",
                f"relire la citation et la rattacher au critère qui remplace {link.entry}, ou la retirer",
            )
        )
    return found


# `evidence-in-inbox` (G-193): the severity by status of the artefact that cites an inbox path; a status not listed (dropped, retired, superseded, rejected) is history
INBOX_CITATION_SEVERITY = {
    "draft": "warning",
    "new": "warning",
    "exploring": "warning",
    "proposed": "warning",
    "parked": "warning",
    "blocked": "warning",
    "not-measurable": "warning",
    "validated": "error",
    "ready": "error",
    "in-progress": "error",
    "done": "error",
    "active": "error",
    "accepted": "error",
}
# `inbox/<path>` as a token: not the end of a longer path, and stopping at a placeholder (`inbox/<chemin>` ends at `inbox/`)
INBOX_PATH_RE = re.compile(rf"(?<![\w/.-]){vl.INBOX_FOLDER}/(?![*])[^\s`'\")\]<>|]*")


def check_evidence_in_inbox(art: vl.Artefact, kind: vl.ArtefactType) -> list[dict[str, Any]]:
    """`evidence-in-inbox` (G-193): the inbox is not kept clean, so an artefact cites a promoted source (`src-nnn`), never an `inbox/` path."""
    severity = INBOX_CITATION_SEVERITY.get(art.status or "")
    if kind.name == "source" or severity is None:
        return []
    first: dict[str, int] = {}
    count: dict[str, int] = {}
    for number, line in enumerate(vl.mask(art.text).split("\n"), 1):
        for match in INBOX_PATH_RE.finditer(line):
            path = match.group(0).rstrip(".,;:")
            if path.endswith("/"):
                continue  # a folder (`inbox/`, `inbox/neurones-cache/`) is no file to promote
            first.setdefault(path, number)
            count[path] = count.get(path, 0) + 1
    return [
        finding(
            "evidence-in-inbox",
            severity,
            art.rel,
            first[path],
            f"cite {path} ({count[path]} fois) au lieu d'une source promue : un fichier de l'inbox n'est pas gardé",
            f"`inbox.py promote {path}` crée la source `src-<nnn>` et remplace la citation par son identifiant",
        )
        for path in first
    ]


def check_source_replaced(vault: vl.Vault, art: vl.Artefact, kind: vl.ArtefactType) -> list[dict[str, Any]]:
    """`source-replaced` (G-193): an info for a citation of a `retired` source that a later `active` one took over by `replaces`."""
    if kind.name == "source":
        return []
    successor = {
        str(s.frontmatter["replaces"]): s
        for s in vault.of_type("source")
        if not s.error and s.frontmatter.get("replaces")
    }
    found: list[dict[str, Any]] = []
    seen: set[str] = set()
    for link in vl.find_links(art.body, art.text.count("\n", 0, len(art.text) - len(art.body)) + 1):
        old = vault.find(link.id)
        if link.id in seen or old is None or old.type != "source" or old.status != "retired":
            continue
        seen.add(link.id)
        newest, hops = old, 0
        while newest.status == "retired" and str(newest.id) in successor and hops < len(vault.artefacts):
            newest, hops = successor[str(newest.id)], hops + 1
        if newest.status == "active":
            found.append(
                finding(
                    "source-replaced",
                    "info",
                    art.rel,
                    link.line,
                    f"{link.id} est remplacée par {newest.id}, `active`",
                    f"relire la citation et la rattacher à {newest.id}, ou garder {link.id} si l'ancienne version est voulue",
                )
            )
    return found


def criterion_text_changed(vault: vl.Vault, file: str, text: str, own: str | None) -> list[dict[str, Any]]:
    """`criterion-text-changed` (G-169): a warning for each citation `req-nnn#acN « titre »` whose recorded title is no longer the criterion's heading; a citation with no title is not compared."""
    found: list[dict[str, Any]] = []
    for cite in vl.find_citations(text):
        req = vault.find(cite.id)
        if cite.recorded is None or cite.id == own or req is None or req.type != "requirement" or req.error:
            continue
        now = vl.criterion_titles(req.text).get(cite.entry)
        if now is None or now == cite.recorded:
            continue
        found.append(
            finding(
                "criterion-text-changed",
                "warning",
                file,
                cite.line,
                f"{cite.ref} est cité sous le titre « {cite.recorded} », le critère s'intitule maintenant « {now} »",
                "relire la citation : si le critère dit encore la même chose, écrire son titre actuel ; sinon la rattacher au critère qui convient",
            )
        )
    return found


def check_criterion_form(art: vl.Artefact) -> list[dict[str, Any]]:
    """`criterion-form` (G-200): an info for a heading `### ~~ac<n> …~~`, the earlier form that strikes the ID too; it is no criterion, the one form is `### ac<n> · ~~titre~~`."""
    return [
        finding(
            "criterion-form",
            "info",
            art.rel,
            art.text.count("\n", 0, m.start()) + 1,
            f"{m.group(0)!r} n'est pas un critère : l'identifiant ne doit pas être barré",
            "écrire `### ac<n> · ~~titre~~` (identifiant en clair, titre barré)",
        )
        for m in vl.LEGACY_CRITERION_HEADING_RE.finditer(vl.mask(art.text))
    ]


def check_entries(art: vl.Artefact) -> list[dict[str, Any]]:
    found: list[dict[str, Any]] = []
    groups = [vl.decisions_of(art.text), vl.questions_of(art.text)]
    for entries in groups:
        seen: set[str] = set()
        for entry in entries:
            if entry.malformed:
                found.append(
                    finding(
                        "entry-malformed",
                        "error",
                        art.rel,
                        entry.line,
                        f"entrée mal formée : {entry.id}",
                        "réécrire l'entrée dans la forme de agf-method/scripts/entries.py",
                    )
                )
            elif entry.id in seen:
                found.append(
                    finding(
                        "entry-duplicate",
                        "error",
                        art.rel,
                        entry.line,
                        f"identifiant local en double : {entry.id}",
                        "ne jamais réutiliser un identifiant local : donner à l'entrée le numéro suivant",
                    )
                )
            seen.add(entry.id)
    seen_adr: set[str] = set()
    for adr in vl.adrs_of(art.text):
        if adr.id in seen_adr:
            found.append(
                finding(
                    "entry-duplicate",
                    "error",
                    art.rel,
                    adr.line,
                    f"identifiant d'ADR en double : {adr.id}",
                    "donner à l'ADR le numéro suivant",
                )
            )
        seen_adr.add(adr.id)
    return found


def check_replaced_citations(
    vault: vl.Vault, art: vl.Artefact, kind: vl.ArtefactType, line: int | None
) -> list[dict[str, Any]]:
    """A warning for each requirement the open ticket cites that was retired by replacement (`done` tickets stay as history)."""
    found = []
    for ident in dict.fromkeys(link.id for link in vl.all_links(art, kind)):
        old = vault.find(ident)
        if old is None or old.type != "requirement" or old.status != "retired":
            continue
        new = next(
            (
                r
                for r in vault.of_type("requirement")
                if vl.parse_ref(str(r.frontmatter.get("replaces") or ""))[0] == ident
            ),
            None,
        )
        if new is not None:
            found.append(
                finding(
                    "ticket-cites-replaced",
                    "warning",
                    art.rel,
                    line,
                    f"ticket `{art.status}` qui cite {ident}, remplacée par {new.id}",
                    f"relire le ticket et le rattacher à {new.id}, ou l'abandonner",
                )
            )
    return found


def check_history(vault: vl.Vault, names: list[str]) -> list[dict[str, Any]]:
    """The shared history: well-formed entries, no local ID twice, and an entry in exactly one of artefact and history."""
    found: list[dict[str, Any]] = []
    for name in names:
        art = vault.find(name)
        in_art = {e.id for e in vl.decisions_of(art.text) + vl.questions_of(art.text)} if art else set()
        seen: set[str] = set()
        for held in vl.history_entries(vault.root, name):
            entry = held.entry
            where = (held.file, entry.line)
            if entry.malformed:
                found.append(
                    finding(
                        "entry-malformed",
                        "error",
                        *where,
                        f"entrée mal formée : {entry.id}",
                        "réécrire l'entrée dans la forme de agf-method/scripts/entries.py",
                    )
                )
            elif held.reason == vl.SUPERSEDED:
                continue  # the earlier text of a corrected entry: its ID is still in force in the artefact
            elif entry.id in seen:
                found.append(
                    finding(
                        "entry-duplicate",
                        "error",
                        *where,
                        f"identifiant local en double : {entry.id}",
                        "ne jamais réutiliser un identifiant local : donner à l'entrée le numéro suivant",
                    )
                )
            elif entry.id in in_art:
                found.append(
                    finding(
                        "entry-duplicate",
                        "error",
                        *where,
                        f"{entry.id} est à la fois dans l'historique et dans {art.rel if art else name}",
                        "une entrée est dans un seul des deux : retirer la copie de l'artefact si elle est sortie",
                    )
                )
            seen.add(entry.id)
    return found


def adr_replacements(vault: vl.Vault) -> dict[str, str]:
    """Each replaced adr mapped to its successor: the adr files first (`superseded` and the `supersedes` link), the blocks of a one-file architecture only when the vault has no adr file."""
    if vault.of_type("adr"):
        succession = vault.adr_supersessions()
        return {old: new for old, new in succession.items() if (a := vault.find(old)) and a.status == "superseded"}
    architecture = vault.find("architecture")
    return vl.adr_replacements(architecture.text) if architecture and not architecture.error else {}


def check_replaced_adr_citations(vault: vl.Vault, art: vl.Artefact, kind: vl.ArtefactType) -> list[dict[str, Any]]:
    """`ticket-cites-replaced-adr` (G-120, G-173, G-223): for each ADR a later ADR replaces, an error on an open ticket past `draft`, a warning on a `draft` ticket and on an open feature, nothing on a `done` or `dropped` one (history).

    A feature's decisions, and a ticket's, cite the ADRs they were made under: a link inside a decision entry of a ticket is a warning, and the error stays for the same ADR cited anywhere else.
    """
    if art.status not in OPEN_TICKET_STATUSES + ("validated",):
        return []
    replaced = adr_replacements(vault)
    is_feature = kind.name == "feature"
    lenient = art.status == "draft" or is_feature
    decisions = [(d.line, d.end) for d in vl.decisions_of(art.text)]
    found: dict[str, dict[str, Any]] = {}
    for link in vl.all_links(art, kind):
        if link.id not in replaced:
            continue
        in_decision = any(first <= link.line < end for first, end in decisions)
        severity = "warning" if lenient or in_decision else "error"
        if link.id in found and (severity == "warning" or found[link.id]["severity"] == "error"):
            continue
        found[link.id] = finding(
            "ticket-cites-replaced-adr",
            severity,
            art.rel,
            link.line,
            f"{'feature' if is_feature else 'ticket'} `{art.status}` qui cite {link.id} (ligne {link.line or 'frontmatter'}), remplacé par {replaced[link.id]}",
            f"relire {'la feature' if is_feature else 'le ticket'} et citer {replaced[link.id]}, ou ce qui le remplace à son tour",
        )
    return list(found.values())


def check_pre_d110_questions(art: vl.Artefact) -> list[dict[str, Any]]:
    """`ready-open-question` (G-196): a `ready` ticket that keeps an open question written on or before the day D110 was decided, when `transition.py` began to refuse `ready` with one."""
    return [
        finding(
            "ready-open-question",
            "warning",
            art.rel,
            q.line,
            f"ticket `ready` qui garde la question {q.id} ouverte, écrite le {q.date}, avant D110",
            "répondre à la question, l'abandonner, ou la garder comme décision étiquetée `[hypothèse]`",
        )
        for q in vl.questions_of(art.text)
        if q.open and q.date <= D110_DATE
    ]


def check_adr_placeholders(vault: vl.Vault, art: vl.Artefact) -> list[dict[str, Any]]:
    """`adr-placeholder` (G-121) for a one-file architecture only: a placeholder left in an ADR block, an info when a later ADR replaces it and a warning otherwise.

    An adr file has its own placeholder gate in `transition.py`; this rule goes with the one-file layout (0.8.0 migration).
    """
    replaced = vl.adr_replacements(art.text)
    found: list[dict[str, Any]] = []
    for adr, number, message in vl.adr_placeholders(art.text)[0]:
        successor = replaced.get(adr.id)
        found.append(
            finding(
                "adr-placeholder",
                "info" if successor else "warning",
                art.rel,
                number,
                f"{adr.id} (ligne {number}) : {message}" + (f" ; remplacé par {successor}" if successor else ""),
                "écrire une décision qui remplace cet ADR, ou le laisser tel quel s'il est remplacé : l'architecte ne le réécrit pas",
            )
        )
    return found


def check_adr_count(vault: vl.Vault) -> list[dict[str, Any]]:
    """`adr-count` (G-203): an info when the `accepted` adrs outnumber `ADR_PER_FEATURE` per feature plus `ADR_BASE`, a sign that parameters were recorded as decisions."""
    accepted = [a for a in vault.of_type("adr") if a.status == "accepted" and not a.error]
    features = [f for f in vault.of_type("feature") if not f.error]
    cap = ADR_PER_FEATURE * len(features) + ADR_BASE
    if len(accepted) <= cap:
        return []
    architecture = vault.find("architecture")
    return [
        finding(
            "adr-count",
            "info",
            architecture.rel if architecture else "product-knowledge/architecture/decisions",
            None,
            f"{len(accepted)} adrs `accepted` pour {len(features)} feature(s), au-dessus de {cap} ({ADR_PER_FEATURE} par feature plus {ADR_BASE})",
            "un adr porte sur un choix structurant, pas sur un paramètre : ranger les paramètres dans l'architecture, ou remplacer une chaîne d'adrs par un seul",
        )
    ]


def check_depends_on_draft(vault: vl.Vault, art: vl.Artefact) -> list[dict[str, Any]]:
    """`story-depends-on-draft` (G-126): a warning for each `draft` ticket a `ready` or `in-progress` story depends on."""
    found: list[dict[str, Any]] = []
    for ref in dict.fromkeys(str(r) for r in art.frontmatter.get("depends_on") or []):
        dep = vault.find(vl.parse_ref(ref)[0])
        if dep is None or dep.type not in ("story", "spike", "bug") or dep.status != "draft":
            continue
        found.append(
            finding(
                "story-depends-on-draft",
                "warning",
                art.rel,
                key_line(art, "depends_on"),
                f"story `{art.status}` qui dépend de {dep.id}, `draft` : `tickets.py next` la retient",
                f"passer {dep.id} à `ready`, ou retirer {dep.id} de `depends_on`",
            )
        )
    return found


CODE_REF_RE = re.compile(r"^([a-z0-9][a-z0-9-]*):(\S.*)$")
CODE_REF_SUFFIX_RE = re.compile(r"(?::\d+(?:-\d+)?|#\S*)+$")


def code_references(art: vl.Artefact) -> list[tuple[str, str]]:
    """The `(repository, path)` of each `<repo>:<path>` in the artefact's `provenance.reference`, a line number or an anchor cut off the path."""
    provenance = art.frontmatter.get("provenance")
    reference = provenance.get("reference") if isinstance(provenance, dict) else None
    if not isinstance(reference, str):
        return []
    found = []
    for part in re.split(r"\s*[;,]\s+", reference.strip()):
        match = CODE_REF_RE.match(part.strip("` "))
        if match:
            found.append((match.group(1), CODE_REF_SUFFIX_RE.sub("", match.group(2))))
    return found


def check_code_references(
    vault: vl.Vault, art: vl.Artefact, declared: dict[str, bool], unchecked: set[str]
) -> list[dict[str, Any]]:
    """`code-ref-unresolved` (G-133): a `<repo>:<path>` provenance whose path is not in the repository's clone; `code-ref-unchecked` (info, once per repository) when the declared repository has no clone."""
    found: list[dict[str, Any]] = []
    for name, path in code_references(art):
        if name not in declared:
            continue  # « wiki: page des règles » is no code reference
        clone = (vault.root / "repositories" / name).resolve()
        line = key_line(art, "provenance")
        if not clone.is_dir():
            if name in unchecked:
                continue
            unchecked.add(name)
            found.append(
                finding(
                    "code-ref-unchecked",
                    "info",
                    art.rel,
                    line,
                    f"{name}:{path} non vérifié : le dépôt `{name}` n'est pas cloné dans repositories/",
                    f"cloner `{name}` dans repositories/ pour que le contrôle lise ses chemins",
                )
            )
        elif not (target := (clone / path).resolve()).is_relative_to(clone) or not target.exists():
            found.append(
                finding(
                    "code-ref-unresolved",
                    "warning",
                    art.rel,
                    line,
                    f"{name}:{path} : ce chemin n'existe pas dans le dépôt `{name}`",
                    "chercher le fichier dans le dépôt (find, grep) avant de l'écrire, puis corriger la référence",
                )
            )
    return found


def check_status(vault: vl.Vault, art: vl.Artefact, kind: vl.ArtefactType) -> list[dict[str, Any]]:
    found: list[dict[str, Any]] = []
    rel, line = art.rel, key_line(art, "status")
    if kind.name == "requirement" and art.status == "active" and art.frontmatter.get("replaces"):
        old = vault.find(vl.parse_ref(str(art.frontmatter["replaces"]))[0])
        if old is not None and old.status != "retired":
            found.append(
                finding(
                    "status-rule",
                    "error",
                    rel,
                    line,
                    f"{old.id} est remplacée mais n'est pas `retired`",
                    f"passer {old.id} à `retired` par agf-capability",
                )
            )
    if (
        kind.name == "feature"
        and art.status in ("validated", "ready")
        and not any(
            art.id in [vl.parse_ref(str(f))[0] for f in r.frontmatter.get("features") or []]
            for r in vault.of_type("requirement")
            if not r.error
        )
    ):
        found.append(
            finding(
                "feature-no-requirement",
                "error",
                rel,
                line,
                f"feature `{art.status}` qu'aucun requirement ne nomme dans ses `features`",
                "ranger au moins un requirement `proposed` dans la feature par agf-capability",
            )
        )
    if kind.name == "feature" and art.status == "ready":
        found += check_feature_ready(vault, art, line)
    if kind.name == "feature":
        found += check_contracts(vault, art)
    if kind.name in ("story", "spike", "bug") and art.status in OPEN_TICKET_STATUSES:
        found += check_replaced_citations(vault, art, kind, line)
    if kind.name in ("story", "spike", "bug", "feature"):
        found += check_replaced_adr_citations(vault, art, kind)
    if kind.name in ("story", "spike", "bug") and art.status == "ready":
        found += check_pre_d110_questions(art)
    if kind.name == "story" and art.status in ("ready", "in-progress"):
        found += check_depends_on_draft(vault, art)
    if kind.name == "journey" and art.status == "active":
        first_body_line = art.text.count("\n", 0, len(art.text) - len(art.body)) + 1
        cited = [(str(v), key_line(art, "capabilities")) for v in art.frontmatter.get("capabilities") or []]
        cited += [(link.ref, link.line) for link in vl.find_links(art.body, first_body_line)]
        reported: set[str] = set()
        for ref, at in cited:
            target = vault.find(vl.parse_ref(ref)[0])
            if target is not None and target.type in ("capability", "requirement") and target.status == "retired":
                if target.id not in reported:
                    reported.add(target.id or "")
                    found.append(
                        finding(
                            "status-rule",
                            "error",
                            rel,
                            at,
                            f"journey `active` qui s'appuie sur {target.id}, `retired`",
                            f"citer {target.id} remplaçante, ou retirer ou rouvrir la journey par une nouvelle version",
                        )
                    )
    for q in vl.questions_of(art.text):
        if not q.open:
            continue
        if art.status == "done" or (art.status in ("validated", "ready", "active") and q.blocking):
            found.append(
                finding(
                    "status-rule",
                    "error",
                    rel,
                    q.line,
                    f"question {q.id} ouverte alors que l'artefact est `{art.status}`",
                    "répondre à la question, l'abandonner ou la déplacer",
                )
            )
    return found


def check_feature_ready(vault: vl.Vault, art: vl.Artefact, line: int | None) -> list[dict[str, Any]]:
    """A `ready` feature has its stories cut and an acceptance in force (what a vault written before 0.6.0 may lack)."""
    folder = art.path.parent.relative_to(vault.root).as_posix() + "/"
    found: list[dict[str, Any]] = []
    if not any(s.rel.startswith(folder) for s in vault.of_type("story")):
        found.append(
            finding(
                "feature-ready",
                "warning",
                art.rel,
                line,
                "feature `ready` sans aucune story dans son dossier",
                "découper la feature par agf-breakdown, ou la repasser à `validated`",
            )
        )
    verdicts = [e.fields["Verdict"] for e in vl.decisions_of(art.text) if "Verdict" in e.fields]
    if not verdicts or verdicts[-1] != "acceptée":
        found.append(
            finding(
                "feature-ready",
                "warning",
                art.rel,
                line,
                "feature `ready` dont la décision en vigueur ne porte pas `Verdict : acceptée`",
                "enregistrer l'acceptation par agf-feature (Accepter), ou la repasser à `validated`",
            )
        )
    return found


def other_contracts(vault: vl.Vault, ident: str) -> Path | None:
    """The `contracts/` folder of another feature, `None` when `ident` is not a feature of the vault."""
    other = vault.find(ident)
    return other.path.parent / "contracts" if other is not None and other.type == "feature" else None


def check_contracts(vault: vl.Vault, art: vl.Artefact) -> list[dict[str, Any]]:
    """A feature's « Évolutions de contrat » table against its `contracts/` folder and the architecture's `## Contrats`."""
    rows = [(n, c) for n, c in vl.table_rows(art.text, "Évolutions de contrat") if len(c) >= 3]
    folder = art.path.parent / "contracts"
    found: list[dict[str, Any]] = []
    architectures = vault.of_type("architecture")
    known = (
        {c[0] for _, c in vl.table_rows(architectures[0].text, "Contrats") if c}
        if architectures and not architectures[0].error
        else None
    )
    if rows and known is None:
        found.append(
            finding(
                "contract-unknown",
                "error",
                art.rel,
                rows[0][0],
                "la feature change des contrats, mais l'architecture qui les liste est absente ou illisible",
                "écrire l'architecture et sa section « Contrats » par agf-architecture",
            )
        )
    decisions = [" ".join([e.text, *e.fields.values()]).lower() for e in vl.decisions_of(art.text)]
    listed: set[str] = set()
    for line, (contract, file, nature, *rest) in rows:
        refs = [r.strip(" `") for r in re.split(r"[,;]", file) if r.strip(" `")]
        if not refs:
            refs = [""]
        for ref in refs:
            if ref.casefold().startswith("à décrire"):
                continue
            other = re.match(r"(ftr-\d+):(.+)$", ref)
            if other is None and re.match(r"[\w.-]+:.+$", ref):
                continue
            if other is None:
                listed.add(ref)
            home, name = (folder, ref) if other is None else (other_contracts(vault, other.group(1)), other.group(2))
            if home is None or not (home / name).is_file():
                where = "`contracts/`" if other is None else f"`contracts/` de {other.group(1)}"
                found.append(
                    finding(
                        "contract-file",
                        "error",
                        art.rel,
                        line,
                        f"le fichier `{ref}` du contrat « {contract} » n'est pas dans {where}",
                        "écrire le fichier par agf-architecture, ou corriger son nom dans le tableau",
                    )
                )
        if known is not None and contract not in known:
            found.append(
                finding(
                    "contract-unknown",
                    "error",
                    art.rel,
                    line,
                    f"le contrat « {contract} » n'est pas une ligne de `## Contrats` de l'architecture",
                    "reprendre le nom exact du contrat, ou l'ajouter à l'architecture par agf-architecture",
                )
            )
        if art.status in ("ready", "in-progress") and not (rest[0] if rest else ""):
            found.append(
                finding(
                    "contract-without-story",
                    "warning",
                    art.rel,
                    line,
                    f"le contrat « {contract} » d'une feature `{art.status}` n'a pas de story dans la colonne `Story`",
                    "faire remplir la colonne par agf-feature, appelé par agf-breakdown",
                )
            )
        if nature == "cassant" and not any(contract.lower() in d for d in decisions):
            found.append(
                finding(
                    "contract-breaking",
                    "error",
                    art.rel,
                    line,
                    f"changement cassant du contrat « {contract} » sans décision en vigueur qui le nomme",
                    "enregistrer une décision qui dit pourquoi un changement compatible n'était pas possible, avec l'impact pour les consommateurs",
                )
            )
    if folder.is_dir():
        for path in sorted(folder.iterdir()):
            if path.is_file() and path.name not in listed:
                found.append(
                    finding(
                        "contract-unlisted",
                        "warning",
                        art.rel,
                        None,
                        f"le fichier `contracts/{path.name}` n'est nommé par aucune ligne de « Évolutions de contrat »",
                        "ajouter la ligne par agf-feature, ou retirer le fichier",
                    )
                )
    return found


def check_testids(art: vl.Artefact) -> list[dict[str, Any]]:
    """A warning for each problem of a one-file experience's « Identifiants de test » table (until the 0.8.0 migration moves it to the screens)."""
    return [
        finding(
            "testid-invalid",
            "warning",
            art.rel,
            None,
            f"identifiants de test : {problem}",
            "corriger la ligne de « Identifiants de test » par agf-ux (un écran de l'architecture de l'information, des mots en minuscules séparés par des tirets, un identifiant unique)",
        )
        for problem in vl.testids_of(art.text)[1]
    ]


def check_repository_placeholders(art: vl.Artefact) -> list[dict[str, Any]]:
    """`repository-placeholder` (G-180): a template leftover in an `active` repository file.

    A repository starts `active`, so no transition runs its gate line « No placeholder or template comment is left »: this rule does.
    """
    return [
        finding(
            "repository-placeholder",
            "warning",
            art.rel,
            number,
            f"fichier de dépôt `active` : {message}",
            "écrire le contenu réel du dépôt par agf-architecture, ou retirer le texte du template",
        )
        for number, _rule, message in vl.placeholders_of(art.text)
    ]


TABLE_SHAPE_KINDS = ("architecture", "experience", "feature", "screen")


def check_table_shape(art: vl.Artefact) -> list[dict[str, Any]]:
    """`table-shape` (G-204): a table of a document the scripts parse that lost its separator line or has a row of another width, usually after a hand edit."""
    return [
        finding(
            "table-shape",
            "warning",
            art.rel,
            number,
            f"tableau : {problem}",
            "réparer le tableau (une ligne d'en-tête, une ligne de séparation, des lignes de même largeur, sans ligne vide au milieu)",
        )
        for number, problem in vl.table_shape_problems(art.text)
    ]


def check_screen(art: vl.Artefact) -> list[dict[str, Any]]:
    """A warning for each state or test ID of one screen that is malformed or used twice in the screen (`testid-invalid`)."""
    return [
        finding(
            "testid-invalid",
            "warning",
            art.rel,
            None,
            f"écran : {problem}",
            "corriger l'écran par agf-ux (états `st<n>` uniques, identifiants de test en minuscules séparés par des tirets et uniques)",
        )
        for problem in vl.screen_problems(art)
    ]


def check_testid_duplicates(vault: vl.Vault, names: set[str]) -> list[dict[str, Any]]:
    """`testid-duplicate`: a test ID that two screens both hold, reported on each of them."""
    owners: dict[str, list[vl.Artefact]] = defaultdict(list)
    for screen in vault.of_type("screen"):
        if screen.error:
            continue
        for testid in dict.fromkeys(r["testid"] for r in vl.screen_testids(screen)):
            owners[testid].append(screen)
    found = []
    for testid, screens in sorted(owners.items()):
        if len(screens) < 2:
            continue
        for screen in screens:
            if screen.rel in names:
                others = ", ".join(s.id or "" for s in screens if s is not screen)
                found.append(
                    finding(
                        "testid-duplicate",
                        "warning",
                        screen.rel,
                        None,
                        f"l'identifiant de test `{testid}` est aussi dans {others}",
                        "donner à l'élément un identifiant propre à son écran",
                    )
                )
    return found


def check_pairing(vault: vl.Vault, names: set[str] | None) -> list[dict[str, Any]]:
    """The declared repositories and their files, the experience's index and the screens, the journeys and the screens (D111).

    `names` limits the report to those files; the config file is reported only on a whole-vault check.
    """
    found: list[dict[str, Any]] = []
    config = "agf-method/config.toml"
    declared = {r["name"]: r for r in vault.declared_repositories()}
    files = {a.id: a for a in vault.of_type("repository") if not a.error}
    active = {i: a for i, a in files.items() if a.status == "active"}
    architecture = vault.find("architecture")
    # a one-file architecture (template version 4) has no repository file yet: the 0.8.0 migration creates them
    unmigrated = not files and architecture is not None and (architecture.frontmatter.get("template_version") or 5) < 5
    if names is None and not unmigrated:
        for name in sorted(declared):
            if name not in active:
                found.append(
                    finding(
                        "repository-file-missing",
                        "warning",
                        config,
                        None,
                        f"le dépôt déclaré `{name}` n'a pas de fichier `active` dans product-knowledge/architecture/repositories/",
                        "le décrire par agf-architecture, ou le retirer de la configuration",
                    )
                )
        if not any(a.status == "active" and a.frontmatter.get("kind") == "acceptance" for a in files.values()):
            fallback = sorted(n for n in declared if n.endswith("-acceptance"))
            if fallback:
                found.append(
                    finding(
                        "repository-kind-fallback",
                        "info",
                        config,
                        None,
                        f"le dépôt d'acceptation `{fallback[0]}` n'est reconnu qu'à son suffixe : aucun fichier de dépôt ne porte `kind: acceptance`",
                        "écrire `kind: acceptance` dans le fichier de ce dépôt : le suffixe ne sera plus lu à la version suivante",
                    )
                )
    for ident, art in sorted(active.items()):
        if declared and ident not in declared and (names is None or art.rel in names):
            found.append(
                finding(
                    "repository-undeclared",
                    "warning",
                    art.rel,
                    key_line(art, "id"),
                    f"le dépôt `{ident}` a un fichier `active` mais n'est pas déclaré dans agf-method/config.toml",
                    "le déclarer par agf-setup, ou passer le fichier à `retired`",
                )
            )
    experience = vault.find("experience")
    screens = [a for a in vault.of_type("screen") if not a.error]
    if experience is not None and not experience.error and (experience.frontmatter.get("template_version") or 5) >= 5:
        indexed = {
            cells[0]: line
            for line, cells in vl.table_rows(experience.text, "Architecture de l'information")
            if cells and cells[0].startswith("sc-")
        }
        by_id = {a.id: a for a in screens}
        if names is None or experience.rel in names:
            for ident, line in indexed.items():
                if ident not in by_id:
                    found.append(
                        finding(
                            "screen-index",
                            "warning",
                            experience.rel,
                            line,
                            f"la ligne `{ident}` de l'index n'a pas de fichier d'écran",
                            "créer l'écran par agf-ux, ou retirer la ligne",
                        )
                    )
        for ident, art in sorted(by_id.items()):
            if art.status != "retired" and ident not in indexed and (names is None or art.rel in names):
                found.append(
                    finding(
                        "screen-index",
                        "warning",
                        art.rel,
                        key_line(art, "id"),
                        f"l'écran {ident} n'a pas de ligne dans l'index de l'experience",
                        "ajouter la ligne `ID | Écran` à « Architecture de l'information » par agf-ux",
                    )
                )
    if screens or (experience is not None and (experience.frontmatter.get("template_version") or 5) >= 5):
        named = {str(j) for s in screens for j in (s.frontmatter.get("journeys") or [])}
        for journey in vault.of_type("journey"):
            if journey.error or journey.status == "retired" or journey.id in named:
                continue
            if names is None or journey.rel in names:
                found.append(
                    finding(
                        "journey-without-screen",
                        "warning",
                        journey.rel,
                        key_line(journey, "status"),
                        f"la journey {journey.id} n'est nommée par aucun écran",
                        "créer l'écran qui la porte par agf-ux, ou retirer la journey",
                    )
                )
    return found


def check_size_and_info(art: vl.Artefact, kind: vl.ArtefactType) -> list[dict[str, Any]]:
    found: list[dict[str, Any]] = []
    cap, lines = SIZE_CAP.get(kind.name), art.text.count("\n") + 1
    if cap and lines > cap:
        found.append(
            finding(
                "size",
                "warning",
                art.rel,
                None,
                f"{lines} lignes, au-dessus des {cap} lignes que doit viser un {kind.name}",
                "resserrer le document",
            )
        )
    if kind.name == "feature" and art.status in ("validated", "ready") and not art.frontmatter.get("kpis"):
        found.append(
            finding(
                "feature-no-kpi",
                "info",
                art.rel,
                key_line(art, "kpis"),
                f"feature `{art.status}` sans KPI",
                "recommandé, jamais bloquant : proposer un KPI avec agf-prd",
            )
        )
    version, current = art.frontmatter.get("template_version"), kind.definition.get("template_version")
    if isinstance(version, int) and isinstance(current, int) and version < current:
        found.append(
            finding(
                "template-outdated",
                "info",
                art.rel,
                key_line(art, "template_version"),
                f"écrit avec le template version {version}, le template de {kind.name} est en version {current}",
                "rien à faire maintenant : le skill de l'artefact le met à jour au prochain changement",
            )
        )
    return found


def declared_repositories(root: Path) -> dict[str, bool]:
    """Name -> readonly of each repository declared in agf-method/config.toml (none when the file is missing or unreadable)."""
    try:
        config = tomllib.loads((root / "agf-method/config.toml").read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError):
        return {}
    return {
        r["name"]: r.get("readonly") is True
        for r in config.get("repositories", [])
        if isinstance(r, dict) and isinstance(r.get("name"), str)
    }


def acceptance_repositories(vault: vl.Vault, declared: dict[str, bool]) -> set[str]:
    """The acceptance repositories: those whose active file has `kind: acceptance`; with no such file, the declared names ending with `-acceptance` (D106, one version of fallback)."""
    marked = {
        a.id for a in vault.of_type("repository") if a.status == "active" and a.frontmatter.get("kind") == "acceptance"
    }
    return {i for i in marked if i} or {n for n in declared if n.endswith("-acceptance")}


def check_story_fields(art: vl.Artefact, declared: dict[str, bool], acceptance: set[str]) -> list[dict[str, Any]]:
    found: list[dict[str, Any]] = []
    role, repositories = art.frontmatter.get("role"), art.frontmatter.get("repositories")
    missing = [k for k in ("role", "repositories") if k not in art.frontmatter]
    if missing and art.status not in ("done", "dropped"):
        found.append(
            finding(
                "story-fields-missing",
                "warning",
                art.rel,
                None,
                f"il manque {' et '.join(f'`{k}`' for k in missing)} à cette story",
                "demander à agf-ticket d'ajouter le rôle et les repositories de la story",
            )
        )
    if "role" in art.frontmatter and role not in ("builder", "devops"):
        found.append(
            finding(
                "story-role",
                "error",
                art.rel,
                key_line(art, "role"),
                f"`role` vaut {role!r}, ni `builder` ni `devops`",
                "écrire `role: builder` ou `role: devops` (`devops` pour l'infrastructure), ou retirer la clé",
            )
        )
    if "repositories" not in art.frontmatter:
        return found
    line = key_line(art, "repositories")
    if not isinstance(repositories, list) or not all(isinstance(r, str) for r in repositories):
        found.append(
            finding(
                "story-repositories",
                "error",
                art.rel,
                line,
                "`repositories` n'est pas une liste de noms de dépôts",
                "écrire `repositories: [nom, ...]`, ou `[]` quand la tranche ne touche aucun dépôt de code",
            )
        )
        return found
    for name in repositories:
        if name not in declared:
            found.append(
                finding(
                    "story-repositories",
                    "error",
                    art.rel,
                    line,
                    f"le dépôt `{name}` n'est pas déclaré dans agf-method/config.toml",
                    f"utiliser un dépôt déclaré ({', '.join(sorted(declared)) or 'aucun'}), ou le déclarer avec agf-setup",
                )
            )
        elif declared[name]:
            found.append(
                finding(
                    "story-repositories",
                    "error",
                    art.rel,
                    line,
                    f"le dépôt `{name}` est déclaré `readonly = true` : une story ne peut pas le modifier",
                    "retirer ce dépôt de `repositories`",
                )
            )
        elif name in acceptance:
            found.append(
                finding(
                    "story-repositories",
                    "warning",
                    art.rel,
                    line,
                    f"le dépôt `{name}` est le dépôt d'acceptation : une story ne le liste jamais (D106)",
                    "retirer ce dépôt de `repositories` : le dépôt d'acceptation s'écrit à la conception et se fige au build",
                )
            )
    return found


def split_terms(text: str) -> list[str]:
    terms, depth, current = [], 0, ""
    for char in text:
        depth += (char == "(") - (char == ")")
        if char == "," and depth == 0:
            terms.append(current)
            current = ""
        else:
            current += char
    terms.append(current)
    cleaned = (re.sub(r"\([^)]*\)", "", t).strip() for t in terms)
    return [t for t in cleaned if t]


def spared_spans(text: str) -> str:
    """The line with what the glossary check does not read blanked (G-134): quoted excerpts, paths and file names."""

    def blank(match: re.Match[str]) -> str:
        return " " * len(match.group())

    text = re.sub(r"«[^»]*»|\"[^\"]*\"", blank, text)
    return re.sub(r"\S*/\S*|[\w-]+\.[a-z]{2,5}\b", blank, text)


def other_sense(hit: re.Match[str], term: str, text: str) -> bool:
    """An exact name, not the avoided word: an all-caps word (`PATCH`, `ACR`) or a capitalised one inside a sentence (« Signature »), when the term itself is neither."""
    word = hit.group()
    if len(word) > 1 and word.isupper() and not term.isupper():
        return True
    before = text[: hit.start()].rstrip()
    return word[0].isupper() and not term[0].isupper() and bool(before) and before[-1] not in ".!?:;»"


def check_glossary(vault: vl.Vault, targets: list[vl.Artefact]) -> list[dict[str, Any]]:
    glossary = next((a for a in vault.artefacts if a.type == "product-glossary" and not a.error), None)
    if glossary is None:
        return []
    avoid: list[tuple[str, str]] = []  # (avoided word, the glossary term to use)
    known: list[str] = []
    heading = ""
    for text in vl.mask(glossary.body).split("\n"):
        match = AVOID_RE.match(text)
        if match:
            avoid += [(term, heading) for term in split_terms(match.group(1))]
        elif text.startswith("### "):
            heading = text[4:].strip()
            # a space also matches a hyphen, so the slug `export-comptable` is the term « Export comptable »
            known.append(rf"(?<!\w){'[ -]'.join(map(re.escape, text[4:].split()))}(?!\w)")
    found: list[dict[str, Any]] = []
    for art in targets:
        if art is glossary or art.error:
            continue
        first = art.text.count("\n", 0, len(art.text) - len(art.body)) + 1
        original = art.body.split("\n")
        for number, text in enumerate(vl.mask(art.body, inline_code=True).split("\n"), first):
            context = original[number - first].strip()[:120]
            text = spared_spans(EVIDENCE_TAG_RE.sub(lambda m: " " * len(m.group()), text))
            spans = [m.span() for pattern in known for m in re.finditer(pattern, text, re.IGNORECASE)]
            for term, use in avoid:
                if term.casefold() in METHOD_TERMS:
                    continue
                hits = re.finditer(rf"(?<!\w){re.escape(term)}(?!\w)", text, re.IGNORECASE)
                if any(
                    not any(a <= m.start() and m.end() <= b and (a, b) != m.span() for a, b in spans)
                    and not other_sense(m, term, text)
                    for m in hits
                ):
                    found.append(
                        {
                            **finding(
                                "glossary-avoid",
                                "warning",
                                art.rel,
                                number,
                                f"à éviter : {term}, employer : {use}" if use else f"à éviter : {term}",
                                "employer le terme du glossaire",
                            ),
                            "context": context,
                        }
                    )
    return found


# the French words for a status (« la story est en cours »): the glossary fixes the English value (G-167)
FRENCH_STATUSES = (
    "actif|actifs|active?s|en cours|brouillon|terminée?s?|fini|prête?s?|bloquée?s?|abandonnée?s?|validée?s?|"
    "accepté|acceptée|retirée?s?|archivée?s?|proposée?s?|nouveau|nouvelle"
)
# a status named after « statut » (« le statut en cours »), or a backticked value after a typed subject (« la feature `active` »)
STATUS_CUE_RE = re.compile(
    rf"\bstatuts?\s+(?:est\s+|passe\s+à\s+|devient\s+|à\s+)?(?P<word>{FRENCH_STATUSES})\b", re.IGNORECASE
)
TYPED_STATUS_RE = re.compile(
    r"\b(?P<type>story|stories|feature|features|requirements?|capabilit(?:y|ies)|tickets?|spikes?|bugs?|"
    r"opportunit(?:y|ies)|journeys?|adrs?|kpis?)\s+(?P<verb>est\s+|passe\s+à\s+|devient\s+|soit\s+)?`(?P<value>[a-z][a-z-]*)`"
)
STATUS_TYPE_WORDS = {
    **dict.fromkeys(("story", "stories", "ticket", "tickets", "spike", "spikes", "bug", "bugs"), "tickets"),
    **{"feature": "feature", "features": "feature", "requirement": "requirement", "requirements": "requirement"},
    **{"capability": "capability", "capabilities": "capability", "opportunity": "opportunity"},
    **{"opportunities": "opportunity", "journey": "journey", "journeys": "journey", "adr": "adr", "adrs": "adr"},
    **{"kpi": "kpi", "kpis": "kpi"},
}
# role entries are written the way the team says them (« Posée par : PO »): the glossary's words to avoid do not apply
ROLE_ENTRY_RE = re.compile(r"Posée par|Responsable|Décidé par|Demandeur|Proposé par", re.IGNORECASE)
# the lines the method words are read on: table rows and checklist lines for a role, those and Gherkin steps for a status (G-167)
ROLE_LINE_RE = re.compile(r"^\s*(?:\||[-*]\s+\[[ xX]\])")
GHERKIN_LINE_RE = re.compile(r"^\s*(?:[-*]\s+)?(?:\*\*)?(?:Étant donné|Quand|Alors|Et|Mais)\b")
# ordinary words in the « À éviter » column of the Agents table, too common to flag
GENERIC_AGENT_WORDS = {"assistant", "hub", "dev"}


def table_rows(text: str, heading: str) -> list[list[str]]:
    """The cells of the rows of the first table under `## heading`, header and separator left out."""
    rows: list[list[str]] = []
    inside = False
    for line in text.split("\n"):
        if line.startswith("## "):
            inside = line[3:].strip() == heading
        elif inside and line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not set("".join(cells)) <= set("-: "):
                rows.append(cells)
    return rows[1:]


def method_vocabulary(root: Path) -> tuple[dict[str, set[str]], list[str], list[str]] | None:
    """The statuses (value to the types that have it), the agent titles and the agent titles to avoid, from `agf-method/glossary.md`."""
    path = root / "agf-method" / "glossary.md"
    if not path.is_file():
        return None
    text = path.read_text(encoding="utf-8")
    statuses: dict[str, set[str]] = {}
    for cells in table_rows(text, "Statuts"):
        types = {re.sub(r"\(.*?\)", "", t).strip().lower() for t in cells[1].split(",")}
        statuses[cells[0].strip("`")] = {t for t in types if t}
    titles: list[str] = []
    avoided: list[str] = []
    for cells in table_rows(text, "Agents"):
        titles += [t.strip() for t in cells[1].split(";") if t.strip()]
        avoided += [t for t in split_terms(cells[2]) if len(t) > 3 and t.casefold() not in GENERIC_AGENT_WORDS]
    return statuses, titles, avoided


def check_method_words(
    art: vl.Artefact, vocabulary: tuple[dict[str, set[str]], list[str], list[str]]
) -> list[dict[str, Any]]:
    """`method-word` (G-167): a status or an agent title that is not the glossary's (« actif », a feature `active`, « chef de produit », « product manager »)."""
    statuses, titles, avoided = vocabulary
    lowercase = [t for t in titles if t != t.lower() and len(t) > 4]
    found: list[dict[str, Any]] = []
    first = art.text.count("\n", 0, len(art.text) - len(art.body)) + 1
    original = art.body.split("\n")
    plain = vl.mask(art.body).split("\n")
    coded = vl.mask(art.body, inline_code=True).split("\n")
    for index, (with_code, without_code) in enumerate(zip(plain, coded, strict=True)):
        number = first + index
        context = original[index].strip()[:120]
        on_role_line = bool(ROLE_LINE_RE.match(original[index]))
        if ROLE_ENTRY_RE.search(original[index]) or not (on_role_line or GHERKIN_LINE_RE.match(original[index])):
            continue
        with_code = spared_spans(EVIDENCE_TAG_RE.sub(lambda m: " " * len(m.group()), with_code))
        without_code = spared_spans(EVIDENCE_TAG_RE.sub(lambda m: " " * len(m.group()), without_code))
        problems = [
            f"statut : `{m['word'].lower()}` n'est pas une valeur du glossaire, écrire la valeur anglaise"
            for m in STATUS_CUE_RE.finditer(with_code)
        ]
        for m in TYPED_STATUS_RE.finditer(with_code):
            kind, value = STATUS_TYPE_WORDS[m["type"]], m["value"]
            if value in statuses and kind not in statuses[value]:
                problems.append(f"statut : `{value}` n'existe pas pour une {m['type']}")
            elif value not in statuses and m["verb"]:
                problems.append(f"statut : `{value}` n'est pas un statut du glossaire")
        for title in lowercase if on_role_line else []:
            if re.search(rf"(?<!\w){re.escape(title.lower())}(?!\w)", without_code):
                problems.append(f"rôle : écrire {title}")
        for term in avoided if on_role_line else []:
            if re.search(rf"(?<!\w){re.escape(term)}(?!\w)", without_code, re.IGNORECASE):
                problems.append(f"rôle : à éviter : {term}")
        for message in problems:
            found.append(
                {
                    **finding(
                        "method-word",
                        "warning",
                        art.rel,
                        number,
                        message,
                        "employer le terme du glossaire de la méthode (agf-method/glossary.md)",
                    ),
                    "context": context,
                }
            )
    return found


def significant_words(text: str) -> set[str]:
    return {w for w in re.findall(r"[\w'-]+", text.casefold()) if len(w) > 3}


def check_stale_questions(vault: vl.Vault, art: vl.Artefact) -> list[dict[str, Any]]:
    """After a recut (G-168): `question-on-dropped` (an open question on a `dropped` or `retired` artefact, nobody will answer it) and `question-answered-by-requirement` (an open question on a capability that carries the title of one of its requirements, which may have answered it)."""
    found: list[dict[str, Any]] = []
    own = (
        [r for r in vault.of_type("requirement") if r.path.parent == art.path.parent]
        if art.type == "capability"
        else []
    )
    for q in vl.questions_of(art.text):
        if not q.open:
            continue
        if art.status in ("dropped", "retired"):
            found.append(
                finding(
                    "question-on-dropped",
                    "info",
                    art.rel,
                    q.line,
                    f"la question {q.id} reste ouverte sur un artefact `{art.status}`",
                    "l'abandonner (`entries.py question … dropped`) ou la reprendre sur l'artefact qui la remplace",
                )
            )
        asked = significant_words(q.text)
        for req in own:
            words = significant_words(req.title)
            if req.status != "retired" and len(words) >= 2 and words <= asked:
                found.append(
                    finding(
                        "question-answered-by-requirement",
                        "info",
                        art.rel,
                        q.line,
                        f"la question {q.id} ouverte porte sur « {req.title} », que {req.id} décrit déjà",
                        f"relire {req.id} : si elle y répond, répondre à la question en la citant",
                    )
                )
    return found


def check_disposition(art: vl.Artefact) -> list[dict[str, Any]]:
    """`disposition-missing` (G-172), a warning: a `parked` or `dropped` opportunity whose « Disposition » section is absent or empty."""
    if art.type != "opportunity" or art.status not in ("parked", "dropped"):
        return []
    masked = vl.mask(art.text).split("\n")
    section = vl.find_section(masked, "Disposition")
    body = [i for i in range(section[0] + 1, section[1]) if masked[i].strip()] if section else []
    if body:
        return []
    line = section[0] + 1 if section else None
    return [
        {
            **finding(
                "disposition-missing",
                "warning",
                art.rel,
                line,
                f"l'opportunity {art.id} est `{art.status}` et sa section Disposition est {'vide' if section else 'absente'}",
                f"`transition.py set {art.id} {art.status} --confirm -` avec la raison écrit la section et la consigne comme décision",
            ),
            "context": masked[section[0]].strip() if section else (art.title or ""),
        }
    ]


# people are recorded by role, never by name (conventions.md); this reads the signs of a real person, not every capitalised pair (G-155)
NAME = r"[A-ZÉÈÀ][a-zéèêëïîôûüç'-]+"
PERSON_RES = (
    ("un titre de civilité suivi d'un nom", re.compile(rf"\b(?:M\.|Mme|Mlle|Monsieur|Madame)\s+{NAME}")),
    ("une adresse e-mail", re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")),
    ("un persona nommé", re.compile(rf"\bPersona\s*:\s*{NAME}")),
    (
        "un prénom et un nom après un rôle",
        re.compile(
            rf"\b(?i:sponsor|demandeur|demandeuse|interlocuteur|interlocutrice|contact|directeur|directrice|auteur"
            rf"|validé par|signé par|présenté par|rencontré)\s*:?\s+(?-i:{NAME}\s+(?:{NAME}|[A-ZÉ]{{3,}}))\b"
        ),
    ),
)


def check_person_names(rel: str, text: str, first: int = 1) -> list[dict[str, Any]]:
    """`person-name` (G-155), an info: the sign of a real person's name in a digest or an artefact, to replace by a role and an organisation."""
    found: list[dict[str, Any]] = []
    original = text.split("\n")
    for index, line in enumerate(vl.mask(text, inline_code=True).split("\n")):
        for what, pattern in PERSON_RES:
            if pattern.search(line):
                found.append(
                    {
                        **finding(
                            "person-name",
                            "info",
                            rel,
                            first + index,
                            f"{what} : une personne se nomme par son rôle et son organisation",
                            "remplacer le nom par un rôle (« le sponsor, direction financière »)",
                        ),
                        "context": original[index].strip()[:120],
                    }
                )
                break
    return found


def pins_of(art: vl.Artefact) -> list[tuple[str, str | None, int]]:
    """The company standards an artefact pins: `ck:<id>@<version>` in the text, or `ck:<id>` then its version in the next table cell."""
    masked = vl.mask(art.text)
    return [
        (m.group(1), m.group(2) or m.group(3), masked.count("\n", 0, m.start()) + 1) for m in PIN_RE.finditer(masked)
    ]


def resolve_pin(ident: str, version: str | None) -> dict[str, Any]:
    argv = [sys.executable, str(CK_SCRIPT), "get", ident, "--no-text"] + (["--pin", version] if version else [])
    try:
        done = subprocess.run(argv, capture_output=True, text=True, encoding="utf-8", check=False)
        return json.loads(done.stdout)
    except (OSError, ValueError):
        return {"error": "unavailable"}


def check_pins(targets: list[vl.Artefact]) -> list[dict[str, Any]]:
    found: list[dict[str, Any]] = []
    cache: dict[tuple[str, str | None], dict[str, Any]] = {}
    for art in targets:
        for ident, version, line in pins_of(art):
            result = cache.setdefault((ident, version), resolve_pin(ident, version))
            if result.get("error") == "unavailable":
                return found + [
                    finding(
                        "pin-unchecked",
                        "info",
                        art.rel,
                        line,
                        "standards épinglés non vérifiés : le fournisseur du savoir de l'entreprise est injoignable",
                        "relancer le contrôle quand le fournisseur répond",
                    )
                ]
            if result.get("error"):
                found.append(
                    finding(
                        "pin-not-found",
                        "info",
                        art.rel,
                        line,
                        f"standard introuvable : ck:{ident}",
                        "demander à l'architecte de ré-épingler le standard (agf-company-knowledge)",
                    )
                )
            elif result.get("changed"):
                found.append(
                    finding(
                        "pin-changed",
                        "info",
                        art.rel,
                        line,
                        f"le standard ck:{ident} a changé depuis la version {version} (version actuelle : {result.get('version')})",
                        "relire le standard et mettre la version à jour, ou noter l'écart en décision `exception`",
                    )
                )
    return found


def run(args: argparse.Namespace) -> tuple[dict[str, Any], int]:
    root = Path(args.vault) if args.vault else vl.find_vault(Path.cwd())
    if root is None or not (root / "agf-method").is_dir():
        raise vl.VaultError("no agf-method/ folder found above the working directory: run agf-setup first")
    root = root.resolve()
    vault = vl.Vault(root)
    targets = vault.artefacts
    skipped: list[tuple[str, Path]] = []  # history and inbox files a skill passes as « files written » (G-101)
    if args.paths:
        wanted = set()
        for given in args.paths:
            path = Path(given)
            candidates = [path] if path.is_absolute() else [Path.cwd() / path, root / path]
            hit = next((c.resolve() for c in candidates if c.is_file() or c.is_dir()), None)
            if hit is None:
                raise vl.VaultError(f"{given}: file not found")
            if hit.is_file() and (vl.in_history(root, hit) or vl.in_inbox(root, hit)):
                skipped.append((given, hit))
            elif hit.is_dir():
                under = {a.path.resolve() for a in vault.artefacts if hit in a.path.resolve().parents}
                if not under:
                    raise vl.VaultError(f"{given}: no artefact under this folder")
                wanted |= under
            else:
                wanted.add(hit)
        targets = [a for a in vault.artefacts if a.path.resolve() in wanted]
        unknown = [str(p) for p in wanted if p not in {a.path.resolve() for a in targets}]
        if unknown:
            raise vl.VaultError(
                f"not an artefact of the vault (product-knowledge/ or product-delivery/): {', '.join(unknown)}"
            )
    findings: list[dict[str, Any]] = []
    for given, hit in skipped:
        findings.append(
            finding(
                "not-an-artefact",
                "info",
                hit.relative_to(root).as_posix(),
                None,
                f"{given} is a history or inbox file, not an artefact: it is not checked here",
                "Pass the artefacts written, and run check.py with no path to read the whole history.",
            )
        )
    for _given, hit in skipped:
        if vl.in_inbox(root, hit):
            findings += check_person_names(hit.relative_to(root).as_posix(), vl.read_text(hit))
    declared = declared_repositories(root)
    acceptance = acceptance_repositories(vault, declared)
    unchecked: set[str] = set()
    for art in targets:
        kind, found = check_identity(vault, art)
        findings += found
        if kind is not None:
            findings += check_links(vault, art, kind) + check_status(vault, art, kind) + check_size_and_info(art, kind)
        if kind is not None and kind.name == "experience" and not art.error and not vault.of_type("screen"):
            findings += check_testids(art)
        if kind is not None and kind.name == "screen" and not art.error:
            findings += check_screen(art)
        if kind is not None and kind.name in TABLE_SHAPE_KINDS and not art.error:
            findings += check_table_shape(art)
        if kind is not None and kind.name == "repository" and art.status == "active" and not art.error:
            findings += check_repository_placeholders(art)
        if kind is not None and kind.name == "story":
            findings += check_story_fields(art, declared, acceptance)
        if kind is not None and not art.error:
            findings += check_code_references(vault, art, declared, unchecked)
        if kind is not None and not art.error:
            findings += check_retired_criterion_citations(vault, art, kind)
        if kind is not None and not art.error:
            findings += check_evidence_in_inbox(art, kind) + check_source_replaced(vault, art, kind)
        if kind is not None and kind.name == "requirement" and not art.error:
            findings += check_criterion_form(art)
        if not art.error:
            findings += criterion_text_changed(vault, art.rel, art.text, art.id)
        if not art.error:
            findings += check_entries(art) + check_stale_questions(vault, art) + check_disposition(art)
        if kind is not None and kind.name == "architecture" and not art.error and not vault.of_type("adr"):
            findings += check_adr_placeholders(vault, art)
    ids = {a.id for a in targets} | {hit.stem for _given, hit in skipped if vl.in_history(root, hit)}
    findings += check_history(vault, [n for n in vl.history_names(root) if not args.paths or n in ids])
    names = {a.rel for a in targets}
    findings += [f for f in check_duplicates(vault) if f["file"] in names]
    findings += check_testid_duplicates(vault, names)
    if not args.paths:
        findings += check_adr_count(vault)
        for path in vl.contract_files(root):
            findings += criterion_text_changed(vault, path.relative_to(root).as_posix(), vl.read_text(path), None)
    findings += check_pairing(vault, None if not args.paths else names)
    findings += check_glossary(vault, targets)
    for art in targets:
        if not art.error:
            first = art.text.count("\n", 0, len(art.text) - len(art.body)) + 1
            findings += check_person_names(art.rel, art.body, first)
    vocabulary = method_vocabulary(root)
    if vocabulary is not None:
        for art in targets:
            if not art.error:
                findings += check_method_words(art, vocabulary)
    findings += check_pins([a for a in targets if not a.error])
    order = {"error": 0, "warning": 1, "info": 2}
    findings.sort(key=lambda f: (order[f["severity"]], f["file"], f["line"] or 0, f["rule"]))
    counts = {s: sum(1 for f in findings if f["severity"] == s) for s in order}
    summary = f"{'paths' if args.paths else 'vault'}: {count_line(counts)}"
    shown = [f for f in findings if f["severity"] == "error"] if args.errors_only else findings
    result = {"summary": summary, "findings": shown, "counts": counts, "checked": len(targets)}
    return result, 1 if counts["error"] else 0


def count_line(counts: dict[str, int]) -> str:
    return f"{counts['error']} error(s), {counts['warning']} warning(s), {counts['info']} info(s)"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", help="racine du vault (par défaut : le dossier courant et ses parents)")
    parser.add_argument(
        "--paths", nargs="+", metavar="CHEMIN", help="ne contrôler que ces fichiers, ou les artefacts sous ces dossiers"
    )
    parser.add_argument(
        "--errors-only", action="store_true", help="ne lister que les erreurs ; les avertissements restent comptés"
    )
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
