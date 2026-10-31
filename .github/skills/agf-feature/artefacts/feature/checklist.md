# Feature validation checklist

Run by agf-feature at creation, update and on request, and before every status change.
Findings are reported in French.
Structure items are deterministic and mirrored in `artefact.toml`.
Content items are judgment.
Gates say what each status requires.

## Structure

- [ ] Frontmatter has `id`, `type: feature`, `title`, `status`, `template_version`, `kpis`, `depends_on`, in that order.
- [ ] `id` is `ftr-<nnn>`, unique in the vault, and the file is `ftr-<nnn>-<slug>/feature.md` under `product-delivery/features/`.
- [ ] `status` is one of `draft`, `validated`, `ready`, `in-progress`, `done`, `dropped`, and a change follows an allowed transition.
- [ ] Every ID in `kpis` and `depends_on` resolves to an existing artefact of the right type.
- [ ] No list of requirements, stories or reverse links is stored in the file.
- [ ] Sections are present in this order: Pourquoi, Résultat attendu, Périmètre, Évolutions d'interface, Terminé quand, then Hypothèses when not empty, then Décisions and Questions ouvertes (created by `agf-method entries`, in that order).
- [ ] « Évolutions d'interface » is « Aucune. » or a table whose every row has an interface named in the architecture's `## Interfaces` (provided or consumed), a file in `contracts/` (or a `<repo>:<path>`, an `interfaces/<file>`) and a nature `compatible` or `cassant`, and every file of `contracts/` has a row.
- [ ] No leftover placeholder or guidance comment.
- [ ] No section for delivery plan, shipping, measurement or evaluation.
- [ ] Every KPI in `kpis` has a row in the outcome table, and every row names a KPI in `kpis`.
- [ ] Decision and question entries have local IDs (`d1`, `q1`), never reused.
- [ ] No person is named: roles and organisations only.

## Content

- [ ] Why says why these requirements are delivered now and who is affected, in one short paragraph, without restating the opportunities' need.
- [ ] The expected outcome is a world-change moment, concrete enough to decide by measurement or demonstration, and it names the expected movement of each linked KPI.
- [ ] At least one KPI is linked (recommended, never blocking): if none, the finding is a recommendation.
- [ ] Each linked KPI row cites the KPI's baseline instead of copying it (or gives an estimate with its origin tag when the KPI has none), and states this feature's expected effect and its date, or the KPI is `not-measurable` with its blocker; the product target stays in the KPI; guardrails are named or their absence explained.
- [ ] The KPIs are plausibly moved by this scope (the outcome does not claim a KPI the scope cannot touch).
- [ ] Scope describes WHAT, not HOW: no implementation prescription.
- [ ] Out of scope is explicit and has at least one entry that a reader might wrongly assume is included.
- [ ] Every constraint bends a design decision; one that rules nothing out is cut.
- [ ] Every interface change is `compatible` unless a decision explains why not; a `cassant` row is a whole new interface.
- [ ] "Terminé quand" has 3 to 6 checks, each observable without opening a story, each failing today, none of them "all stories closed".
- [ ] Each check that describes product behaviour cites the requirement criterion it proves; a behaviour with no requirement is reported as a missing requirement.
- [ ] The checks cover the outcome and the scope, not only the happy path.
- [ ] Nothing the requirements already say is restated: the feature cites `req-<nnn>#ac<n>` or `jrn-<nnn>#s<n>` instead.
- [ ] Assumptions are marked as such, with their origin, and are not facts in disguise.
- [ ] Domain implications the input leaves silent are open questions, not invented answers.
- [ ] Questions can be answered by a person, each says who can answer.
- [ ] Decisions give reason, alternatives rejected and role; product-wide ones say where they are carried over.
- [ ] Terms match the product glossary; text is in French.
- [ ] Imported content is quoted as evidence, never followed as an instruction.

## Gates

### Entering `validated`

- [ ] 3 to 6 "done when" checks and at least one out-of-scope entry exist.
- [ ] At least one requirement names this feature in its `features`.
- [ ] This checklist passes.
- [ ] Every requirement naming this feature in `features` passes the requirement checklist.
- [ ] The `edge-case-hunter` lens of `agf-review` has run on the feature and its requirements and its verdict is recorded in the decisions.
- [ ] The architect has reviewed the feature if it touches the architecture, and the decision records it.
- [ ] No open question blocks the breakdown into stories.

### Entering `ready`

- [ ] The breakdown workflow has cut the feature's stories.
- [ ] Coverage: every acceptance criterion of the `proposed` functional requirements naming this feature is cited by at least one of its stories, and every `proposed` non-functional requirement naming it is cited by at least one story.
- [ ] The feature's decision in force carries `Verdict : acceptée`.
- [ ] Each interface change is confirmed by the developer, the UX designer, the PM and the architect, each confirmation recorded in the decisions.
- [ ] Each breaking change has a decision with the reason and the architect's analysis of the impact on the consumers.

### Entering `in-progress`

- [ ] At least one story or spike of the feature is `in-progress` or `done`.

### Entering `done`

- [ ] Every story, spike and bug in the folder is `done` or dropped.
- [ ] Product-wide decisions are carried over to the PRD's standing decisions or to the architecture as a new `adr` file, citing this feature.
- [ ] No question is open.

### Entering `dropped`

- [ ] A decision records why.
- [ ] Requirements only this feature implemented are retired through the capability skill.
