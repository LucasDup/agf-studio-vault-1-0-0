# Experience: foundations, screens, states

Read by `SKILL.md` before creating or updating the experience (`product-knowledge/EXPERIENCE.md`).
Forked from `bmad-ux`'s EXPERIENCE.md guidance (surface closure, the split with the design), without Key Flows: the flows are the journeys (D85).
Everything written into the artefact is French.

## What each section holds

- « Fondations »: the form factor and platform, a reference to the design's « Socle », and the company standards that bind the front end, pinned.
- « Architecture de l'information »: one row per screen or surface: how it is reached, its role, the journeys that pass through it (by ID, a reading aid), then navigation rules.
  Each screen has an ID `sc<n>` in the first column (`experience#sc2`): the next free number at the end of the table, never renumbered.
- « Ton et formulations »: do and don't pairs drawn from real screens.
- « Comportement des composants »: the behaviour of each component the product adds or changes, under the same name as in the design.
- « États »: for each screen, the states it can show (empty, first load, error, no network, no access, stale data, the product's own) and the treatment of each.
  Each state has an ID `st<n>` in the first column (`experience#st4`), allocated the same way.
- « Identifiants de test »: one row per element a test acts on or reads, `| Écran | Élément | data-testid |`, written with the screens and before the breakdown (D11); see « Test IDs » below.
- « Interactions »: primitives, confirmation rules, what is banned everywhere.
- « Accessibilité »: the target level and its origin, and the behaviours that meet it (keyboard order, focus, announcements, errors tied to fields).
- « Inspirations et anti-modèles » and « Adaptation aux écrans »: only when they apply.

## Closure against the journeys

1. Read the journeys (`product-knowledge/journeys/`): every journey that is not `retired` must land on screens listed in the information architecture.
2. Every screen is reached from somewhere; a screen no journey reaches is an open question, not an error to hide.
3. Never copy a journey's steps: cite it by ID.

## States per screen

Ask, screen by screen, what the user sees when there is nothing, while waiting, on failure and without access; every row has a treatment the user can act on.
A state that comes from a requirement cites it by ID; a behaviour that should be a requirement and is not is a finding for `agf-capability`.

## Test IDs

The builder puts each `data-testid` in the code and the tester targets it (D12); `links.py testids` returns them to the workflow.
`Écran` is the screen's ID (`sc<n>`), `Élément` names the element in the product glossary's words.
The name is lowercase words separated by dashes, in English, `<screen>-<element>` or `<screen>-<element>-<role>` (`invoices-late-filter`), unique in the whole experience.
Only what a test acts on or reads gets one (an action, a field, a message, a list, the message of a state), never decoration; a state whose message a test reads has its element too.
Never rename one once a story or a test cites it: add a row, never rewrite one.
The code is never read to check them: a missing one is a code bug.

## Company knowledge

Consult `agf-company-knowledge` before writing « Fondations » and « Accessibilité »: pin each standard read as `ck:<id>` with its version.
A point the corpus does not cover is « non documenté », and the team's choice (an accessibility level, for example) is recorded as a decision; never fill it from memory.

## Never invent a behaviour

- Never propose a screen, a state or a rule the user or a source does not carry; a gap is an open question (`entries.py question experience`).
- No colour, size or font value: cite the design's tokens by name.
- Component names are identical to the design's.
- When no design exists, the « Socle » line names the interface system and an open question asks for the design.
