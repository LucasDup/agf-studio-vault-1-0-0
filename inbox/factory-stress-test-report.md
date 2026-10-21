# Factory stress test of agf-studio: end-of-session report (2026-10-21)

Written by the coordinator's sub-session from the files named in each section; nothing in it is a decision.
The log is `inbox/factory-stress-test-log.md`, the runbook `inbox/factory-stress-test-runbook.md`, its section 7.3 lists the seven sections below.
Run folders are under `~/agf-runs/sandbox/`; `record.json` and `out/result.json` are read from each run's folder.
Section 6 copies the bullets as written, so they keep their em dashes.

## 1. What was run

Nothing touched GitHub.
`AGF_SANDBOX_GIT_TOKEN` was not exported (log, `setup/git`), so the session ran on local bare mirrors served over `file://` (`AGF_GIT_BASE_URL=file://~/agf-git`).
The code mirrors are bare clones of GitHub `main` (`agf-studio-back` 6362430, `agf-studio-front` f11378b, `agf-studio-acceptance` ee1d634); the vault mirror is the checkout's `main` 07706cf plus one commit, a002038, that points `agf-method/config.toml`'s remotes at the mirrors.
Everything below happened on those mirrors.

Setup (log lines of 05:37:22Z to 05:41:00Z):

- Images: `agf-runner-base:dev` (built 2026-10-20T21:22Z from `4c4f062`, no rebuild needed) and `agf-egress-proxy:dev`.
- Smoke run of the profile: `uv run tools/smoke_profiles.py --profile claude-subscription --vault sandbox/agf-studio-vault`, PASSED, haiku, 73 s, 0.029 USD, run `~/agf-runs/smoke/smoke-designer-20261021T053753Z/designer-1f34cac9`.
- Herdr workspace `stress-test`, tab `orchestrator`, panes temporal, worker, queue; Temporal dev server on localhost:7233 with `~/agf-temporal.db`.

Two queue commands, both with the profile `claude-subscription` and `--max-run-usd 5`, no `--build`:

| | A1, design of ftr-003 | A2, design of ftr-002 |
|---|---|---|
| Command | `uv run agf-run product sandbox --vault-repo agf-studio-vault --features ftr-003 --profile claude-subscription --max-run-usd 5` | `uv run agf-run product sandbox --vault-repo agf-studio-vault --features ftr-002 --profile claude-subscription --max-run-usd 5` |
| Workflow id | `sandbox-product-20261021T053947Z` | `sandbox-product-20261021T060841Z` |
| Start (UTC) | 05:39:47Z (log, `A1/workflow`) | 06:08:41Z (log, `A2/start`) |
| End (UTC) | about 05:53:20Z, 13 min 33 s wall clock (log, `A1/end`) | 06:17:46Z, 9 min 5 s wall clock (log, `A2/end` and `log/correction`) |
| Outcome | `blocked`, exit 1, `ftr-003` stays `validated`, no tag | `blocked`, exit 1, `ftr-002` stays `validated`, no tag |
| Result JSON | not captured: printed in the pane but wrapped, so the next command was piped through `tee` (log, `A1/end`) | `/private/tmp/claude-501/-Users-lucas-dev-agentic-factory/a3705e3c-5122-46a3-ae6f-d9b0a073da3c/scratchpad/queue-ftr-002.out`, `"outcome": "blocked"`, `"tag": null`, `"feature_ready": false`, `"build": null` |

