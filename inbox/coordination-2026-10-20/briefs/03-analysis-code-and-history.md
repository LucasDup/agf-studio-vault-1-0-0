# Brief 03 · Analysis: what the inherited code offers agf-studio, and how the method's history can be shown

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. This is an **analysis** task: you write no artefact and change no file of the vault or of the repository; your only output is the report file named at the end. Paths are relative to the vault root unless absolute.

## Context

The product is reoriented to **agf-studio**: a web application for product owners and business analysts that reads an agf-method vault and renders its artefacts (frontmatter as badges, links with a local and a global graph, git history as a readable diff, who changed what and when, the decision log, the linked repositories, later a side chat with the super agent). Read `inbox/cadrage-agf-studio-2026-10-20.md` first, section 2 in full. The stack stays Angular and Spring Boot; the rest of the inherited stack is kept only if needed. The vault is read through agf-method's scripts where they exist.

## Part A · Inventory of the inherited code (repository `bmad-ihm`, at `~/dev/agentic-factory/sandbox/bmad-ihm-vault/repositories/bmad-ihm/`)

Answer, with `bmad-ihm:<path>` references you have opened (never a guessed path):

1. **Front end.** The Angular version, the UI kit (Angular Material and the token files), the routing, and the components of `frontend/src/app/features/artifacts/`: what the artefact page renders today (metadata, body, history, comments), how markdown is rendered (which library), how the status badges are built. List what is reusable as-is for agf-studio (shell, routing, markdown rendering, tokens pipeline), what needs rework, what is specific to the proof chain and would go.
2. **Back end.** The Spring Boot version and modules; the hexagonal layout (`domain`, `application`, `adapter`, `infrastructure`); how a Git repository is indexed (`artifact_index`, the Git adapters, JGit or a provider API), how the artefact content is fetched and cached, and which parts depend on PostgreSQL, Vault, S3 WORM, Ping Identity, webhooks. For each dependency: needed for reading a local or remote vault folder, or only for the proof chain?
3. **Data model.** The Flyway migrations under `db/migration/`: which tables serve indexing and reading (keep), which serve approvals, change proposals, WORM, GDPR (drop).
4. **Local run.** What `make bootstrap`, `docker-compose.yml` and `.env.example` require; what a minimal agf-studio run would need if PostgreSQL and the others were removed.
5. **BMAD coupling.** Where the code assumes BMAD's artefact layout (`_bmad-output/`, BMAD statuses, artefact kinds); what changes to read an agf-method vault (frontmatter `id`, `type`, `title`, `status`, `template_version`; `product-knowledge/` and `product-delivery/`; links by ID; the five living documents).

## Part B · The method's history and what a viewer can show

The product owner wants, as the simplified governance of agf-studio: who modified an artefact and when (git history) and a clean visualisation of the decision log. Study:

1. **History files.** How `product-delivery/history/<name>.md` are written: `agf-method/scripts/entries.py` (read its code), the examples in `product-delivery/history/` of this vault, and `agf-method/conventions.md` (entries, decisions, questions). Describe the exact format of an entry in an artefact (`## Décisions`, `## Questions ouvertes`, the `dN`, `qN` IDs, the fields) and of a history line (what moves there, when, with what fields). Is the format parseable without ambiguity by a program? Does a history line carry the date of the move, the author or role, the artefact and entry ID, the reason?
2. **Git history.** What `agf-method/scripts/vault_git.py` and the method's `agf-git` skill write in commits (message shape, author identity, one commit per skill run?); whether the pseudonymisation rule (people by role, never by name; `agf-method/logs/` hashes the git identity) conflicts with showing « who changed this » from git author fields. Check the vault's own `git log` as an example (`git log --format='%h %an %ad %s' -20` in the vault, read-only).
3. **Scripts for a viewer.** For each of `links.py` (`incoming`, `resolve`, `overview`, `requirements`, `index`), `catalogue.py`, `vault_git.py status`, `check.py`: the exact JSON shape of its output (run them read-only in the vault and paste one example each), its runtime on this vault, and whether a Spring Boot service could call it (process call, Python dependency, `uv`). Name what is missing for the viewer: a command listing every artefact with id, type, title, status and path; the git history of one artefact; the entries of one artefact as JSON; the links of one artefact both ways in one call.
4. **Gaps.** Where the history or the scripts do not fit a visual decision log, state the gap as a feedback bullet (area `method`), with evidence; do not propose patches to agf-method, which is read-only this session.

## Rules

- Read with the read tool, search with the search tool (Grep, Glob); shell only for `uv run agf-method/scripts/...` read-only commands and the read-only `git log`. Never modify anything.
- Quote only paths you opened. No person's name in the report: roles and organisations.
- English report.

## Report

Write `<scratchpad>/reports/03-analysis-code-and-history.md`: Part A as a table per topic (component or dependency, path, keep / rework / drop, why), Part B as the four points with the pasted JSON samples, then a « What the architect should decide » list of at most ten items, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
