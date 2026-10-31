# Experience and screens: foundations, index, states

Read by `SKILL.md` before creating or updating the experience (`product-knowledge/experience/EXPERIENCE.md`) or a screen (`product-knowledge/experience/screens/sc-<nnn>-<slug>.md`, D111).
Forked from `bmad-ux`'s EXPERIENCE.md guidance (surface closure, the split with the design), without Key Flows: the flows are the journeys (D85).
Everything written into the artefact is French.

## What the experience holds

- « Fondations »: the form factor and platform, a reference to the design's « Socle », and the company standards that bind the front end, pinned.
- « Architecture de l'information »: the index, a two-column table `ID | Écran` with one row per screen file, then the navigation rules.
  The skill maintains it and `agf-method check` pairs it with the files: every row has a file, every file a row.
  Role, access and journeys are not repeated here, they are in the screen.
- « Ton et formulations »: do and don't pairs drawn from real screens.
- « Comportement des composants »: the behaviour of each component the product adds or changes, under the same name as in the design.
- « Interactions »: primitives, confirmation rules, what is banned everywhere.
- « Règles transverses » (optional): `Règle | Échoue si | Étend`, one row per rule that holds on every screen and that a reviewer can apply by looking; `Échoue si` is an observable fault, not a wish, and `Étend` cites a section, `experience#d<n>`, a requirement or a pinned standard, or « — ».
  A rule written as a bullet of « Interactions » stays there only when it is a primitive; a rule a reviewer checks goes in this table.
- « Accessibilité »: the target level and its origin, and the behaviours that meet it (keyboard order, focus, announcements, errors tied to fields).
- « Inspirations et anti-modèles » and « Adaptation aux écrans »: only when they apply.
- It holds no state and no test ID: they are in the screens.

## What a screen holds

One file per screen, allocated with `agf-method ids next screen --input '<json>'` (`sc-<nnn>`, status `draft`).

- `journeys`: the journeys that pass through it, by ID; never copy their steps.
- `prototype`: `null`; it is where a prototype will live (a link, or `<repo>:<path>` of an export), and no script reads it yet.
- « Rôle »: what the user does there.
- « Accès depuis »: how the user reaches it (a menu, another screen `sc-<nnn>`, a link).
- « États »: `ID | État | Traitement`, IDs `st1`, `st2`… local to the screen and cited `sc-<nnn>#st<n>`: the next free number at the end of the table, never renumbered.
- « Éléments et identifiants de test »: `Élément | data-testid`, see « Test IDs » below.
- « Interactions », « Décisions » and « Questions ouvertes »: only when they apply.
- A removed screen is set `retired`, never deleted: the stories that cited it stay readable.

## Closure against the journeys

1. Read the journeys (`product-knowledge/journeys/`): every journey that is not `retired` must be named in the `journeys` of at least one screen (`agf-method check` reports `journey-without-screen`).
2. Every screen is reached from somewhere (« Accès depuis »); a screen no journey reaches is an open question, not an error to hide.
3. Never copy a journey's steps: cite it by ID.

## States per screen

Ask, screen by screen, what the user sees when there is nothing, while waiting, on failure and without access; every row has a treatment the user can act on.
A state that comes from a requirement cites it by ID; a behaviour that should be a requirement and is not is a finding for `agf-capability`.

## Test IDs

The builder puts each `data-testid` in the code and the tester targets it (D12); `agf-method links testids` returns them to the workflow, with the screen as `sc-<nnn>`.
`Élément` names the element in the product glossary's words.
The name is lowercase words separated by dashes, in English, `<screen>-<element>` or `<screen>-<element>-<role>` (`invoices-late-filter`), unique in all the screens.
Only what a test acts on or reads gets one (an action, a field, a message, a list, the message of a state), never decoration; a state whose message a test reads has its element too.
Never rename one once a story or a test cites it: add a row, never rewrite one.
The code is never read to check them: a missing one is a code bug.
Brownfield: write the mark « proposé » or « présent dans le code » after each ID in its cell; « présent dans le code » only when a source cited in the screen shows the ID, « proposé » otherwise, and a proposed ID never replaces one the code already has.

## Company knowledge

Consult `agf-company-knowledge` before writing « Fondations » and « Accessibilité »: pin each standard read as `ck:<id>` with its version, verified with `agf-method company-knowledge get <id> --pin <version> --no-text`.
A standard that applies and that the product does not follow is not recorded here: it is an `exception` adr of the architecture, listed in its « Standards hérités »; cite the adr by ID.
A point the corpus does not cover is « non documenté », and the team's choice (an accessibility level, for example) is recorded as a decision; never fill it from memory.

## Never invent a behaviour

- Never propose a screen, a state or a rule the user or a source does not carry; a gap is an open question (`agf-method entries question experience`, or `agf-method entries question sc-<nnn>` for a screen).
- No colour, size or font value: cite the design's tokens by name.
- Component names are identical to the design's.
- When no design exists, the « Socle » line names the interface system and an open question asks for the design.
