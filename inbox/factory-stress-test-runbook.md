# Runbook: the agf-studio stress test through Temporal and the factory

Written on 2026-10-20 by a coordination session, for the coordinator of a later, longer session.
Every command, path, variable and status below was checked on 2026-10-20 against the code and the vault named beside it; a fact not measured is written « unmeasured », and a choice that is the maintainer's is a decision in section 3, never guessed.
The vault is `~/dev/agentic-factory/sandbox/agf-studio-vault` (`VAULT` below), the orchestrator `~/dev/agentic-factory/repositories/agf-orchestrator` (`ORCH` below), the umbrella `~/dev/agentic-factory` (`UMB` below).
Variables are named, never valued.

## 1. Purpose and scope

The session proves three things.

- **Design.** The design queue (`agf-run product`) cuts the two validated features, `ftr-003` and `ftr-002`, into stories and brings each to `ready` with its `ftr-<nnn>-accepted-<n>` tag.
  The queue does the whole design of D13, not the breakdown alone: UX (flag `ux`), Business Analyst when the feature has no story, Architect (flag `architect`), scaffold of the acceptance repository, devops when a repository lacks `.agf/runner.Dockerfile`, spec review, tester with the dry run, the coverage floor and the test judge, then the Product Manager's acceptance (`design_workflow.py`, `_design`, `_accept`).
  There is no flag that stops after the breakdown; the only early stop is `devops-only`, which skips the breakdown too.
- **Build.** The build (`--skip-design --build`) takes each feature's ready stories to merged code on `agf-studio-back`, `agf-studio-front` and `agf-studio-acceptance`: builder, CI step, code review, signed merge into `main`, tag `sty-<nnn>`, story `done` (`build_feature.py`, `build_workflow.py`).
- **Trace.** Everything that goes right or wrong is written when it happens in `inbox/factory-stress-test-log.md`, and becomes bullets of the umbrella's `delivery/inbox/feedback.md` at the end.

It does not prove a release: the release (`--release`, `agf-run release`) is phase C, optional, and only when a feature's build is complete.
It changes neither the method (agf-method) nor the orchestrator during the run, beyond a fix that unblocks it, which is recorded as feedback with its evidence and done through the repository's own rules (a build worktree, its quality command), never in the checkout the worker runs from.
It is a stress test of the factory, not of the product: the product's code quality is read, not judged, here.

What the product holds today (measured on 2026-10-20):

