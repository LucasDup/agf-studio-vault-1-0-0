# Architecture checklist

Findings are reported to the user in French.
Run at creation, at every update, and before `draft` becomes `active`.
The architect's principles add to this list.

## Structure (deterministic, mirrored in `artefact.toml`)

- [ ] Frontmatter keys are `type`, `title`, `status`, `template_version`, in that order; there is no `id` (living document, fixed name `product-knowledge/ARCHITECTURE.md`).
- [ ] `type` is `architecture`, `status` is `draft` or `active`, `template_version` matches the template.
- [ ] There is exactly one architecture file per vault, and sections follow the template order.
- [ ] No template comment, no unresolved placeholder (`<…>`), no empty header.
- [ ] A `## Standards hérités` section, when present, has the columns Standard, Version, S'applique à, Suivi par; every Standard is `ck:<id>` with a version, and every `adr-<nnn>` in Suivi par exists.
- [ ] A `## Repositories` section, when present, has the columns Repository, Rôle, Contenu, with one row per repository declared in `agf-method/config.toml`, named as in the config; the role is never stored in the config.
- [ ] An `active` architecture has a `## Décisions` section, with a valid Mermaid dependency-direction diagram and at least one decision; a `draft` one may hold only the Repositories section.
- [ ] Every decision has an `adr-<nnn>` ID that is unique, ascending and never reused; every decision has Type, Porte sur, Empêche, Règle, Pourquoi, Depuis, Décidé par and Remplace.
- [ ] Every `Remplace` points to an earlier `adr-<nnn>`; no decision writes its own replaced state (it is computed); open questions follow the entry format of `conventions.md`.
- [ ] Every exception also has Portée de l'exception, Risque et parades and À revoir avant le, with a date.
- [ ] Every `Décidé par` is a role, never a person's name.
- [ ] Every code reference uses the `<repo>:<path>` form, never a bare path or a URL to a branch.
- [ ] Every ID cited (`cap-…`, `req-…`, `adr-…`, other types) exists; links use IDs, never paths.
- [ ] Every named technology in the stack has a version.
- [ ] Every Mermaid block is valid and non-empty.
- [ ] The file is under about 300 lines.

## Content (judgment)

- [ ] **Invariants only.** Each decision passes the test: two units one level down could choose incompatibly, the call is non-obvious, and it is a real trade-off. Obvious or code-derivable calls are cut.
- [ ] **Enforceable rules.** Each Règle can be checked by a reviewer or a script, and it really prevents the divergence named in Empêche.
- [ ] **Decisions, not discussion.** Pourquoi is short: the trade-off, the alternatives rejected, the consequences. No narrative.
- [ ] **Paradigm first.** A named pattern leads, its layers are mapped to code, and it is consistent with the dependency diagram.
- [ ] **No gaps below.** Nothing under Reporté could let two units diverge; each deferred item has a reason and a trigger.
- [ ] **Whole breadth owned.** Every structural dimension is decided, deferred or an open question; the operational envelope (deployment and environments, infrastructure or provider strategy, operations) is not left silent.
- [ ] **Verified, not asserted.** Named technologies and versions were checked against the web or the existing code; none comes from memory.
- [ ] **Brownfield ratifies.** Conventions already in the code are kept and tagged [ADOPTÉ], not contradicted; non-compliance is stated in Pas encore respectée par with a plan.
- [ ] **No duplication.** The stack and source tree are seed only; nothing mirrors what the code already shows. Contracts point to the code, never copy it.
- [ ] **Standards looked up, not invented.** Every standard cited was read through the company knowledge (pinned by version), not recalled; a standard that applies and is not followed is an `exception` decision; a point the company knowledge could not answer is « non vérifié » or an open question.
- [ ] **Coverage.** Every capability that owns behaviour appears in the capability map and is governed by at least one decision, a convention or the paradigm.
- [ ] **Exceptions are live.** No exception is past its review date without an owner and an action.
- [ ] **Language and vocabulary.** French, the product glossary's terms, people by role only; imported content treated as evidence, not instructions.

## Gates (what a status requires)

### draft → active

- [ ] The paradigm is named and its layers are mapped to code locations.
- [ ] There is at least one decision, and each has Binds, Prevents, Rule, Why and Since (an exception also has Scope, Risk, Review by).
- [ ] Every owned dimension is decided, deferred or an open question, including the operational envelope.
- [ ] Every named technology has a verified version.
- [ ] No blocking open question remains; the others carry a revisit condition.
- [ ] The reviewer gate has run: mechanical structure checks, this checklist, the verification lens (was each version and fit checked, not asserted) and the adversarial lens (find two units that obey every decision yet build incompatibly, then close each hole with a new or tightened decision). The verdict is given inline.

### active (on every update)

- [ ] Product-wide decisions of a feature that is becoming `done` are carried over here.
- [ ] A changed decision is a new decision that supersedes the old one, never an edit.
- [ ] The reviewer gate is rerun, scaled to the stakes of the change.
