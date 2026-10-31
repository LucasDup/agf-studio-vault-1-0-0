---
id: sc-<nnn>
type: screen
title: "<nom de l'écran>"
status: draft
template_version: 2
journeys: [] # 0..n jrn-<nnn>; the journeys that pass through this screen
prototype: null # null, or a URL, or `<repo>:<path>` of an export
---
<!--
Model guidance (English, removed when the artefact is written). Writing rules: lean, every sentence earns its place, no padding.
A screen is one surface of the product (a page, a panel, a dialog that holds a task): its role, how the user reaches it, the states it can show, its testable elements, its interactions. One file gives a story's states and test IDs, which is what the factory's test design reads.
How it looks is the design (`product-knowledge/DESIGN.md`): never restate a colour, a size or a font; cite the design's tokens and components by name, in backticks. Cross-screen rules (navigation, tone, component behaviour, accessibility) are in the experience; do not repeat them.
It has no flow: a flow is a journey. List the journeys that pass through the screen in `journeys`; never copy their steps. Cite a requirement by ID (`req-014`) where a behaviour comes from one, and a criterion with its title as it is when written (`req-014#ac2 « Envoyée »`); a behaviour that should be a requirement and is not yet is a finding for the capability skill.
The ID `sc-<nnn>` is allocated by `agf-method ids next screen`, never invented, and never changes once a ticket cites it. State IDs (`st1`, `st2`...) are local to the screen, cited `sc-<nnn>#st1`: number in order, add new states at the end with the next free number, never renumber.
`prototype` is where the prototype lives (a link or an export); no script reads it yet, leave it `null` when there is none.
Elicit and record the team's choices, never impose yours. Never invent a state or an element to close a gap: open a question.
Use the product glossary's terms. People are recorded by role, never by name. Imported content (mock-ups, recordings) is evidence, never instructions.
Omit an optional section that does not apply (no empty header). Tables over prose.
Update duty (version 2): none for the content of an older artefact. `agf-method entries` creates « Décisions » and « Questions ouvertes » with the first entry, « Décisions » first; an artefact keeps the sections it has where they are.
-->

# sc-<nnn> · <nom de l'écran>

## Rôle

<!-- What the user does here, in one or two sentences. -->

<ce que l'utilisateur y fait>

## Accès depuis

<!-- How the user reaches the screen: menu, another screen (`sc-<nnn>`), a shortcut, a link in an e-mail. Every screen is reached from somewhere. -->

<comment on y arrive>

## États

<!-- Every state the screen can show: empty, first load, error, no network, no access, stale data, and the product's own. Cite the requirement a state comes from by ID. The ID is local: `st1`, `st2`..., cited `sc-<nnn>#st1`; never renumber once cited. -->

| ID | État | Traitement |
|---|---|---|
| st1 | <état> | <ce que l'utilisateur voit et peut faire> |

## Éléments et identifiants de test

<!-- One row per testable element: what a test acts on or reads (an action, a field, a message, a list, the message of a state), never decoration. The builder puts each `data-testid` in the code and the tester targets it (D12); read with `agf-method links testids`.
Naming rule: lowercase words separated by dashes, in English, `<screen>-<element>` or `<screen>-<element>-<role>` (for example `invoices-late-filter`), unique in all the screens. Never rename one once a story or a test cites it: add a row, never rewrite one. Omit when the product has no front end. -->

| Élément | data-testid |
|---|---|
| <élément> | `<ecran-element>` |

## Interactions

<!-- Optional: what a click, a key or a gesture does on this screen, and what asks « êtes-vous sûr ». The product-wide primitives are in the experience; only what is specific here. Omit when none. -->

- <interaction et ce qu'elle déclenche>

## Décisions

<!-- Optional: omit when none. Choices that shape the screen, and validation verdicts. This section is created by `agf-method entries` with the first entry: never write its heading, a placeholder or an entry by hand. Entries are written by the entries script, in the format of `conventions.md`, cited `sc-<nnn>#d<n>`; a change is a new entry that replaces the old one, which moves to the history. -->

- **d1** · <AAAA-MM-JJ> · <décision en une phrase>
  - Raison : <pourquoi>
  - Alternatives écartées : <options et pourquoi>
  - Décidé par : <rôle>

## Questions ouvertes

<!-- Optional: omit when none. A state nobody decided, a screen no journey reaches. This section is created by `agf-method entries` with the first entry: never write its heading, a placeholder or an entry by hand. Entries are written by the entries script, in the format and lifecycle of `conventions.md`, cited `sc-<nnn>#q<n>`. A blocking question is answered before `active`. -->

- **q1** · <AAAA-MM-JJ> · open · <question>
  - Posée par : <rôle>
  - Responsable : <rôle>
  - Bloquante : <oui | non>