- The vault `main` is `3f90645`, pushed to `git@github.com:sandbox/agf-studio-vault.git`; `agf-method/config.toml` says `mode = "external"`, `factory = true` (no manual gate for the orchestrator) and declares `agf-studio-back`, `agf-studio-front` and `agf-studio-acceptance` on `main`, over HTTPS, none read-only.
- `ftr-002` (conversation with an agent) and `ftr-003` (read the product's knowledge) are `validated`, with no `depends_on`: the local tranche of `prd#d32`.
  `ftr-001` (login and trigram space) is `draft`; `ftr-004` (guided setup) is `draft` and depends on `ftr-001` and `ftr-002`.
  No story exists yet (`python3 agf-method/scripts/tickets.py status --feature ftr-003` answers `"tickets": []`).
- Both validated features have a `contracts/` folder (`ftr-002`: `conversations.yaml`; `ftr-003`: seven files, from `artifact.yaml` to `vaults.yaml`).
- The three code repositories each hold one commit on `main`, `first commit`, and one file, a README of one line (`agf-studio-back`, `agf-studio-front`, `agf-studio-acceptance`), read through a shallow clone over SSH.
  None holds a `.agf/`, a `ci/` folder, a `compose.yaml`, a `pom.xml` or an `angular.json`.

## 2. Prerequisites

Run the checks in the terminal where the worker will start unless said otherwise; a line is done when its command gives the expected output.

### 2.1 Variables in the worker's shell

The check prints `set` or `unset` and never a value:

```sh
for v in AGF_RUNS_ROOT AGF_GIT_BASE_URL AGF_SANDBOX_GIT_TOKEN AGF_GIT_COMMITTER_NAME AGF_GIT_COMMITTER_EMAIL \
         AGF_GIT_SIGNING_KEY AGF_REPOSITORIES_ROOT AGF_REFERENCE_REPOSITORY AGF_CLAUDE_OAUTH_TOKEN \
         AGF_CODEX_HOME AGF_COPILOT_TOKEN AGF_ANTHROPIC_API_KEY AGF_MISTRAL_API_KEY AGF_PROFILE; do
  [ -n "$(printenv "$v")" ] && echo "set   $v" || echo "unset $v"
done
```

| Variable | Needed for | State on 2026-10-20 | To do |
|---|---|---|---|
| `AGF_RUNS_ROOT` | every run | set (`~/agf-runs`, a folder Docker Desktop shares: the smoke runs of the day mounted it) | none |
| `AGF_GIT_BASE_URL` | every git call | unset | export `https://github.com` (`https://` only, no credentials: `gitops.py`) |
| `AGF_SANDBOX_GIT_TOKEN` | clone and push over HTTPS | unset | export a fine-grained token, see 2.2 |
| `AGF_GIT_COMMITTER_NAME`, `AGF_GIT_COMMITTER_EMAIL` | every commit, merge and tag | set | none |
| `AGF_GIT_SIGNING_KEY` | every commit, merge and tag (text of an OpenSSH private key) | set | see 2.3 |
| `AGF_REPOSITORIES_ROOT` | harness build, vault scripts | unset | export `~/dev/agentic-factory/repositories` (see 2.4) |
| `AGF_REFERENCE_REPOSITORY` | the design's scaffold step, see 2.6 | unset | export an HTTPS URL, see 2.6 |
| `AGF_CLAUDE_OAUTH_TOKEN` | profile `claude-subscription` | set | none |
| `AGF_CODEX_HOME` | profile `codex-subscription` | set, as the literal `~/.codex`, the live Codex folder | decision 3.6 |
| `AGF_ANTHROPIC_API_KEY` | profile `claude-api` | set | none |
| `AGF_MISTRAL_API_KEY` | profile `mistral-api` | set but refused by Mistral (`401 Invalid API Key`) | do not use the profile |
| `AGF_COPILOT_TOKEN` | profile `copilot-subscription` | unset (the old `COPILOT_GITHUB_TOKEN` is set and is not read by the worker since D31) | do not use the profile, or export it |
| `AGF_PROFILE` | the default profile | unset | leave unset: always pass `--profile` (every recipe's default is `copilot-subscription`, `recipes/*.toml`) |
| `AGF_FYL_GIT_TOKEN` | a product named `fyl-...` | set | not used here |

The token variable is `AGF_SANDBOX_GIT_TOKEN`: `gitops.token_env` takes the product name, splits it on `-`, keeps the first segment, lowercases it, then upper-cases it into `AGF_<TRIGRAM>_GIT_TOKEN`, and `TOKEN_NAME` accepts `^AGF_[A-Z0-9]+_GIT_TOKEN$`.
The product name `sandbox` has no dash, so the whole name is the trigram.
The product name is also the GitHub owner: a repository is `${AGF_GIT_BASE_URL}/sandbox/<repo>.git`, and the vault's repository name for `--vault-repo` is `agf-studio-vault`.

### 2.2 The GitHub token

A fine-grained personal access token, owner `sandbox`, limited to the four repositories (`agf-studio-vault`, `agf-studio-back`, `agf-studio-front`, `agf-studio-acceptance`), with Contents read and write and Metadata read.
Nothing else is needed: `gitops.py` clones, commits, merges, tags and pushes branches and tags (`push_refs`), and opens no pull request; no GitHub API is called.
If a devops run pushes a file under `.github/workflows/`, GitHub refuses the push without the Workflows permission; devops writes `ci/*` scripts and Dockerfiles, not workflows (`design_workflow.py`, `CODE_FILES`), so the permission is not asked unless a push is refused (record it).
Check, from any folder (the token is read from the environment, never typed):

```sh
export AGF_GIT_BASE_URL=https://github.com
ASK=$(mktemp) && chmod 700 "$ASK"
printf '#!/bin/sh\ncase "$1" in Username*) echo x-access-token;; *) echo "$AGF_SANDBOX_GIT_TOKEN";; esac\n' > "$ASK"
for r in agf-studio-vault agf-studio-back agf-studio-front agf-studio-acceptance; do
  GIT_ASKPASS="$ASK" GIT_TERMINAL_PROMPT=0 git -c credential.helper= ls-remote --heads "$AGF_GIT_BASE_URL/sandbox/$r.git" main
done
rm -f "$ASK"
```

Expected: four lines `<sha>	refs/heads/main`.
This does not prove the write right; the first push of the session does, and a refusal is an `error` that names `git push failed` with the remote's words (`gitops._remote_words`).
To prove it earlier without touching a repository's `main`, ask the maintainer to push a throwaway branch by hand; the runbook does not do it.

### 2.3 The signing key

`AGF_GIT_SIGNING_KEY` holds the text of the factory's own OpenSSH private key, on the host only (D20, D28: off the bank's network the factory signs with its own key, never the bank's).
Check it is a key and name its type without printing it:

```sh
f=$(umask 077; mktemp) && printf '%s\n' "$AGF_GIT_SIGNING_KEY" > "$f" && ssh-keygen -y -f "$f" >/dev/null && echo "signing key parses"; rm -f "$f"
```

Expected: `signing key parses`.
GitHub shows these commits `Unverified` unless the public part is registered as a signing key on the account; D21 accepts that, it does not stop a push.

### 2.4 The repositories root

`AGF_REPOSITORIES_ROOT` must point at a folder holding `agf-method`, `agf-builder` and `agf-tester`: the umbrella's `repositories/` is that folder.

```sh
export AGF_REPOSITORIES_ROOT=~/dev/agentic-factory/repositories
ls -d "$AGF_REPOSITORIES_ROOT"/agf-method "$AGF_REPOSITORIES_ROOT"/agf-builder "$AGF_REPOSITORIES_ROOT"/agf-tester
git -C ~/dev/agentic-factory submodule status | cut -c1-60
```

Expected: the three folders listed, and the submodules initialised (no leading `-`).
The recipes pin plugins by commit (the builder's recipe pins agf-builder `e03e3bc`, `git -C ORCH log`); a harness build fails when a clone does not hold the pinned commit, naming it.
`bpi-team-dsb` (Propulsion) is optional in the builder and code-reviewer recipes and absent here: the product does not declare Propulsion (D28; the design system is the Agentic Factory's, `inbox/cadrage-agf-studio-2026-10-20.md`, decision 8).

### 2.5 Images, Temporal and the worker

The images on 2026-10-20: `agf-egress-proxy:dev` built 12 hours before the check and `agf-runner-base:dev` an hour before.
The runner image copies `src/`, so it must be rebuilt after every merge into `main` that touches `src/`, and at the start of the session from the `main` the session runs:

```sh
cd ~/dev/agentic-factory/repositories/agf-orchestrator
git status -sb | head -1                      # expected: ## main...origin/main, nothing to commit
git log --oneline -1                          # note the hash in the log's first line
docker build -t agf-runner-base:dev -f images/base/Dockerfile .
docker build -t agf-egress-proxy:dev images/proxy
docker images --format '{{.Repository}}:{{.Tag}} {{.CreatedSince}}' | grep '^agf-'
```

Expected: both images created seconds ago.
Per-repository runner images (`agf-runner-<repo>...`) are built by the factory itself from each repository's `.agf/runner.Dockerfile`; none exists yet.

Temporal and the worker run in two terminals (Herdr: two panes of the orchestrator tab, section 7), the worker with the environment of 2.1 to 2.4:

```sh
# pane "temporal"
temporal server start-dev --db-filename ~/agf-temporal.db
# pane "worker", from the orchestrator, after the exports
cd ~/dev/agentic-factory/repositories/agf-orchestrator && uv run agf-worker
```

The dev server listens on `localhost:7233` (`TEMPORAL_ADDRESS` overrides it) and serves its web UI on port 8233 by default (Temporal's own default, unmeasured here).
Check: `temporal workflow list --limit 3` answers (an empty list is fine), and the worker pane prints no error.
A worker started before an export does not see it: restart it after any change to the environment.
A rebuilt `agf-runner-base:dev` is picked up by the next run without restarting the worker; a merge into the orchestrator's `main` is not, restart it.

### 2.6 The acceptance repository and the scaffold

Measured in the clones (`git ls-files`): `agf-studio-acceptance` holds a README and nothing else, so it is not « nothing but `.git` ».
What `acceptance.py` does with it, read in `scaffold_acceptance`:

1. It reads `AGF_REFERENCE_REPOSITORY` first, with `activities._env`, which raises `AGF_REFERENCE_REPOSITORY is not set` as a non-retryable error: with the variable unset the design of any feature ends `error` at the scaffold step, before it looks at the repository.
2. The repository then holds a file (the README), so the reference project is not copied; with no `pom.xml` the activity returns `scaffolded = False` and touches nothing (`if not (work / "pom.xml").is_file()`).
3. The reference project (the bank's `cucumber_selenium4_runner`) is therefore never cloned here, and it is unreachable anyway; `AGF_REFERENCE_REPOSITORY` only has to be a non-empty value without credentials in it.

So export any HTTPS URL that is not a secret, for instance `AGF_REFERENCE_REPOSITORY=https://example.invalid/unused.git`, and write the fact down as feedback: a variable required before it is known to be needed.
The consequence is the risk of the whole design phase: the acceptance repository starts as a README, so devops must write all of `ACCEPTANCE_FILES` (`.agf/runner.Dockerfile`, `ci/dry-run`, `ci/acceptance`, `compose.yaml`) and the tester a whole Cucumber project from nothing, where the recipes and agf-tester's skills assume the reference project's layout (`automation-java`).
Whether they can is unmeasured; decision 3.9 lists the options.

### 2.7 The code repositories and devops

Because none of `agf-studio-back`, `agf-studio-front` or `agf-studio-acceptance` holds `.agf/runner.Dockerfile` on `main`, the first design of any feature runs devops for the three (`_devops`: `runner_state` lists the repositories lacking it, and `names = lacking` without the `devops` flag).
Devops saves nothing unless each repository holds the D17 files (`design_workflow.py`, `CODE_FILES`, `ACCEPTANCE_FILES`): for a code repository `.agf/runner.Dockerfile`, `.agf/app.Dockerfile`, `ci/build`, `ci/unit` (executable) and, where an `angular.json` exists, `ci/accessibility`; for the acceptance repository `.agf/runner.Dockerfile`, `ci/dry-run`, `ci/acceptance`, `compose.yaml`.
It gets two tries, the second on the first's uncommitted work, then the feature is blocked with an open question.
The code repositories have no `pom.xml`, `package.json` or source: devops writes the Dockerfiles and scripts for a stack that does not exist yet (Spring Boot and Angular, `inbox/cadrage-agf-studio-2026-10-20.md`, decision 5), and `ci/build` and `ci/unit` of an empty project may pass or fail: unmeasured, and the first thing the build phase shows.
Every repository is writable (no `readonly` in `config.toml`), and each has a commit on `main`, so none is skipped and none is an `error` for being empty.

### 2.8 The profile's smoke run

Run once per profile chosen in section 3, from `ORCH`, with the vault of the product (the script copies it into a fresh bare repository under `~/.agf-smoke` and serves it over `file://`; it sets its own `AGF_GIT_BASE_URL`, starts Temporal and its own worker when none answers, and stops them at the end):

```sh
cd ~/dev/agentic-factory/repositories/agf-orchestrator
uv run tools/smoke_profiles.py --check --profile claude-subscription        # lists what is missing; exit 2 when something is
uv run tools/smoke_profiles.py --profile claude-subscription --vault ~/dev/agentic-factory/sandbox/agf-studio-vault
```

Expected: the checks print `ok` and the exit code is 0.
Stop the dev server and the worker of 2.5 before it, or the script reuses the server that answers on `TEMPORAL_ADDRESS` and starts its own worker on the group of the smoke run, which is harmless but confusing in the Temporal UI.
Measured on 2026-10-20 (`tools/smoke_profiles.py`, tier `light`): `claude-subscription` passed (`haiku`, 59 s, 0.024 USD); `codex-subscription` reached OpenAI on `gpt-6.1-sol` and failed on the strict schema, which the branch `build/codex-strict-schema` of the orchestrator fixes and the branch `build/codex-tiers` (D33: `gpt-6-luna` at `low`, `gpt-6.1-sol` at `medium`, `gpt-6-astra` at `high`) builds on; neither is merged into `main` as of this writing (`git branch -a` in `ORCH`); `mistral-api` cannot run on the key in the shell; `copilot-subscription` has no token.
A designer run saves nothing, so the smoke run does not cover the save path (sign, commit, push): the first real step does.

### 2.9 The vault

```sh
cd ~/dev/agentic-factory/sandbox/agf-studio-vault
git fetch origin && git status -sb | head -3                    # expected: ## main...origin/main, no ahead, no behind
git log --oneline -1                                            # expected: the hash the log's first line records
python3 agf-method/scripts/check.py | python3 -c 'import json,sys; print(json.load(sys.stdin)["counts"])'
python3 agf-method/scripts/tickets.py status --feature ftr-003  # expected: "tickets": [] before the session
```

On 2026-10-20 `check.py` answers `{'error': 0, 'warning': 5, 'info': 1}` (two size warnings, three glossary warnings, one feature without KPI): a design step saves only if `check.py --paths` on the files it wrote has no error, so the warnings do not stop it.
The runbook and the log (this file and `inbox/factory-stress-test-log.md`) are committed locally and not pushed (section 3.12); push them before the session so that the vault is in sync with GitHub, which the workflow clones.
The `ftr-002` and `ftr-003` features carry open questions (`ftr-002#q1` to `q3`, `ftr-003#q1`): check that none is blocking before the session (`grep -c 'Bloquante : oui'` answered 0 for the four features on 2026-10-20), because `FeatureState.blocking_questions` is read by the Product Manager's acceptance (`_accept`).

### 2.10 The checklist, in order

- [ ] 2.1 variables set (and `AGF_SANDBOX_GIT_TOKEN`, `AGF_GIT_BASE_URL`, `AGF_REPOSITORIES_ROOT`, `AGF_REFERENCE_REPOSITORY` added).
- [ ] 2.2 four `ls-remote` lines.
- [ ] 2.3 the signing key parses.
- [ ] 2.4 the three clones under `AGF_REPOSITORIES_ROOT`.
- [ ] 2.5 images rebuilt from the `main` whose hash is in the log; Temporal and the worker up.
- [ ] 2.8 the smoke run green for each chosen profile.
- [ ] 2.9 the vault in sync with GitHub, `check.py` without error.
- [ ] Decisions of section 3 answered and written in the log's first lines.

## 3. Decisions for the maintainer

Each decision has the coordinator's recommendation in one line; none is taken in this runbook.

### 3.1 The profile of the design queue

Options: `claude-subscription` (proved by a smoke run on 2026-10-20); `claude-api` (same runtime, billed per token on `AGF_ANTHROPIC_API_KEY`, never smoke-run); `codex-subscription` (after the merge of `build/codex-strict-schema` and `build/codex-tiers` and a green smoke run per tier; one run at a time per login, D29); `copilot-subscription` and `mistral-api` are out (no token, refused key).
Recommendation: `claude-subscription`; a comparison run on `codex-subscription` of the same feature doubles the cost and the time and goes in a separate session.

### 3.2 The profile of the build

Same options.
Recommendation: `claude-subscription` too, so that a failure is the factory's and not a second runtime's; `codex-subscription` for the build only once its smoke run has passed on all three tiers.

### 3.3 The tier override

The recipes' tiers are `deep` for the spec reviewer, the test judge, the code reviewer, the Product Manager and the architect, `standard` for the builder, devops, the tester, the triager, the UX designer and the business analyst, and `light` for the analyst's rewording of one check (`recipes/*.toml`, `design_workflow.py`); on `claude-subscription` that is `opus`, `sonnet` and `haiku`.
`--tier` sets one tier for every role (it beats the recipes' and the steps'), `--model` one exact model.
Recommendation: no override for the first feature, to measure the cost of the regular case; `--tier light` only to debug the plumbing.

### 3.4 `--max-run-usd`

Each recipe caps a run at 10 USD (`max_budget_usd = 10`), a story at 40 USD and a day at 150 USD (`caps.py`, summed over the run records, never converted); `--max-run-usd` replaces the per-run cap for the queue, the story and day caps stay.
The cost of a design or a build step on a product of this size is unmeasured; the only data point is 0.024 USD for one `light` smoke run.
Recommendation: `--max-run-usd 5` for phase A, so that a looping step stops early and is read, then the default for phase B if phase A stayed under it.

### 3.5 `ftr-001` and `ftr-004`

Both are `draft`; `ftr-001` is the shared tranche (the server, the sign-in), `ftr-004` depends on it and on `ftr-002` (`prd#d32`).
Setting a feature `validated` is a manual gate (`agf-feature` headless: the run copies the `to_confirm` lines and ends `partial`); the earlier sessions had the coordinator confirm the gates as `coordinateur` and the product owner re-read them (cadrage, decision 10).
Options: leave both out of this session; or have the coordinator validate `ftr-001` the same way before the session.
Recommendation: leave both out; they are not the local tranche, and `ftr-004` cannot be built before `ftr-001`.

### 3.6 `AGF_CODEX_HOME`

Today it is the live `~/.codex`; the README asks for a folder of its own (`~/.agf-codex`), because the worker copies `auth.json` into each run and writes the refreshed login back (D29), and a worker writing into the live folder can race the maintainer's own Codex.
Only relevant if `codex-subscription` is chosen.
Recommendation: make `~/.agf-codex` with `CODEX_HOME=~/.agf-codex codex login` (README, "Run a product queue") before the first Codex run, and do not point the worker at `~/.codex`.

### 3.7 The order

`ftr-003` first, then `ftr-002`.
Reasons: neither has a dependency; `ftr-003` is a read-only feature whose contracts exist and whose screens the design covers, so it exercises the factory with the least product risk; `ftr-002` makes the Copilot SDK harness spike (`req-056`) its first ticket and conditions every other story, which tests the factory against a ticket that is not a story (see 3.10).
`--features ftr-003,ftr-002` runs them in that order inside one queue, one feature at a time; a blocked feature does not stop the queue, an `error` or `usage_limit` does.

### 3.8 The flags per feature

`ux`, `architect` and `devops` force the step; without them the UX designer and the architect do not run, the business analyst runs when the feature has no story, and devops runs when a repository lacks its runner file (always, here, on the first design).
`ftr-003` has screens and contracts already (`product-knowledge/DESIGN.md`, `EXPERIENCE.md`, `ftr-003/contracts/`); `ftr-002` has one contract.
Recommendation: no flag on `ftr-003`; `ftr-002:architect` only if the breakdown must change `conversations.yaml`.
The architect is the step that creates or changes a contract, and the spec reviewer must confirm the `[review]` lines about contracts (`agf-feature` headless Accept, step 4): a missing confirmation ends the Product Manager's run `partial` and the feature stays `validated`.

### 3.9 The acceptance repository

Because of 2.6 the tester and devops start from a README.
Options: (a) run as is, and measure whether devops and the tester can build an acceptance project from nothing; (b) the maintainer pushes a minimal Java Cucumber project (a `pom.xml` and the layout agf-tester's `automation-java` skill expects) to `agf-studio-acceptance` first, which makes `scaffold_acceptance` prepare it instead of leaving it alone; (c) give `AGF_REFERENCE_REPOSITORY` a reachable reference project and empty the repository to « nothing but `.git` », which is a force-push and is out of this runbook's rules.
Recommendation: (a), because the point of the test is to see what the factory does with a bare product; if the tester ends blocked on the missing layout, record it and take (b) for the next session.

### 3.10 The spike of `ftr-002`

`ftr-002#d2` makes the Copilot SDK spike the feature's first ticket.
`BuildFeatureWorkflow` builds tickets of type `story` only (`build_feature.py`, `_stories` keeps `type == "story"`; no code in `src/` or the README mentions a spike), and `tickets.py next` lists a ticket only when each `depends_on` is `done` or `in-progress`: a story that depends on a spike the build never starts is never ready.
Whether the business analyst makes the spike a story, a `spk-` ticket or both is unmeasured until the breakdown exists.
Options: build `ftr-002` anyway and record what happens; or build `ftr-003` only in phase B and treat `ftr-002`'s spike as the maintainer's, outside the factory.
Recommendation: read the breakdown of `ftr-002` (phase A) before deciding; if a story depends on a spike, stop and ask, do not set the spike `done` by hand.

### 3.11 `--build` right after each design, or review the stories first

`--build` builds each feature right after its design is ready, one feature at a time; without it the queue stops at `ready`, and phase B is a second command (`--skip-design --build`).
Recommendation: not `--build` for the first run: design `ftr-003` and `ftr-002`, read the stories (count, roles, repositories, `depends_on`, size) in the vault, then start the build with `--skip-design --build` per feature.
The cost of the build is the least known number of the session.

### 3.12 Pushing the runbook and the log

The vault holds the runbook and the log as a local commit not pushed.
A run clones the vault from GitHub and pushes its commits to `main`; a local branch that is ahead then diverges from `origin/main`.
Recommendation: the maintainer pushes the commit before the session (the files are in `inbox/`, which no step reads or writes), and the coordinator appends to the log without committing during the session (a dirty tree does not stop `git pull --ff-only` when the pulled files are not the log) and commits it once at the end.

## 4. The run plan

All commands run in the third pane (the queue) of the orchestrator tab, from `ORCH`, with the environment of 2.1 to 2.4 exported in the shell of that pane too (the command reads `TEMPORAL_ADDRESS` only; the worker reads the rest).
Replace `<profile>` with the answer to 3.1 and 3.2.

Before every step: note the start in the log (section 5), and note the vault's `main` and each repository's `main`:

```sh
cd ~/dev/agentic-factory/sandbox/agf-studio-vault && git pull --ff-only && git log --oneline -1
for r in back front acceptance; do git ls-remote git@github.com:sandbox/agf-studio-$r.git main; done
```

### 4.1 Phase A, step 1: design of `ftr-003`

```sh
cd ~/dev/agentic-factory/repositories/agf-orchestrator
uv run agf-run product sandbox --vault-repo agf-studio-vault --features ftr-003 --profile <profile> --max-run-usd 5
```

What it does, in the order of `_design` and `_accept`: reads the feature and checks it (`_stops`: every story names its role and repositories, an acceptance repository whose name ends in `-acceptance` is declared, no story lists a read-only repository); skips and warns about an empty read-only repository, fails on an empty writable one; business analyst (`agf-breakdown`, then `agf-ticket` per story, standard) since the feature has no story; scaffold of the acceptance repository (2.6); devops for the repositories lacking their runner file (2.7, standard, two tries); spec reviewer (`agf-review`, deep); tester (standard) then the dry run `ci/dry-run`, the coverage floor per story and a second tester round if they fail; test judge (deep, at most 3 judge rounds in all; a to-clarify check goes back to the analyst at `light`); the Product Manager's acceptance (deep, at most 2 refusals); then the workflow sets the feature and its stories `ready`, saves, and tags `ftr-003-accepted-<n>` in the acceptance repository (`design_workflow.py`).
Each step is an `AgentStepWorkflow` child saving its own files (vault files checked by `check.py --paths`, commits with `AGF-*` trailers, pushed to `main`), never the agent.

Time and cost: unmeasured; expect tens of minutes and several containers, the longest activity timeouts being 45 minutes (`LONG`).
The command prints the workflow id (`sandbox-product-<timestamp>`), then one JSON line per feature, and exits 0 only when the feature is `ready`.

After it:

- The JSON: `outcome` is `ready`; `steps` lists each recipe with its `run_id`, `status` and `commits`; `tag` is `ftr-003-accepted-1`; `warnings` and `blocked_reasons` are read in full.
- The vault: `git pull --ff-only`, then `git log --oneline -15`, `python3 agf-method/scripts/tickets.py status --feature ftr-003` (stories, their `status`, `role`, `repositories`, `depends_on`), `python3 agf-method/scripts/check.py` (no error), `python3 agf-method/scripts/entries.py verdict ftr-003` (`accepted` and the `acceptance_tests` `agf-studio-acceptance@<commit>`).
- The acceptance repository: `git ls-remote --tags git@github.com:sandbox/agf-studio-acceptance.git` shows `ftr-003-accepted-1`.
- The code repositories: `git ls-remote --heads` and a shallow clone into the scratchpad show whether devops committed its files (`.agf/`, `ci/`).
- The run folders: `ls ~/agf-runs/sandbox/<workflow id>/`; in each `<run id>/` read `record.json` (agent, profile, tier, model, status, tokens, cost and its unit, duration, `dropped`, `error`; `commits` when the step saved) and `egress-refused.log` (empty is expected; a host listed is a widening to decide, D18); `events.jsonl` in the workflow folder is the workflow's trace.
- Sum the cost per unit: `jq -s '{usd: (map(.cost.usd // 0) | add), ai_credits: (map(.cost.ai_credits // 0) | add)}' ~/agf-runs/sandbox/*/*/record.json` (a record's `cost` is `{usd, ai_credits, unit}`, and `tokens` is `{input, output, cache_read, cache_write}`; both are null on a run that reported none, as the Codex smoke run did).

What stops the queue: an `error` outcome (a factory failure: proxy, Docker, image build, git, a missing variable, a schema or step error, a timeout, a cost cap) and `usage_limit` stop it and write nothing to the vault; `blocked` does not stop it, it records one blocking open question per cause on the feature (in French, with the role's reason) and the feature stays `validated`; a second refusal by the Product Manager, a third judge round, or devops leaving files missing twice are `blocked`.
Done for this step: `outcome = "ready"`, the tag exists, the stories are `ready`, the vault has no error and the log has one line per sub-step.

### 4.2 Phase A, step 2: design of `ftr-002`

Same command with `--features ftr-002` (or, to run both in one queue from the start, `--features ftr-003,ftr-002`; the recommendation is two commands, so that the log of the first is read before the second starts).
Additional checks: the feature's first ticket (the spike, 3.10) and every story's `depends_on`, the contract change in `ftr-002/contracts/` if the `architect` flag was given, and the spec reviewer's decisions confirming the `[review]` lines.
Done for this step: as 4.1 with `ftr-002-accepted-1`, or a `blocked` outcome whose open question the maintainer reads.

### 4.3 Phase A, done

`ftr-003` and `ftr-002` are `ready` with their tags (or blocked with the questions written), every story of both has a role, repositories and status, the vault is in sync, and the log holds the events of both designs.
The coordinator stops here and reads the stories with the maintainer (3.11) before phase B.

### 4.4 Phase B: build, per feature

```sh
cd ~/dev/agentic-factory/repositories/agf-orchestrator
uv run agf-run product sandbox --vault-repo agf-studio-vault --features ftr-003 --skip-design --build --profile <profile>
```

`--skip-design` needs `--build` (the command refuses it alone with exit 2), and requires the feature to be `ready` or `in-progress` and the acceptance repository to hold its `ftr-<nnn>-accepted-<n>` tag (`_prepared`); otherwise the result is `blocked` and says to run the design first.
`BuildFeatureWorkflow` then loops: a fresh clone of the vault, `tickets.py next --feature`, the first story not yet tried whose dependencies are met (a story left `in-progress` resumes first), then `BuildStoryWorkflow` (`build_workflow.py`): the builder (or devops, when the story's role says so) on a branch named after the story, one run per listed repository in order, each in its repository's runner image; the CI step (`build`, `unit`, `contract`, `accessibility`, `acceptance` in that order, no model call, a stage that is not `passed` makes the later ones `skipped`); a red stage goes back to the builder, a red acceptance stage to the tester's triage, an `error` to devops; on green the code reviewer; on a clean review the workflow merges each repository's branch into `main` (signed, `--no-ff`), tags the merge `sty-<nnn>`, records the reviewer's decision and sets the story `done`.
The caps are D13's: 5 build iterations, 2 quick fixes, a stop after two identical CI failures (`caps.py`).
The acceptance stage builds the services of `compose.yaml` on the host with `docker compose -p agf-stack-<run id>`, up to 30 minutes, and always removes the stack; the worker host needs the `docker compose` plugin (check: `docker compose version`).

Time and cost: unmeasured; the build is the longest and most expensive phase, one story at a time.
After each story:

- The result JSON: the feature's `build` is `complete` (nothing left to start), and `build_waiting` and `build_reasons` list what waits.
- The vault: `git pull --ff-only`, `tickets.py status --feature <id>` (the story `done`), the decisions of the story.
- The repositories: `git ls-remote --tags git@github.com:sandbox/agf-studio-<repo>.git` shows `sty-<nnn>`, and `git ls-remote --heads` shows no leftover `sty-<nnn>` branch you did not expect.
- The run folders: the builder's and the reviewer's `record.json` (`review` in the reviewer's holds every finding of every round), `reports/` of the CI step (`<run folder>/reports/<stage>-<repo>/`, JUnit and Cucumber), `stack-logs/` (`stack.log`, `app.log`), `egress-refused.log`.

What stops the queue: a build ending `usage_limit`, `merge_failed` or `error`; a story that hits a cap or cannot go on ends with a blocking open question and stays `in-progress`, and what depends on it waits (README, "Build"); the feature then ends with `build` still `complete` and `build_waiting` non-empty, which exits 1 only if a story outcome was an error.
Done for the phase: for each feature, every story is `done` (or `blocked` with its question), the merges are on `main` of the repositories, the tags exist, and `build` is `complete` with `build_waiting` empty.

### 4.5 Phase C (optional): release

Only for a feature whose build is `complete` with every story `done`:

```sh
uv run agf-run release sandbox --vault-repo agf-studio-vault --feature ftr-003 --version 0.1.0
```

Or `--build --release` in the phase B command (with `--release-version x.y.z` for a queue of one feature).
It cuts the release candidate `v<x.y.z>-rc.<n>`, runs the full test (the changed stories' scenarios, then the regression) and tags `v<x.y.z>` in every repository, the acceptance repository included, only when green (D13).
Skipped results: `not_ready` (the build is not complete), `already_released`; a `red` or `regression_failed` release does not stop a queue, an `error` (a half-tagged release included) does.
The version argument is chosen by the maintainer (the default is the next minor); unmeasured whether `0.1.0` is accepted as a first version, `VERSION` in `release_contract.py` is the rule.
Done: `released`, the tag in all three repositories (`git ls-remote --tags`), the command's exit code 0.
Do not start phase C if phase B left a story blocked or unmerged.

## 5. The trace

The log is `inbox/factory-stress-test-log.md` in the vault, append-only, created with its header and no entry.
One line per event, in this format:

`- <ISO timestamp> · <phase/step> · <command or workflow id> · <outcome> · <vault commit or run folder> · [+|-|?] <observation>`

Rules:

- The timestamp is UTC (`date -u +%Y-%m-%dT%H:%M:%SZ`).
- Write a line at every start and end of a step, and at every surprise, when it happens, with its evidence path (a run folder, a file and line, a command and its output): a surprise written later is a surprise forgotten.
- `[+]` for what worked, `[-]` for what went wrong, `[?]` for an open question; a number or a time is written as measured (« 14 min », « 3.2 USD ») or « unmeasured ».
- Never edit or delete a line; correct with a new line that cites the earlier one.
- Never write a secret value, a token or a login file content; names only.
- Do not commit the log during the session (3.12); commit it with the final report.

At the end, each `[-]`, `[?]` and each `[+]` that taught something becomes one bullet of the umbrella's `delivery/inbox/feedback.md`, in its format, dated the day of the session, one to six per theme, each with its evidence:

`- <date> · [+|-|?] <area: method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`

The areas: `factory` for the orchestrator, its workflows, its profiles and its images; `method` for agf-method's scripts, skills and vault format; `tooling` for the tools and the docs; `herdr/intercom` for the coordination.
The coordinator delegates the conversion to a Sonnet pane (section 7) and reads the bullets before appending them to the inbox in the umbrella's own commit.

## 6. Recovery

The README's own words are the rule; none of these steps is done by editing the vault.

| Stop | What the coordinator does | Never |
|---|---|---|
| `error` with a reason (proxy, Docker, image build, git, a missing variable, a schema or step error, a timeout, a cost cap) | Read the reason in the command's output and the failing run's `container.log`, `egress-refused.log` and `record.json`; fix the cause (an export, an image rebuild, a refused host, a cap); log it; relaunch the same command. The feature kept its status and nothing was written to the vault. | Edit the vault to « help » the step; relaunch without reading the reason. |
| `usage_limit` | Wait for the plan's window, log the time, relaunch. A Codex login rejects a second run at once (D29), so one queue per login. | Switch profile in the middle of a feature without logging it and deciding it. |
| A blocked feature | Read the open question the workflow wrote (French, the role's reason) in `feature.md`; it is the product owner's (owner `product`): the maintainer answers it or decides; then relaunch the design. | Answer the question by hand in the vault; raise a cap to get past it. |
| A blocked story | Read its blocking question; a factory vault has no way to confirm `blocked` without a person on agf-method 0.6.5, and 0.6.6 and later set it through `transition.py` (the vault is at 0.6.9, `README.md`). Fix the cause and relaunch `--skip-design --build`: a blocked story whose questions are answered builds again. | Set the status by hand. |
| `merge_failed` | The story is `in-progress`, merged in part; relaunch `--skip-design --build` resumes it first (`build_feature.py` lists `in_progress` stories before `ready_to_start`). Read which repositories were merged in the story's `record.json` and the tags with `git ls-remote --tags`. | Force-push; delete a tag; merge by hand. |
| A half-tagged release (a rejected push midway) | Run `agf-run release sandbox --vault-repo agf-studio-vault --feature <id> --version <the same x.y.z>` again: it cuts no new candidate and runs no new test; without the version the plan refuses. | Retag by hand. |
| A crashed worker | Restart `uv run agf-worker`; the Temporal workflow continues from its history; a crash during a Codex run leaves a folder under `AGF_CODEX_HOME/runs/` that the next checkout deletes (D29). Check `docker ps --filter name=agf-` for a proxy or a stack left behind and remove it with `docker rm -f` of that name only. | Delete the Temporal database to « start clean » (the log needs the workflow ids). |
| A rejected push (`git push failed: ... remote:`) | Read the remote's words in the error; check the token's rights (2.2) and that `main` has no protection that refuses the bot. | Force-push; bypass a protection. |

Never, in any recovery:

- Edit the vault by hand during a run, or while a queue is running on it.
- Force-push, delete a branch or a tag, or rewrite a history on a product repository.
- Bypass a gate: the spec reviewer's confirmation, the judge's verdict, the Product Manager's acceptance, the CI step, the code review, a cap, a signature.
- Change the method or the orchestrator in the checkout the worker runs from; a fix goes through the repository's own build worktree and quality command, and the worker is restarted after it merges.

## 7. Session setup

### 7.1 The Herdr layout

Claude Code sessions only, with the cheapest model that fits (`AGENTS.md` of the umbrella; the coordinator's own session is Opus).
One Herdr tab per repository or vault; one pane per kind of request.

- **Tab `vault`** (`~/dev/agentic-factory/sandbox/agf-studio-vault`): a shell pane for the read-only checks of section 4 (`git pull --ff-only`, `tickets.py status`, `check.py`); a Sonnet pane to read the stories and the features the factory wrote and report their size and their gaps; a Haiku pane to turn the log into feedback bullets (mechanical).
- **Tab `orchestrator`** (`~/dev/agentic-factory/repositories/agf-orchestrator`): three shell panes, `temporal` (the dev server), `worker` (`uv run agf-worker`) and `queue` (the `agf-run` commands); a Sonnet pane to read a failing run folder (`container.log`, `record.json`, `egress-refused.log`) and say what failed.
- **Tab `umbrella`** (`~/dev/agentic-factory`): a Sonnet pane for the feedback inbox bullets and the roadmap or gap entries the session produces; the umbrella's commits are made there, in its working loop, never from the other tabs.

A pane is reused for the next request of its kind when its context is under 30 %, otherwise it is compacted first; a request is a brief file and the answer a report file ending with its feedback bullets (the umbrella's `AGENTS.md`, « Delegating to sessions »).

### 7.2 The coordinator's checklist at the start

- [ ] Read this runbook, the log's header, and the maintainer's answers to section 3 (written in the log's first lines).
- [ ] Section 2.10 all checked; the hash of the orchestrator's `main` and of the vault's `main` in the log.
- [ ] `git -C ~/dev/agentic-factory status -s` and the same in `ORCH` and `VAULT`: nothing uncommitted that is not the log.
- [ ] Temporal and the worker up, in their own panes, with the exports of 2.1 to 2.4.
- [ ] The first line of the log is the plan: profiles, tier, `--max-run-usd`, the order, the flags.

### 7.3 The end-of-session report

A file `inbox/factory-stress-test-report.md` of the vault, in English, with:

1. What was run: each command, its workflow id, its start and end, its outcome.
2. The state of the product at the end: the features' statuses, the stories and their statuses, the tags in each repository, the vault's and the repositories' `main`.
3. The cost and the time per step and per profile, from the run records, with the cost unit, and what stayed unmeasured.
4. What stopped the queue, if anything, and how it was recovered.
5. The decisions of section 3 as taken, and the open ones.
6. The feedback bullets of section 5, the same as appended to the umbrella's inbox.
7. The gaps the coordinator proposes (G-NNN entries for the orchestrator or the method), with their evidence, not decided alone.
