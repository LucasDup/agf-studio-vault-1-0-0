# Breakdown logic · BMAD-IHM, from opportunities to the first stories

Coordinator's notes, 2026-10-20. English, as the test brief asks. This file is not an artefact: it records how the product was cut for delivery, what was rejected, and where the method gave no guidance. The artefacts it explains are in `product-knowledge/opportunities/`, `product-knowledge/capabilities/*/req-*.md` and `product-delivery/features/`.

## 1. Starting point

- The product exists: every story of the five BMAD epics is `done` (sprint status of 2026-09-27). What remains is what the sources carry: the deferred code-review findings (`deferred-work.md`), the growth list of the planning PRD (v2), and the sponsor's commitments the code cannot deliver (CI on a real runner, accessibility audit, compliance dossier).
- The method's own path was followed: opportunities (opp-001 to opp-012, agf-opportunity), ranking (agf-next-opportunity), requirements `proposed` (req-001 to req-014, agf-capability), features (ftr-001 to ftr-004, agf-feature), then the breakdown of the first feature (agf-breakdown). The user chose that the vault describes BMAD-IHM as it exists and that Task 2 breaks down its remaining work.

## 2. Criteria, in the order they were applied

1. **Deliverable by the factory.** A feature must be code the factory's builder can change and a test can prove. Opportunities that are organisational (opp-011 external accessibility audit, opp-012 compliance dossier) or blocked on a product decision (opp-005 multi-project, open on `prd#q2`) do not become features now; they stay `new` with their evidence.
2. **Value for the sponsor's next milestone.** The one dated event the sources name is the demonstration of the four regulatory acceptance scenarios to the risk and compliance department (PRD « Visé »). The ranking put opp-010 first on that ground. The first feature is the one that makes that demonstration true in CI.
3. **Dependencies.** B (observability of the proof chain) needs the failure-path tests of A to exercise its signals; C (guard-rails) touches the same CI job A relies on (the requirements session found that req-009 would break the e2e job unless the `test` profile is set, see `cap-administration#q1`); D is independent. Hence A → B → C, D.
4. **Risk.** Integrity of the proof chain is the product's reason to exist (adr-001 to adr-003); work on it comes before front-end hardening. The failure paths of signing and backfill (opp-001) were therefore attached to A, not left in a later « tests » feature.
5. **Walking skeleton.** A is the thinnest end-to-end slice that proves the whole chain: the four existing scenarios running as a blocking gate on a real runner, with OpenSSL installed by the pipeline. It changes little code and much proof. The breakdown of A is asked to name its own thinnest story (a CI job that runs what already exists) before adding the failure-path tests.
6. **Size.** Three or four requirements per feature, six « terminé quand » checks each (the template's maximum), at most eight tickets per breakdown (the breakdown skill's ceiling). Opportunities were capped at twelve by grouping the deferred items by theme rather than by finding.

## 3. Alternatives rejected

- **One feature per opportunity.** Rejected: opp-001 (test gaps) and opp-004 (guard-rails) each spread over three capabilities and would give features with no single outcome; the themes were recut into A to D by outcome (demonstrated, observable, bounded, resilient).
- **One « hardening » feature for opp-001 to opp-004.** Rejected: it would have 11 requirements, more than six checks can cover, and no single demonstrable outcome.
- **Cutting by epic or by role**, as BMAD's epics or the RBAC roles suggest. Rejected at the capability stage (report 02a) for the same reason the method gives: a role or an epic crosses behaviours; features group requirements of several capabilities (A spans cap-nfr, cap-audit, cap-journal-preuve).
- **Starting with D (front-end hardening)**: cheapest and least risky, but no regulatory value and no dependency relief. Rejected on criterion 2.
- **Merging B and C** (both touch the WORM copy): rejected because C retries before declaring failure while B counts failures; the two requirements cite each other in « Hors périmètre » instead, which keeps each feature independently deliverable.
- **Multi-project as the first growth feature** (opp-005, ranked 8th): rejected until the sponsor answers `prd#q2`, since the code already stores several projects and the planning says one; a feature written now would guess the answer.
- **A KPI-driven order.** Not possible: no KPI exists (`prd#q1` open), so the ranking's impact criterion fell back on PRD sections.

## 4. Where the method gave no guidance (gaps)

