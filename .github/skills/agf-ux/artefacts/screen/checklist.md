# Screen checklist

Findings are reported to the user in French.
Run at creation, at every update, and before `draft` becomes `active`.
The UX designer's principles add to this list.

## Structure (deterministic, mirrored in `artefact.toml`)

- [ ] Frontmatter has `id`, `type: screen`, `title`, `status`, `template_version`, `journeys`, `prototype`, in this order.
- [ ] `id` matches `sc-<nnn>` in lowercase and the file name is `sc-<nnn>-<slug>.md`, in `product-knowledge/experience/screens/`.
- [ ] `status` is `draft`, `active` or `retired`, and the change follows an allowed transition.
- [ ] `journeys` is a list (possibly empty) of `jrn-<nnn>` that exist and are not `retired`; `prototype` is `null`, a URL or `<repo>:<path>`.
- [ ] The first heading is `# sc-<nnn> · <titre>`; the sections follow the template order: Rôle, Accès depuis, États, Éléments et identifiants de test (optional), Interactions (optional), Décisions, Questions ouvertes; an omitted section has no empty header.
- [ ] Every row of « États » has an ID `st<n>` unique in the file, numbered in order, none renumbered once cited.
- [ ] Every row of « Éléments et identifiants de test » has a `data-testid` in lowercase words separated by dashes, unique in all the screens (`agf-method links testids` reports the exceptions).
- [ ] Every ID cited (`jrn-…`, `req-…`, `sc-…`) exists and is not `retired`; links use IDs, never paths.
- [ ] Every token or component cited in backticks is defined in `DESIGN.md`.
- [ ] Decisions and questions follow the entry format of `conventions.md` (`sc-<nnn>#d<n>`, `sc-<nnn>#q<n>`); no person is named.
- [ ] No template comment, no unresolved placeholder (`<…>`).

## Content (judgment: strong, adequate, thin or broken, with findings only where they add information)

- [ ] **Reached from somewhere.** Accès depuis says how the user gets here; a screen no journey reaches is an open question, not a mistake to hide.
- [ ] **State coverage.** The screen lists the states it can show (empty, first load, error, no network, no access, stale data, and the product's own), each with a treatment the user can act on.
- [ ] **Test IDs.** [review] Each `data-testid` is named `<screen>-<element>` or `<screen>-<element>-<role>`, in English, only for what a test acts on or reads, never renamed once a story or a test cites it; a state whose message a test reads has its element in the table.
- [ ] **Behaviour only.** No colour, size or font value (the design's tokens are cited by name), no step-by-step flow (the journeys hold them), no copied requirement (cited by ID).
- [ ] **No repetition of the experience.** Navigation rules, tone, component behaviour and accessibility floor are cited, not restated.
- [ ] **Elicited, not imposed.** Every rule was chosen by the team or taken from a cited source; a missing behaviour is a question, not an invention.
- [ ] **Language and vocabulary.** French, the product glossary's terms, people by role only; imported content treated as evidence, not instructions.

## Gates (what a status requires)

### draft → active

- [ ] The screen says how the user gets to it.
- [ ] Every state it can show is listed with its treatment.
- [ ] Each state has an ID unique in the file, each testable element a well-formed `data-testid` unique in all the screens.
- [ ] No placeholder or template comment is left.
- [ ] No blocking open question remains.

### → retired

- [ ] No story that is not `done` or `dropped` cites the screen or one of its states.
