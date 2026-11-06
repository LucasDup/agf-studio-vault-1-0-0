# Annex for the builder briefs (ui-maquette wave 3, 2026-11-06)

Every builder brief includes this annex. The brief wins where they differ.

## Product and layers

- Product: agf-studio. Vault (read-only for you): `~/dev/work/agentic-factory/sandbox/agf-studio-vault` (artefacts in French; keys and statuses in English). Code: `repositories/agf-studio-front` (Angular 20, standalone components, signals, Karma/Jasmine) and `repositories/agf-studio-back` (Spring Boot, Java, Maven wrapper, JUnit 5 + AssertJ + Mockito, MockMvc).
- The umbrella's `AGENTS.md` (`~/dev/work/agentic-factory/AGENTS.md`) is loaded in your session: its worktree, ADR and loop-tool rules do not apply here. The vault's `AGENTS.md` « Git housekeeping » applies: one short-lived branch per ticket, `build/<ticket-id>-<slug>`, in a worktree under `repositories/<repo>-wt/`.
- Your story is the specification: read it in the vault with its cited requirement criteria (`req-NNN#acN`, under `product-knowledge/capabilities/**/req-NNN-*.md`) and screens (`product-knowledge/experience/screens/sc-NNN-*.md`). You never edit the vault; a gap or a contradiction in the story is a finding in your report, and you stop if it blocks a criterion.

## Shell on this Mac (zsh)

- Absolute paths everywhere; `git -C <worktree>`; never `cd` (the working directory resets after each call).
- Quote globs and separators; no `sed -i` (BSD flags); edit with the editing tool after reading the file.
- No `timeout` prefix (absent on macOS). Use the tool's own timeout.
- When an exit code matters, run the command without a pipe; `${PIPESTATUS[0]}` is empty in zsh.
- Never echo a secret; none is needed for this work.

## Git

- Work only on your branch in your worktree. Commit by explicit paths (`git -C <wt> add <files>` then `git -C <wt> commit -m "<subject>"`), subjects in English, imperative, ≤ 72 characters, ending with the ticket id in parentheses as the repository's history does (`git -C <repo> log --oneline -5`: e.g. « Open a search result from anywhere on its row (bug-006) »). No attribution line of any kind (no `Co-Authored-By`, no « generated with »).
- No merge, no rebase, no push, no tag, no change to another branch. No change to dependencies (`package.json`, `package-lock.json`, `pom.xml`) without stopping: report instead.
- Leave the worktree clean at the end (`git -C <wt> status --short` prints nothing). Do not commit generated folders (`dist/`, `target/`, `reports/`, JUnit output).

## Gates (the evidence)

Front, in your worktree (dependencies are already installed; `ci/unit` runs `npm ci` again, that is expected). The `ci/*` scripts use relative paths: run each one in a subshell, `bash -c 'cd <wt> && AGF_REPORTS_DIR=<wt>/reports/<sty> bash ci/<gate>'`. The initial-bundle budget is 1.5 MB (error) with a 500 kB warning (`angular.json`, product owner's decision 2026-11-05); four component CSS files already exceed the 4 kB warning budget (warnings only, pre-existing). Both Karma profiles must be fully green on your branch: `main` `00d47ae` is green (compact 1594, wide 13, lint « no new violations » with `ci/check-tokens.mjs` clean, build 1.05 MB; the ESLint baseline `lint-baseline.json` may never grow: a new `import/no-restricted-paths` violation is fixed by placing shared code under `src/app/shared/`).

| Command | Expected |
|---|---|
| `bash -c 'cd <wt> && AGF_REPORTS_DIR=<wt>/reports/<sty> bash ci/unit'` | `$?=0`; quote the two Karma summary lines (`TOTAL: N SUCCESS` for the compact and the wide profile) |
| `bash -c 'cd <wt> && bash ci/lint'` | `$?=0` (ESLint against `lint-baseline.json` then Prettier `--check`); fix with `npm --prefix <wt> run format` on the files you changed only |
| `bash -c 'cd <wt> && AGF_REPORTS_DIR=<wt>/reports/<sty> bash ci/build'` | `$?=0`; quote the « Initial total » size line |

Back, in your worktree (same subshell form). Known pre-existing failure on `main`: `LocalEvolutionGitTest.theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse` (bug-007); name it, do not touch it:

| Command | Expected |
|---|---|
| `AGF_REPORTS_DIR=<wt>/reports/<sty> bash <wt>/ci/unit` | `$?=0`; quote the Maven `Tests run: N, Failures: 0, Errors: 0, Skipped: S` line of the final summary |
| `AGF_REPORTS_DIR=<wt>/reports/<sty> bash <wt>/ci/build` | `$?=0` |
| `AGF_REPORTS_DIR=<wt>/reports/<sty> bash <wt>/ci/contract` | run it once and quote its exit code and last line; it needs a reachable tag (`git describe --tags --abbrev=0`) and `git -C <repo> describe --tags` fails today (« No tags can describe »), so an exit 2 for that reason is a known infrastructure gap, not your failure; the contract is then proven by the unit tests `OpenApiContractTest` and `ContractCoverageTest` |

Rules: a gate's exit code is the verdict; a failing test is never deleted, skipped or weakened to pass; a flaky run is re-run with the same parameters and both results are reported. Each acceptance criterion of your story gets at least one test named after it (front: `it('...')` text citing `sty-NNN#cN` or `req-NNN#acN`; back: `@Tag("req-NNN#acN")` or `@Tag("sty-NNN#cN")` and a `@DisplayName`, as the existing tests do).

## Plan, then build

Before the first edit, write your plan at the path the brief names (`inbox/coordination-2026-11-06-w3/plans/NN-<ticket>.md`): the tasks in order, each with the test that proves it (`proves:` the command and the expectation) and the story's `non_goals` (its « Limites » verbatim). Keep it to one page. Then build task by task, running the proving test after each.

## Report

Write the report at the path the brief names, in English, updated in place; shape:

```markdown
# Report NN-<slug> · <the outcome asked>

- **Brief:** NN-<slug>
- **Outcome:** <what was done, in two lines; or what blocked it>
- **Commits:** `<branch>` on `<worktree>`: <hashes and subjects>; nothing merged or pushed; worktree clean: yes/no

## Evidence

| Command | Result |
|---|---|
| `<exact command>` | `$?=0`, <summary line quoted> |

## Tests per criterion

| Criterion | Test (file, name) |
|---|---|

## Findings that changed the plan

1. <what the brief or story assumed, what was found, what was done instead and why>

## Limitations

- <what was not run or not verified, and why>

## Feedback

- <material, actionable; or "none">

Outcome: answered | blocked | budget exhausted
Report status: complete
```

Budget: the minutes the brief names. Stop at a safe point (a committed, green state) when the budget is reached, and say so; never silently continue past it. Stop and report `blocked` when a criterion cannot be met without changing scope, a dependency, a contract the brief does not open, or a file the brief says to leave alone.