1. **Sequencing features.** `agf-next-opportunity` ranks opportunities (organisations, deadline, impact) but nothing ranks or orders features, and with no deadline in any source the ranking degenerates to the sponsor's phrasing (« v2 », « post-MVP »). The order A → B → C → D was decided by the coordinator on criteria 2 to 5 above; the method has no place to record that order except each feature's prose and `depends_on`.
2. **Meaning of `depends_on` on a feature.** The template has the field, the brief wrongly said it did not; nothing says whether it carries a hard prerequisite (B cannot build without A) or a chosen order (C after B by priority). Here it holds only the hard one (B on A).
3. **Headless order of requirement and feature.** `path.md` says the PM writes the feature, then the analyst writes the requirements it delivers; the headless feature skill refuses to create a feature that names no `proposed` requirement. The coordinator therefore ran the analyst first, with the feature scopes given in prose, then the PM. The sequence works but is the reverse of the documented path.
4. **No walking-skeleton notion.** Neither the feature skill nor the breakdown references name the thinnest end-to-end slice as a goal; `slice.md` and `tree-rules.md` cut a feature into stories but do not say which story goes first for proof rather than for dependency. The brief asked for it explicitly.
5. **No increment above the feature.** The method has features and stories but no release, milestone or increment that would say « A and B before the demonstration »; the order lives in this file and in the features' prose.
6. **Opportunities that are not product changes.** opp-011 and opp-012 are work for the sponsor, not for the product; the opportunity type has `parked` and `dropped` but no state for « accepted, not a feature », and no `Questions ouvertes` section to carry the doubt.
7. **Gates in a coordinated run.** The `validated` gate needs a person; the coordinator confirmed it as « coordinateur » after reading the feature. The method says what a reviewer role may confirm in a factory vault, but not what a coordinating agent outside the factory may.
8. **Linking a requirement to its feature.** The Group step has no script; the PM session edited `features:` by hand in fourteen files.
9. **Requirement gaps found by the feature review** (signing timeout, breaker scope) can only become open questions on the feature; no headless path sends them back to the analyst as an update request.

## 5. Decisions the coordinator took alone (assumptions to confirm)

- The four features and their order, as above.
- opp-001's failure-path items go to A (proof) and C (retry), not to a separate testing feature.
- opp-005, opp-006, opp-007, opp-008, opp-009, opp-011 and opp-012 stay `new`, unpromoted, until the sponsor decides.
- The `validated` gate of ftr-001 was confirmed by the coordinator, not by the Product Manager role.

## 6. The first breakdown (ftr-001)

To be completed from the breakdown session's report: the ticket set in build order, the walking-skeleton story, and the rules of `slice.md` and `tree-rules.md` that shaped the cut.

Completed from report 06c (agf-breakdown, headless, 2026-10-20). Six stories, no spike, no bug, coverage complete on the first run (13 criteria of req-001 to req-004 all cited), all `draft` until the Product Manager's Accept.

| Order | Story | Role | Depends on | What it proves |
|---|---|---|---|---|
| 1 | sty-001 · the acceptance-scenario job runs the four scenarios on the CI runner | devops | — | the walking skeleton: the job that exists today skips every scenario because the database command is unset, so it is green without proving anything |
| 2 | sty-002 · a skipped or missing scenario fails the job and blocks the merge | devops | sty-001 | the gate bites |
| 3 | sty-003 · the export scenario rejects a tampered archive and names OpenSSL when it is missing | builder | sty-001 | verification outside the system |
| 4 | sty-004 · the backend test job gets a database and a signing service | devops | — | delivery-only, no requirement: without it the journal's failure tests never run in CI |
| 5 | sty-005 · a journal write refused by the signing service leaves no trace and can be replayed | builder | sty-004 | failure path of the proof chain |
| 6 | sty-006 · the backfill completes after an interruption and never reports success on failure | builder | sty-004, sty-005 | the other failure path |

Slicing rules that shaped it (`tree-rules.md`): the first ticket is a tracer with no prerequisite; a criterion is cited once, never copied; parallel tickets touch separate jobs or files (sty-002 and sty-003 can run in parallel after sty-001; sty-004 can start at once). Alternatives the session rejected: one CI story for all of req-001 and req-002 (eight criteria, not thin); folding the OpenSSL install into sty-003; a spike for the signing timeout (a test value suffices, the setting is a question); a bug for the suspected duplicate-row defect (no reproduction possible without a stack, so it is a `[hypothèse]` question on sty-005). The gaps the breakdown added to section 4: a product « scenario » is not a test case in the JUnit report (the method has no mapping rule); a criterion that is a platform setting rather than code (merge blocked by a failed pipeline) has no ticket shape; `ticket.md` forbids code paths in tickets while `slice.md` asks for them.

## 7. What happens next

The method's next steps, not run in this test: the Product Manager's Accept of ftr-001 (verdict recorded as a decision), then `transition.py` sets the feature and its stories `ready`; the factory's builder takes sty-001 first. ftr-002 to ftr-004 wait, `draft`, for their own gate.
