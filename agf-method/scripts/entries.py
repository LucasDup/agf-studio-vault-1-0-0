#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Écrit les décisions et les questions d'un artefact (knowledge/scripts.md, new 5; REQ-16.7).

Seul écrivain des entrées « Décisions » et « Questions ouvertes », au format de agf-method/conventions.md.
Le texte arrive en JSON sur l'entrée standard (--input -), jamais en arguments.

Commandes :
  decision <artefact> --input -       {text, reason, by, alternatives?, replaces?, review?, verdict?, acceptance_tests?, history_only?} écrit d<n>
  question <artefact> --input -       {text, by, owner, blocking?, review?} écrit q<n> « open »
  correct <id>#<entrée> --input -     {text} : corrige le texte de sa propre entrée, tant que l'artefact est `draft` (l'ancien texte va à l'historique, « corrected »)
  answer <artefact> q<n> --decision <id>#d<n>      la question est « answered » et passe à l'historique, avec « Réponse » et « Texte de la réponse » (le texte de la décision)
  drop <artefact> q<n> --input -      {reason} : la question est « dropped » et passe à l'historique
  move <artefact> q<n> --to <id>      la question est écrite dans <id> en nouvelle question ouverte q<m> (« Venue de : <artefact>#q<n> »),
                                      puis « moved » (« Déplacée vers : <id>#q<m> ») et passe à l'historique
  verdict <ftr-id>                    lecture seule : {feature, verdict, acceptance_tests, by, date} de la dernière décision de la feature qui porte un `Verdict`,
                                      `verdict: null` quand elle n'en a aucune
  trace <sty-id> --input -            {run, versions, stages} : ajoute une ligne à la section `## Trace` d'une story (la crée si elle manque) et l'imprime,
                                      avec la date UTC du jour (jamais passée en entrée)
  trace <sty-id>                      lecture seule : {story, lines: [{date, run, versions, stages}]}, du plus ancien au plus récent, `[]` sans section
  adr --input -                       {title, type?, binds, prevents, rule, why, by, replaces?, not_followed_by?,
                                       scope?, risk?, review_by?} écrit adr-<nnn> dans ARCHITECTURE.md

`verdict` (`accepted` ou `refused`, le fichier écrit `acceptée` ou `refusée`) n'est admis que sur la décision d'une feature ; le dernier en vigueur fait foi.
`acceptance_tests` (`<repository>@<commit>`, commit de 7 à 40 caractères hexadécimaux) nomme le commit accepté du repository de tests d'acceptation ; il n'est admis qu'avec `verdict`, et rien ne vérifie que le repository ou le commit existent.
Une décision écrite avec `replaces` envoie la décision remplacée à l'historique ; `history_only: true` écrit la décision à l'historique seul.
L'historique est `product-delivery/history/<artefact>.md` : l'entrée y est écrite avant de quitter l'artefact, donc aucune n'est perdue.
L'artefact ne garde que ce qui est en vigueur, et « n décision(s) remplacée(s), voir l'historique » sous `## Décisions`.

<artefact> est un identifiant (ftr-002, prd, architecture…).
Refuse un fichier qui contient des marqueurs de conflit, et un « Remplace » ou une « Réponse » qui ne pointe sur rien.
Le vault est le plus proche dossier, depuis le dossier courant, qui contient agf-method/ (option --vault pour le forcer).
Chaque appel imprime un objet JSON ; code de sortie 0, 1 (entrée invalide) ou 2 (usage).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import tomllib
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import vault as vl

sys.dont_write_bytecode = True

DECISION_TYPES = {
    "feature",
    "prd",
    "capability",
    "requirement",
    "kpi",
    "opportunity",
    "journey",
    "design",
    "experience",
    "product-glossary",
    "story",
    "spike",
    "bug",
}
QUESTION_TYPES = {
    "feature",
    "prd",
    "architecture",
    "design",
    "experience",
    "capability",
    "kpi",
    "journey",
    "story",
    "spike",
    "bug",
}
ACCEPTANCE_TESTS_RE = re.compile(r"^[a-z0-9][a-z0-9-]*@[0-9a-f]{7,40}$")
# The scripts take and return English values; the feature file shows the French words a user reads.
VERDICTS = {"accepted": "acceptée", "refused": "refusée"}
VERDICT_VALUES = {french: english for english, french in VERDICTS.items()}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
TRACE_HEADING = "Trace"
TRACE_STAGES = ("build", "unit", "contract", "accessibility", "acceptance")
TRACE_RESULTS = ("passed", "failed", "error", "skipped")
TRACE_RUN_RE = re.compile(r"^[a-z0-9-]+(/[a-z0-9-]+)?$")
TRACE_COMMIT_RE = re.compile(r"^[0-9a-f]{7,40}$")
TRACE_LINE_RE = re.compile(r"^- (\d{4}-\d{2}-\d{2}) · (\S+) · (.+?) · (.+)$")
ADR_FIELDS = (
    ("Type", None),
    ("Porte sur", "binds"),
    ("Empêche", "prevents"),
    ("Règle", "rule"),
    ("Pourquoi", "why"),
    ("Depuis", None),
    ("Décidé par", "by"),
    ("Remplace", None),
    ("Pas encore respectée par", None),
)


def today() -> str:
    return datetime.now().astimezone().date().isoformat()


def utc_today() -> str:
    return datetime.now(timezone.utc).date().isoformat()


def one_line(data: dict[str, Any], key: str, *, required: bool = False) -> str:
    value = vl.text_field(data, key, required=required)
    if "\n" in value:
        raise vl.VaultError(f"{key} must be on one line")
    return value


def review_date(data: dict[str, Any], key: str = "review") -> str:
    value = one_line(data, key)
    if value and not DATE_RE.match(value):
        raise vl.VaultError(f"{key} must be a date AAAA-MM-JJ")
    return value


def load(vault: vl.Vault, ident: str, allowed: set[str], what: str) -> vl.Artefact:
    found = vault.by_id(ident)
    if not found:
        raise vl.VaultError(f"{ident} not found in the vault")
    if len(found) > 1:
        raise vl.VaultError(f"{ident} is used by several files: {', '.join(a.rel for a in found)}")
    art = found[0]
    if art.error:
        raise vl.VaultError(f"{art.rel}: {art.error}")
    if art.conflict_lines:
        raise vl.VaultError(
            f"{art.rel} has git conflict markers (line {art.conflict_lines[0]}): resolve the conflict first"
        )
    if art.type not in allowed:
        raise vl.VaultError(f"a {art.type} has no {what}")
    return art


def insert_block(text: str, heading: str, block: list[str], *, create: bool) -> tuple[str, int]:
    """Add `block` after the last content line of `## heading`; returns the new text and the block's first line."""
    lines = text.split("\n")
    section = vl.find_section(vl.mask(text).split("\n"), heading)
    if section is None:
        if not create:
            raise vl.VaultError(f"the file has no '## {heading}' section")
        while lines and lines[-1] == "":
            lines.pop()
        lines += ["", f"## {heading}", "", *block, ""]
        return "\n".join(lines), len(lines) - len(block)
    start, stop = section
    last = stop
    while last > start + 1 and not lines[last - 1].strip():
        last -= 1
    previous = lines[last - 1] if last > start + 1 else ""
    glue = [""] if last == start + 1 or not previous.startswith(("- ", "  ")) else []
    if block[0].startswith("### ") and glue == []:
        glue = [""]
    lines[last:last] = [*glue, *block]
    return "\n".join(lines), last + len(glue) + 1


def check_replaces(vault: vl.Vault, ref: str) -> None:
    ident, entry = vl.parse_ref(ref)
    ok = (entry is not None and entry[0] == "d") or (entry is None and ident.startswith("adr-"))
    if not ok or not vault.resolve(ref):
        raise vl.VaultError(f"Remplace {ref} points to no decision")


COUNT_RE = re.compile(r"^_\d+ décisions? remplacées?, voir l'historique\._$")


def count_line(vault: vl.Vault, art: vl.Artefact) -> str:
    n = sum(
        1
        for h in vl.history_entries(vault.root, art.id or "")
        if h.entry.kind == "decision" and h.origin == art.id and h.reason == "replaced"
    )
    return f"_{n} décision{'s' if n > 1 else ''} remplacée{'s' if n > 1 else ''}, voir l'historique._" if n else ""


def set_count_line(text: str, line: str) -> str:
    """Keep the « n décision(s) remplacée(s) » line of `## Décisions` up to date, in place once it exists."""
    lines = text.split("\n")
    masked = vl.mask(text).split("\n")
    section = vl.find_section(masked, vl.DECISIONS_HEADING)
    if section is None:
        if not line:
            return text
        text, _ = insert_block(text, vl.DECISIONS_HEADING, [line], create=True)
        return text
    at = next((i for i in range(*section) if COUNT_RE.match(masked[i])), None)
    if at is not None:
        if line:
            lines[at] = line
        else:
            del lines[at]
            if at < len(lines) and not lines[at].strip() and not lines[at - 1].strip():
                del lines[at]
        return "\n".join(lines)
    if line:
        text, _ = insert_block(text, vl.DECISIONS_HEADING, [line], create=False)
        return text
    return text


def move_entry(
    vault: vl.Vault,
    art: vl.Artefact,
    entry_id: str,
    reason: str,
    extra: list[str] | None = None,
    *,
    change: str | None = None,
) -> str:
    """Send an entry to the history, then remove it from the artefact: the history is written first, so none is lost."""
    text = vl.read_text(art.path)
    kind = "decision" if entry_id[0] == "d" else "question"
    found = vl.decisions_of(text) if kind == "decision" else vl.questions_of(text)
    entry = next((e for e in found if e.id == entry_id and not e.malformed), None)
    if entry is None:
        raise vl.VaultError(f"{art.id}#{entry_id} not found")
    lines = text.split("\n")
    block = lines[entry.line - 1 : entry.end - 1]
    if change:
        block[0] = block[0].replace(" · open · ", f" · {change} · ", 1)
    block += [f"  - {line}" for line in extra or []]
    already = any(
        h.entry.id == entry_id and h.origin == art.id and h.reason == reason
        for h in vl.history_entries(vault.root, art.id or "")
    )
    if not already:  # a retry after an interrupted move does not write the entry twice
        vl.append_history(vault.root, art.id or "", kind, art.id or "", reason, block)
    start, stop = entry.line - 1, entry.end - 1
    if start > 0 and not lines[start - 1].strip() and (stop >= len(lines) or not lines[stop].strip()):
        start -= 1
    del lines[start:stop]
    new = "\n".join(lines)
    if kind == "decision":
        new = set_count_line(new, count_line(vault, art))
    vl.write_text(art.path, new)
    return art.id or ""


def decision_text(vault: vl.Vault, ref: str) -> str:
    """The one-sentence text of the decision `<id>#d<n>`, in its artefact or in the history."""
    ident, entry = vl.parse_ref(ref)
    owner = vault.find(ident)
    found = [e for e in vl.decisions_of(vl.read_text(owner.path)) if e.id == entry] if owner else []
    if found:
        return found[0].text
    kept = vault.in_history(ident, entry or "")
    return kept.entry.text if kept else ""


def add_decision(vault: vl.Vault, art: vl.Artefact, data: dict[str, Any]) -> dict[str, Any]:
    text = one_line(data, "text", required=True)
    reason = one_line(data, "reason", required=True)
    by = one_line(data, "by", required=True)
    alternatives, replaces, review = one_line(data, "alternatives"), one_line(data, "replaces"), review_date(data)
    verdict = one_line(data, "verdict")
    if ("verdict" in data and not verdict) or (verdict and verdict not in VERDICTS):
        raise vl.VaultError("verdict must be accepted or refused")
    if verdict and art.type != "feature":
        raise vl.VaultError(f"a verdict belongs to a feature's decision, not to a {art.type}")
    tests = one_line(data, "acceptance_tests")
    if "acceptance_tests" in data and not tests:
        raise vl.VaultError("acceptance_tests must be <repository>@<commit>")
    if tests and not ACCEPTANCE_TESTS_RE.match(tests):
        raise vl.VaultError(
            "acceptance_tests must be <repository>@<commit>, a lowercase name and 7 to 40 hexadecimal characters"
        )
    if tests and not verdict:
        raise vl.VaultError("acceptance_tests goes with a verdict")
    history_only = data.get("history_only", False)
    if not isinstance(history_only, bool):
        raise vl.VaultError("history_only must be true or false")
    if replaces:
        check_replaces(vault, replaces)
    number = vault.next_number(art.id or "", "decision")
    block = [f"- **d{number}** · {today()} · {text}", f"  - Raison : {reason}"]
    if alternatives:
        block.append(f"  - Alternatives écartées : {alternatives}")
    if replaces:
        block.append(f"  - Remplace : {replaces}")
    if review:
        block.append(f"  - À revoir le : {review}")
    block.append(f"  - Décidé par : {by}")
    if verdict:
        block.append(f"  - Verdict : {VERDICTS[verdict]}")
    if tests:
        block.append(f"  - Tests d'acceptation : {tests}")
    out = {"artefact": art.id, "entry": f"d{number}", "ref": f"{art.id}#d{number}"}
    if history_only:
        rel = vl.append_history(vault.root, art.id or "", "decision", art.id or "", "kept", block)
        file, line = rel, vl.history_entries(vault.root, art.id or "")[-1].entry.line
    else:
        new, line = insert_block(art.text, vl.DECISIONS_HEADING, block, create=True)
        vl.write_text(art.path, new)
        file = art.rel
    if replaces and vl.parse_ref(replaces)[1]:  # the replaced decision leaves its artefact once the new one is written
        ident, entry = vl.parse_ref(replaces)
        owner = vault.find(ident)
        if owner is not None and any(e.id == entry for e in vl.decisions_of(vl.read_text(owner.path))):
            move_entry(vault, owner, entry or "", "replaced")
    return {**out, "file": file, "line": line}


def add_question(vault: vl.Vault, art: vl.Artefact, data: dict[str, Any]) -> dict[str, Any]:
    text = one_line(data, "text", required=True)
    by, owner = one_line(data, "by", required=True), one_line(data, "owner", required=True)
    blocking = data.get("blocking", False)
    if isinstance(blocking, str):
        blocking = blocking.strip().lower() in ("oui", "yes", "true")
    elif not isinstance(blocking, bool):
        raise vl.VaultError("blocking must be true or false")
    review = review_date(data)
    number = vault.next_number(art.id or "", "question")
    block = [
        f"- **q{number}** · {today()} · open · {text}",
        f"  - Posée par : {by}",
        f"  - Responsable : {owner}",
        f"  - Bloquante : {'oui' if blocking else 'non'}",
    ]
    if review:
        block.append(f"  - À revoir le : {review}")
    new, line = insert_block(art.text, vl.QUESTIONS_HEADING, block, create=True)
    vl.write_text(art.path, new)
    return {"artefact": art.id, "entry": f"q{number}", "ref": f"{art.id}#q{number}", "file": art.rel, "line": line}


def carry_question(vault: vl.Vault, art: vl.Artefact, qid: str, target: vl.Artefact) -> str:
    """Write the open question `qid` of `art` in `target` as a new open question; returns its number there.

    A retry finds the open question already carrying the same « Venue de » and reuses it."""
    source = next((e for e in vl.questions_of(art.text) if e.id == qid and not e.malformed), None)
    if source is None:
        raise vl.VaultError(f"{art.id}#{qid} not found")
    if not source.open:
        raise vl.VaultError(f"{art.id}#{qid} is {source.state}: only an open question changes state")
    origin = f"{art.id}#{qid}"
    for e in vl.questions_of(target.text):
        if e.open and not e.malformed and e.fields.get("Venue de") == origin:
            return e.id
    number = vault.next_number(target.id or "", "question")
    lines = art.text.split("\n")[source.line : source.end - 1]
    block = [f"- **q{number}** · {source.date} · open · {source.text}", *lines, f"  - Venue de : {origin}"]
    new, _line = insert_block(target.text, vl.QUESTIONS_HEADING, block, create=True)
    vl.write_text(target.path, new)
    return f"q{number}"


def change_question(
    vault: vl.Vault, art: vl.Artefact, qid: str, state: str, extra: list[str], reason: str
) -> dict[str, Any]:
    entry = next((e for e in vl.questions_of(art.text) if e.id == qid and not e.malformed), None)
    if entry is None:
        raise vl.VaultError(f"{art.id}#{qid} not found")
    if not entry.open:
        raise vl.VaultError(f"{art.id}#{qid} is {entry.state}: only an open question changes state")
    move_entry(vault, art, qid, reason, extra, change=state)
    rel = vl.history_path(vault.root, art.id or "").relative_to(vault.root).as_posix()
    return {"artefact": art.id, "entry": qid, "ref": f"{art.id}#{qid}", "state": state, "file": rel}


def correct_entry(vault: vl.Vault, ref: str, data: dict[str, Any]) -> dict[str, Any]:
    ident, entry_id = vl.parse_ref(ref)
    if entry_id is None or entry_id[0] not in "dq":
        raise vl.VaultError(f"{ref} is not a decision or question: use <id>#<entry>")
    art = load(vault, ident, DECISION_TYPES if entry_id[0] == "d" else QUESTION_TYPES, "decision or question")
    if art.status != "draft":
        raise vl.VaultError(
            f"{ref}: {art.id} is {art.status}, so an entry changes only by replacement: write a new one"
        )
    text = one_line(data, "text", required=True)
    found = vl.decisions_of(art.text) if entry_id[0] == "d" else vl.questions_of(art.text)
    entry = next((e for e in found if e.id == entry_id and not e.malformed), None)
    if entry is None:
        raise vl.VaultError(f"{ref} not found")
    lines = art.text.split("\n")
    old = lines[entry.line - 1 : entry.end - 1]
    vl.append_history(vault.root, art.id or "", entry.kind, art.id or "", vl.SUPERSEDED, old)
    state = f"{entry.state} · " if entry.state else ""
    lines[entry.line - 1] = f"- **{entry.id}** · {entry.date} · {state}{text}"
    vl.write_text(art.path, "\n".join(lines))
    return {"artefact": art.id, "entry": entry_id, "ref": ref, "file": art.rel, "line": entry.line}


def add_adr(vault: vl.Vault, data: dict[str, Any]) -> dict[str, Any]:
    arch = vault.find("architecture")
    if arch is None:
        raise vl.VaultError("architecture not found in the vault")
    arch = load(vault, "architecture", {"architecture"}, "decision")
    kind = one_line(data, "type") or "decision"
    if kind not in ("decision", "exception"):
        raise vl.VaultError("type must be decision or exception")
    title = one_line(data, "title", required=True)
    values = {key: one_line(data, key, required=True) for _label, key in ADR_FIELDS if key}
    exception = {key: one_line(data, key, required=kind == "exception") for key in ("scope", "risk", "review_by")}
    if kind == "decision" and any(exception.values()):
        raise vl.VaultError("scope, risk and review_by belong to an exception")
    if exception["review_by"] and not DATE_RE.match(exception["review_by"]):
        raise vl.VaultError("review_by must be a date AAAA-MM-JJ")
    replaces = one_line(data, "replaces")
    if replaces and not (replaces.startswith("adr-") and vault.resolve(replaces)):
        raise vl.VaultError(f"Remplace {replaces} points to no decision")
    number = max((int(a.id[4:]) for a in vl.adrs_of(arch.text)), default=0) + 1
    ident = f"adr-{number:03d}"
    shown = {
        "Type": kind,
        "Depuis": today(),
        "Remplace": replaces or "aucune",
        "Pas encore respectée par": one_line(data, "not_followed_by") or "aucun",
    }
    block = [f"### {ident} · {title}", ""]
    for label, key in ADR_FIELDS:
        block.append(f"- **{label} :** {values[key] if key else shown[label]}")
    if kind == "exception":
        block += [
            f"- **Portée de l'exception :** {exception['scope']}",
            f"- **Risque et parades :** {exception['risk']}",
            f"- **À revoir avant le :** {exception['review_by']}",
        ]
    new, line = insert_block(arch.text, vl.DECISIONS_HEADING, block, create=False)
    vl.write_text(arch.path, new)
    return {"artefact": "architecture", "entry": ident, "ref": ident, "file": arch.rel, "line": line}


def verdict_in_force(art: vl.Artefact) -> dict[str, Any]:
    """The latest decision of a feature that carries a `Verdict`; read-only."""
    found = [e for e in vl.decisions_of(art.text) if not e.malformed and "Verdict" in e.fields]
    if not found:
        return {"feature": art.id, "verdict": None, "acceptance_tests": None, "by": None, "date": None}
    last = found[-1]
    return {
        "feature": art.id,
        "verdict": VERDICT_VALUES.get(last.fields["Verdict"], last.fields["Verdict"]),
        "acceptance_tests": last.fields.get("Tests d'acceptation") or None,
        "by": last.fields.get("Décidé par") or None,
        "date": last.date,
    }


def declared_repositories(vault: vl.Vault) -> set[str]:
    """Every `repositories[].name` of the vault's `agf-method/config.toml`, read-only ones included."""
    path = vault.root / "agf-method" / "config.toml"
    try:
        config = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError):
        return set()
    return {r["name"] for r in config.get("repositories", []) if isinstance(r, dict) and isinstance(r.get("name"), str)}


def trace_object(data: dict[str, Any], key: str) -> dict[str, str]:
    value = data.get(key)
    if not isinstance(value, dict) or not value:
        raise vl.VaultError(f"{key} must be a non-empty object")
    if not all(isinstance(k, str) and isinstance(v, str) for k, v in value.items()):
        raise vl.VaultError(f"{key} must map names to strings")
    return value


def trace_line(vault: vl.Vault, data: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    """Validate a trace input; returns the line to write and its parsed form."""
    extra = sorted(set(data) - {"run", "versions", "stages"})
    if extra:
        raise vl.VaultError(f"unknown trace field: {', '.join(extra)} (allowed: run, versions, stages)")
    run_id = data.get("run")
    if not isinstance(run_id, str) or not TRACE_RUN_RE.match(run_id):
        raise vl.VaultError("run must be <workflow-id>/<run-id>: lowercase letters, digits and dashes, one slash")
    versions, stages = trace_object(data, "versions"), trace_object(data, "stages")
    declared = declared_repositories(vault)
    for repo, commit in versions.items():
        if repo not in declared:
            raise vl.VaultError(f"{repo} is not a repository declared in agf-method/config.toml")
        if not TRACE_COMMIT_RE.match(commit):
            raise vl.VaultError(f"the commit of {repo} must be 7 to 40 lowercase hexadecimal characters")
    for stage, result in stages.items():
        if stage not in TRACE_STAGES:
            raise vl.VaultError(f"unknown stage {stage}: allowed {', '.join(TRACE_STAGES)}")
        if result not in TRACE_RESULTS:
            raise vl.VaultError(f"unknown result {result} for {stage}: allowed {', '.join(TRACE_RESULTS)}")
    date = utc_today()
    ordered_versions = {r: versions[r] for r in sorted(versions)}
    ordered_stages = {s: stages[s] for s in TRACE_STAGES if s in stages}
    line = (
        f"- {date} · {run_id} · "
        + ", ".join(f"{r}@{c}" for r, c in ordered_versions.items())
        + " · "
        + ", ".join(f"{s} {r}" for s, r in ordered_stages.items())
    )
    return line, {"date": date, "run": run_id, "versions": ordered_versions, "stages": ordered_stages}


def trace_lines(art: vl.Artefact) -> list[dict[str, Any]]:
    lines = art.text.split("\n")
    section = vl.find_section(vl.mask(art.text).split("\n"), TRACE_HEADING)
    found: list[dict[str, Any]] = []
    for text in lines[section[0] + 1 : section[1]] if section else []:
        match = TRACE_LINE_RE.match(text)
        if not match:
            continue
        date, run_id, versions, stages = match.groups()
        found.append(
            {
                "date": date,
                "run": run_id,
                "versions": dict(v.split("@", 1) for v in versions.split(", ")),
                "stages": dict(s.split(" ", 1) for s in stages.split(", ")),
            }
        )
    return found


def trace(vault: vl.Vault, art: vl.Artefact, data: dict[str, Any] | None) -> dict[str, Any]:
    if data is None:
        return {"story": art.id, "lines": trace_lines(art)}
    line, parsed = trace_line(vault, data)
    new, _at = insert_block(art.text, TRACE_HEADING, [line], create=True)
    vl.write_text(art.path, new)
    return {"story": art.id, "line": line, "date": parsed["date"]}


def run(args: argparse.Namespace) -> dict[str, Any]:
    root = Path(args.vault) if args.vault else vl.find_vault(Path.cwd())
    if root is None or not (root / "agf-method").is_dir():
        raise vl.VaultError("no agf-method/ folder found above the working directory: run agf-setup first")
    vault = vl.Vault(root)
    if args.command == "verdict":
        return verdict_in_force(load(vault, args.artefact, {"feature"}, "verdict"))
    if args.command == "trace":
        art = load(vault, args.artefact, {"story"}, "trace")
        return trace(vault, art, vl.read_json_input() if args.input else None)
    if args.command == "adr":
        return add_adr(vault, vl.read_json_input())
    if args.command == "correct":
        return correct_entry(vault, args.ref, vl.read_json_input())
    if args.command == "decision":
        target = vault.find(args.artefact)
        if target is not None and target.type == "architecture":
            raise vl.VaultError("the architecture's decisions are written with the adr command")
        art = load(vault, args.artefact, DECISION_TYPES, "Décisions section")
        return add_decision(vault, art, vl.read_json_input())
    art = load(vault, args.artefact, QUESTION_TYPES, "Questions ouvertes section")
    if args.command == "question":
        return add_question(vault, art, vl.read_json_input())
    if args.command == "answer":
        _ident, entry = vl.parse_ref(args.decision)
        if entry is None or entry[0] != "d" or not vault.resolve(args.decision):
            raise vl.VaultError(f"Réponse {args.decision} points to no decision")
        extra = [f"Réponse : {args.decision}", f"Texte de la réponse : {decision_text(vault, args.decision)}"]
        return change_question(vault, art, args.question, "answered", extra, "answered")
    if args.command == "drop":
        reason = one_line(vl.read_json_input(), "reason", required=True)
        return change_question(vault, art, args.question, "dropped", [f"Raison : {reason}"], "dropped")
    if vault.find(args.to) is None or args.to == args.artefact:
        raise vl.VaultError(f"Déplacée vers {args.to} points to no other artefact")
    target = load(vault, args.to, QUESTION_TYPES, "Questions ouvertes section")
    moved = carry_question(vault, art, args.question, target)
    return change_question(vault, art, args.question, "moved", [f"Déplacée vers : {args.to}#{moved}"], "moved")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", help="racine du vault (par défaut : le dossier courant et ses parents)")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("decision", "question"):
        command = sub.add_parser(name)
        command.add_argument("artefact")
        command.add_argument("--input", required=True, choices=["-"])
    correct = sub.add_parser("correct")
    correct.add_argument("ref")
    correct.add_argument("--input", required=True, choices=["-"])
    answer = sub.add_parser("answer")
    answer.add_argument("artefact")
    answer.add_argument("question")
    answer.add_argument("--decision", required=True)
    drop = sub.add_parser("drop")
    drop.add_argument("artefact")
    drop.add_argument("question")
    drop.add_argument("--input", required=True, choices=["-"])
    move = sub.add_parser("move")
    move.add_argument("artefact")
    move.add_argument("question")
    move.add_argument("--to", required=True)
    verdict = sub.add_parser("verdict")
    verdict.add_argument("artefact")
    trace_cmd = sub.add_parser("trace")
    trace_cmd.add_argument("artefact")
    trace_cmd.add_argument("--input", choices=["-"])
    adr = sub.add_parser("adr")
    adr.add_argument("--input", required=True, choices=["-"])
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
