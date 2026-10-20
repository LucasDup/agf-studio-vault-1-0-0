# Experience checklist

Findings are reported to the user in French.
Run at creation, at every update, and before `draft` becomes `active`.
The UX designer's principles add to this list.

## Structure (deterministic, mirrored in `artefact.toml`)

- [ ] The file is `product-knowledge/EXPERIENCE.md`; frontmatter keys are `type`, `title`, `status`, `template_version`, in that order; there is no `id`, no link field and no date.
- [ ] `type` is `experience`, `status` is `draft` or `active`, `template_version` matches the template.
- [ ] Sections follow the template order: Fondations, Architecture de l'information, Ton et formulations, Comportement des composants, États, Identifiants de test (optional), Interactions, Accessibilité, Inspirations et anti-modèles (optional), Adaptation aux écrans (optional), Décisions, Questions ouvertes; an omitted section has no empty header.
- [ ] There is no flow section and no numbered user flow: flows are journeys, cited by ID.
- [ ] Every standard in « Fondations » is `ck:<id>` with a version.
- [ ] Every ID cited (`jrn-…`, `req-…`, `cap-…`) exists and is not `retired`; links use IDs, never paths.
- [ ] Every row of « Architecture de l'information » and « États » has an ID (`sc<n>`, `st<n>`), numbered in order; none is renumbered once cited.
- [ ] Every row of « Identifiants de test » has a screen ID of the information architecture and a `data-testid` in lowercase words and dashes, unique in the experience (`links.py testids` reports the exceptions).
- [ ] Every token cited in backticks is defined in `DESIGN.md`.
- [ ] Decisions and questions follow the entry format of `conventions.md` (`experience#d<n>`, `experience#q<n>`); no person is named.
- [ ] No template comment, no unresolved placeholder (`<…>`).
- [ ] The file is under about 300 lines (a warning, not an error).

## Content (judgment: strong, adequate, thin or broken, with findings only where they add information)

- [ ] **Screen closure.** Every screen is reached from somewhere; every journey that is not `retired` lands on screens listed here; a screen no journey reaches is an open question.
- [ ] **State coverage.** Each screen lists the states it can show (empty, first load, error, no network, no access, stale data, and the product's own), each with a treatment the user can act on.
- [ ] **Component coverage.** Every component named has a behaviour rule here and a visual spec in the design, or comes from the interface system unchanged; names are identical in both documents.
- [ ] **Test IDs.** [review] Each `data-testid` is named `<screen>-<element>` or `<screen>-<element>-<role>`, in English, only for what a test acts on or reads (an action, a field, a message, a list, a state's message), never renamed once a story or a test cites it; a state whose message a test reads has its element in the table.
- [ ] **Behaviour only.** No colour, size or font value (the design's tokens are cited by name), no step-by-step flow (the journeys hold them), no copied requirement (cited by ID).
- [ ] **Standards looked up, not invented.** Every standard was read through the company knowledge and pinned; a point it does not cover is « non documenté » or an open question.
- [ ] **Accessibility floor.** A target level is named with its origin, and the rules describe behaviour (keyboard order, focus, announcements, errors tied to fields).
- [ ] **Wording.** The « À écrire » column uses the product glossary's terms and matches the screens' real labels.
- [ ] **Elicited, not imposed.** Every rule was chosen by the team or taken from a cited source; a missing behaviour is a question, not an invention.
- [ ] **Lean.** No section or row that a builder or a story writer would not use; inspirations and responsive layout only when they apply.
- [ ] **Language and vocabulary.** French, the product glossary's terms, people by role only; imported content treated as evidence, not instructions.

## Gates (what a status requires)

### draft → active

- [ ] The form factor and the interface system are stated; every binding company standard is pinned or « non documenté ».
- [ ] Every screen is reached, and every journey that is not `retired` lands on listed screens.
- [ ] Every screen lists its states, each with its treatment.
- [ ] Every component named has a behaviour rule and a visual spec, or comes from the system unchanged.
- [ ] The accessibility floor names its target level and the behaviours that meet it.
- [ ] No placeholder or template comment is left.
- [ ] No blocking open question remains.

### active (on every update)

- [ ] A new or changed journey lands on screens listed here, or the information architecture is updated in the same pass.
- [ ] A component added here has its visual spec in the design, or the design is updated in the same pass.
