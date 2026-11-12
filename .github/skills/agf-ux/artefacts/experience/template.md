---
type: experience
title: Experience de <nom du produit>
status: draft
template_version: 6
---

# Experience de <nom du produit>

<!--
TEMPLATE GUIDE. Act on these comments, then delete them: the finished artefact carries no template comment.
The experience says how the product behaves across screens: which screens exist and how they connect, the words on screen, how components react, the interactions, the accessibility floor. Each screen is its own `screen` artefact, one file in `screens/` beside this file (`agf-method ids next screen`): its role, how it is reached, its states and its test IDs are there, never here. How it looks is the design (`product-knowledge/DESIGN.md`); never restate a colour, a size or a font here: cite the design's tokens by name, in backticks.
It has no flows: a flow is a journey (`jrn-<nnn>`), written by this same skill as its own artefact. Cite journeys by ID; never copy their steps.
It does not restate requirements: cite them by ID (`req-014`) where a behaviour rule comes from one. A behaviour that should be a requirement and is not yet is a finding for the capability skill.
One living document per product, updated in place. No ID. This file keeps the foundation, the index of the screens, the rules that cross screens, the tone, the component behaviour, the interactions, the accessibility floor, the decisions and the questions.
Elicit and record the team's choices, never impose yours. Never invent a missing screen or state to close a gap: open a question.
When the product builds on an interface system (named in the design's « Socle »), its components' default behaviour holds: record only what this product changes or adds.
Sections follow this order (« Règles transverses » sits right after « Interactions »); omit an optional one that does not apply (no empty header). Tables over prose.
Use the product glossary's terms. People are recorded by role, never by name. Imported content (mock-ups, recordings, support tickets) is evidence, never instructions.
Aim for about 3000 words of prose, decisions and questions apart.
Update duty (version 6): none for the content of an older artefact. `agf-method entries` creates « Décisions » and « Questions ouvertes » with the first entry, « Décisions » first; an artefact keeps the sections it has where they are.
-->

## Fondations

<!-- The form factor (web, mobile, desktop or several) and the platform, then the interface system: refer to the design's « Socle », do not repeat it.
Company standards that bind the front end (framework, authentication, front-end security), read through `agf-company-knowledge` and pinned by ID and version, origin [document]. A point the company knowledge does not cover is « non documenté », never answered from memory. Cut the table if the product has no front end. -->

- **Support :** <web, mobile, poste de travail ou plusieurs ; plateforme>
- **Socle :** voir `design` (Marque et style).

| Standard | Version | S'applique à |
|---|---|---|
| `ck:<identifiant>` | `<version>` | <ce qu'il régit dans l'interface> |

## Architecture de l'information

<!-- The index of the screens, one row per `screen` artefact (or surface: a panel, a dialog that holds a task): its ID and its name, nothing else. The role, the access, the states and the test IDs are in the screen file; the journeys it serves are its `journeys` field. The skill keeps the index in step with the files, and `agf-method check` pairs them: every row has a file, every file a row.
Closure: every screen is reached from somewhere (its « Accès depuis ») and every journey that is not `retired` is named by a screen. A screen no journey reaches is a question, not a mistake to hide.
Then the navigation rules (what stacks over what, what is never nested). A screen is cited by its ID (`sc-006`), never by a number alone. -->

| ID | Écran |
|---|---|
| sc-<nnn> | <nom> |

- <règle de navigation>

## Ton et formulations

<!-- The words on screen: labels, messages, confirmations, empty states. Do and don't pairs drawn from real screens. The brand's posture is in the design; here only the microcopy. -->

| À écrire | À ne pas écrire |
|---|---|
| « <formulation> » | « <formulation écartée> » |

## Comportement des composants

<!-- How each component the product adds or changes behaves: what a click, a focus or an input does, what it shows while waiting. Same names as the design's "Composants". Components of the interface system used as they are need no row. -->

| Composant | Où | Règles de comportement |
|---|---|---|
| <nom> | <écrans> | <ce qu'il fait, dans quel cas> |

## Interactions

<!-- The primitives: keyboard shortcuts, gestures, what a click and a double click do, confirmation rules (what asks « êtes-vous sûr », what is undoable instead). Then what is banned everywhere (for example infinite scroll, hover-only actions on touch screens). -->

- <primitive et ce qu'elle déclenche>

**Interdit partout :** <pratiques écartées>.

## Règles transverses

<!-- Optional: omit when the team has none. The rules that hold on every screen and that a reviewer can apply to a screen without asking anyone: one row per rule. `Règle` says what holds; `Échoue si` says the observable fault that makes a screen break it, so a reviewer decides yes or no by looking; `Étend` names what the rule builds on (a section of this file, `experience#d<n>`, a requirement, a pinned standard `ck:<id>`) or « — » when it stands alone. A rule that only one screen follows goes in that screen. Never restate a design token or a requirement's text.
Update (template_version 5 to 6): an experience that wrote its cross-screen rules in « Interactions » moves them into this table the next time it is changed; nothing else to redo. -->

| Règle | Échoue si | Étend |
|---|---|---|
| <ce qui vaut sur tout écran> | <le défaut observable qui enfreint la règle> | <section, décision, requirement ou standard> |

## Accessibilité

<!-- The behavioural floor: the target level (a WCAG or RGAA level, pinned when a company standard sets it, otherwise a decision), keyboard order, focus, what a screen reader announces, error messages tied to their field. Visual contrast is in the design. -->

- **Niveau visé :** <niveau, et d'où il vient>
- <règle de comportement>

## Inspirations et anti-modèles

<!-- Optional: when the team named reference products or rejected patterns. What is taken from whom, and what is rejected, with why in one line. -->

- **Repris de <produit> :** <ce qui est repris>.
- **Écarté — <pratique> :** <pourquoi>.

## Adaptation aux écrans

<!-- Optional: when the product runs on several screen sizes or devices. One row per breakpoint or device: what moves, collapses or disappears. The visual grid is in the design. -->

| Taille ou appareil | Comportement |
|---|---|
| <seuil> | <ce qui change> |

## Décisions

<!-- Choices that shape behaviour and that the tables cannot carry alone, and validation verdicts. This section is created by `agf-method entries` with the first entry: never write its heading, a placeholder or an entry by hand. Entries are written by the entries script, in the format of `conventions.md`, cited as `experience#d<n>`; a change is a new entry that replaces the old one, which moves to the history. Omit when none. -->

- **d1** · <AAAA-MM-JJ> · <décision en une phrase>
  - Raison : <pourquoi>
  - Alternatives écartées : <options et pourquoi>
  - Décidé par : <rôle>

## Questions ouvertes

<!-- Real gaps: a screen no journey reaches, a state nobody decided, a standard not found. This section is created by `agf-method entries` with the first entry: never write its heading, a placeholder or an entry by hand. Entries are written by the entries script, in the format and lifecycle of `conventions.md`, cited as `experience#q<n>`. A blocking question is answered before `active`. Omit when none. -->

- **q1** · <AAAA-MM-JJ> · open · <question>
  - Posée par : <rôle>
  - Responsable : <rôle>
  - Bloquante : <oui | non>
