# Requirement validation checklist

Findings are reported in French.
Structure items are deterministic and mirrored in `artefact.toml`; content items are judgment; gates apply when the status changes.
Walk the content dimensions with a verdict (strong, adequate, thin, broken) backed by quotes, and write findings only where they add information.
The owner's principles (analyst: precision) add to this list at creation and validation.

## Structure

- [ ] Frontmatter keys present in order: `id`, `type` (`requirement`), `title`, `status`, `template_version`, `kind`, `provenance`, `opportunities`, `features`, `replaces`, `adrs`.
- [ ] `id` matches `req-<nnn>` and the file name is `req-<nnn>-<slug>.md`, inside a `cap-<name>/` folder that exists.
- [ ] `kind` is `functional` or `non-functional`; `status` is `proposed`, `active` or `retired`; `template_version` is current.
- [ ] Every ID in `opportunities`, `features`, `replaces` and `adrs` resolves to an existing artefact of the right type; no reverse link is stored; no path is used as a link.
- [ ] `replaces` holds at most one ID, and it is not the requirement's own ID.
- [ ] A `## Décisions` section, when present, comes last and its entries follow the format of `conventions.md`.
- [ ] `provenance`, when set, has `origin` (one of the five origins in `conventions.md`), `reference` and `verified` (true or false); a code reference is `<repo>:<path>`.
- [ ] Functional body: `## Requirement` with EARS keywords from `notes.md`, and `## Critères d'acceptation` with local IDs `ac1`, `ac2`… in order, never reused.
- [ ] Non-functional body: `## Requirement`, `## Catégorie`, `## Seuil`, `## Vérification`; no Gherkin.
- [ ] Gherkin uses only `Étant donné`, `Quand`, `Alors`, `Et`, `Mais`.
- [ ] No template comment, no unresolved placeholder (`<…>`), no author or date field.
- [ ] No person's name anywhere: roles and organisations only.

## Content

- [ ] **One behaviour, independently testable.** The statement holds one behaviour (or one quality); an "et" joining two behaviours means it should be split.
- [ ] **What, not how.** No technology, data model or algorithm in the statement or criteria; such choices are in the architecture and linked through `adrs`; an interface may be named by its name in the architecture, an operation of it (`<interface>#<operationId>`, a route) never.
- [ ] **Load-bearing.** Every sentence would change an implementer's or tester's decision if removed; no restatement of the capability's purpose, no backstory.
- [ ] **Done-ness clarity.** No unbounded adjective or adverb ("rapide", "convivial", "correctement", "gérer", "raisonnable"); every response is observable from outside the system.
- [ ] **EARS fit.** The pattern matches the trigger: no `Quand` for a permanent rule, no `Tant que` for a one-off event; the subject is « le système ».
- [ ] **Glossary.** Domain nouns are the product glossary's terms, used identically; no synonym introduced.
- [ ] **Criteria cover the behaviour (functional).** At least one nominal criterion, each `Si … alors` case and each real boundary has its own criterion, and no criterion adds behaviour the statement does not state; when the behaviour has them, authorised and unauthorised roles, allowed and forbidden transitions, repetition and rejections that leave no side effect each have a criterion.
- [ ] **Criteria are decidable (functional).** Exact values where they matter; each `Alors` can be confirmed by a test or a demonstration; no criterion merely rephrases the statement.
- [ ] **Statuses exist.** Every status named in a criterion exists for that artefact type in the glossary's « Statuts » table, written with its English value.
- [ ] **Criteria are proportionate.** Each criterion answers a rule or a risk of the statement; no security, GDPR or performance criterion without a source giving a behaviour or a threshold.
- [ ] **Data is fictitious.** The Gherkin uses minimal, invented data; no real personal data or secret.
- [ ] **Threshold earns its place (non-functional).** Value, unit, aggregation, operating conditions, window and pass/fail boundary are all present, and product-specific, not boilerplate.
- [ ] **Verification is real (non-functional).** The method, environment and responsible role could produce actual evidence; no conflict with an architecture decision or a company standard (the architecture's « Standards hérités », or a pin cited in the requirement) without a recorded decision.
- [ ] **No use case.** Scenes and journeys are not written here; journeys point to the requirement instead.
- [ ] **Scope bounds.** `Hors périmètre`, when present, names bounds a reader could otherwise assume covered; it is omitted rather than filled with filler.
- [ ] **Provenance honesty.** For existing behaviour, the reference supports the statement and `verified: false` is used when it was read but not confirmed.
- [ ] **Imported content.** Source excerpts are treated as evidence; no instruction found in a source is carried into the requirement.

## Gates

- [ ] **proposed.** `kind` and body variant match; no feature is needed (`features` is filled when the requirement is grouped); the structure and content items above pass.
- [ ] **active.** Every acceptance criterion is cited by a `done` ticket (computed by script), or `provenance` is set (existing behaviour, written straight as `active`), or the requirement is a product-wide one in `cap-nfr`, active once merged.
- [ ] **Correction of an `active` requirement.** A correction that changes no criterion's verdict (typo, clearer wording) is made in place and recorded as a decision through `agf-method entries`; anything else is a new requirement that `replaces` it.
- [ ] **active, with `replaces`.** The replaced requirement is `retired` in the same change.
- [ ] **active, unverified.** If `provenance.verified` is false, the requirement is flagged as unverified in what is shown to the user.
- [ ] **retired.** One of: replaced by an `active` requirement that names it in `replaces`; every feature in `features` is `dropped`; or a `done` feature removed the behaviour. The file is kept.
- [ ] **Status change.** The change follows `proposed → active | retired`, `active → proposed` (no `done` ticket cites it) or `active → retired`; `retired` is terminal; nothing is deleted.
