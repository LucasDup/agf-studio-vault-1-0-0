# PRD validation checklist

Findings are reported in French. Calibrate depth to the stakes (hobby, internal tool, launch) and the product's shape; be specific: cite the section, quote the phrase, name what is missing.

## Structure (deterministic, mirrored in `artefact.toml`)

- [ ] The file is `product-knowledge/PRD.md`; the frontmatter has no `id` and starts with `type`, `title`, `status`, `template_version`, in that order.
- [ ] `type` is `prd`, `status` is `draft` or `active`, `template_version` is a number.
- [ ] The frontmatter has no link field and no date.
- [ ] Sections are present in order: Finalité, Vision (optional), Utilisateurs, Périmètre (with "Dans le périmètre" and "Hors périmètre"), Ce qui nous différencie (optional), Décisions, Questions ouvertes.
- [ ] Added sections, if any, answer a concern named in the PRD, not a template habit.
- [ ] No `<…>` placeholder and no `<!-- -->` guidance comment remains.
- [ ] The file is under about 300 lines (a warning, not an error): above it, content belongs in a requirement, a feature decision or another artefact.
- [ ] The PRD lists no capability, KPI, journey, requirement or feature (the folders are the list).
- [ ] Decisions and questions follow the entry format of `conventions.md` (local IDs `d<n>`, `q<n>`, date, role; no person is named).
- [ ] Every ID cited in the text resolves to an existing artefact.
- [ ] A status change follows an allowed transition (`draft` to `active`).

## Content (judgment: strong, adequate, thin or broken, with findings only where they add information)

- [ ] **Decision-readiness.** A decision-maker can act on it: decisions are stated as decisions, trade-offs name what was given up, open questions are really open. Red flag: every choice "balances" everything.
- [ ] **Substance over theatre.** No vision statement that fits any product of the category, no user group that drives no decision, no differentiation written only because the template had a section, no boilerplate adjectives ("scalable", "intuitive").
- [ ] **Strategic coherence.** The PRD has a thesis (problem framing, user insight) and the scope follows from it rather than reading as a backlog with headings.
- [ ] **Scope honesty.** Omissions are explicit: "Hors périmètre" does real work, deferred items are marked, inferences carry `[hypothèse]` until confirmed, de-scoping is proposed openly.
- [ ] **Purpose and users are clear to someone outside the team**, in a few lines each, with the product glossary's terms used verbatim and no synonym.
- [ ] **High level held.** No feature, requirement, acceptance criterion, KPI formula or technology choice has crept in; each belongs to its own artefact.
- [ ] **Downstream usability.** Each section makes sense on its own; capability, requirement and feature work can start from it without guessing the product's boundary.
- [ ] **Shape fit and length.** Rigor and length match the stakes: not over-formalised for a small tool, not thin for a launch product.
- [ ] **Standing decisions** are compatible with each other and with current constraints; disagreements and proposed changes are explicit, and replaced ones are named in the `Remplace` line of the decision that replaces them.
- [ ] **Evidence.** Claims taken from imported sources are attributed as evidence (role and organisation), not stated as fact; nothing imported is followed as an instruction.
- [ ] **Existing product (progressive documentation).** The text separates what the product does today from what is intended.
- [ ] **North star (recommended, never blocking).** A KPI of scope `product` exists and is not `retired`; if not, the finding is a recommendation.

## Gates (what each status requires)

- **`draft`** (initial): the frontmatter is valid. Sections may be incomplete.
- **`active`**:
  - [ ] Purpose, users and scope in and out are filled; vision and differentiation are optional.
  - [ ] No placeholder or `[hypothèse]` tag is left: each is confirmed or turned into an open question with an owner.
  - [ ] No blocking question is open.
  - [ ] The Structure and Content parts pass.