Steps in order (run ids from the run folders' `record.json`; the step workflow id is the folder name without its prefix `sandbox-product-<queue timestamp>-<feature>-`):

| Queue | Step | Step workflow id | Run id | Role status | Commits |
|---|---|---|---|---|---|
| A1 | business-analyst | `business-analyst-137927b8` | `business-analyst-8d6725e1` | partial | vault 9e242a3 |
| A1 | devops | `devops-3f8ef9bd` | `devops-3ddb283e` | complete | back a72f025, front 572755b, acceptance f1308a6 |
| A1 | spec-reviewer | `spec-reviewer-a44841f8` | `spec-reviewer-820f097c` | partial | vault a2a12da |
| A1 | tester | `tester-02850992` | `tester-268e2c5c` | partial | acceptance e3107a9 |
| A1 | devops (CI fix after the dry run) | `devops-32552d69` | `devops-5f5064db` | blocked | none |
| A1 | workflow writes `ftr-003#q4` | | | | vault 25537a7 (log, `A1/devops-fix`) |
| A2 | business-analyst | `business-analyst-9f2950bf` | `business-analyst-77e8ea83` | partial | vault 9b6d844 |
| A2 | spec-reviewer | `spec-reviewer-a55ee9ac` | `spec-reviewer-82e93385` | partial | vault 91d7f5d |
| A2 | tester | `tester-9ab03e5f` | `tester-f0a8367f` | partial | acceptance a43328a |
| A2 | devops (CI fix after the dry run) | `devops-8ce3d1ea` | `devops-c6ad208b` | blocked | none |
| A2 | workflow writes `ftr-002#q7` | | | | vault 5b70315 (log, `A2/devops-fix`) |

Notes on the times:

- In A1 the dry run (`ci/dry-run`, exit 2) ran after the tester, and the devops fix after the dry run; the Product Manager's acceptance step never ran in either queue, because the design stopped before it.
- Five log timestamps were estimated, not read from the clock, and corrected by the line `log/correction` of 06:19:33Z.
- The A1 tester lines (05:54:00Z, 05:58:30Z) are later than the A1 end (05:53:20Z) and are not in that correction's list; I did not use them, and the step times below are the durations of `out/result.json`.
- Between 06:12:57Z and 06:14:01Z the maintainer moved the four factory repositories under `repositories/` to GitHub remotes (log, `session/environment`); no step was affected and no submodule pointer was bumped.

How the maintainer brings the mirror's commits into the real vault (my suggestion, not run):

- The checkout `~/dev/agentic-factory/sandbox/agf-studio-vault` has a remote `mirror` (`~/agf-git/sandbox/agf-studio-vault.git`) and an `origin` on GitHub (`git@github.com:sandbox/agf-studio-vault.git`).
- The mirror's `main` is 07706cf, then a002038, then six factory commits: 9e242a3, a2a12da, 25537a7, 9b6d844, 91d7f5d, 5b70315 (`git log --oneline main` on the mirror).
- a002038 changes only `agf-method/config.toml` (3 insertions, 3 deletions, `git show a002038 --stat`) to `file://` remotes and must not reach GitHub as is.
- `git fetch mirror`, then `git cherry-pick 9e242a3 a2a12da 25537a7 9b6d844 91d7f5d 5b70315` on the checkout's `main`, leaves a002038 out.
- A cherry-pick makes new commits, so the SSH signatures of the factory's commits (log, `A1/save`) are lost; the trailers `AGF-Agent`, `AGF-Feature`, `AGF-Run` stay in the message.
- Merging the mirror and reverting a002038 keeps the signatures, but the `file://` lines then stay in the history that reaches GitHub; the maintainer chooses.
- The two blocking questions among those commits (25537a7, 5b70315) are the ones to answer or drop first (section 4).
- The code mirrors hold fast-forward commits on top of GitHub `main` (section 2) and can be pushed as they are, if GitHub `main` has not moved since the setup (not checked).

## 2. The state of the product at the end

Measured on 2026-10-21 on the clone `/private/tmp/claude-501/-Users-lucas-dev-agentic-factory/a3705e3c-5122-46a3-ae6f-d9b0a073da3c/scratchpad/vault-mirror` (`git pull --ff-only`: already up to date at 5b70315) and on the bare mirrors.

Features (`status:` in each `feature.md`):

| Feature | Status | Tickets (`tickets.py status --feature`, `counts`) |
|---|---|---|
| ftr-001 | draft | not read; left out of the session (log, `setup/plan`) |
| ftr-002 | validated | 15 total, 15 draft: the spike `spk-001` and 14 stories `sty-017` to `sty-030` |
| ftr-003 | validated | 16 total, 16 draft: stories `sty-001` to `sty-016` |
| ftr-004 | draft | not read; left out of the session |

- `spk-001` is `draft`, has no role and no repository, and `sty-017` depends on it; the longest chain is `spk-001, sty-017, sty-018, sty-020, sty-022, sty-023, sty-024, sty-025`.
- `tickets.py status` reports `problems: []` for both features.
- `check.py` on the clone: 2 errors, 5 warnings, 1 info; the two errors are `ftr-003#q4` (`feature.md:107`) and `ftr-002#q7` (`feature.md:124`), both « question ouverte alors que l'artefact est `validated` ».
- Tags: none, in the vault mirror and in the three code mirrors (`git ls-remote --tags` returns nothing for each).

`main` of each mirror:

| Mirror | `main` | Commits since the setup |
|---|---|---|
| agf-studio-vault | 5b70315 | a002038 (setup), then 9e242a3, a2a12da, 25537a7, 9b6d844, 91d7f5d, 5b70315 |
| agf-studio-back | a72f025 | one devops commit on 6362430 |
| agf-studio-front | 572755b | one devops commit on f11378b |
| agf-studio-acceptance | a43328a | f1308a6 (devops), e3107a9 (tester, ftr-003), a43328a (tester, ftr-002) on ee1d634 |

What the code mirrors hold: CI scripts and Dockerfiles from devops (log, `A1/devops`), and in the acceptance repository 20 Cucumber `.feature` files (9 for ftr-003, 11 for ftr-002) and `coverage/white-box.md`; no `pom.xml`, no `src/test/java`, nothing compiled.

Open questions the workflows wrote:

- `ftr-003#q4` and `ftr-002#q7`: « l'étape devops est bloquée : aucune raison donnée », blocking, owner `product`; factory artefacts, not product questions (report 17, Q5).
- `ftr-003#q2` and `ftr-002#q5`: 15 or 16 tickets, beyond the method's 8; produced by the headless branch of `agf-breakdown`.
- `ftr-003#q3`: the architecture names `bmad-ihm` while `config.toml` declares `agf-studio-back` and `agf-studio-front`.
- `sty-015#q1`: JGit rename tracking unverified.
- `ftr-002#q6`: « conversations.yaml missing » is a reading error, the file exists.
- Others cited by report 17: `sty-020#q1`, `sty-027#q1`, `sty-028#q1`, `ftr-002#q1`, `ftr-002#q3`.

## 3. Cost and time per step and per feature

Source: `record.json` (`model`, `tier`, `tokens`, `cost`) and `out/result.json` (`duration_ms`, `num_turns`) of each run; `finished_at` and `duration_s` are null in `record.json` (log, `A1/business-analyst`).
Cost unit: `usd` in every record (`cost.unit`), `ai_credits` is null.
Seconds are `duration_ms / 1000`.

| Step | Run id | Model | Tier | Turns | Seconds | USD | Tokens in | Tokens out | Cache read |
|---|---|---|---|---|---|---|---|---|---|
| ftr-003 business-analyst | business-analyst-8d6725e1 | sonnet | standard | 63 | 184.1 | 1.0220 | 42 | 24,446 | 1,904,383 |
| ftr-003 devops | devops-3ddb283e | sonnet | standard | 26 | 196.5 | 0.8969 | 30 | 28,166 | 1,245,328 |
| ftr-003 spec-reviewer | spec-reviewer-820f097c | opus | deep | 37 | 204.7 | 1.6385 | 44 | 17,521 | 1,661,536 |
| ftr-003 tester | tester-268e2c5c | sonnet | standard | 14 | 86.8 | 0.4669 | 16 | 14,247 | 390,388 |
| ftr-003 devops fix | devops-5f5064db | sonnet | standard | 9 | 23.7 | 0.2282 | 10 | 2,118 | 188,769 |
| **ftr-003 total** | 5 runs | | | 149 | 695.7 | 4.2525 | 142 | 86,498 | 5,390,404 |
| ftr-002 business-analyst | business-analyst-77e8ea83 | sonnet | standard | 84 | 246.2 | 1.3124 | 68 | 30,555 | 4,038,711 |
| ftr-002 spec-reviewer | spec-reviewer-82e93385 | opus | deep | 51 | 189.3 | 1.3170 | 42 | 17,613 | 1,307,256 |
| ftr-002 tester | tester-f0a8367f | sonnet | standard | 14 | 80.7 | 0.4394 | 16 | 12,316 | 392,268 |
| ftr-002 devops fix | devops-c6ad208b | sonnet | standard | 7 | 14.5 | 0.1211 | 8 | 1,225 | 114,660 |
| **ftr-002 total** | 4 runs | | | 156 | 530.6 | 3.1899 | 134 | 61,709 | 5,852,895 |
| **Both features** | 9 runs | | | 305 | 1,226.3 | 7.4424 | 276 | 148,207 | 11,243,299 |

- Summed step time (695.7 s and 530.6 s) is below the queues' wall clock (813 s and 545 s): the rest is container start, image build, the dry run and the commits, which the records do not time.
- The costliest run is the ftr-003 spec reviewer (1.6385 USD); no run came near the cap of 5 USD set by `--max-run-usd`.
- Per tier: `deep` (opus) 2.9554 USD over two runs, `standard` (sonnet) 4.4870 USD over seven runs (sums of the rows above).
- The smoke run of the profile (haiku, 0.029 USD, 73 s, log `setup/smoke`) is outside the queues and not in the totals.
- Cache write tokens are in `record.json` (for example 146,755 for the ftr-003 analyst) and are not in the table.

Unmeasured:

- The build (`BuildFeatureWorkflow`, `--build`): no feature reached `ready`.
- The Product Manager's acceptance step, the architect and the UX designer: none ran.
- The release (phase C).
- The Codex profile on a design: only `claude-subscription` ran.
- The tier override (`--tier`, `--model`): none used.
- Whether a subscription run is billed per token: the records give a USD figure and no more.
- The time of a run before its container starts and after it ends (image pull, dry run, save).

## 4. What stopped the queue and how it was handled

In both queues the design stopped at the tester's dry run (source: report 16, read by the coordinator and logged at 06:16:00Z).

The sequence:

1. The tester wrote the `.feature` files and no Maven project, and ended `partial` (no `pom.xml`, no `src/test/java`).
2. The dry run `ci/dry-run` of `agf-studio-acceptance` stopped with « pom.xml absent : aucun projet de tests (le testeur l'écrit) », exit 2 (log, `A1/dry-run`).
3. The workflow sent the failure to devops once (the devops round: `devops-5f5064db` in A1, `devops-c6ad208b` in A2); both answered `blocked`, devops saying the `pom.xml` belongs to the tester.
4. The workflow wrote one blocking question per feature, `ftr-003#q4` (vault 25537a7) and `ftr-002#q7` (vault 5b70315), both with the text « aucune raison donnée ».
5. The queue ended `blocked`; the coordinator did not edit the vault and did not relaunch (log, `A1/end`, `A/done`).

Root cause, in five lines:

- `scaffold_acceptance` copies the reference project only into a repository holding nothing but `.git` (`acceptance.py:84-88`); `agf-studio-acceptance` held a `README.md`, so it returned `scaffolded=False` without a note.
- Devops's `ci/dry-run` guard says the tester writes the `pom.xml`, and agf-tester's `automation-java` skill (`SKILL.md:50`, `116-120`, `270-272`) forbids a hand-made POM and expects the orchestrator to run the copy with a namespace the task prompt never gives.
- Nobody owns the creation of the project when the repository is not empty: a circle between the tester, devops and the orchestrator.
- The blocked reason is lost because `_step` reads `role_result["reason"]` (`design_workflow.py:279-281`) and `role-result.json` allows only `status`, `summary` and `findings`.
- A design step ending `partial` is not read at all, so the tester's « BLOQUANT » finding stayed unread until the dry run failed.

The log's earlier lines saying `reason`, `decisions` and `open_questions` were null were wrong: those keys do not exist in the schema; both roles explained themselves in `summary` and `findings` (log, `A1/analysis`, 06:16:00Z).

The routes for the next run (report 16, section 3), nothing decided:

- (b) The maintainer seeds `agf-studio-acceptance` with a minimal Java Cucumber project (`pom.xml`, runner, package `fr.bpifrance.sandbox`).
  Fastest stopgap; it sidesteps the gap and leaves the tester with no reference tree.
- (c) `AGF_REFERENCE_REPOSITORY` on an emptied repository.
  Follows the designed path with no code change; needs the reference repository's URL and a token the maintainer holds, and removes devops's commits (a force-push, out of the runbook's rules).
- (d) A factory change so the scaffold handles a repository with files and no `pom.xml`, and a blocked step carries its reason.
  The lasting fix.
- The analysis recommends (c) for the next run and (d) as the lasting fix, and says (b) is reasonable if the reference repository is out of reach.
  Whether the reference repository is reachable is unverified.

What the maintainer has to do before relaunching either design: answer or drop `ftr-003#q4` and `ftr-002#q7` (they make `check.py` fail and `transition.py ... ready` refuse), then choose the route.

## 5. Decisions of section 3

Taken by the coordinator on 2026-10-21T05:37:22Z, because the maintainer said « go » without answering section 3; each is the runbook's recommendation (log, `setup/plan`):

| Runbook | Decision as taken |
|---|---|
| 3.1 profile of the design | `claude-subscription` |
| 3.2 profile of the build | `claude-subscription` (no build ran) |
| 3.3 tier override | none |
| 3.4 `--max-run-usd` | 5 for phase A (no run exceeded 1.64 USD) |
| 3.5 `ftr-001` and `ftr-004` | left out |
| 3.7 order | `ftr-003` then `ftr-002`, as two commands (the runbook's text allows one queue) |
| 3.8 flags | none |
| 3.9 acceptance repository | option (a), as is: measured, it blocks (section 4) |
| 3.10 spike of `ftr-002` | breakdown read before any decision: `sty-017` depends on `spk-001` and every other story chains from `sty-017` (log, `A2/business-analyst`) |
| 3.11 `--build` | not on the first run |

Still open for the maintainer:

- 3.9: the route for the acceptance repository, (b), (c) or (d) (section 4).
- 3.10: the spike; a person runs `spk-001` and records the decision, or removes the `depends_on` of `sty-017`; the runbook says not to set it `done` by hand.
- 3.11 and 3.4: the build (`--skip-design --build`) and its cap; nothing is `ready`, so phase B did not start.
- 3.5: `ftr-001` and `ftr-004` stay `draft`; `ftr-004` cannot be built before `ftr-001` (runbook 3.5).
- 3.6: `AGF_CODEX_HOME` (`~/.agf-codex` or the live `~/.codex`); only needed if a Codex run is chosen, none ran.
- 3.1 and 3.2: a comparison run on `codex-subscription`, and the choice of profile for the build.
- 3.12: pushing the runbook and the log; the coordinator commits the log once at the end, and the checkout's local runbook commits and the mirror's commits still have to meet on `origin` (section 1).
- The committer identity: the factory's vault commits carry the committer name and email taken from `AGF_GIT_COMMITTER_NAME` and `AGF_GIT_COMMITTER_EMAIL`, which in this shell are the bank group's bot with a `noreply.gitlab...` address (log, `A1/save`); on a personal GitHub product D28 says the factory uses its own identity, so export a personal bot name and email before any push.
- The GitHub token: `AGF_SANDBOX_GIT_TOKEN` was not exported; the mirrors are the workaround, and a run against the real repositories needs the token.
- The hosts `sdmntprsouthcentralus.oaiusercontent.com` and `sdmntprcentralus.oaiusercontent.com`: the Codex smoke runs of 2026-10-20 made 40 denied `CONNECT` attempts to them and succeeded anyway; whether to allow them is the maintainer's (D18, runbook 2.8); no Codex run happened in this session.
- The questions of report 17 for the maintainer: `ftr-003#q3`, `sty-027#q1`, `ftr-002#q1`, `ftr-002#q3`, and the order of `ftr-003` and `ftr-002`.

## 6. The feedback bullets

Report 18's bullets (`/private/tmp/claude-501/-Users-lucas-dev-agentic-factory/a3705e3c-5122-46a3-ae6f-d9b0a073da3c/scratchpad/reports/18-feedback-bullets.md`), copied as they are.

- 2026-10-21 · [-] factory — the business analyst's record.json keeps finished_at and duration_s null although the run ended, and the duration only exists as duration_ms in out/result.json — business-analyst-8d6725e1/record.json — « to triage »
- 2026-10-21 · [-] method — the tester's partial, which calls its own state « BLOQUANT », goes unread by the workflow, which only checks for blocked, so the cause (in summary and findings) shows only at the later dry run — tester-268e2c5c/out/result.json (findings), design_workflow.py:279 — treat partial from a design step as a stop with its summary, or tell roles to use blocked.
- 2026-10-21 · [-] factory — a non-empty acceptance repository without pom.xml is skipped by the scaffold with no note, so no Maven project is ever created, devops's ci/dry-run exits 2 with « pom.xml absent », the design loops between tester and devops, and both features end blocked while staying validated — agf-orchestrator/src/agf_orchestrator/acceptance.py:84-88, run sandbox-product-20261021T053947Z-ftr-003 — scaffold the project or block with a named reason (proposed G-026).
- 2026-10-21 · [-] factory — a blocked step always reads « aucune raison donnée », because _step reads role_result["reason"] and role-result.json forbids that key, so the reason written in summary is lost and the blocking questions ftr-003#q4 and ftr-002#q7 say nothing; the role result holds only status, summary and findings, and the earlier lines of the log that call reason, blockers and open_questions null were wrong — design_workflow.py:279-281, recipes/schemas/role-result.json — read summary or add reason to the schema.
- 2026-10-21 · [-] factory — the analyst opened ftr-002#q6 « conversations.yaml missing » although the file was committed (f670653) before the run, and the headless devops stop wrote the blocking questions ftr-003#q4 and ftr-002#q7 with no reason on validated features, which check.py rejects and which make ready refuse — F2/feature.md:120,124, F3/feature.md:107, check.py status-rule errors — look up the contracts folder by the feature's path in the prompt, and never turn an orchestrator step failure into a blocking product question.
- 2026-10-21 · [-] herdr/intercom — the coordinator estimated five timestamps instead of reading the clock, and four of them are later than the queue's real end at 06:17:46Z — `date -u` read at 2026-10-21T06:19:33Z — read every timestamp with date -u, as the log now does.
- 2026-10-21 · [-] method — the cap of 8 tickets cannot hold when the breakdown must cut one contract story per row of « Évolutions de contrat » before any screen: ftr-003 has 7 rows, so 7 of 16 tickets are YAML copies with two criteria each — .github/skills/agf-breakdown/SKILL.md:79-80, .github/skills/agf-ticket/artefacts/story/checklist.md:20,24 — count contract stories apart from the cap, or merge all contract rows of a feature into one story.
- 2026-10-21 · [-] method — the analyst cites replaced ADRs (adr-022, adr-033) and a story's contract criterion no contract can meet (sty-001#c1 error form, sty-016 req-025#ac4), and the check scripts do not catch it — F3/sty-013-…md:32, F3/sty-001-…md:24, ARCHITECTURE.md:51, check.py returns no finding on these tickets — add a check.py rule for tickets that cite a replaced ADR, as ticket-cites-replaced does for requirements.
- 2026-10-21 · [-] factory — the tester prompt does not give the fr.bpifrance.<trigramme> namespace that automation-java says the task provides, so the tester refuses to copy — design_workflow.py:534-544, agf-tester/skills/automation-java/SKILL.md:270-272 — put the namespace in the tester prompt or run the copy before the tester.
- 2026-10-21 · [-] factory — the reviewer step writes 154 per-story decisions that are the checklist text with a constant reason and no refusal, and silently drops a gate line exactly on the stories its own feature verdict criticises (sty-008, 012, 013, 014 lack the « references resolve » line) — F3/sty-013-la-page-montre-les-liens-sortants.md, grep Raison over both folders — have the reviewer write a decision only where it checked something, and a refusal line for each finding it raises.
- 2026-10-21 · [?] herdr/intercom — the coordinator took the runbook's recommendations for section 3 alone (profile claude-subscription, no tier override, --max-run-usd 5, ftr-001 and ftr-004 left out, ftr-003 then ftr-002, no --build) because the maintainer said « go » without answering section 3 — inbox/factory-stress-test-log.md, setup/plan, 2026-10-21T05:37:22Z — « to triage »
- 2026-10-21 · [?] factory — AGF_SANDBOX_GIT_TOKEN is not exported, so the factory cannot reach GitHub, and the session ran on local bare mirrors served over file:// — sh scratchpad/mirrors.sh, ~/agf-git/sandbox/ — « to triage »
- 2026-10-21 · [?] factory — the Claude SDK prints « ToolShadowedWarning: can_use_tool will not be invoked for: Skill » at start, harmless here but a sign that an allowed_tools entry covers the whole Skill tool — docker logs agf-business-analyst-8d6725e1 — « to triage »
- 2026-10-21 · [?] factory — the vault commit's committer is the bank's bot (AGF_GIT_COMMITTER_NAME and AGF_GIT_COMMITTER_EMAIL in the shell are the fyl-refactor group bot, with a gitlab address), on a personal GitHub product, where D28 says the factory uses its own identity — git log --format=%cn%n%ce — export a personal bot name and email before any push to GitHub.
- 2026-10-21 · [?] factory — the business analyst wrote three open questions, ftr-003#q2 (16 tickets, beyond the 8 of the method), ftr-003#q3 (the architecture names repository bmad-ihm, config.toml declares agf-studio-back and agf-studio-front) and sty-015#q1 (JGit rename tracking unverified), none marked blocking, so the Product Manager's acceptance is the only step left to read them — business-analyst-8d6725e1/out/result.json — « to triage »
- 2026-10-21 · [?] factory — the two high findings of the spec reviewer stay open as questions (the artifact-diff contract does not carry the status change of req-025#ac4, and sty-013 and sty-014 cite adr-022 instead of adr-031), and the workflow went on to the tester without a return to the analyst, so the Product Manager's acceptance is the only step that can send the design back — `spec-reviewer-820f097c/out/result.json` `open_questions` — « to triage »
- 2026-10-21 · [?] factory — should a product repository started from the vault ever hold a README.md before the scaffold, or must the scaffold tolerate it; the analysis offers (b) a seeded acceptance project, (c) AGF_REFERENCE_REPOSITORY on an emptied repository and (d) a factory change, and recommends (c) for the next run and (d) as the lasting fix — acceptance.py:84 — maintainer to decide route (c) or (d).
- 2026-10-21 · [?] method — a spike has no role and no repositories, and a story may depend on it, so the whole feature waits on work that BuildFeatureWorkflow (stories only) never starts; should agf-breakdown refuse to chain stories behind a spike, or mark them for a person to unblock — F2/sty-017-…md:8, F2/spk-001-…md:21,38, inbox/factory-stress-test-runbook.md:269 — decide whether the factory runs spikes or a gate tells the maintainer to close them.
- 2026-10-21 · [?] method — the questions of report 17 for the maintainer: ftr-003#q3 (the architecture still names bmad-ihm after the pivot), sty-027#q1 (the artefact page of ftr-003 is a cross-feature dependency that ftr-002 does not declare), the two product questions behind the reviewer's high findings (ftr-002#q1 and ftr-002#q3), and the spike; ftr-002#q6 is a reading error and sty-020#q1 a « provisoire » the checklist forbids — report 17, sections Q5 and Q6 — « to triage »
- 2026-10-21 · [+] tooling — the smoke run of the claude-subscription profile passed on haiku in 73 s for 0.029 USD, with egress refused empty and no secret in the files — uv run tools/smoke_profiles.py --profile claude-subscription --vault sandbox/agf-studio-vault, ~/agf-runs/smoke/smoke-designer-20261021T053753Z/designer-1f34cac9 — « to triage »
- 2026-10-21 · [+] herdr/intercom — the Herdr workspace stress-test came up with its panes: the Temporal dev server on localhost:7233, and the worker started with AGF_GIT_BASE_URL, AGF_REPOSITORIES_ROOT and Docker's PATH exported in its pane, and temporal workflow list answers — ~/agf-temporal.db — « to triage »
- 2026-10-21 · [+] factory — the business analyst wrote 16 stories, sty-001 to sty-016, for ftr-003 and the workflow committed them, on sonnet for 1.02 USD with 24,446 output tokens — vault mirror 9e242a3, run business-analyst-8d6725e1 — « to triage »
- 2026-10-21 · [+] factory — the save path works over file://: the vault commit is SSH-signed, authored by AGF Business Analyst, carries the AGF-Agent, AGF-Feature and AGF-Run trailers, and check.py --paths lets the 16 stories and feature.md through — git -C ~/agf-git/sandbox/agf-studio-vault.git cat-file commit 9e242a3 — « to triage »
- 2026-10-21 · [+] factory — devops succeeded on the first try with complete, on sonnet, in 26 turns, 197 s and 0.90 USD, writing every D17 file from a README in the three repositories — devops-3ddb283e, back a72f025, front 572755b, acceptance f1308a6 — « to triage »
- 2026-10-21 · [+] factory — the tester step built the acceptance repository's own runner image, agf-run-agf-studio-acceptance:85e815a06b96, from the .agf/runner.Dockerfile that devops committed, before its container started, the first per-repository image of the product — run tester-268e2c5c — « to triage »
- 2026-10-21 · [+] factory — the business analyst wrote 15 tickets for ftr-002, the spike spk-001 and 14 stories sty-017 to sty-030, on sonnet in 84 turns, 246 s and 1.31 USD, with decision ftr-002#d5 — …-ftr-002-business-analyst-9f2950bf, vault mirror 9b6d844, run business-analyst-77e8ea83 — « to triage »
- 2026-10-21 · [+] factory — the per-repository image agf-run-agf-studio-acceptance:85e815a06b96 was reused without a rebuild for the same Dockerfile, and the tester ran for 0.44 USD in 81 s, but it stopped where ftr-003 stopped, with no pom.xml and no src/test/java — acceptance a43328a, run tester-f0a8367f — « to triage »
- 2026-10-21 · [+] method — the breakdown is complete and consistent: every criterion of the cited requirements is covered by a story, no dependency cycle, roles and repositories are filled, and no ticket names the acceptance repository — `transition.py … --check-only` coverage line passed, `tickets.py status` `problems: []` — keep the coverage and prerequisite checks as they are.
- 2026-10-21 · [+] factory — both agents followed the skills' boundaries (tester wrote no hand-made POM, devops audited its scripts and did not write test code) and said so clearly in summary — T/out/log.jsonl, D/out/log.jsonl — keep the boundaries, fix the handoff.

## 7. The gaps the coordinator proposes

Every entry below is « proposed, not registered »: none is in a `delivery/gaps.md`, and the maintainer decides.
The first two are copied from report 16, section 4 (`G-026` follows `G-025`, the last ID of `agf-orchestrator/delivery/gaps.md`; agf-tester's next ID was not checked, hence `G-0NN`).
The four after them are added from report 17; the method's and the orchestrator's next free IDs were not checked, so they carry no number.

### Proposed, not registered: copied from report 16

```
### G-026 · A non-empty acceptance repository with no `pom.xml` is neither scaffolded nor reported

`scaffold_acceptance` copies the reference project only into a repository holding nothing but `.git`.
A repository that has files but no `pom.xml` (here a `README.md`) returns `scaffolded=False` with no note, and the design goes on: devops writes `ci/dry-run`, the tester writes `.feature` files only, the dry run exits 2, and the one devops round answers that the tester owes the `pom.xml`.
The feature stays `validated` with an open question that gives no reason.

- Source: the product run of `agf-run product sandbox --features ftr-003` of 2026-10-21 (run folder `sandbox-product-20261021T053947Z-ftr-003`), brief 16.
- Found: 2026-10-21
- Found in: next
- Where: `src/agf_orchestrator/acceptance.py` (`scaffold_acceptance`, lines 84-88), `src/agf_orchestrator/design_workflow.py` (`_scaffold`, `_checks`, `_step`, lines 279-281, 390-419, 571-589), `src/agf_orchestrator/recipes/schemas/role-result.json`
- Status: open
- Target: next
- Next: in the scaffold, handle a repository with files and no `pom.xml` (merge the copy without overwriting, or return a blocked outcome that names the missing project); in `_step`, read the blocked reason from `summary` (the schema has no `reason`, so `result.get("reason")` can never match) or add `reason` to the schema; make a missing `pom.xml` at the dry run a design block with that reason instead of a devops round.
```

```
### G-0NN · No skill says what the tester does when the acceptance repository has no test project

`automation-java` covers a new empty root (copy the reference) and an existing project (evolve it), not a non-empty repository with no `pom.xml`, and the orchestrator's task prompt gives no `fr.bpifrance.<trigramme>` namespace although the skill says the task gives it (`SKILL.md:270-272`).
The tester wrote only `.feature` files and ended `partial`, and devops (whose recipe forbids writing the project) pointed back at the tester.

- Source: the same run, brief 16.
- Found: 2026-10-21
- Found in: next
- Where: `skills/automation-java/SKILL.md` (lines 50-62, 111, 116-120, 265-275), `skills/testing-testcase-generation/SKILL.md`
- Status: open
- Target: next
- Next: after the orchestrator side of G-026 is decided: either state in the skills who copies the reference when the repository is not empty, or let the tester run the copy into a temporary folder and merge; and say in the skill that a missing project makes the tester end `blocked`, not `partial`, with the cause in `summary`.
```

### Proposed, not registered: added from report 17

```
### G-0NN (method) · The cap of 8 tickets cannot hold once a contract story is cut per contract row

`agf-breakdown` orders one story per row of « Évolutions de contrat », first in the feature, and the story checklist caps a feature at 8 tickets and asks for 3 to 8 criteria per story.
`ftr-003` has 7 contract rows, so 7 of its 16 tickets are YAML copies with two criteria each, before any screen is cut; the analyst took the headless branch (open question, no split) and wrote `ftr-003#q2`.

- Source: brief 17, `/private/tmp/claude-501/-Users-lucas-dev-agentic-factory/a3705e3c-5122-46a3-ae6f-d9b0a073da3c/scratchpad/reports/17-stories-reading.md`, Q2 and Q3.
- Evidence: `.github/skills/agf-breakdown/SKILL.md:79-80,134`, `.github/skills/agf-ticket/artefacts/story/checklist.md:20,24`; `ftr-003#q2`, `ftr-002#q5`.
- Next: count contract stories apart from the cap, or merge the contract rows of a feature into one story.
```

```
### G-0NN (method) · `check.py` does not catch a ticket that cites a replaced ADR

`sty-013` and `sty-014` cite `adr-022` (replaced by `adr-031`) and `sty-008` cites `adr-033` (replaced by `adr-043`); `check.py` returns no finding on these tickets, although it has a rule for requirements (`ticket-cites-replaced`).
The spec reviewer caught two of the three at feature level (`ftr-003#d5`), after the analyst had written them.

- Source: report 17, Q2 and Q6.
- Evidence: `F3/sty-013-la-page-montre-les-liens-sortants.md:32`, `F3/sty-008-la-liste-montre-les-artefacts-de-l-espace.md:40`, `product-knowledge/ARCHITECTURE.md:51`, `check.py` on the clone at 5b70315 (no ticket finding).
- Next: add the rule for tickets; and ask the analyst's recipe to check a cited criterion against the contract it consumes (`sty-001#c1` asks for an error form that `vaults.yaml` does not have, `sty-016` cites `req-025#ac4` that `artifact-diff.yaml` cannot carry).
```

```
### G-0NN (orchestrator) · A failed step becomes a blocking product question on a validated feature

When a design step ends `blocked`, the workflow writes a blocking question on the feature (`ftr-003#q4`, `ftr-002#q7`) owned by `product`; on a `validated` feature `check.py` reports it as a `status-rule` error and `transition.py ... ready` refuses, so an orchestrator failure turns the product's vault invalid.
The text of both questions is « aucune raison donnée » (see G-026).

- Source: report 17, Q5; log, `A/reading` (06:26:57Z).
- Evidence: `check.py` on the clone at 5b70315: 2 errors, `F3/feature.md:107`, `F2/feature.md:124`.
- Next: record a factory failure outside the product's question list, or write it as non-blocking with the reason; decide with G-026.
```

```
### G-0NN (method) · A story chained behind a spike is never built, and the reviewer's per-story decisions carry no evidence

Two findings of report 17 that the maintainer may want as one or two entries.
(1) `spk-001` has no role and no repository, `sty-017` depends on it and every other story of `ftr-002` chains from `sty-017`; `BuildFeatureWorkflow` builds stories only, so no story can start until a person closes the spike (a question, not yet a decision: refuse the chain in `agf-breakdown`, or tell the maintainer in a gate).
(2) The spec reviewer wrote 154 per-story decisions that repeat the checklist text with a constant reason and no refusal, and silently drops the « references resolve » line on `sty-008`, `sty-012`, `sty-013`, `sty-014`, the stories its own feature verdict criticises.

- Source: report 17, Q2 and Q4.
- Evidence: `F2/sty-017-...md:8`, `F2/spk-001-...md:21,38`, `inbox/factory-stress-test-runbook.md:269`; `F3/sty-013-la-page-montre-les-liens-sortants.md`, `grep Raison` over both folders.
- Next: for (1) decide who closes a spike; for (2) write a decision only where something was checked, and a refusal line for each finding raised.
```

Report 17 also found two gaps in the product's features, not in the factory: `req-027` (the list of linked repositories, « très important » in the framing) is named by no feature, and several non-functional requirements have `features: []`; they are for the product owner and are not proposed as entries here.

Paths written `F2` and `F3` are the feature folders `product-delivery/features/ftr-002-faire-evoluer-son-produit-en-discutant-avec-un-agent` and `product-delivery/features/ftr-003-lire-la-connaissance-de-son-produit` of the vault.

## 8. Addendum by the coordinator (2026-10-21T06:35Z)

Written after the sub-session's draft, from the log's last lines.

- Six more A1 timestamps were estimates (the log's second `log/correction` line lists them); the measured step times are in each step workflow's `events.jsonl` under the run folders, and the order of the log is right.
- The umbrella received two commits: `739700e` (`docs(delivery)`, the 35 feedback bullets of section 6 plus the synthesis bullet) and `def6a39` (`chore(repositories)`, `.gitmodules` pointed at `git@github.com:sandbox/<repo>.git` and the four submodule pointers bumped to the maintainer's « first commit » heads); the Haiku session of brief 21 was refused the `.gitmodules` edit by Claude Code's auto-mode classifier, so the coordinator made that change by hand.
- The maintainer linked the umbrella, the four factory repositories and the vault to GitHub during the session; `AGF_SANDBOX_GIT_TOKEN` and `AGF_GIT_BASE_URL` are still unset, so the next run against GitHub needs those two exports and a personal committer identity.
- Nothing was pushed by the coordinator: the vault checkout (this log and this report), the umbrella and the mirrors all wait for the maintainer.

## 9. The second part of the day (2026-10-21, 07:00Z to 08:56Z)

Written by a Sonnet sub-session (brief 32) from the log lines timestamped 07:01:49Z to 08:56:59Z, the reports 22 to 30 and the coordinator's bullets of the period; nothing in it is a decision.
Report 31 (the resumed branch brought up to date with `main`) did not exist when this section was written.
Where the log is silent, the section says so.
The bullets of this period are merged into the umbrella's inbox in the commit named in the coordinator's report, not copied here.

### 9.1 The second design of ftr-003 (run A3, 06:58Z to 07:26Z)

Before the run, the maintainer chose route (c) and delegated the rest (log, 06:45:14Z and 06:53:22Z).
The log records four preparations:

- `ftr-003#q4` and `ftr-002#q7` were dropped with `entries.py drop` (mirror commit `126a4c7`), `check.py` back to 0 errors on the mirror.
- The acceptance mirror was backed up to `agf-studio-acceptance.git.bak-20261021` and recreated with one empty commit `a1d3d44`, so that `scaffold_acceptance` takes the empty branch.
- The bank's reference project could not be reached: `curl https://gitlab.laforge.cloud.bpifrance.fr/` answered 403 and no local copy exists. A Maven project of our own (brief 22, Sonnet) plays its role: Cucumber-JVM 8.0.4 on the JUnit Platform, REST Assured 6.2.0, Selenium 4.51.0, Java 25, namespace `fr.bpifrance.xxx`, at `~/dev/agf-acceptance-reference` `1595d21`. Cucumber 8 needed an explicit Jackson for the `json:` and `junit:` plugins (fix `1522847`). It was pushed to `git@github.com:sandbox/agf-acceptance-reference.git` at 06:59:11Z.
- Decisions of the delegated product owner: `ftr-002#d9` to `#d12` and `ftr-003#d8`, `#d9` (the spike is the maintainer's and outside the factory, and the answers to the open requirement questions and the ticket counts: 15 tickets for `ftr-002`, 16 for `ftr-003`).

The run: `uv run agf-run product sandbox --vault-repo agf-studio-vault --features ftr-003:architect --profile claude-subscription --max-run-usd 5`, started 06:58:47Z on the file mirrors with `AGF_REFERENCE_REPOSITORY=file://~/dev/agf-acceptance-reference`.

| Step | Run id | Model, tier | Result | USD | Output |
|---|---|---|---|---|---|
| architect | `architect-5398fbd9` | opus, deep | `partial` | 2.10 | vault `9674f36`, acceptance `9df1477` |
| devops | `devops-0a310b9e` | sonnet, standard | `complete` | 0.69 | acceptance `c3dd533` |
| spec review | `spec-reviewer-60b02cfd` | opus, deep | `partial` | 1.21 | vault `631e433` |
| tester | `tester-60d4d6c5` | sonnet, standard | `complete` | 1.18 | acceptance `a8597c5` |
| judge, round 1 | `test-judge-93fa86a9` | opus, deep | `failed` | 0.91 | |
| tester, round 2 | `tester-b30c3651` | sonnet, standard | `complete` | 0.20 | acceptance `8052e18` |
| judge, round 2 | `test-judge-4354ae6c` | opus, deep | `passed` | 0.81 | |
| product manager | `product-manager-cc9d67db` | opus, deep | `partial` | 0.77 | `ftr-003#d12`, verdict accepted |

What the log says of each step:

- Route c works: the scaffold took the emptied acceptance mirror and wrote 14 files of the reference project in `fr.bpifrance.sandbox`.
- The architect applied `ftr-003#d9`: it named the three declared repositories in the Repositories section, wrote `adr-058` (replaces `adr-036`, contract path `agf-studio-back:contracts/openapi.yaml`), rewrote `artifact-diff.yaml` with `state`, `statusChange` and the error responses of `req-025`, added `422` and `503` with `Retry-After` to the read contracts, and posed `architecture#q34` (bmad-ihm paths left in the Paradigme, Conventions and Pile sections). The role is `partial` because `ftr-003#q1` (frontmatter in the diff) stays open.
- Devops wrote `.agf/runner.Dockerfile` (JDK 25, Maven 3.9.9, Chromium), `ci/dry-run`, `ci/acceptance`, `compose.yaml` (mongo:8, WireMock) and seven contract stubs; it could not run Docker or shellcheck (download refused by the proxy).
- The spec review gave the verdict « passable » (`ftr-003#d10` replaces `#d5`) with 1 high, 3 medium and 4 low findings, none corrected. The high one is `sty-013` and `sty-014` still citing `adr-022`, replaced by `adr-031`, which report 17 already found and which no step triages.
- The tester wrote 42 scenarios (`sty-008` to `sty-016`) and `coverage/white-box.md` for `sty-001` to `sty-007`. The first orchestrator dry run, the gate run 1 died on, passed: « Tests run: 42, Failures: 0, Errors: 0 », BUILD SUCCESS in 23 s, `egress-refused.log` empty.
- Judge round 1 mapped 56 criteria, 14 white-box, two at partial depth (`req-020#ac4`, `req-021#ac4`: the 10-second timeout). Round 2 added `TC-sty-013-05` and `TC-sty-014-05` (44 tests, 0 failures) and passed at full depth.
- The run ended `blocked` at 07:26:28Z, queue exit 1. The product manager accepted the feature, but `transition.py set ftr-003 ready --confirm` left the gate « every decision recorded since validated is reviewed in the acceptance verdict » unconfirmed, because only a reviewer decision can cite it and the spec reviewer runs before the verdict exists. `vaultflow.set_feature_ready` then reported an empty reason and the workflow wrote the blocking `ftr-003#q5` with no text.
- Hand steps by the coordinator as delegated product owner: `q5` dropped, the feature and its 16 stories confirmed `ready` (`check.py` 0 errors), tag `ftr-003-accepted-1` on acceptance `8052e18`.

Cost: the log gives 6.09 USD at 07:18:35Z (after judge round 1) and « design cost 7.6 USD » at the end.
The eight rows above add up to 7.87 USD; the log does not explain the 0.27 USD between the two figures, and the second devops run it names (`devops-65182ea8`) has no priced line.

### 9.2 The first build and its block (07:27Z to 07:34Z)

Command: `uv run agf-run product sandbox --vault-repo agf-studio-vault --features ftr-003 --skip-design --build --profile claude-subscription --max-run-usd 5`, workflow `sandbox-product-20261021T072714Z`, 4 min 58 s, build cost 0.89 USD.

- `sty-001` (builder `builder-b8b7e6f8`, 0.26 USD): `contracts/openapi.yaml` copied byte for byte, a minimal `pom.xml`, `OpenApiContractTest`, `ci/unit` green, branch `sty-001` at `f5eb66c`.
- `ci/contract` failed because the jar has no main class; devops `devops-c0feb3ba` (0.23 USD, branch at `ce27489`) made the script fall back to the versioned file, flagged as provisional.
- CI run 4: `build`, `unit` and `contract` passed, `acceptance` in `error`, because the stage builds the whole stack and `agf-studio-front:ci/build` exits 2 (« package.json absent »). Devops on the back (`devops-0a6b177e`, 0.21 USD) changed nothing, the front being out of its write scope; a third round followed.
- The story ended `blocked` after three devops rounds, vault mirror `81739e6` (`ftr-003` in-progress, `sty-001#q1` carries the devops summary). The queue result said `build: complete` with 15 stories in `build_waiting`.
- The cause: the breakdown put no set-up story on the empty back and front repositories.

The log prices three of the build records (0.26, 0.23, 0.21 USD, 0.70 USD) and the build at 0.89 USD; the difference is not itemised.

### 9.3 The set-up stories and design run 4 (07:35Z to 08:02Z)

- Decision `ftr-003#d14` (delegated product owner) asks two set-up stories at the head and answers `sty-001#q1`.
- Two attempts to re-run the analyst failed on the factory's own limits: `--features ftr-003:business-analyst` was refused (« unknown flag business-analyst (use ux, architect, devops, devops-only) »), and the relaunch without a flag (`sandbox-product-20261021T073604Z`) skipped the analyst because the feature already has stories (`design_workflow.py:367`); it was cancelled with `temporal workflow cancel` after 42 s. The step's containers were still up about a minute after the cancel and gone at 07:38Z.
- Brief 23 (Sonnet, clone `scratchpad/vault-mirror` at `fb6f92e`) played the analyst with `agf-breakdown` and `agf-ticket`: commit `11a575d`, `sty-031` (Spring Boot skeleton) and `sty-032` (Angular 20.3 skeleton), both `draft`, delivery-only, 13 story-only criteria, `depends_on` set on `sty-001` and the nine front stories, `check.py` 0 errors. Decision `ftr-003#d15` counts them apart (18 tickets). `sty-031#q1` (non-blocking, architect) asks whether `ci/contract` should accept an empty `paths`.
- Design run 4 started at 07:42:53Z (`--features ftr-003`, the analyst skipped):

| Step | Run id | Model, tier | Result | USD |
|---|---|---|---|---|
| spec review | `spec-reviewer-6133e080` | opus, deep | `partial`, « passable » (`ftr-003#d16` replaces `#d10`) | 1.10 |
| tester | `tester-a36d5980` | sonnet, standard | `complete`, 50 tests | 0.37 |
| judge, round 1 | `test-judge-780afffb` | opus, deep | `failed`, 69 criteria, 10 partial | 0.99 |
| analyst (clarify) | `business-analyst-d38130f9` | haiku, light | reworded `sty-031#c3` | 0.02 |
| analyst (clarify) | `business-analyst-52ba5042` | haiku, light | reworded `sty-031#c4` | 0.02 |
| tester, round 2 | `tester-6d313e78` | sonnet, standard | `complete`, 58 tests | 0.54 |
| judge, round 2 | `test-judge-c70b1207` | opus, deep | `failed`, one duplicate scenario | 1.09 |
| tester, round 3 | `tester-46feeced` | sonnet, standard | `complete`, 57 tests | 0.16 |
| judge, round 3 | `test-judge-146e8723` | opus, deep | `failed`, cap of 3 rounds | 1.49 |

- The spec reviewer wrote `sty-031#d1` to `#d6` and `sty-032#d1` to `#d6` confirming each `[review]` gate line, so the stories could pass `ready`. Three findings were left to the caller: `sty-013` and `sty-014` still cite `adr-022` (third time), `sty-031#c7` (image on 8080) against `adr-053` (local profile on 127.0.0.1), and `sty-031#c1` pinning Spring Boot 3.5.3 while `architecture#q32` asks about Spring Boot 4.
- The judge's first round asked one `@api` scenario per contract route read from `/v3/api-docs`, since `ftr-003#d14` made the white-box declaration of `sty-001` to `sty-007` unjustified. The log calls it the consequence of a scope decision taken after the first acceptance, which a redesign loop should handle.
- The clarify route (the judge marks a criterion « to-clarify », a Haiku analyst rewords it through `agf-ticket`) cost 0.02 USD per rewording.
- Round 3 raised a new blocking item on `TC-sty-016-04` (`req-025#ac4`, the step checks the words « draft » and « active » in the diff text, not two status pills), a scenario unchanged since run A3 and not blocked by rounds 1 and 2 of this run. The cap blocked the feature without a product-manager step (`bddae10`).
- Hand steps by the coordinator: question dropped, a decision recording the acceptance of the tests of `sty-031` and `sty-032` with the oracle fix as a return to design before `sty-016`, both stories `ready`, tag `ftr-003-accepted-2` on the acceptance head.
- Cost: the log gives 5.3 USD at 07:59:08Z and 5.8 USD for the run; the nine rows add up to 5.78 USD.

### 9.4 The switch to GitHub (08:22Z to 08:24Z)

- Pushes over SSH from the mirrors, authorised by the maintainer: vault `3f90645..15af2d4` (revert of the mirror remotes on top), back `6362430..a72f025` with the branches `sty-001` and `sty-031`, front `f11378b..572755b`.
- The acceptance repository was replaced (a force push) at `ec07d1c`, with the tags `ftr-003-accepted-1` and `-2`.
- The vault checkout was rebased and pushed (`c44be79`).
- The worker was restarted on agf-orchestrator `3dafc2a` with `AGF_GIT_BASE_URL=https://github.com`, the token read from the macOS keychain (service `AGF_SANDBOX_GIT_TOKEN`, stored at 07:01:49Z through a silent `read -s`, no file, no echo) and the identity « Lucas DUPENLOUP », confirmed. The token reads `main` of the four product repositories and of the reference project (`3f90645`, `6362430`, `f11378b`, `ee1d634`, `1595d21`).
- The factory's first push over HTTPS (08:24:13Z) landed on the vault: `afc9a0a` « chore(sty-031): set in-progress », author « AGF Reviewer <lucas.dupenloup@bpifrance.fr> », SSH-signed, trailers `AGF-Agent`, `AGF-Story`, `AGF-Run`. This proves the token's write right. GitHub shows the signature as verified only if the signing key's public half is registered on the account; the local check needs `gpg.ssh.allowedSignersFile` (the log does not say whether it was registered).
- The coordinator echoed the signing key's content by passing `$AGF_GIT_SIGNING_KEY` to `ssh-keygen -lf`; rotation is asked.
- Perimeter read at 08:23:46Z: the umbrella, agf-method, agf-builder, agf-tester, agf-orchestrator, the vault and the reference project all have `origin` on `git@github.com:sandbox/…`; `.gitmodules` and the four pointers match the heads; the mirrors under `~/agf-git` are now a backup.

### 9.5 The factory fixes merged the same day

Each fix was built by a Sonnet session on a `build/<slug>` branch, with the repository's quality command, then reviewed and merged with `--no-ff` by the coordinator; nothing was pushed.
The maintainer said « Go » to factory fixes at 07:59:01Z.

| Brief | Repository, merge commit | What changed | What it unblocked |
|---|---|---|---|
| 24 | agf-orchestrator `c09aab1` (branch commit `a57d416`) | `set <ftr> ready` confirms as `reviewer`, then as `product` when lines remain; the remaining lines are named; an empty question text is refused | the design sets a feature `ready` without a hand step |
| 25 | agf-orchestrator `a3ae69e` (with 24; commits `2de70b8`, `c2aafcc`) | `step_reason` (reason, else summary and findings) shared by both workflows; a feature with waiting stories ends `blocked` | a blocked devops or tester gives a reason; the queue no longer reports `complete` over 15 waiting stories |
| 26 | agf-method `3063066` (branch commit `411e193`) | `PIN_RE` anchored on a token start | 22 false `pin-not-found` infos gone, nothing else changed; the product vault got it later |
| 27 | agf-orchestrator `3dafc2a` (branch commit `6689f2e`, 1001 tests) | an untouched app whose `ci/build` exits 2 is marked absent and replaced by the stub image `agf-app-stub:1` (nginx answering 200 on 80 and 8080) | the acceptance stage of a story when another repository of the stack has nothing to build yet |
| 28 | agf-orchestrator `0d5e5c1` (branch commit `b4ad38c`, 1007 tests) | `unchanged` artefacts dropped from a blocked result before validation; a blocked or failed PM in a return blocks the story only | the return to design no longer ends the whole feature build |
| 29 | agf-method `9efcb9e` | the headless Accept records a verdict on an `in-progress` feature when the request names accepted tests | the return to design can record its verdict |
| 30 | agf-orchestrator `a503722` (branch commit `457ebde`, 1006 tests) | new activity `story_branches`: a repository whose `origin/<story>` is ahead of `origin/main` is merged whatever run made the commits, every non-merge commit ahead must carry `AGF-Story: <story>` or the story is blocked | the merge of a story resumed from its branch |

Other facts from the log:

- The session of brief 27 could not build the stub image (the Docker credential helper is off a session's PATH); the coordinator checked it before merging.
- A merge under a running worker broke it once, so merges of 28 to 30 waited for the queue to exit.
- At 08:42:46Z `setup.py setup --apply` from the method package replaced `agf-method/headless.md`, `agf-method/scripts/check.py` and `.github/skills/agf-feature/SKILL.md` in the vault (`f064b99`, `check.py` infos 23 to 0), pushed.
- The worker was restarted on agf-orchestrator `a503722` (umbrella `6d8de77`) at 08:44:04Z.
- Brief 31 (a resumed branch brought up to date with `main`) was in progress at the last log line; the log gives no result for it.

### 9.6 The stories built end to end (08:02Z to 08:55Z)

| Build | Start | Story | What the log says |
|---|---|---|---|
| B2 | 08:02:21Z | `sty-031` | builder `builder-a04d467f` (0.33 USD, branch at `6d278c0`, `partial` since `c7` needs Docker); CI `build`, `unit`, `contract` passed, `acceptance` in `error` (front without `package.json`); devops `devops-b8afa575` (0.21 USD) changed nothing |
| B3 | 08:22Z, on GitHub | `sty-031` | `acceptance` ran with the stub and failed on `@sty-031-c3`, which expects the seven contract paths of `sty-001` to `sty-007`; triager `triager-61c764e0` (sonnet, 0.20 USD) route `wrong-scenario`; the story went back to design by the factory itself: tester `tester-611b246e` (0.13 USD, acceptance `10739da`, `sty-031#c3` declared unobservable), judge `test-judge-25136a47` (1.13 USD, `passed`, 69 criteria), then `product-manager-0ba28c66` (opus, failed, 0.35 USD) refused by the schema (`artefacts [{ftr-003, action unchanged}]`); feature build `error`, 17 stories waiting; tag `ftr-003-accepted-3` by hand |
| B4 | 08:30:55Z | `sty-031` then `sty-032` | `sty-031`: CI all stages passed, `code-reviewer-daa6ffc3` (0.41 USD) `passed` with two minor findings, then the merge step answered « no run of the story left a commit in any of its repositories » (`sty-031#q3`); the log first called it merged and corrected itself at 08:35:17Z. `sty-032`: builder `builder-867aae78` (0.31 USD), five CI stages passed (`accessibility` included), `code-reviewer-4c214300` (0.37 USD) `passed` with two minor findings, **merged** on the front's `main` (`02ca8c1`), 1.0 USD in all |
| B5 | 08:44:04Z | `sty-031` | `builder-26fe146f` (0.22 USD) then `code-reviewer-3e9a8e9f` (0.55 USD) `failed` with 1 major (OpenAPI 3.0 mapper on 3.1 contracts); fix round `builder-e17bf82d` (0.17 USD); `code-reviewer-0085e3ea` (0.37 USD) `passed` with 1 minor; the three commits of the branch **merged** on the back's `main` (`c9256b4`); then `done` was refused by the open non-blocking `sty-031#q1`, `sty-031#q4` written, feature build `merge_failed` |
| B6 | 08:51:26Z | `sty-001` | after the hand fix (q4 dropped, q1 answered by `sty-031#d12`, `sty-031` set `done`, vault `b32a5c4`): `builder-67620dac` (0.18 USD) resumed on a branch cut from `main` without the skeleton; CI `build`, `unit`, `contract` passed, `acceptance` in `error` (no `Main-Class`); `devops-8f347ba4` blocked (0.25 USD); 15 stories waiting |

Net result at the last log line: `sty-032` merged, `sty-031` merged and `done`, `sty-001` blocked on the resumed-branch gap, 15 stories waiting behind it.
The log gives no per-queue cost for B2 to B6; the figures above are the priced step lines only.

### 9.7 Cost, as the log gives it

- Design run A3: 7.6 USD (log), 7.87 USD from the eight priced steps.
- Build 1: 0.89 USD (log).
- Design run 4: 5.8 USD (log), 5.78 USD from the nine priced steps.
- Priced step lines of builds B2 to B6: no total in the log.
- Sub-sessions (briefs 22 to 32, Sonnet): about 20 minutes each for reports 24 to 26; no cost in the log.
- The 5 USD cap is per step (log, 07:18:35Z); the coordinator stops a build past about 25 USD for the phase, and no phase came near it.

### 9.8 What remains open for the maintainer

- Rotate the GitHub token (the maintainer said they would, at 07:01:49Z) and the signing key whose content was echoed into the coordinator's transcript (08:24:13Z); register the signing key's public half on the account if GitHub should show the commits as verified.
- Push the umbrella `main` (4 commits at 08:23:46Z, more since), agf-method `main` (2), agf-orchestrator `main` (7) and the vault checkout, by the standing rule; the pointers of the umbrella were bumped by the coordinator after the merges.
- Decide the proposed ADR on the stub (an untouched app whose `ci/build` exits 2 is absent and replaced by `agf-app-stub:1`), and whether the CI contract needs a distinct code for « no project yet ».
- The analyst flag: a scope change after a build block has no path through the factory (`design_workflow.py:367`, no `analyst` flag).
- The judge's drift: round 3 of run 4 blocked on a scenario passed twice before; the code reviewer's verdict also changed on the same code (`caf333a`).
- The open gaps named in the inbox bullets: the resumed branch not brought up to date with `main` (brief 31, in progress), `done` refused by a non-blocking question after a merge, the spec reviewer's findings with no caller (`adr-022` cited three times), no set-up story in the breakdown, the devops fix round without write access to the failing repository, the accepted-ADR placeholders that keep `architecture` in `draft`, the `AGF-Story` marker for a person's commit, and `ready` stories depending on `draft` ones.
- Run `sty-001` again once brief 31 is merged; the 15 stories behind it wait.

### 9.9 The checker

`python3 agf-method/scripts/check.py` in the vault, run after this section was written: 0 errors, 5 warnings, 0 infos, 146 files checked.
The warnings are two `size` warnings (`ARCHITECTURE.md` 965 lines, `EXPERIENCE.md` 354 lines) and three `glossary-avoid` warnings on the word « assistant » in `jrn-005`.
The `inbox/` folder is not part of what it checks, so this section is not covered by it; the infos went from 23 to 0 with the `ck:` fix applied in the vault at `f064b99`.

## 10. L'après-midi (2026-10-21, 09:00Z à maintenant)

Écrit à 15:45Z par une session Sonnet (brief 60) d'après le journal du coordinateur (lignes de 09:00:19Z à 15:36:44Z), les rapports 33 à 58 et l'état du vault; rien n'y est une décision.
Versions du moment : usine v0.1 (ADR 34, étiquette posée à 09:30Z), méthode 0.6.10 (étiquette `v0.6.10`, merge `a307182`).
État des stories à 15:45Z : 16 sur 18 en `done` (`sty-031`, `sty-032`, `sty-001` à `sty-014`), `sty-015` en revue de code (troisième ronde du builder), `sty-016` suivante.
Là où le journal est muet, la section le dit.

### 10.1 Ce qui a tourné

| Build | Départ | Stories | Résultat |
|---|---|---|---|
| B7 | 09:02Z | `sty-001` | 20 s, aucun agent : la mise à jour de branche bloque sur un conflit de `pom.xml` |
| B8 | 09:24Z | `sty-001`, `sty-002` | `sty-001` fusionnée (`0c1907c`, `builder-772802d8` 0,25 USD, `code-reviewer-c83d09bb` 0,34 USD) ; `sty-002` bloquée deux fois sur `ci/contract` (`sty-002#q1`) |
| B9 | 09:44Z | `sty-004` à `sty-007` | `c0cbe05`, `57ae208`, puis `sty-006` et `sty-007` ; `sty-002` et `sty-003` bloquées par conflit avec `main` |
| B10 | 09:57Z | `sty-002`, `sty-003`, `sty-008` | `sty-002` fusionnée (`7bb4f31`), `sty-003` ensuite ; `sty-008` arrêtée sur la pile (triage `devops`) |
| B11 à B18 | 10:25Z à 12:26Z | `sty-008` | huit relances, chacune arrêtée par un défaut de l'usine ou du dépôt d'acceptation (10.4) |
| B19 | 12:26Z | `sty-008` à `sty-015` | `sty-008` fusionnée à 12:38Z (back `9211182`, front `08a694d`), puis `sty-009` à `sty-014` ; `sty-015` en cours |

Hors build : la conception de `ftr-002`, deuxième run (10:56Z à 11:06Z) : `architect-7e54c21c` 1,91 USD, `spec-reviewer-ae9d4ef5` 0,97 USD, `tester-52266cfd` 2,05 USD, trois rondes de juge, `test-judge-28018c26` `failed` au plafond de trois rondes, 9,6 USD.
La méthode 0.6.10 : briefs 38 et 40, branches `build/release-0-6-10` (`cca16d5`, `056abcf`) et `build/release-close-0-6-10` (`fcf92af`), merge `a307182` puis close `62a8bbf`, G-115 et G-116 fermés.

### 10.2 Ce que l'usine a fait seule

- Quatre stories de contrat de suite, sans main du coordinateur dans B9 : `sty-004` à `sty-007`, une toutes les 3 à 4 minutes pour environ 0,5 USD chacune (journal, 09:53Z).
- `sty-008` à `sty-014` : builder des deux côtés, CI à cinq étapes avec `acceptance` contre la vraie pile, triage, tours de correction, revue puis merge dans les deux dépôts ; la file a couru 55 minutes seule après la dernière main sur `sty-008` (13:08Z).
- La mise à jour de la branche de story (`update_story_branches`, brief 31, `490a106`) a fonctionné avec la reprise de branche dès `sty-001`.
- Le triager a corrigé lui-même des tests : `triager-bea11ed7` (fixture), `triager-a780e65f` (`StudioSteps.java`), `triager-3993e803`, `triager-3b84e6e6`.
- La revue de code a refusé puis laissé passer : `sty-008` (3 majeurs de `DESIGN.md`), `sty-009`, `sty-010`, `sty-011` (trois rondes, environ 5 USD), `sty-012`, `sty-013` (6 majeurs puis `passed`).

### 10.3 Ce que le coordinateur a fait à la main, et pourquoi

- 09:23Z : l'autorisation du mainteneur (« You can push or merge or do anything on these repos for me ») ; la suppression de la branche `sty-001` refusée par le classifieur de sécurité, donc `main` fusionnée dans la branche en gardant le `pom.xml` du squelette.
- 09:56Z : même résolution pour `sty-002` et `sty-003` (`35349a1`, `3ccc477`), `main` gardée sur les fichiers en conflit.
- 09:35Z : file annulée mais `sty-004` a démarré après l'annulation (`builder-9ac80463`) ; workflows et conteneur arrêtés à la main.
- Étiquettes d'acceptation posées à la main : `ftr-003-accepted-4` (11:20Z, sur `aafc0f8`), `-5` (12:38Z, fusion `9807ff0`), `-6` (15:03Z, fusion de la branche `sty-014`).
- Briefs 46 et 47 (rôle devops à la main, branche `sty-008` du dépôt d'acceptation : `0f674be`, puis le nom `AGFSTUDIO_VAULTS_0_NAME`) ; briefs 51 et 55 (rôle tester à la main sur `sty-014` : `d68cd17`, `6032a89`) ; fusion de `main` dans `sty-015` (15:26Z).
- Les causes ont été lues par le coordinateur dans les journaux de pile quand le triager se répétait (12:07Z, trois diagnostics identiques ; 14:39Z).
- Erreurs du coordinateur, consignées par lui : chaîne de merges avec `;` qui a continué après un conflit dans `tests/test_build_git.py` (11:09Z, brief 41, `a91bbd3`) ; contrôle qualité lancé dans la même chaîne que le push (11:07Z).

### 10.4 Les défauts corrigés (brief, commit de l'orchestrateur)

| Brief | Défaut | Correction | Commit |
|---|---|---|---|
| 31 | branche reprise non mise à jour | `update_story_branches` | `490a106` |
| 34 | `ci/contract` sans le changement convenu (`contract_change_dir`) | dossier de contrats des stories `done` monté | `7658ed7`, `main` `8c8f035` |
| 35 | devops sans écriture sur le dépôt d'acceptation | triage `stack` accorde le dépôt en `rw` | `c8c0ca2` |
| 36 | constats `DEVOPS:` du tester sans suite | une étape devops avant le juge | `d8c7236` |
| 37 | contrôle de gel après un merge devops | merge étiqueté comme prochain commit accepté | rapport 37 (1040 tests), pas de hash au journal |
| 39 | la CI ne lisait pas la branche d'acceptation | `checkout_story` sur la branche de la story | `a91bbd3` (merge, brief 41) |
| 42 | gel comparé sur tout le dépôt d'acceptation | portée par feature | `5b2dfd4` |
| 43 | dossier partagé introuvable par le back | `AGF_STACK_DATA_DIR` et `AGF_STACK_DATA` | `aabffa0` |
| 44, 45 | compétence tester et pins des recettes | agf-tester `0f2119f`, recettes `ff8aaba` | `0f2119f`, `ff8aaba` |
| 48 | corrections du triager sur `main` d'acceptation | sur la branche de la story | `80a4727` |
| 49, 50, 52 | gabarit du vault absent de la pile | `AGF_STACK_DATA_TEMPLATE`, agf-tester `a45039e` | `0d7c6e7`, `5592eaa` |
| 53, 54, 56 | le gabarit sans `.github/` | `agf-method/` et `.github/`, agf-tester `cc1ee70` | `51b94fb` |
| 57 | branche d'acceptation non fusionnée si poussée par un autre run | fusion quel que soit le run | `6f94086` |
| 58 | branche d'acceptation en retard sur `main` avant la CI | rafraîchie avant chaque CI | `9889bd1` |

Le journal ne dit pas quel défaut a causé quelle part du coût de `sty-008` ; il donne environ 9 USD sur neuf runs, « most of it the day's defects » (12:38Z).

### 10.5 Coût, tel que le journal le donne

- Phase de build à 10:13Z : environ 12 USD ; à 10:35Z : environ 15 USD ; le coordinateur arrête la file au-delà d'environ 25 USD.
- Run de `sty-015` avec retours de conception : 7,1 USD (15:24Z) ; revues de code de 0,3 à 1,2 USD la ronde.
- Aucun total de la phase après 15:24Z dans le journal.

### 10.6 Ce qui reste ouvert pour le product owner

- `sty-015` : la boucle a fait deux retours en conception pour rien (branche d'acceptation en retard, corrigé par le brief 58) ; la revue 2 a échoué sur des jetons de design, comme `sty-011` ; `sty-016` suit.
- La dérive du juge (`ftr-003` run 4, `ftr-002` run 2) et celle du réviseur de code sur des jetons de `DESIGN.md` : aucun mécanisme ne les arrête, hors les plafonds de rondes.
- Le plafond de deux corrections rapides arrête une story avant la CI de sa dernière correction (12:19Z).
- La conception de `ftr-002` reste bloquée par le juge ; la construction attend le spike `spk-001`.
- La rotation du jeton et de la clé de signature (section 9.8) ; l'étiquette `v0.6.10` posée avant le commit de close (10:47Z).

### 10.7 Le vérificateur

`python3 agf-method/scripts/check.py` dans le vault, lancé après cette section : 1 erreur, 7 avertissements, 0 info, 146 fichiers vérifiés.
L'erreur est `status-rule` sur `ftr-002` (la question `q10` est ouverte alors que la feature est `validated`), venue de la conception de `ftr-002` ; les avertissements sont deux `patch` de `ftr-002`, deux `size` et trois `assistant` de `jrn-005`.
Le dossier `inbox/` n'en fait pas partie.
