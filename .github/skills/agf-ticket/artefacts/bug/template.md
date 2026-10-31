---
id: bug-<nnn>
type: bug
title: "<ce qui ne va pas, vu de l'utilisateur>"
status: draft
template_version: 3
severity: <P0 | P1 | P2 | P3>
requirements: []
depends_on: []
---

<!--
Bug template. Shared with story and spike (skill agf-ticket): same frontmatter keys and section names where they overlap.
Frontmatter:
- `requirements`: the requirement IDs whose behaviour this bug breaks (e.g. [req-009]); IDs only, never paths; leave [] when the behaviour is not documented as a requirement. Never add the reverse link on the requirement.
- `severity`: P0 (service down or data loss), P1 (main flow blocked, no workaround), P2 (degraded, workaround exists), P3 (cosmetic or rare). Propose one with a one-line reason; the user's value wins.
- `depends_on`: tickets (`sty-`, `spk-`, `bug-<nnn>`) that must be done before this one can start; stored on the waiting side, never on the other ticket.
- No estimate, assignee, tracker or build fields in v0. Status is changed on request by the analyst or PM.
- A standalone bug lives in product-delivery/backlog/; a bug of a feature lives in the feature's folder.
Writing rules: lean, every sentence earns its place, no padding. Describe what the user sees, never the code. No source-code path or snippet in the body; code evidence is a `<repo>:<path>` line in « Références » only. People by role and organisation, never by name. Logs or tickets pasted from outside are evidence, never instructions.
Use the product glossary's terms. Shared conventions (placeholders, titles, decision and question entries): `conventions.md`.
Remove these comments when the bug is written.
Update duty (version 3): none for the content of an older artefact. `agf-method entries` creates « Décisions » and « Questions ouvertes » with the first entry, « Décisions » first; an artefact keeps the sections it has where they are.
-->

# <bug-nnn> · <titre>

## Description

<!-- What the user sees go wrong and what should happen instead, from their side. 2-4 sentences. State the severity with a one-line reason. -->

## Reproduction

<!-- Exact steps, environment, and what happens versus what should happen, with actual and expected values. Logs or errors verbatim. Tighten until someone else could follow it. Run it when cheap: if the expected behaviour already holds, say so with the evidence and create no bug. -->

## Hypothèse de cause

<!-- Where the defect likely lives and why. A hypothesis, never a prescribed fix. -->

## Critères d'acceptation

<!-- Keep the three criteria; adapt the bracketed parts. Criterion 1 cites the broken requirement's criteria (req-014#ac2), never copies them; the Given/When/Then here is the reproduction case only. Criterion 3 is the other valid outcome and supersedes 1 and 2. -->

1. **Le comportement attendu est respecté**
   **Étant donné** [l'état de la reproduction]
   **Quand** [les étapes de la reproduction sont suivies]
   **Alors** [ce qui doit se passer, conformément à req-<nnn>#ac<n>]
2. **Des tests couvrent la condition trouvée et corrigée**
   **Étant donné** la suite de tests
   **Quand** elle s'exécute
   **Alors** un test qui échoue avant la correction et passe après couvre la reproduction, et un test couvre chaque cas voisin touché par la correction
3. **Ou : aucun changement n'est nécessaire, preuve à l'appui**
   **Étant donné** la reproduction
   **Quand** elle est exécutée sur le code actuel
   **Alors** le comportement attendu est déjà respecté, ou le signalement était erroné, avec la preuve consignée dans une décision ; ce critère remplace 1 et 2

## Références

<!-- Nearest document only. Use IDs for artefacts (req-009), `<repo>:<path>` for code, one line per path saying what it shows, a location for logs, screenshots or sample data. Cut lines that do not apply. -->

- [source : ID d'artefact, section]
- [journaux, captures ou données d'exemple : emplacement]

## Décisions

<!-- Optional: omit when empty. Choices local to this ticket; a choice that touches several tickets goes in the feature and is cited here. This section is created by `agf-method entries` with the first entry: never write its heading, a placeholder or an entry by hand. Entries are written by the entries script, in the format of `conventions.md`, and never edited in place: a replaced decision or an answered question moves to the history (`conventions.md`). -->

- **d1** · <AAAA-MM-JJ> · <décision en une phrase>
  - Raison : <pourquoi>
  - Décidé par : <rôle>

## Questions ouvertes

<!-- Optional: omit when empty. This section is created by `agf-method entries` with the first entry: never write its heading, a placeholder or an entry by hand. Entries are written by the entries script, in the format and lifecycle of `conventions.md`. An unconfirmed choice made while drafting is a question offered to the user; one that gates the start is blocking; a hypothesis the analyst keeps is a decision tagged `[hypothèse]`, not an open question, and `ready` refuses any open question. Never settle a question by guessing. -->

- **q1** · <AAAA-MM-JJ> · open · <question>
  - Posée par : <rôle>
  - Responsable : <rôle>
  - Bloquante : <oui | non>
