#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Contrôle de cohérence du vault, sans modèle et en lecture seule (knowledge/scripts.md, new 4).

Commande :
  check.py [--paths <chemins>]    contrôle tout le vault, ou seulement les fichiers donnés, ou les artefacts sous un dossier donné, à toute profondeur ; un dossier sans artefact est une erreur (les identifiants restent comparés au vault entier) ; un fichier de l'historique ou de l'inbox est passé sans contrôle, avec une ligne info

Erreurs : liens qui ne mènent à rien ou vers le mauvais type (entrées comprises), identifiants en double, nom ou dossier qui ne
correspond pas au type, frontmatter manquant, type ou statut inconnu, requirement hors d'un dossier de capability, marqueurs de conflit,
entrées mal formées ou à identifiant local en double, statuts incohérents.
Avertissements : mots que le product glossary donne à éviter (sauf les mots de la méthode, `METHOD_TERMS` : ticket, story, spike, bug, feature, PRD, KPI, opportunity, capability, requirement, journey, architecture… ; un terme composé s'admet par sa propre entrée du glossaire), taille dépassée, ticket ouvert qui cite un requirement remplacé, feature `ready` sans story dans son dossier ou dont la décision en vigueur ne porte pas `Verdict : acceptée`.
Champs d'une story : erreur `story-role` (`role` autre que `builder` ou `devops`), erreur `story-repositories` (`repositories` qui n'est pas une liste de noms, un nom que `agf-method/config.toml` ne déclare pas, ou déclaré `readonly = true`) et l'avertissement `story-repositories` (le dépôt d'acceptation, dont le nom finit par `-acceptance`, listé par une story, D106) ; les deux champs sont facultatifs, mais l'avertissement `story-fields-missing` signale une story ni `done` ni `dropped` à laquelle il en manque un (agf-ticket les ajoute).
Contrats d'une feature (dossier `contracts/` et tableau « Évolutions de contrat », sans jamais lire le contenu d'un fichier) : erreur `contract-file` (une ligne dont le fichier n'est pas dans `contracts/`), erreur `contract-unknown` (un contrat qui n'est pas une ligne de `## Contrats` de l'architecture, ou une architecture absente ou illisible), avertissement `contract-unlisted` (un fichier de `contracts/` qu'aucune ligne ne nomme), erreur `contract-breaking` (une ligne `cassant` sans décision en vigueur de la feature qui nomme le contrat).
Informations : un artefact écrit avec un `template_version` plus ancien que celui de son type (son skill le met à jour au prochain changement), une feature `validated` ou `ready` sans KPI, un standard épinglé (`ck:<id>`) dont la version a changé ou qui est introuvable (`company_knowledge.py get --no-text`), et une note quand le fournisseur est injoignable.
Le vault est le plus proche dossier, depuis le dossier courant, qui contient agf-method/ (option --vault pour le forcer).
Imprime un objet JSON {findings, counts, checked} ; code de sortie 0, 1 (au moins une erreur ou entrée invalide) ou 2 (usage).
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

SIZE_CAP = {"prd": 300, "architecture": 300, "design": 300, "experience": 300}
PLACEHOLDERS = {"nnn": r"\d{3,}", "slug": r"[a-z0-9]+(?:-[a-z0-9]+)*", "name": r"[a-z0-9]+(?:-[a-z0-9]+)*"}
CAPABILITY_FOLDER_RE = re.compile(r"^product-knowledge/capabilities/(cap-[^/]+)/[^/]+\.md$")
CK_SCRIPT = Path(__file__).with_name("company_knowledge.py")
# `ck:` opens a token (after a line start, a space, a backtick, a parenthesis or a quote): the end of `agf-studio-back:ci/contract` is no pin
PIN_RE = re.compile(
    r"(?<![^\s`(\"'])ck:([a-z0-9][a-z0-9#/-]*)(?:@([0-9a-f]{7}))?`?(?:[ \t]*\|[ \t]*`?([0-9a-f]{7})`?[ \t]*\|)?"
)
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
            owner = vault.find("architecture") if ident.startswith("adr-") else vault.find(ident)
            if owner is not None and owner.type not in targets:
                add(
                    "link-type",
                    value,
                    line,
                    f"{field} : {value} est un(e) {owner.type}, attendu : {' ou '.join(targets)}",
                    "pointer vers un artefact du bon type",
                )
    first_body_line = art.text.count("\n", 0, len(art.text) - len(art.body)) + 1
    for link in vl.find_links(art.body, first_body_line):
        if not vault.resolve(link.ref):
            add(
                "link-unresolved",
                link.ref,
                link.line,
                f"{link.ref} ne mène à rien",
                "corriger l'identifiant ou créer l'artefact visé",
            )
    return found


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


