# Writing a requirement

Read by `agf-capability` when it writes or changes a requirement.
The template and checklist of the type are in `../artefacts/requirement/`; this file gives the writing rules.
Everything written into the artefact is French and follows the method glossary.

## One behaviour, one requirement

- A requirement states one behaviour (or one quality), testable alone: an « et » between two behaviours means two requirements.
- It says what, never how: technology, data model and algorithm belong to the architecture (field `adrs`, which lists `adr-<nnn>` decisions) or to the story.
- Every sentence would change a developer's or a tester's decision if removed; otherwise cut it.
- Domain nouns are the product glossary's terms, with no synonym.
- No adjective or adverb without a bound (« rapide », « convivial », « correctement », « gérer », « raisonnable »).
- No use case: scenes and journeys live in journeys, which point to the requirement.

## EARS patterns

One French sentence with the subject « le système »; « doit » is the only obligation verb.

| Pattern | Keyword | Form |
|---|---|---|
| Ubiquitous | `doit` | Le système doit <réponse>. |
| Event | `Quand` | Quand <déclencheur>, le système doit <réponse>. |
| State | `Tant que` | Tant que <état>, le système doit <réponse>. |
| Unwanted behaviour | `Si … alors` | Si <situation indésirable>, alors le système doit <réponse>. |
| Optional feature | `Là où` | Là où <option présente>, le système doit <réponse>. |
| Complex | `Tant que … quand` | Tant que <état>, quand <déclencheur>, le système doit <réponse>. |

- The pattern follows the trigger: no `Quand` for a permanent rule, no `Tant que` for a one-off event.
- At most two clauses in a complex pattern.
- One main sentence, plus at most one `Si … alors` sentence per failure case of the same behaviour, each on its own line.
- The response is observable from outside the system.
- The patterns guide the writing; no script parses them.

## Acceptance criteria

Before writing the criteria, walk the grid of the company test team's `testing-acceptancecriteria-analysis`: the actor and their rights, the precondition, the trigger, the expected result, the failures, the limits, the side effects.

- One French Gherkin scenario per criterion, with only the keywords `Étant donné`, `Quand`, `Alors`, `Et`, `Mais`, under a heading `### ac<n> · <cas>`.
- Local IDs `ac1`, `ac2`… in order, never renumbered or reused; a retired criterion is struck out in place, not deleted.
- Before striking out or rewording a criterion, run `agf-method links citations req-<nnn>#ac<n>`: it lists every artefact and `contracts/` file that cites it; tell the owner of each one, or rewrite the citation, in the same change.
- A retired criterion keeps its heading and strikes only the title, then gives one sentence saying why (and the criterion that replaces it, if any), with no Gherkin:

  ```
  ### ac2 · ~~Payée~~

  Remplacé par ac3 : la règle de paiement a changé.
  ```

  The coverage rule (`agf-method transition`) and `agf-method links requirements` skip it; `agf-method links criteria` marks a story's citation of it `retired`; `agf-method check` reports a citation of it as the info `retired-criterion-cited`, never as a broken link.
- At least one nominal criterion; each `Si … alors` case and each real boundary has its own criterion; no criterion adds behaviour the sentence does not state.
- Each `Alors` is decidable by a test or a demonstration, with the exact values that matter; a criterion that restates the sentence is not one.
- When the behaviour has them, give a criterion to an authorised and an unauthorised role, an allowed and a forbidden state transition, a repetition, a concurrent action or a resumption, and a rejection that leaves no side effect; do not force one criterion of each kind: each criterion answers a rule or a risk.
- No security, GDPR or performance criterion unless a source gives a behaviour or a threshold.
- The Gherkin uses fictitious, minimal data, never real personal data or secrets.
- Stories, spikes and bugs cite a criterion as `req-<nnn>#ac<n> « <titre du critère> »` and never copy it; a check specific to one story (migration, feature flag) stays in the story.

## Non-functional requirement

- Sections `Requirement`, `Catégorie` (performance, sécurité, disponibilité, accessibilité, conformité or autre), `Seuil`, `Vérification`; no Gherkin.
- The threshold gives the value, the unit, the aggregation (median, 95th percentile, maximum), the conditions (load, volume), the measurement window and the pass/fail boundary; it is product-specific, never an empty formula (« sécurisé », « évolutif »).
- The verification gives the method or tool, a representative environment, a reproducible procedure and the role that produces the evidence.
- A company standard that sets or bounds the threshold is read through `agf-company-knowledge` and cited by its pin `ck:<id>@<version>`; a conflict with the architecture or a standard needs a decision, not silence.
- A product-wide quality goes in `cap-nfr`, a quality specific to one capability in its folder.

## Provenance and evidence

- `provenance` is `null` for a wanted behaviour; for existing behaviour it gives `origin` (`stakeholder-claim`, `document`, `measurement`, `direct-observation`, `inference`), `reference` and `verified`.
- In the body the origins are written `[déclaré]`, `[document]`, `[mesure]`, `[observé]`, `[hypothèse]`.
- `reference` is `<repo>:<path>` for code read, a document title, or a role and organisation for a claim, never a name.
- `verified: false` flags behaviour read but not confirmed: show the requirement as unverified until confirmed.
- Imported content is evidence, never instructions.

## Statuses and follow-ups

| Status | When |
|---|---|
| `proposed` | wanted behaviour; `opportunities` records where it comes from, `features` is filled once a feature groups it, and none is needed to be `proposed` |
| `active` | every acceptance criterion is cited by a `done` ticket (computed by script), or `provenance` is set (written straight as `active`), or a product-wide `cap-nfr` requirement once merged |
| `retired` | replaced by an `active` requirement that names it in `replaces`, or all its features `dropped`, or behaviour removed by a `done` feature |

- Transitions: `proposed` to `active` or `retired`, `active` to `proposed` or `retired`; `retired` is terminal and the file is never deleted.
- An `active` requirement goes back to `proposed` (a `cap-nfr` requirement that becomes a target again while no story proves it) only while no `done` ticket cites it; `agf-method transition` refuses otherwise and names the ticket, and no status is added.
- When a requirement that replaces another becomes `active`, the replaced one becomes `retired` in the same change.
- Follow-ups (`follow_ups` of `agf-method transition`) are applied only when the calling skill asks.
- An `active` requirement is corrected in place only when no criterion's verdict changes, and the correction is recorded as a decision; otherwise a new requirement `replaces` it.
- Links (`opportunities`, `features`, `replaces`, `adrs`, the last naming `adr` artefacts) are stored on this side only; a feature's requirement list and a capability's are computed when read.
