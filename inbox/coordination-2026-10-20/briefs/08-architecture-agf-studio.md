# Brief 08 · Architecture of agf-studio (agf-architecture, headless, Update)

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. Only the vault's rules apply: `agf-method/conventions.md`, `agf-method/headless.md`, the skill `.github/skills/agf-architecture/SKILL.md` and its references. Paths are relative to the vault root unless absolute.

## Goal

Run `agf-architecture` **headless** (explicit flag), intent **Update**, on `product-knowledge/ARCHITECTURE.md`, so that it describes agf-studio. The current document describes BMAD-IHM's proof chain (adr-001 to adr-012): those decisions are not rewritten; each one that no longer holds is superseded by a new adr that names it in `Remplace`, or left in place when it still describes the inherited code, with the text saying so.

## Sources, in order

1. `inbox/cadrage-agf-studio-2026-10-20.md` section 2 (decisions 3, 5, 6, 7, 8): `[déclaré]`.
2. `product-knowledge/PRD.md` (decisions d4, d5, d6, d7, questions q10, q11) and `product-knowledge/PRODUCT-GLOSSARY.md`.
3. The capabilities not `retired` under `product-knowledge/capabilities/` and their `proposed` requirements: the « Carte capabilities → architecture » section maps them.
4. The analysis report `<scratchpad>/reports/03-analysis-code-and-history.md` (read it whole): the inventory of the inherited code with keep / rework / drop verdicts, the scripts' JSON shapes and timings, the history format, and ten points for the architect. Its `bmad-ihm:` paths were checked by the coordinator on a sample; re-open every path you cite.
5. The code, `~/dev/agentic-factory/sandbox/bmad-ihm-vault/repositories/bmad-ihm/` (`code_roots`), cited as `bmad-ihm:<path>` only after opening the file.
6. The scripts: `uv run agf-method/scripts/resolve.py --config` (returns `repositories` and `code_roots`), `resolve.py --artefact <type>` (statuses, transitions, link fields, gates per type), `links.py --help`, `vault_git.py --help`, `entries.py --help`, `check.py`.
7. Company standards through `agf-company-knowledge`, cited by pin; the design system exception is already decided (PRD d6).

## Decisions the request states (record each as an `adr` through `entries.py adr --input -`, `[déclaré]`, `by` as the headless rule says; the reason names « proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner » and, where it applies, the cadrage decision)

