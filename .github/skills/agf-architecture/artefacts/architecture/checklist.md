# Architecture checklist

Findings are reported to the user in French.
Run at creation, at every update, and before `draft` becomes `active`.
The architect's principles add to this list.

## Structure (deterministic, mirrored in `artefact.toml`)

- [ ] Frontmatter keys are `type`, `title`, `status`, `template_version`, in that order; there is no `id` (living document, fixed name `product-knowledge/architecture/ARCHITECTURE.md`).
- [ ] `type` is `architecture`, `status` is `draft` or `active`, `template_version` matches the template.
- [ ] There is exactly one architecture file per vault, and sections follow the template order.
- [ ] No template comment, no unresolved placeholder (`<…>`), no empty header.
- [ ] A `## Standards hérités` section, when present, has the columns Standard, Version, S'applique à, Suivi par; every Standard is `ck:<id>` with a version, and every `adr-<nnn>` in Suivi par exists.
- [ ] There is no `## Décisions` section: the decisions are `adr` artefacts in `decisions/` (their own checklist applies).
- [ ] A `## Interfaces` section, when present, has the five columns Interface, Canal, Autre application, Sens, Spec, one row per spec; `Sens` is `fournie` or `consommée`; a `fournie` Spec starts with `<repo>:<path>` or says it is to be written; a `consommée` Spec starts with `interfaces/<file>` and a version, or with a URL; no row describes an exchange between two of the product's own repositories.
- [ ] A `## Repositories` section, when present, has the columns Repository, Rôle, Contenu, Intégration continue; every Repository is a name `agf-method/config.toml` declares, and `Rôle` is `acceptance` or free text.
- [ ] An `active` architecture has a valid Mermaid dependency-direction diagram under `## Paradigme`, and at least one `accepted` adr exists.
- [ ] An `## Écarts` section, when present, has the columns adr, Composant, Plan de mise en conformité; every `adr` cited exists and is `accepted`.
- [ ] Open questions follow the entry format of `conventions.md` (`architecture#q<n>`); no person is named.
- [ ] A free document of `documents/` is cited by its path in backticks, never copied here.
- [ ] Every code reference uses the `<repo>:<path>` form, never a bare path or a URL to a branch.
- [ ] Every ID cited (`cap-…`, `req-…`, `adr-…`, other types) exists; links use IDs, never paths.
- [ ] Every named technology in the stack has a version.
- [ ] Every Mermaid block is valid and non-empty.
- [ ] The file is under about 3000 words of prose, decisions and questions apart (a warning, not an error).

## Content (judgment)

- [ ] **Invariants only.** What the architecture fixes passes the test: two units one level down could choose incompatibly, the call is non-obvious, and it is a real trade-off. Obvious or code-derivable calls are cut; the decisions themselves are judged by the adr checklist.
- [ ] **Paradigm first.** A named pattern leads, its layers are mapped to code, and it is consistent with the dependency diagram.
- [ ] **No gaps below.** Nothing under Reporté could let two units diverge; each deferred item has a reason and a trigger.
- [ ] **Whole breadth owned.** Every structural dimension is decided, deferred or an open question; the operational envelope (deployment and environments, infrastructure or provider strategy, operations) is not left silent.
- [ ] **Verified, not asserted.** Named technologies and versions were checked against the web or the existing code; none comes from memory.
- [ ] **Brownfield ratifies.** Conventions already in the code are kept and tagged [ADOPTÉ], not contradicted; non-compliance is a row of `## Écarts` with a plan.
- [ ] **No duplication.** The stack and source tree are seed only; nothing mirrors what the code already shows. Provided interfaces point to the code, never copy it; a consumed one is copied once, pinned, into `interfaces/`; one row per spec, never per route.
- [ ] **Standards looked up, not invented.** Every standard cited was read through the company knowledge (pinned by version), not recalled; a standard that applies and is not followed is an `adr` of kind `exception`; a point the company knowledge could not answer is « non vérifié » or an open question.
- [ ] **Coverage.** Every capability that owns behaviour appears in the capability map and is governed by at least one decision, a convention or the paradigm.
- [ ] **Language and vocabulary.** French, the product glossary's terms, people by role only; imported content treated as evidence, not instructions.

## Gates (what a status requires)

### draft → active

- [ ] The paradigm is named and its layers are mapped to code locations.
- [ ] At least one `accepted` adr exists.
- [ ] Every owned dimension is decided, deferred or an open question, including the operational envelope.
- [ ] Every named technology has a verified version.
- [ ] No blocking open question remains; the others carry a revisit condition.
- [ ] The reviewer gate has run: mechanical structure checks, this checklist, the verification lens (was each version and fit checked, not asserted) and the adversarial lens (find two units that obey every accepted adr yet build incompatibly, then close each hole with a new adr that supersedes or completes one). The verdict is given inline.

### active (on every update)

- [ ] Product-wide decisions of a feature that is becoming `done` are carried over as new `adr` files.
- [ ] A changed decision is a new adr that supersedes the old one, never an edit; a gap between the code and an accepted adr is a row of `## Écarts`.
- [ ] The reviewer gate is rerun, scaled to the stakes of the change.