def table_rows(text: str, heading: str) -> list[tuple[int, list[str]]]:
    """(1-based line, cells) of each data row of the first table in the `## heading` section."""
    lines = vl.mask(text).split("\n")
    section = vl.find_section(lines, heading)
    if section is None:
        return []
    rows = []
    for i in range(section[0] + 1, section[1]):
        line = lines[i].strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip().strip("`").strip() for c in line.strip("|").split("|")]
        if all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
            continue
        rows.append((i + 1, cells))
    return rows[1:]  # the first row is the header


def check_contracts(vault: vl.Vault, art: vl.Artefact) -> list[dict[str, Any]]:
    """A feature's « Évolutions de contrat » table against its `contracts/` folder and the architecture's `## Contrats`."""
    rows = [(n, c) for n, c in table_rows(art.text, "Évolutions de contrat") if len(c) >= 3]
    folder = art.path.parent / "contracts"
    found: list[dict[str, Any]] = []
    architectures = vault.of_type("architecture")
    known = (
        {c[0] for _, c in table_rows(architectures[0].text, "Contrats") if c}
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
    for line, (contract, file, nature, *_) in rows:
        if not (folder / file).is_file():
            found.append(
                finding(
                    "contract-file",
                    "error",
                    art.rel,
                    line,
                    f"le fichier `{file}` du contrat « {contract} » n'est pas dans `contracts/`",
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
    listed = {c[1] for _, c in rows}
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
    """A warning for each problem of the experience's « Identifiants de test » table (unknown screen, malformed or duplicate ID)."""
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


def check_story_fields(art: vl.Artefact, declared: dict[str, bool]) -> list[dict[str, Any]]:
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
        elif name.endswith("-acceptance"):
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


def check_glossary(vault: vl.Vault, targets: list[vl.Artefact]) -> list[dict[str, Any]]:
    glossary = next((a for a in vault.artefacts if a.type == "product-glossary" and not a.error), None)
    if glossary is None:
        return []
    avoid: list[str] = []
    known: list[str] = []
    for text in vl.mask(glossary.body).split("\n"):
        match = AVOID_RE.match(text)
        if match:
            avoid += split_terms(match.group(1))
        elif text.startswith("### "):
            # a space also matches a hyphen, so the slug `export-comptable` is the term « Export comptable »
            known.append(rf"(?<!\w){'[ -]'.join(map(re.escape, text[4:].split()))}(?!\w)")
    found: list[dict[str, Any]] = []
    for art in targets:
        if art is glossary or art.error:
            continue
        first = art.text.count("\n", 0, len(art.text) - len(art.body)) + 1
        for number, text in enumerate(vl.mask(art.body, inline_code=True).split("\n"), first):
            text = EVIDENCE_TAG_RE.sub(lambda m: " " * len(m.group()), text)
            spans = [m.span() for pattern in known for m in re.finditer(pattern, text, re.IGNORECASE)]
            for term in avoid:
                if term.casefold() in METHOD_TERMS:
                    continue
                hits = re.finditer(rf"(?<!\w){re.escape(term)}(?!\w)", text, re.IGNORECASE)
                if any(not any(a <= m.start() and m.end() <= b and (a, b) != m.span() for a, b in spans) for m in hits):
                    found.append(
                        finding(
                            "glossary-avoid",
                            "warning",
                            art.rel,
                            number,
                            f"mot à éviter selon le product glossary : « {term} »",
                            "employer le terme du glossaire",
                        )
                    )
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
    declared = declared_repositories(root)
    for art in targets:
        kind, found = check_identity(vault, art)
        findings += found
        if kind is not None:
            findings += check_links(vault, art, kind) + check_status(vault, art, kind) + check_size_and_info(art, kind)
        if kind is not None and kind.name == "experience" and not art.error:
            findings += check_testids(art)
        if kind is not None and kind.name == "story":
            findings += check_story_fields(art, declared)
        if not art.error:
            findings += check_entries(art)
    ids = {a.id for a in targets} | {hit.stem for _given, hit in skipped if vl.in_history(root, hit)}
    findings += check_history(vault, [n for n in vl.history_names(root) if not args.paths or n in ids])
    names = {a.rel for a in targets}
    findings += [f for f in check_duplicates(vault) if f["file"] in names]
    findings += check_glossary(vault, targets)
    findings += check_pins([a for a in targets if not a.error])
    order = {"error": 0, "warning": 1, "info": 2}
    findings.sort(key=lambda f: (order[f["severity"]], f["file"], f["line"] or 0, f["rule"]))
    counts = {s: sum(1 for f in findings if f["severity"] == s) for s in order}
    return {"findings": findings, "counts": counts, "checked": len(targets)}, 1 if counts["error"] else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", help="racine du vault (par défaut : le dossier courant et ses parents)")
    parser.add_argument(
        "--paths", nargs="+", metavar="CHEMIN", help="ne contrôler que ces fichiers, ou les artefacts sous ces dossiers"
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
