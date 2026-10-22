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
  next <artefact> d|q                 lecture seule : {artefact, entry, ref} de la prochaine décision (d) ou question (q), sans rien écrire
  correct <id>#<entrée> --input -     {text?, owner?, review?, by?} : corrige l'entrée (en vigueur, ou déjà sortie vers l'historique) ; l'ancien texte va à l'historique, « corrected » ;
                                      le texte change tant que l'artefact est `draft`, ou seulement par ses identifiants sinon ; `owner` (question) et `review` changent toujours ;
                                      `quoted` liste les lignes qui citent l'ancien texte (12 caractères au moins)
  answer <artefact> q<n> --decision <id>#d<n>|adr-<nnn> [--by <rôle>]
                                      la question est « answered » et passe à l'historique, avec « Réponse » et « Texte de la réponse » (le texte de la décision,
                                      ou le titre d'un adr `accepted`) ; une même décision peut répondre à plusieurs questions (un appel par question)
  answer <artefact> q<n> --decision <id>#d<n>|adr-<nnn> --partial
                                      la réponse ne couvre qu'une part : la question reste `open` dans l'artefact et gagne « Réponse partielle : <réf>[, <réf>…] »
                                      (un adr ou une décision de plus s'ajoute à la liste) ; la sortie rend `state: "partial"` ; la question se ferme par un `answer` sans --partial
  drop <artefact> q<n>... --input -   {reason, by?} : chaque question nommée est « dropped » et passe à l'historique (une raison pour toutes ; `by` s'écrit « Fermée par »)
  move <artefact> q<n> --to <id> [--by <rôle>]  la question est écrite dans <id> en nouvelle question ouverte q<m> (« Venue de : <artefact>#q<n> »),
                                      puis « moved » (« Déplacée vers : <id>#q<m> ») et passe à l'historique
  list <artefact>                     lecture seule : {version, artefact, decisions, questions}, chaque entrée en vigueur ou dans l'historique avec son texte, ses champs,
                                      son état (question), son fichier et sa ligne, `location` (`artefact` ou `history`), et pour l'historique `origin` et `reason`
  verdict <ftr-id>                    lecture seule : {feature, verdict, acceptance_tests, by, date} de la dernière décision de la feature qui porte un `Verdict`,
                                      `verdict: null` quand elle n'en a aucune
  trace <sty-id> --input -            {run, versions, stages} : ajoute une ligne à la section `## Trace` d'une story (la crée si elle manque) et l'imprime,
                                      avec la date UTC du jour (jamais passée en entrée)
  trace <sty-id>                      lecture seule : {story, lines: [{date, run, versions, stages}]}, du plus ancien au plus récent, `[]` sans section

`decision` et `question` prennent aussi un tableau JSON d'objets : un lot, écrit dans l'ordre, qui rend `{"results": [...]}` (un résultat par objet) ;
un objet refusé annule tout le lot (rien n'est écrit). `drop` avec plusieurs questions rend aussi `{"results": [...]}`.
Chaque écriture prend un verrou sur le vault (`agf-method/cache/vault.lock`, périmé après 30 s) : deux écrivains ne se mélangent pas.

`verdict` (`accepted` ou `refused`, le fichier écrit `acceptée` ou `refusée`) n'est admis que sur la décision d'une feature ; le dernier en vigueur fait foi.
`acceptance_tests` (`<repository>@<commit>`, commit de 7 à 40 caractères hexadécimaux) nomme le commit accepté du repository de tests d'acceptation ; il n'est admis qu'avec `verdict`, et rien ne vérifie que le repository ou le commit existent.
Une décision écrite avec `replaces` envoie la décision remplacée à l'historique ; `history_only: true` écrit la décision à l'historique seul.
L'historique est `product-delivery/history/<artefact>.md` : l'entrée y est écrite avant de quitter l'artefact, donc aucune n'est perdue.
Chaque entrée y suit sa ligne `Origine : <artefact> · <raison> · <date du déplacement> · <rôle> · r<n>` (`-` quand le rôle ou la date est inconnu) :
le rôle est le `by` de la décision, de la fermeture ou de la correction (`--by` pour `answer` et `move`), et `r<n>` compte les écritures de cet identifiant dans le fichier,
donc `<fichier>#<entrée>@r<n>` est unique. Une décision remplacée y porte `Remplacée par : <id>#d<n>`.
L'artefact ne garde que ce qui est en vigueur, et « n décision(s) remplacée(s), voir l'historique » sous `## Décisions`.

<artefact> est un identifiant (ftr-002, sc-006, prd, architecture…).
Un adr n'a ni décisions ni questions : il est lui-même la décision, écrite depuis son template après `ids.py next adr` puis acceptée par `transition.py` ;
une question sur lui se pose dans l'architecture (`architecture#q<n>`), et le verdict de la revue sur lui s'y enregistre en décision (`architecture#d<n>`, qui nomme l'adr et le verdict, D111). Un écran (`sc-<nnn>`) prend décisions et questions comme les autres types (D111).
Refuse un fichier qui contient des marqueurs de conflit, et un « Remplace » ou une « Réponse » qui ne pointe sur rien.
Le vault est le plus proche dossier, depuis le dossier courant, qui contient agf-method/ (option --vault pour le forcer).
Chaque appel imprime un objet JSON ; code de sortie 0, 1 (entrée invalide) ou 2 (usage).
Les commandes en lecture seule (`list`, `next`, `verdict`, `trace` sans `--input`) ajoutent `"version": 1` à leur objet : une clé s'ajoute à une forme, jamais ne se renomme ni ne disparaît.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import vault as vl

sys.dont_write_bytecode = True

DECISION_TYPES = {
    "feature",
    "prd",
    "architecture",
    "capability",
    "requirement",
    "kpi",
    "opportunity",
    "journey",
    "design",
    "experience",
    "screen",
    "product-glossary",
    "story",
    "spike",
    "bug",
}
QUESTION_TYPES = {
    "opportunity",
    "feature",
    "prd",
    "architecture",
    "design",
    "experience",
    "screen",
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
READ_ONLY = ("verdict", "list")
JSON_VERSION = 1
# The JSON keys of each command (required, optional): `--help` prints them and any other key is refused, so a misspelt
# key (`texte`, `owner` on a decision) fails at once instead of being dropped.
KEYS: dict[str, tuple[tuple[str, ...], tuple[str, ...]]] = {
    "decision": (
        ("text", "reason", "by"),
        ("alternatives", "replaces", "review", "verdict", "acceptance_tests", "history_only"),
    ),
    "question": (("text", "by", "owner"), ("blocking", "review")),
    "correct": ((), ("text", "owner", "review", "by")),
    "drop": (("reason",), ("by",)),
    "trace": (("run", "versions", "stages"), ()),
}
# The two sections only this script creates, in the order it lays them out (the templates follow it, G-138).
SECTION_ORDER = (vl.DECISIONS_HEADING, vl.QUESTIONS_HEADING)
TRACE_HEADING = "Trace"
TRACE_STAGES = ("build", "unit", "contract", "accessibility", "acceptance")
TRACE_RESULTS = ("passed", "failed", "error", "skipped")
TRACE_RUN_RE = re.compile(r"^[a-z0-9-]+(/[a-z0-9-]+)?$")
TRACE_COMMIT_RE = re.compile(r"^[0-9a-f]{7,40}$")
TRACE_LINE_RE = re.compile(r"^- (\d{4}-\d{2}-\d{2}) · (\S+) · (.+?) · (.+)$")


def today() -> str:
    return datetime.now().astimezone().date().isoformat()


def utc_today() -> str:
    return datetime.now(timezone.utc).date().isoformat()


def check_keys(command: str, data: dict[str, Any]) -> None:
    vl.check_keys(command, data, *KEYS[command])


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


def prepare_section(text: str, heading: str) -> str:
    """Make `## heading` ready for its first entry (G-138).

    Refuses a bullet that is no numbered entry (the numbering would sit after a line the scripts cannot read) and drops
    a lone prose line in a section with no entry (« Aucune décision. »), which the first entry replaces."""
    lines = text.split("\n")
    masked = vl.mask(text).split("\n")
    section = vl.find_section(masked, heading)
    if section is None:
        return text
    start, stop = section
    body = [i for i in range(start + 1, stop) if masked[i].strip()]
    for i in body:
        if masked[i].startswith("- ") and not vl.ENTRY_MALFORMED_RE.match(masked[i]):
            raise vl.VaultError(
                f"'## {heading}' holds a line that is no entry (line {i + 1}): entries are written by entries.py, "
                "so remove it or rewrite it as an entry before adding one"
            )
    only = [i for i in body if not masked[i].startswith("- **")]
    if len(only) == 1 and len(body) == 1 and not COUNT_RE.match(masked[only[0]]):
        del lines[only[0]]
        if only[0] < len(lines) and not lines[only[0]].strip() and not lines[only[0] - 1].strip():
            del lines[only[0]]
        return "\n".join(lines)
    return text


def insert_block(text: str, heading: str, block: list[str], *, create: bool) -> tuple[str, int]:
    """Add `block` after the last content line of `## heading`; returns the new text and the block's first line.

    A missing « Décisions » or « Questions ouvertes » is created in that order, before the other one if it exists."""
    if heading in SECTION_ORDER and not COUNT_RE.match(block[0]):  # the count line is no entry
        text = prepare_section(text, heading)
    lines = text.split("\n")
    masked = vl.mask(text).split("\n")
    section = vl.find_section(masked, heading)
    if section is None:
        if not create:
            raise vl.VaultError(f"the file has no '## {heading}' section")
        later = vl.find_section(masked, SECTION_ORDER[1]) if heading == SECTION_ORDER[0] else None
        if later is not None:
            at = later[0]
            glue = [] if at == 0 or not lines[at - 1].strip() else [""]
            lines[at:at] = [*glue, f"## {heading}", "", *block, ""]
            return "\n".join(lines), at + len(glue) + 3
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
    by: str = "",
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
        vl.append_history(vault.root, art.id or "", kind, art.id or "", reason, block, date=today(), by=by)
    start, stop = entry.line - 1, entry.end - 1
    if start > 0 and not lines[start - 1].strip() and (stop >= len(lines) or not lines[stop].strip()):
        start -= 1
    del lines[start:stop]
    new = "\n".join(lines)
    if kind == "decision":
        new = set_count_line(new, count_line(vault, art))
    vl.write_text(art.path, new)
    return art.id or ""


def answer_partly(vault: vl.Vault, art: vl.Artefact, qid: str, ref: str) -> dict[str, Any]:
    """Record `ref` as a partial answer on the open question, which stays open: its remainder is still to be answered (G-142)."""
    answer_text(vault, ref)  # the reference must point to a decision or an accepted adr
    text = vl.read_text(art.path)
    entry = next((e for e in vl.questions_of(text) if e.id == qid and not e.malformed), None)
    if entry is None:
        raise vl.VaultError(f"{art.id}#{qid} not found")
    if not entry.open:
        raise vl.VaultError(f"{art.id}#{qid} is {entry.state}: only an open question changes state")
    refs = [r for r in entry.fields.get(PARTIAL_FIELD, "").split(", ") if r]
    if ref not in refs:
        refs.append(ref)
    lines = text.split("\n")
    block = set_field(lines[entry.line - 1 : entry.end - 1], PARTIAL_FIELD, ", ".join(refs))
    lines[entry.line - 1 : entry.end - 1] = block
    vl.write_text(art.path, "\n".join(lines))
    return {
        "artefact": art.id,
        "entry": qid,
        "ref": f"{art.id}#{qid}",
        "state": "partial",
        "file": art.rel,
        "partial": refs,
    }


def decision_text(vault: vl.Vault, ref: str) -> str:
    """The one-sentence text of the decision `<id>#d<n>`, in its artefact or in the history."""
    ident, entry = vl.parse_ref(ref)
    owner = vault.find(ident)
    found = [e for e in vl.decisions_of(vl.read_text(owner.path)) if e.id == entry] if owner else []
    if found:
        return found[0].text
    kept = vault.in_history(ident, entry or "")
    return kept.entry.text if kept else ""


def answer_text(vault: vl.Vault, ref: str) -> str:
    """The text an answer carries: the decision `<id>#d<n>`'s, or the title of an accepted adr (`adr-<nnn>`, G-201)."""
    ident, entry = vl.parse_ref(ref)
    if entry is None and ident.startswith("adr-"):
        adr = vault.find(ident)
        if adr is None or adr.type != "adr":
            raise vl.VaultError(f"Réponse {ref} points to no adr file of the vault")
        if adr.status != "accepted":
            raise vl.VaultError(f"Réponse {ref}: the adr is {adr.status}, only an accepted adr answers a question")
        return adr.title
    if entry is None or entry[0] != "d" or not vault.resolve(ref):
        raise vl.VaultError(f"Réponse {ref} points to no decision")
    return decision_text(vault, ref)


def add_decision(vault: vl.Vault, art: vl.Artefact, data: dict[str, Any]) -> dict[str, Any]:
    check_keys("decision", data)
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
        rel = vl.append_history(vault.root, art.id or "", "decision", art.id or "", "kept", block, date=today(), by=by)
        file, line = rel, vl.history_entries(vault.root, art.id or "")[-1].entry.line
    else:
        new, line = insert_block(art.text, vl.DECISIONS_HEADING, block, create=True)
        vl.write_text(art.path, new)
        file = art.rel
    if replaces and vl.parse_ref(replaces)[1]:  # the replaced decision leaves its artefact once the new one is written
        ident, entry = vl.parse_ref(replaces)
        owner = vault.find(ident)
        if owner is not None and any(e.id == entry for e in vl.decisions_of(vl.read_text(owner.path))):
            move_entry(vault, owner, entry or "", "replaced", [f"Remplacée par : {out['ref']}"], by=by)
    return {**out, "file": file, "line": line}


def add_question(vault: vl.Vault, art: vl.Artefact, data: dict[str, Any]) -> dict[str, Any]:
    check_keys("question", data)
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
    vault: vl.Vault, art: vl.Artefact, qid: str, state: str, extra: list[str], reason: str, by: str = ""
) -> dict[str, Any]:
    entry = next((e for e in vl.questions_of(art.text) if e.id == qid and not e.malformed), None)
    if entry is None:
        raise vl.VaultError(f"{art.id}#{qid} not found")
    if not entry.open:
        raise vl.VaultError(f"{art.id}#{qid} is {entry.state}: only an open question changes state")
    move_entry(vault, art, qid, reason, extra, change=state, by=by)
    rel = vl.history_path(vault.root, art.id or "").relative_to(vault.root).as_posix()
    return {"artefact": art.id, "entry": qid, "ref": f"{art.id}#{qid}", "state": state, "file": rel}


PARTIAL_FIELD = "Réponse partielle"
QUOTE_MIN = 12  # a shorter wording would match almost any line


def without_ids(text: str) -> str:
    """The text with every link replaced by a mark: two wordings that differ only in IDs give the same result."""
    return vl.LINK_RE.sub("<id>", text)


def set_field(block: list[str], name: str, value: str) -> list[str]:
    """The entry block with the field `name` set: replaced in place, else added before `Décidé par`, else last."""
    line = f"  - {name} : {value}"
    for i, text in enumerate(block):
        match = vl.ENTRY_FIELD_RE.match(text)
        if match and match.group(1) == name:
            return [*block[:i], line, *block[i + 1 :]]
    at = next((i for i, t in enumerate(block) if t.startswith("  - Décidé par :")), len(block))
    return [*block[:at], line, *block[at:]]


def quoting(vault: vl.Vault, wording: str, skip: tuple[str, int]) -> list[dict[str, Any]]:
    """Where else the wording of a corrected entry is quoted: `{file, line}` of each line holding it."""
    if len(wording) < QUOTE_MIN:
        return []
    files = [(a.rel, a.text) for a in vault.artefacts]
    files += [
        (
            vl.history_path(vault.root, n).relative_to(vault.root).as_posix(),
            vl.read_text(vl.history_path(vault.root, n)),
        )
        for n in vl.history_names(vault.root)
    ]
    found = []
    for rel, text in files:
        for number, line in enumerate(text.split("\n"), 1):
            if wording in line and (rel, number) != skip:
                found.append({"file": rel, "line": number})
    return found


def correct_entry(vault: vl.Vault, ref: str, data: dict[str, Any]) -> dict[str, Any]:
    ident, entry_id = vl.parse_ref(ref)
    if entry_id is None or entry_id[0] not in "dq":
        raise vl.VaultError(f"{ref} is not a decision or question: use <id>#<entry>")
    art = load(vault, ident, DECISION_TYPES if entry_id[0] == "d" else QUESTION_TYPES, "decision or question")
    check_keys("correct", data)
    text, owner, review = one_line(data, "text"), one_line(data, "owner"), review_date(data)
    by = one_line(data, "by")
    if not (text or owner or review):
        raise vl.VaultError("correct needs text, owner or review")
    if owner and entry_id[0] != "q":
        raise vl.VaultError("owner belongs to a question: a decision has a « Décidé par »")
    kept = None
    found = vl.decisions_of(art.text) if entry_id[0] == "d" else vl.questions_of(art.text)
    entry = next((e for e in found if e.id == entry_id and not e.malformed), None)
    if entry is None:  # an entry that left the artefact is corrected where it now is: its history
        kept = vault.in_history(ident, entry_id)
        if kept is None:
            raise vl.VaultError(f"{ref} not found")
        entry = kept.entry
    path = vl.history_path(vault.root, ident) if kept else art.path
    rel = path.relative_to(vault.root).as_posix()
    source = vl.read_text(path)
    old_block = source.split("\n")[entry.line - 1 : entry.end - 1]
    if text and text != entry.text and art.status != "draft" and without_ids(text) != without_ids(entry.text):
        raise vl.VaultError(
            f"{ref}: {art.id} is {art.status}, so an entry's wording changes only by replacement: write a new one "
            "(only its IDs may change here)"
        )
    quoted = quoting(vault, entry.text, (rel, entry.line)) if text and text != entry.text else []
    vl.append_history(vault.root, ident, entry.kind, ident, vl.SUPERSEDED, old_block, date=today(), by=by)
    if kept:  # the history grew: find the entry again before changing it
        entry = vault.in_history(ident, entry_id).entry  # type: ignore[union-attr]
        source = vl.read_text(path)
    lines = source.split("\n")
    block = lines[entry.line - 1 : entry.end - 1]
    if text:
        state = f"{entry.state} · " if entry.state else ""
        block[0] = f"- **{entry.id}** · {entry.date} · {state}{text}"
    if owner:
        block = set_field(block, "Responsable", owner)
    if review:
        block = set_field(block, "À revoir le", review)
    lines[entry.line - 1 : entry.end - 1] = block
    vl.write_text(path, "\n".join(lines))
    return {"artefact": art.id, "entry": entry_id, "ref": ref, "file": rel, "line": entry.line, "quoted": quoted}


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
        "by": last.author,
        "date": last.date,
    }


def entry_item(entry: vl.Entry, ident: str, file: str, location: str, origin: str, reason: str) -> dict[str, Any]:
    return {
        "id": entry.id,
        "ref": f"{ident}#{entry.id}",
        "date": entry.date,
        "state": entry.state,
        "text": entry.text,
        "fields": entry.fields,
        "file": file,
        "line": entry.line,
        "location": location,
        "origin": origin,
        "reason": reason,
        "malformed": entry.malformed,
    }


def list_entries(vault: vl.Vault, art: vl.Artefact) -> dict[str, Any]:
    """The decisions and questions of an artefact, in force and in its history, as the file writes them; read-only."""
    out: dict[str, list[dict[str, Any]]] = {"decisions": [], "questions": []}
    for entry in vl.decisions_of(art.text) + vl.questions_of(art.text):
        out[f"{entry.kind}s"].append(entry_item(entry, art.id or "", art.rel, "artefact", "", ""))
    for kept in vl.history_entries(vault.root, art.id or ""):
        out[f"{kept.entry.kind}s"].append(
            entry_item(kept.entry, art.id or "", kept.file, "history", kept.origin, kept.reason)
        )
    return {"artefact": art.id, **out}


def declared_repositories(vault: vl.Vault) -> set[str]:
    """Every `repositories[].name` of the vault's `agf-method/config.toml`, read-only ones included."""
    return {r["name"] for r in vault.declared_repositories()}


def trace_object(data: dict[str, Any], key: str) -> dict[str, str]:
    value = data.get(key)
    if not isinstance(value, dict) or not value:
        raise vl.VaultError(f"{key} must be a non-empty object")
    if not all(isinstance(k, str) and isinstance(v, str) for k, v in value.items()):
        raise vl.VaultError(f"{key} must map names to strings")
    return value


def trace_line(vault: vl.Vault, data: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    """Validate a trace input; returns the line to write and its parsed form."""
    extra = sorted(set(data) - set(KEYS["trace"][0]))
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


def next_entry(vault: vl.Vault, ident: str, kind: str) -> dict[str, Any]:
    """The ID the next decision (`d`) or question (`q`) of an artefact will take; writes nothing."""
    load(
        vault,
        ident,
        DECISION_TYPES if kind == "d" else QUESTION_TYPES,
        "Décisions section" if kind == "d" else "Questions ouvertes section",
    )
    number = vault.next_number(ident, "decision" if kind == "d" else "question")
    return {"artefact": ident, "entry": f"{kind}{number}", "ref": f"{ident}#{kind}{number}"}


def execute(root: Path, args: argparse.Namespace, data: dict[str, Any] | None, question: str | None) -> dict[str, Any]:
    """One call on a vault read afresh, so a call of a batch sees what the previous one wrote."""
    vault = vl.Vault(root)
    if args.command == "list":
        return list_entries(vault, load(vault, args.artefact, DECISION_TYPES | QUESTION_TYPES, "decision or question"))
    if args.command == "verdict":
        return verdict_in_force(load(vault, args.artefact, {"feature"}, "verdict"))
    if args.command == "trace":
        return trace(vault, load(vault, args.artefact, {"story"}, "trace"), data)
    if args.command == "correct":
        return correct_entry(vault, args.ref, data or {})
    if args.command == "decision":
        return add_decision(vault, load(vault, args.artefact, DECISION_TYPES, "Décisions section"), data or {})
    art = load(vault, args.artefact, QUESTION_TYPES, "Questions ouvertes section")
    if args.command == "question":
        return add_question(vault, art, data or {})
    if args.command == "answer":
        if args.partial:
            return answer_partly(vault, art, args.question, args.decision)
        extra = [f"Réponse : {args.decision}", f"Texte de la réponse : {answer_text(vault, args.decision)}"]
        return change_question(vault, art, args.question, "answered", extra, "answered", args.by)
    if args.command == "drop":
        check_keys("drop", data or {})
        reason, by = one_line(data or {}, "reason", required=True), one_line(data or {}, "by")
        extra = [f"Raison : {reason}", *([f"Fermée par : {by}"] if by else [])]
        return change_question(vault, art, question or "", "dropped", extra, "dropped", by)
    if vault.find(args.to) is None or args.to == args.artefact:
        raise vl.VaultError(f"Déplacée vers {args.to} points to no other artefact")
    target = load(vault, args.to, QUESTION_TYPES, "Questions ouvertes section")
    moved = carry_question(vault, art, args.question, target)
    return change_question(vault, art, args.question, "moved", [f"Déplacée vers : {args.to}#{moved}"], "moved", args.by)


def is_read(args: argparse.Namespace) -> bool:
    """A command that writes nothing: it takes no lock and its JSON answer carries the shape's `version`."""
    return args.command in READ_ONLY or args.command == "next" or (args.command == "trace" and not args.input)


def run(args: argparse.Namespace) -> dict[str, Any]:
    root = Path(args.vault) if args.vault else vl.find_vault(Path.cwd())
    if root is None or not (root / "agf-method").is_dir():
        raise vl.VaultError("no agf-method/ folder found above the working directory: run agf-setup first")
    if args.command == "next":
        return next_entry(vl.Vault(root), args.artefact, args.kind)
    many = False
    if args.command in ("decision", "question"):  # an array is a batch
        items, many = vl.read_json_batch(args.input)
        calls: list[tuple[dict[str, Any] | None, str | None]] = [(item, None) for item in items]
    elif args.command == "drop":
        data = vl.read_json_input(args.input)
        many = len(args.question) > 1
        calls = [(data, q) for q in args.question]
    elif args.command == "correct" or (args.command == "trace" and args.input):
        calls = [(vl.read_json_input(args.input), None)]
    else:
        calls = [(None, None)]

    def go() -> dict[str, Any]:
        if not many:
            return execute(root, args, *calls[0])
        with vl.transaction():  # all or nothing: a refused item undoes the ones written before it
            return {"results": [execute(root, args, data, question) for data, question in calls]}

    if is_read(args):
        return go()
    with vl.vault_lock(root):
        return go()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", help="racine du vault (par défaut : le dossier courant et ses parents)")
    sub = parser.add_subparsers(dest="command", required=True)
    add_parser = sub.add_parser

    def keyed(name: str, **kwargs: Any) -> argparse.ArgumentParser:
        """A subparser whose `--help` ends with the JSON keys it accepts."""
        required, optional = KEYS[name]
        epilog = f"JSON keys on --input -: {vl.keys_summary(required, optional)}"
        return add_parser(name, epilog=epilog, formatter_class=argparse.RawDescriptionHelpFormatter, **kwargs)

    for name in ("decision", "question"):
        command = keyed(name)
        command.add_argument("artefact")
        command.add_argument("--input", required=True, help=vl.INPUT_HELP)
    correct = keyed("correct")
    correct.add_argument("ref")
    correct.add_argument("--input", required=True, help=vl.INPUT_HELP)
    answer = sub.add_parser("answer")
    answer.add_argument("artefact")
    answer.add_argument("question")
    answer.add_argument("--decision", required=True)
    answer.add_argument(
        "--partial", action="store_true", help="la réponse n'en couvre qu'une part : la question reste ouverte"
    )
    answer.add_argument("--by", default="", help="le rôle qui répond, écrit dans la ligne Origine de l'historique")
    drop = keyed("drop")
    drop.add_argument("artefact")
    drop.add_argument("question", nargs="+")
    drop.add_argument("--input", required=True, help=vl.INPUT_HELP)
    move = sub.add_parser("move")
    move.add_argument("artefact")
    move.add_argument("question")
    move.add_argument("--to", required=True)
    move.add_argument("--by", default="", help="le rôle qui déplace, écrit dans la ligne Origine de l'historique")
    following = sub.add_parser("next")
    following.add_argument("artefact")
    following.add_argument("kind", choices=["d", "q"])
    verdict = sub.add_parser("verdict")
    verdict.add_argument("artefact")
    sub.add_parser("list").add_argument("artefact")
    trace_cmd = keyed("trace")
    trace_cmd.add_argument("artefact")
    trace_cmd.add_argument("--input", help=vl.INPUT_HELP)
    return parser


def main(argv: list[str] | None = None) -> int:
    vl.configure_stdout()
    args = build_parser().parse_args(argv)
    try:
        result, code = run(args), 0
        if is_read(args):  # a key is added to a shape, never renamed or removed
            result = {"version": JSON_VERSION, **result}
    except vl.VaultError as error:
        result, code = {"error": str(error)}, 1
    print(json.dumps(result, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