1. **Stack**: Angular 20 front and Spring Boot 3.5 / Java 21 back are kept (cadrage decision 5, PRD d4); the hexagonal layout and its ArchUnit tests are kept as the back end's skeleton.
2. **No database in the first release**: the vault is read from a local folder or a persistent full clone on disk; PostgreSQL, Flyway, Spring Session JDBC, JPA, HashiCorp Vault, S3 WORM, Bouncy Castle, Ping Identity OIDC, Resilience4j and Bucket4j leave the dependencies; an in-memory cache keyed by the vault's git HEAD replaces the index tables. Supersedes adr-001, adr-002, adr-003, adr-009, adr-010, adr-011, adr-012 where they bind the proof chain or the session.
3. **The vault is read through agf-method's scripts** (cadrage decision 6, PRD d5): the back end calls `uv run agf-method/scripts/<x>.py` as a process and parses its JSON (`links.py incoming|resolve|overview|requirements`, `resolve.py --config|--artefact`, `check.py`, `entries.py verdict`); Python 3.11 and `uv` are runtime dependencies of the back end's host and image. The frontmatter and the markdown body are parsed in Java only for rendering (cadrage decision 6). Where no script exists (the list of every artefact, the entries of an artefact as JSON, the git history, the full link graph), the back end reads the files or git itself **as a temporary measure**, named as such in the text, and the gap is a feedback bullet for agf-method (already filed by the analysis), never a patch to the scripts.
4. **Git history and diff through JGit** on the non-shallow clone or the local folder: commits touching an artefact's file (following renames, since file names carry the slug), the content at two commits, and a word-level diff of the markdown sent to the front end; the git author name and date are shown as git records them (cadrage decision 3: « qui a modifié et quand »); whether to pseudonymise the author is an open question for the product owner (see the analysis, B2).
5. **The decision log** is built from the entries still in the artefacts (`## Décisions`, `## Questions ouvertes`) and from `product-delivery/history/<name>.md`, joined with the git commit that added each history block to date the move, until the method exposes entries and move dates (gap filed).
6. **Statuses, types and link fields come from the type definitions** (`resolve.py --artefact <type>`), never hard-coded; the contract between back and front is: type, status, a status family for the badge colour (`en cours`: draft, proposed, exploring, validated, ready, in-progress, new; `en vigueur`: active, done; `terminé ou clos`: retired, dropped, parked, not-measurable), and the typed link fields. The five living documents are keyed by their type name (`prd`, `architecture`, `design`, `experience`, `product-glossary`), as `links.py resolve` does.
7. **Links and graphs**: outgoing links from the typed frontmatter fields of the artefact (read for rendering) and body citations `<id>#dN`, incoming links from `links.py incoming`; the local graph is computed per artefact, the global graph from one pass over all artefacts cached by HEAD; the graph library is a `[hypothèse]` in the text, not an adr.
8. **Refresh**: on start and on a « refresh » action, plus a periodic re-read of HEAD; no webhook in the first release (supersedes adr-011).
9. **No authentication in the first release**, for a local or single-team use; a shared deployment needs a decision first (open question, owner product owner, not blocking).
10. **The super agent chat runtime** is not decided (PRD q10): record it as an open question on the architecture, owner Architect, not blocking, with the three candidates and the constraint that the method's skills run in Claude Code or Copilot today (`agf-method/help/agents.md`).
11. **Front-end UI kit**: Angular Material is removed in stages and the Angular CDK is kept for behaviour (overlay, a11y, scrolling, layout, portal); the visible components are written from the design system's classes; a design-system token file is added and the current Material-3 token names become an alias layer until the consuming files are renamed; icons move to a Lucide-like outline set; the design system's fonts are self-hosted under the front's `public/fonts/` with their licence files, the licences of Bricolage Grotesque and Hanken Grotesk being an open point (« non vérifié ») until the files are fetched. Source: the analysis `<scratchpad>/reports/07a-analysis-design-system-fit.md` (read it whole; option B of its section 2, section 1 for the alias layer, section 3 for the fonts), proposed by the coordinator.
12. **Status families** between back and front follow the mapping of that analysis' section 4 unless the design (`product-knowledge/DESIGN.md`, written today) says otherwise: read the design first and align the contract on it.

## Expected output

- `product-knowledge/ARCHITECTURE.md` updated on the template, `draft`: Paradigme, Standards hérités (through `agf-company-knowledge`, with the design system exception cited from PRD d6), Décisions (new adrs, old ones superseded or kept with a sentence), Conventions, Contrats (the REST surface between front and back: list of artefacts, one artefact with frontmatter and rendered body, its links both ways, its history, a diff, the decision log, the overview, the linked repositories, the configuration of vaults), Pile technique (kept / removed, with the analysis as evidence), Repositories, Structure et déploiement (local run: `ng serve` plus the Spring Boot jar, one property for the vault path, `uv` present), Carte capabilities → architecture, Reporté (the chat, authentication, search at scale), Questions ouvertes.
- The document under 300 lines if the template allows (`check.py` warns above); the old adrs that are superseded keep their heading and get the pointer the template gives for a superseded adr; if the template has none, say so in the report.
- `check.py --paths product-knowledge/ARCHITECTURE.md` and the skill's `lint_architecture.py` with no error.

## Rules

- Follow the skill's Headless section step by step. No greeting, no question, no `agf-git`, no commit.
- Decisions only through `entries.py adr --input -`; questions through `entries.py question architecture --input -`; a choice this brief does not state is a `[hypothèse]` in the text or an open question, never an adr.
- Never invent a code reference; never a person's name; French in the artefact, English report.
- Do not touch any other file.

## Report

Write `<scratchpad>/reports/08-architecture-agf-studio.md` in English: the headless result JSON, the adrs written (ID, title, what each supersedes), the questions, the `[hypothèse]` tags, the contracts listed, the `check.py` and lint outputs, the decisions of the brief you could not record and why, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
