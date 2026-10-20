# Report 03 · What the inherited code offers agf-studio, and how the method's history can be shown

Date of the analysis: 2026-10-20. Read-only: nothing was changed in the vault or in `bmad-ihm`.
Paths `bmad-ihm:<path>` are relative to `repositories/bmad-ihm/`; `agf-method/...` and `product-delivery/...` are relative to the vault root.
Note: while I worked, another session was editing the vault (ftr-001..004 and their stories became `dropped`, requirements `retired`, opportunities `dropped`); the JSON samples below show the vault at that moment.

## Part A · Inventory of the inherited code

### A1 · Front end (`bmad-ihm:frontend/`)

Facts: Angular `^20.3` (`bmad-ihm:frontend/package.json`), Angular Material + CDK `^20.2`, `marked ^15.0` for markdown, Jest + Playwright, zone.js change detection (`bmad-ihm:frontend/src/app/app.config.ts`), standalone components with `loadComponent` lazy routes (`bmad-ihm:frontend/src/app/app.routes.ts`).
UI kit: M3 theme from `mat.theme()` in `bmad-ihm:frontend/src/styles.scss`, a generated palette in `bmad-ihm:frontend/src/styles/theme-colors.scss`, custom `--md-sys-*` and `--bmad-*` tokens in `bmad-ihm:frontend/src/styles/tokens/{colors,typography,spacing,shape,elevation}.scss`, governed by `bmad-ihm:frontend/src/styles/tokens/tokens.md`. Light mode only (dark mode "prepared for v1.5+"). All user text is French, hard-coded (no i18n files).

What the artefact page renders today (`bmad-ihm:frontend/src/app/features/artifacts/artifact-detail/artifact-detail.component.html`): a shell with the markdown in the centre; on the right, a metadata panel (`frontmatter-sidebar`) above an approval history (`audit-trail-panel`); an approval cluster (comment / approve / reject); a "request a change" button; a parent/child change-proposal badge. Comments are posted through the cluster (`bmad-ihm:frontend/src/app/shared/components/approval-cta-cluster/`), approvals come from the BMAD-IHM event log, not from git.

Markdown: `marked` (GFM) → DOM parse → strip dangerous tags/attributes → heading ids → h2 sections (accordion when > 800 lines) → table sorting, commit-SHA links, `FR\d+/NFR\d+` references, external-link decoration, heading anchors (`bmad-ihm:frontend/src/app/shared/components/markdown-polymorphic-renderer/markdown-render.util.ts`). It does not read frontmatter, does not render `[[id]]`-style or `ftr-001`-style links between artefacts, and does not understand the `## Décisions` / `## Questions ouvertes` entry format.

Status badges: not built from frontmatter. The list page builds `status-chip status-chip--<status>` spans (`bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.html`, lines ~280-290) from a closed list `draft | ready-for-dev | in-progress | in-review | done` (`bmad-ihm:frontend/src/app/core/artifact/artifact.model.ts`), coloured by `--bmad-status-*` tokens (`bmad-ihm:frontend/src/styles/tokens/colors.scss`, lines 65-90). The metadata panel renders frontmatter as a plain `<dl>` of key/value rows (`bmad-ihm:frontend/src/app/shared/components/frontmatter-sidebar/frontmatter-sidebar.component.html`; formatting in `.../frontmatter-entry.util.ts`: French date formatting, hash truncation, an "inert" `parent_artifact` key). Only `type`, `phase`, `status`, `author` are treated as semantic.

| Component / dependency | Path | Verdict | Why |
|---|---|---|---|
| Angular 20 workspace, ESLint, Prettier, Jest, Playwright config | `bmad-ihm:frontend/{angular.json,package.json,eslint.config.js,jest.config.ts,playwright.config.ts}` | keep | Same stack as the target; build and test pipeline already works. |
| Angular Material + CDK | `bmad-ihm:frontend/package.json` | rework | Kept only if the Agentic Factory design system (`inbox/design-system-agentic-factory.md`, cadrage §2.8) is compatible with it; not read in this analysis. |
| Token pipeline (`tokens/*.scss`, `theme-colors.scss`, `fonts.scss`, `patterns.scss`) | `bmad-ihm:frontend/src/styles/` | rework | The mechanism (CSS variables → Material theme) is reusable; the values are BMAD-IHM's, to be replaced by the design system's. Status tokens must map agf-method statuses (below). |
| Routing skeleton with lazy standalone routes | `bmad-ihm:frontend/src/app/app.routes.ts` | rework | Pattern reusable; every route except `projects/:projectId/artifacts` and `.../:artifactId` is auth, role dashboards, admin or change proposals. |
| `app.component` (global chrome) | `bmad-ihm:frontend/src/app/app.component.{ts,html,scss}` | rework | Not read in depth; it carries the role chip and avatar from the identity model. |
| `app-shell` (2-zone layout with breadcrumb, breakpoints) | `bmad-ihm:frontend/src/app/shared/components/app-shell/` | keep (rework) | A centre canvas plus a right rail is what agf-studio wants (local graph, history, later chat); the "audit trail" slot name and the 1366 px minimum are to revisit. |
| `markdown-render.util.ts` + `markdown-polymorphic-renderer` | `bmad-ihm:frontend/src/app/shared/components/markdown-polymorphic-renderer/` | keep (rework) | `marked`, sanitising and heading anchors are reusable as-is. Rework: the 14 BMAD `ArtifactType` values and the type badge, FR/NFR references (agf-method uses `req-014`, `ftr-002#d3`), links by ID, the entries format, and the sort/accordion heuristics. |
| `frontmatter-sidebar` + `frontmatter-entry.util.ts` | `bmad-ihm:frontend/src/app/shared/components/frontmatter-sidebar/` | rework | Replace the key/value list by badges (`type`, `status`, link fields as chips). Date formatting helpers are reusable; the validation and approval chips go. |
| Status chip styles | `bmad-ihm:frontend/src/styles/tokens/colors.scss` | rework | agf-method statuses differ per type (`draft`, `validated`, `ready`, `active`, `proposed`, `retired`, `dropped`, `done`, `in-progress`, `blocked`...; they live in each type's `artefact.toml`). |
| `artifact-list` (filters, counts, cursor pagination, search) | `bmad-ihm:frontend/src/app/features/artifacts/artifact-list/` | rework | A filtered catalogue is needed; it is 724 lines wired to the BMAD phase/status/validation model and to `/api/v1/projects/{id}/artifacts*`. |
| `artifact-detail` | `bmad-ihm:frontend/src/app/features/artifacts/artifact-detail/` | rework | The composition pattern is reusable; approvals, change requests and authorship logic go. |
| `audit-trail-panel` | `bmad-ihm:frontend/src/app/shared/components/audit-trail-panel/` | rework | Vertical timeline UI is a candidate for the git history and decision log; its data model is the hash-chained event log (`GIT_MIRROR` / `BMAD_IHM` origins) and goes. |
| `project-tile`, `repo-status-badge`, `empty-state`, `confirm-dialog`, `inline-field-error` | `bmad-ihm:frontend/src/app/shared/components/` | rework / keep | Generic UI pieces; `project-tile`/`repo-status-badge` are the nearest start for the "linked repositories" view (they show a project's repo and `active`/`unreachable`, not agf-method's `[[repositories]]`). |
| `shared/utils` (relative time, initials), `a11y/contrast-ratio.ts` | `bmad-ihm:frontend/src/app/shared/` | keep | Pure helpers. |
| Auth guards, role guards, interceptor, `me`, role chip, no-role error, Ping Identity health and degraded mode | `bmad-ihm:frontend/src/app/core/auth/`, `core/health/`, `shared/components/{role-chip,no-role-error,ping-identity-unavailable,degraded-mode-banner}/` | drop | Identity and four roles belong to the proof chain. |
| Approval cluster, approval type selector, rejection dialog, SoD banner, stripe error banner, role guide panel | `bmad-ihm:frontend/src/app/shared/components/` | drop | Four-eyes approval flow. |
| Change requests and change-proposal badge/list/form | `bmad-ihm:frontend/src/app/features/artifacts/changes-list/`, `shared/components/{change-request-form,change-link-badge}/`, `core/change-proposal/` | drop | Cadrage §2.3: change requests are no longer the direction. |
| Chain-state badge, crypto disclosure, auditor dashboard, forensic export | `bmad-ihm:frontend/src/app/shared/components/{chain-state-badge,crypto-disclosure}/`, `features/dashboard/auditor-dashboard/` | drop | Proof chain. |
| Role dashboards (validator, reader), About, `legal-text.constants.ts` | `bmad-ihm:frontend/src/app/features/dashboard/`, `features/about/`, `shared/legal-text.constants.ts` | drop | Role-based; legal positioning. |
| Admin: onboarding wizard (4 steps), project detail, credential rotation, system logs, provisioning | `bmad-ihm:frontend/src/app/features/admin/` | drop (rework) | The "add a project by Git URL" wizard is the nearest thing to "open a vault"; steps 3-4 are Ping role mapping and Vault secrets. |
| Graph visualisation | none | missing | No graph library in `package.json` and no graph component; the local and global graphs are new work. No diff component either. |

### A2 · Back end (`bmad-ihm:backend/`)

Facts: Spring Boot `3.5.3`, Java 21, Maven (`bmad-ihm:backend/pom.xml`). Dependencies: `web`, `security`, `oauth2-client`, `spring-session-jdbc`, `actuator` + Prometheus registry, `data-jpa`, `validation`, `aop`, Bucket4j, Caffeine, Resilience4j, `spring-vault-core 3.1.3`, JGit `6.10.0`, Flyway + PostgreSQL driver, AWS SDK S3, Bouncy Castle (`bcprov`, `bcpkix`). Tests: ArchUnit, WireMock, Spring test.
Layout `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/`: `domain/` (artifact, exception, ports in/out, webhook), `application/` (artifact, audit, auth, change, eventlog, indexing, project, retention, snapshot, sync), `adapter/in/web/` (admin, artifact, auditor, auth, config, webhook), `adapter/in/scheduling/`, `adapter/out/` (git, identity, persistence, secrets, security, worm), `infrastructure/crypto/`. A single package `adapter/out/persistence/` holds JPA for comments and change proposals; the indexing service uses `JdbcTemplate` directly.

How a repository is indexed (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/indexing/ArtifactIndexingService.java`):
1. fetch the Git credential from Vault by path (`SecretFetcherPort`);
2. `GitCloneAdapter` clones the repository with JGit, depth 1, no checkout until `core.autocrlf=false`, lists every `*.md` into memory and deletes the temporary clone (`adapter/out/git/GitCloneAdapter.java`);
3. keeps only paths starting with `_bmad-output/` (`BMAD_ARTIFACT_PATH_PREFIX`);
4. `FrontmatterParser` (SnakeYAML) reads `phase`, `type`, `status` and the whole map (`domain/artifact/FrontmatterParser.java`);
5. writes `artifact_index` (frontmatter as `jsonb`) and `artifact_snapshot` (content keyed by SHA-256), and for new or changed files asks the GitHub or GitLab REST API for the last commit author (`adapter/out/git/GitCommitAuthorAdapter.java`); logs events to the hash-chained `event_log`.
Because the clone is depth 1, JGit never sees git history: the file's past versions exist only as snapshots taken at each indexing, and "who changed what" is limited to the last commit author fetched from the provider.
Content is served from PostgreSQL (`application/artifact/ArtifactContentService.java`: `artifact_index` joined to `artifact_snapshot`). Refresh: signed webhooks (`adapter/in/web/webhook/GitWebhookController.java`) plus a 15-minute polling fallback (`application/sync/GitPollingScheduler.java`), with repo availability tracking.
URL validation accepts only `https://github.com/...` and an enterprise GitLab host pattern (`application/project/GitUrlParser.java`): a local folder or an SSH remote is rejected before it reaches JGit.
Endpoints actually used by the artefact UI: `GET /api/v1/projects/{id}/artifacts`, `.../artifacts/counts`, `GET /api/v1/artifacts/{id}/frontmatter`, `.../content`, `.../audit-trail` (`bmad-ihm:frontend/src/app/core/artifact/artifact.service.ts`).

| Component / dependency | Path | Verdict | Why / needed for reading a vault? |
|---|---|---|---|
| Spring Boot 3.5 / Java 21 / Maven wrapper, `web`, `validation`, `actuator` | `bmad-ihm:backend/pom.xml` | keep | Stack kept by the cadrage. Needed. |
| Hexagonal layout and ArchUnit tests | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/{domain,application,adapter,infrastructure}`, `bmad-ihm:backend/src/test/java/tech/bank/bmadihm/architecture/` | keep (decision) | Fits a read model with ports (`VaultReader`, `VaultGit`); whether to keep the layering is the Architect's call. |
| JGit | `bmad-ihm:backend/pom.xml` | rework | Can read a local or remote repository and could produce history and diffs (`git log`, `DiffFormatter`) if the clone is not shallow. The method itself says it reads through its scripts, so JGit would be for git history only. |
| `GitCloneAdapter` | `adapter/out/git/GitCloneAdapter.java` | rework | Lists `*.md` from a depth-1 clone; needs a persistent full clone (or a local path) for history; also lists every markdown file, not only artefacts. |
| `GitContentFetcherAdapter`, `GitCommitAuthorAdapter`, `GitRepositoryValidatorAdapter` | `adapter/out/git/` | rework / drop | Content at a commit is useful for diffs (JGit fetch of one SHA, already written); the REST author lookup duplicates what local git history gives. The `GitWriteScopeRestrictionTest` guard (see `GitContentFetcherAdapter` Javadoc) forbids REST file reads and should be reviewed. |
| `GitReviewCommentAdapter`, `GitReviewApprovalPort`, `GitReviewRejectionPort`, PR locator, `CodeOwnersReaderAdapter` | `adapter/out/git/`, `domain/port/outbound/` | drop | PR comments, approvals, CODEOWNERS: four-eyes flow. |
| `ArtifactIndexingService` | `application/indexing/ArtifactIndexingService.java` | rework | The reconcile loop (added / updated / deleted by SHA) is reusable; the `_bmad-output/` filter, the PostgreSQL writes, the event log, the system log and the commit-author calls are not. |
| `FrontmatterParser`, `ParsedArtifact`, `Sha256ContentHasher`, `UuidV7` | `domain/artifact/` | rework / keep | SnakeYAML frontmatter extraction is fine as the cadrage allows ("frontmatter parsing only for rendering"); the phase/status synonym table is BMAD-specific. |
| `ArtifactQueryService`, list/frontmatter/content controllers | `application/artifact/`, `adapter/in/web/artifact/` | rework | The REST surface shape is reusable; queries are SQL against `artifact_index`. |
| PostgreSQL (`spring-session-jdbc`, `data-jpa`, Flyway, driver) | `bmad-ihm:backend/pom.xml`, `bmad-ihm:db/` | drop for a reading-only product | Only serves the index, snapshots, sessions, comments, event log. Needed for reading a vault folder: no (the vault is the source; an in-memory or file cache suffices). The Architect may keep it for caching or for the later chat. |
| HashiCorp Vault (`spring-vault-core`, `VaultSecretFetcherAdapter`, `VaultTransitSigner`) | `adapter/out/secrets/`, `infrastructure/crypto/VaultTransitSigner.java` | drop | Stores per-project Git tokens and signs events. Needed for reading a local vault folder: no. For a private remote: a token from an environment variable would do. |
| S3 WORM (`software.amazon.awssdk:s3`, `adapter/out/worm/`) | same | drop | Proof-chain copy. |
| Bouncy Castle, hash chain, forensic export | `infrastructure/crypto/`, `application/audit/`, `application/eventlog/` | drop | Proof chain. |
| Ping Identity (`oauth2-client`, `adapter/out/identity/`, `adapter/out/security/`, `adapter/in/web/auth/`) | same | drop | SSO and four roles. Needed for reading: no. If the app is shared, some authentication will be needed again (open decision). |
| Resilience4j (Ping circuit breaker, Git retry), Bucket4j, Caffeine | `bmad-ihm:backend/pom.xml`, `application.yml` | drop (Caffeine may stay) | Support the Ping circuit and rate limits for exports. |
| Webhooks and polling (`application/sync/`, `GitWebhookController`) | `application/sync/`, `adapter/in/web/webhook/` | rework | Useful pattern for refreshing a remote vault; for a local folder a file watch or a "refresh" button replaces them. |
| Admin, GDPR erasure, retention, system-log CSV, credential rotation, onboarding | `adapter/in/web/admin/`, `application/{project,retention,audit}/` | drop | Operations of the proof chain. The "register a vault" use case is the only survivor. |
| Actuator + Prometheus | `bmad-ihm:backend/pom.xml` | keep (actuator) | Health endpoint is used by compose healthchecks. |

### A3 · Data model (`bmad-ihm:db/migration/`, 31 Flyway files, V0..V30)

| Table / change | Migration | Verdict | Why |
|---|---|---|---|
| `projects` (name, git_url, git_provider, vault_secret_path, role_group_mapping, repo_status, counters, sync tracking) | V3, V6, V7, V9, V10 | rework | Closest to a "registered vault"; `vault_secret_path`, `role_group_mapping`, counters and sync columns are proof-chain/Ping specific. |
| `artifact_index` (type, phase, status, path, sha256_content, `frontmatter_jsonb`, commit author) | V4, V11 (trgm search), V13, V28 | keep (as a cache, if any) | Indexing and reading. |
| `artifact_snapshot` | V5 | keep (as a cache, if any) | Content by SHA-256; with a real git history this table is redundant. |
| `artifact_index` columns `status_override*`, `validation_status*` | V14, V22 | drop | Approval and rejection overrides. |
| `artifact_snapshot_event` / `captured_for_event` | V21 | drop | Ties snapshots to approval events. |
| `webhook_event_queue` | V8 | rework | Only if webhooks are kept. |
| `user_local`, `oidc_groups` | V2, V15 | drop | Local user record for Ping identity and roles. |
| `spring_session*` | V0 | drop | Session store of the OIDC login. |
| `event_log`, partitioning, writer role, hash-chain columns, `event_log_dedup`, `event_log_worm_ref` | V12, V16-V20, V25 | drop | Hash-chained journal and WORM. |
| `system_log`, partitions, purge audit | V1, V23, V24 | drop | Admin audit and retention. |
| `artifact_comment` + backfill | V26, V27 | drop | Approval comments (GDPR erasure). |
| `change_proposal` and projection fix | V29, V30 | drop | Change requests. |
| `db/Dockerfile`, `db/init/` | `bmad-ihm:db/Dockerfile` | drop | `pg_partman` image for partitions. |

### A4 · Local run

`make bootstrap` runs `npm ci` (front), Maven `dependency:go-offline` (back), `npm ci` at the root (husky hooks), `docker compose up -d db` + a 60 s PostgreSQL wait, `mvn flyway:migrate`, then the front and back test suites (`bmad-ihm:Makefile`). Prerequisites: Node 22, Java 21, Maven, Docker, make (`bmad-ihm:README.md`).
`bmad-ihm:docker-compose.yml` has three services: `db` (custom Postgres 16 with `pg_partman`, `max_connections=300`), `backend` (needs `PING_IDENTITY_*`, including mTLS keystore/truststore variables, and `APP_BASE_URL`), `frontend` (nginx, port 4200). There is no Vault container despite `.env.example` and `application.yml` mentioning one.
The backend does not start without `PING_IDENTITY_CLIENT_ID`, `PING_IDENTITY_CLIENT_SECRET`, `PING_IDENTITY_ISSUER_URI` and the four mTLS properties (`bmad-ihm:backend/src/main/resources/application.yml`: no defaults), because the OIDC client registration triggers issuer discovery at startup. `.env.example` says to point the issuer at a simulated IdP (WireMock) in tests; a fake Ping Identity is used by the README's local setup.
A minimal agf-studio run, without PostgreSQL, Vault, S3, Ping: `ng serve` (proxy `/api` → `:8080`, `bmad-ihm:frontend/proxy.conf.json`) and a Spring Boot jar with `web`, `actuator`, optionally JGit, reading a vault folder path from one property (for example `AGF_VAULT_PATH`) and calling `uv run agf-method/scripts/...`. Requirements: Java 21, Node, and `uv` + Python 3.11 on the same machine (the scripts declare `requires-python = ">=3.11"`). Authentication would be none for a local run; a shared deployment needs a decision.

### A5 · BMAD coupling

| Place | Path | Assumption | What changes for an agf-method vault |
|---|---|---|---|
| Path filter | `ArtifactIndexingService.java`, constant `BMAD_ARTIFACT_PATH_PREFIX = "_bmad-output/"` | Only `_bmad-output/` is artefacts | A vault is `product-knowledge/` and `product-delivery/` (plus `inbox/`, not artefacts; and `product-delivery/history/`, not artefacts). The scripts already know the folders (`vl.VAULT_FOLDERS`), so the filter should not be reimplemented. |
| Frontmatter fields | `domain/artifact/FrontmatterParser.java` | `phase` ∈ analysis/planning/dev/qa/deployment, `type`, `status`; defaults `unknown`/`draft`; synonyms `review→in-review`, `final→done`, `complete→done` | agf-method frontmatter is `id`, `type`, `title`, `status`, `template_version` then type-specific and link fields (`agf-method/conventions.md`); no `phase`, no `author`, no dates. Statuses are per type. Titles come from `title`, not from a path. |
| Types | `frontend/.../artifact.model.ts` (`ArtifactType` union), `markdown-polymorphic-renderer.component.ts` (`KNOWN_TYPES`) | 14 BMAD kinds (story, prd, architecture-spine, epics, ...) | agf-method types: feature, requirement, capability, opportunity, journey, story, spike, bug, kpi, and the living documents (PRD, ARCHITECTURE, DESIGN, EXPERIENCE, PRODUCT-GLOSSARY, which have no `id`). Names come from `agf-method/schemas/artefact.toml` and the per-type `artefact.toml`. |
| Statuses | `artifact.model.ts`, `colors.scss`, `ArtifactListController` filters | `draft, ready-for-dev, in-progress, in-review, done` | Per-type vocabulary (seen in this vault: `draft`, `active`, `proposed`, `retired`, `dropped`, `validated`, `ready`). The code must read the type's statuses (`resolve.py --artefact <type>`), not a fixed list. |
| IDs | `UuidV7` ids in `artifact_index`, URLs `/projects/:projectId/artifacts/:artifactId` | Identity is a database UUID | The identity is the frontmatter `id` (`ftr-001`, `req-014`); living documents have none and are cited as `prd`, `architecture`. Routes should use that. |
| Links | `markdown-render.util.ts` (`FR\d+`/`NFR\d+`), `parent_artifact` handling in `frontmatter-entry.util.ts` | No link graph | agf-method links are IDs in typed frontmatter fields (`features`, `depends_on`, `opportunities`, `replaces`, `adrs`, ...), stored only on the dependent side, plus `id#d3` entry citations in the body; the reverse side is computed by `links.py incoming`. |
| Five living documents | none | not modelled | `product-knowledge/{PRD,ARCHITECTURE,DESIGN,EXPERIENCE,PRODUCT-GLOSSARY}.md` have no `id`; `PRD.md`'s frontmatter `title` is the product name (seen: `links.py resolve prd#d1` → title `agf-studio`). |
| File names | indexer lists all `*.md` | no rule | agf-method file names are `<id>-<slug>.md` inside type folders (`capabilities/cap-x/capability.md`, `features/ftr-x/feature.md`). Folder structure carries meaning (a requirement lives in its capability's folder). |
| Repository link | `projects.git_url`, `GitUrlParser` | one repository = one project | agf-method declares code repositories in `agf-method/config.toml` as `[[repositories]]` with `name`, `remote` (SSH form in this vault), `branch`, and a `readonly` flag the scripts read (`check.py` story-repositories rule). The "linked repositories" display reads that file; no script returns it as JSON (see Part B3). |

## Part B · The method's history and what a viewer can show

### B1 · History files

Format in an artefact (`agf-method/conventions.md`, "Decisions and questions"; parser `vl.parse_entries` in `agf-method/scripts/vault.py`, lines 43-45 and 371-413). Entries live under `## Décisions` and `## Questions ouvertes`:

```markdown
- **d1** · 2026-09-22 · <décision en une phrase>
  - Raison : <pourquoi>
  - Alternatives écartées : <...>          (optional)
  - Remplace : <ftr-002#d3>                (optional)
  - À revoir le : <AAAA-MM-JJ>             (optional)
  - Décidé par : <rôle>
  - Verdict : acceptée | refusée           (feature decisions only)
  - Tests d'acceptation : <repository>@<commit>

- **q1** · 2026-09-22 · open · <question>
  - Posée par : <rôle>
  - Responsable : <rôle>
  - Bloquante : oui | non
  - À revoir le : <AAAA-MM-JJ>             (optional)
```
Start-of-entry regex: `^- \*\*([dq]\d+)\*\* · ([^\s·]+) · (.*)$`; fields: `^ {2}- ([^:]+?) : (.*)$`. A question's first word after the date is its state: `open | answered | dropped | moved`; closed states add `Réponse : <id>#dN` + `Texte de la réponse : ...`, `Raison : ...`, or `Déplacée vers : <id>#qM`. Architecture decisions are different: `### adr-NNN · <title>` followed by `- **Champ :** valeur` lines (`Type`, `Porte sur`, `Empêche`, `Règle`, `Pourquoi`, `Depuis`, `Décidé par`, `Remplace`, `Pas encore respectée par`) — a second grammar in `product-knowledge/ARCHITECTURE.md`.

A history line (`vl.append_history`, `vault.py` lines 638-652): the file `product-delivery/history/<name>.md` has the headings `## Décisions` and `## Questions ouvertes`; each moved entry is a block preceded by one line `Origine : <artefact id> · <reason>` with reason ∈ `answered, dropped, replaced, moved, corrected, kept`, then the entry copied verbatim (for a closed question, with its new state label and extra field). Example (`product-delivery/history/prd.md`):

```markdown
Origine : prd · dropped
- **q2** · 2026-10-20 · dropped · Le produit est-il mono-projet ou multi-projet aujourd'hui ? ...
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question de l'ancienne direction (BMAD-IHM) ... : la réorientation vers agf-studio (prd#d2) la rend caduque.
```

Questions asked, answered:
- **Parseable without ambiguity?** Mostly, using `vl.history_entries`; not with a naive parser. Three traps, all visible in this vault. (1) The ID is not unique inside a history file: `product-delivery/history/prd.md` holds `q1` twice (once `corrected`, once `dropped`) and `jrn-001.md` holds `q1` twice (both `corrected`), because `corrected` copies the earlier text while the ID stays in force in the artefact. The unique key is (file, origin, reason, position), not the ID. (2) An artefact's decision text is one line, but `Raison` can be very long and contains `·` and `:`; fields are safe only through the `  - key : value` regex. (3) A decision replaced by another is found by `Remplace : <ref>` on the *replacing* decision, not on the replaced one: the history entry says `replaced` with no pointer to its successor (e.g. `product-knowledge/PRD.md` line 67 `Remplace : prd#d1` vs `product-delivery/history/prd.md` `Origine : prd · replaced`). A viewer must join them. In addition the ADR entries (`### adr-NNN`) are another grammar, and the artefact shows only "n décision(s) remplacée(s), voir l'historique" (`entries.py` `COUNT_RE`).
- **Does a line carry the date of the move?** No. The only date is the entry's own creation date (`today()` in `agf-method/scripts/entries.py`, a local `AAAA-MM-JJ`, no time, no zone). The date a question was answered, dropped, moved or a decision was replaced is not written. The only trace is the git commit that added the block to the history file.
- **Author or role?** For decisions: `Décidé par : <rôle>` (a role, or `exécution headless`, `coordinateur`, `sponsor`). For questions: `Posée par` and `Responsable`. Closing a question records no actor at all (`Raison` or `Réponse` only).
- **Artefact and entry ID?** Yes: the file name is the artefact name (`prd.md`, `jrn-001.md`), the `Origine` line repeats the origin artefact ID, the entry gives `dN`/`qN`; the full citation is `<origin>#dN` (and `links.py resolve prd#d1` finds it in the history, with `"history": true` and the line).
- **Reason?** Two meanings: the `Origine` reason (why it left the artefact: `answered/dropped/replaced/moved/corrected/kept`) and the entry's own `Raison` field (why the decision was made, or why a question was dropped).

### B2 · Git history

What `vault_git.py` and `agf-git` write (`agf-method/scripts/vault_git.py`; `.github/skills/agf-git/SKILL.md`): `save --message <text>` stages the changed files of `product-knowledge/`, `product-delivery/` and `inbox/` one by one and runs `git commit -m <message>` on the checked-out branch (never a push, merge or new branch; `save --installation` for installation files). The script does not choose an author: it uses the repository's configured `user.name`/`user.email` (exit code 6 if absent). The skill builds one French line of at most 72 characters naming the artefact IDs and the skill that wrote them ("Découpage de ftr-002 en stories (agf-breakdown)") and forbids "a document's content or a person's name" in it. So there is no machine-readable trailer: the skill name and IDs are in the subject line only.
Not one commit per skill run by construction: one commit per `save` call, which covers every changed artefact file at that moment (a commit can hold a whole skill run or the sum of several). This vault's examples: `349318f` "Création des requirements proposed req-001 à req-014 (agf-capability)" changes 23 files.
The vault's own log (`git log --format='%h %an %ad %s' -20`, author name replaced by `<human identity>`):

```
3f0edc9 <human identity> 2026-10-20 13:16:40 +0200 Découpage de ftr-001 en stories sty-001 à sty-006 (agf-breakdown) ; note de découpage
ab6c4e1 <human identity> 2026-10-20 13:10:01 +0200 ftr-001 passe validated, gate confirmée par le coordinateur (agf-feature)
450f47b <human identity> 2026-10-20 13:09:43 +0200 Création des features ftr-001 à ftr-004 et rattachement des requirements (agf-feature)
349318f <human identity> 2026-10-20 13:01:05 +0200 Création des requirements proposed req-001 à req-014 (agf-capability)
1ae6386 <human identity> 2026-10-20 12:52:04 +0200 Correction des références de code des capabilities (agf-capability)
...
66e619f <human identity> 2026-10-20 12:01:43 +0200 chore: install agf-method 0.6.9
```
All 11 commits have the same author identity (one e-mail), whichever agent or role wrote the work. 10 of 11 end with a `Co-Authored-By: Claude ...` trailer; `vault_git.py` does not add it (`commit -m message` only), so it comes from the committing session, not from the method.

Pseudonymisation vs « who changed this »: the rule "name people by role and organisation, never by name" is in `agf-method/glossary.md` line 30 and, for sources, in `agf-method/conventions.md` lines 38-39. The hashing of the git identity is specific to `agf-method/logs/` (usage logs, feedback, snapshots): `author_hash(email)` = first 12 hex characters of SHA-256 of the lower-cased e-mail (`agf-method/scripts/logs.py` lines 70-75; `agf-method/help/privacy.md`: "pseudonymisation, not anonymisation"). Nothing in the method forbids git author fields in the vault; on the contrary `conventions.md` says of frontmatter: "No dates and no authors: git has them". So showing the git author is consistent with the method as written. Two real tensions: (1) the vault's rule is that artefact *content* names people only by role while git author fields hold a personal name and e-mail, so a viewer that shows them puts personal data on screen that the method otherwise keeps out of the vault's text; whether to show the raw name, a hash (as the logs do) or a mapping to a role is a product and privacy decision; (2) the git author is whoever ran the agent (the same human identity for 11 commits written by different skills), while the role that decided is in `Décidé par`. A "who modified this" view would therefore show a person per commit, not the role per decision. No evidence was found of a rule that conflicts mechanically with the viewer; no script checks it either.

### B3 · Scripts for a viewer

All run read-only on this vault with `uv run agf-method/scripts/<x>.py ...` (the scripts carry PEP 723 headers; no dependency to install; Python 3.11+ and `uv` required). Timings are wall time for one cold call on this vault (56 artefacts), measured once on this machine. `catalogue.py` is **not** an artefact catalogue (see gap G2).

`links.py incoming ftr-001` — 0.11 s, 865 bytes:
```json
{"id": "ftr-001", "incoming": [{"id": "ftr-002", "type": "feature", "title": "La chaîne de preuve est observable", "status": "dropped", "field": "depends_on"}, {"id": "req-001", "type": "requirement", "title": "Les quatre scénarios d'acceptation réglementaires bloquent la branche par défaut", "status": "retired", "field": "features"}, {"id": "req-002", "...": "...", "field": "features"}]}
```
`links.py resolve ftr-001` — 0.10 s:
```json
{"id": "ftr-001", "type": "feature", "title": "La chaîne de preuve se démontre en CI", "status": "dropped", "file": "product-delivery/features/ftr-001-la-chaine-de-preuve-se-demontre-en-ci/feature.md", "ref": "ftr-001"}
```
`links.py resolve prd#d1` — 0.10 s (an entry that left the artefact):
```json
{"id": "prd", "type": "prd", "title": "agf-studio", "status": "draft", "file": "product-delivery/history/prd.md", "ref": "prd#d1", "line": 9, "history": true}
```
`links.py overview` — 0.10 s, 992 bytes:
```json
{"counts": {"architecture": {"draft": 1}, "capability": {"active": 9}, "design": {"draft": 1}, "experience": {"draft": 1}, "feature": {"dropped": 4}, "journey": {"draft": 6}, "opportunity": {"dropped": 12}, "prd": {"draft": 1}, "product-glossary": {"active": 1}, "requirement": {"retired": 14}, "story": {"dropped": 6}}, "blocking_questions": [{"artefact": "design", "id": "design#q1", "file": "product-knowledge/DESIGN.md", "line": 171, "text": "Le design system de l'entreprise (Propulsion 8.1.0, ...) ..."}], "validated_features": [], "ready_features": [], "promoted_opportunities": [], "tickets_to_start": []}
```
`links.py requirements --status retired` — about 0.1 s, one object per requirement (`--feature ftr-001` returns `{"requirements": []}` now that they are retired):
```json
{"requirements": [{"id": "req-001", "title": "...", "status": "retired", "kind": "functional", "capability": "cap-nfr", "statement": "Quand le pipeline ...", "criteria": ["ac1", "ac2", "ac3"], "features": ["ftr-001"], "opportunities": ["opp-010"]}, "..."]}
```
`links.py index` — 0.11 s, 3.3 KB of **Markdown**, not JSON (a per-capability coverage table):
```
# Aperçu des capabilities

9 capabilities décrites sur 9

## cap-acces · Accès et authentification (active)

Couverture : décrite · 1 requirement · 4 journeys

| ID | Titre | Nature | Statut | Features |
```
`catalogue.py agents` — 0.09 s, 2.5 KB (`{"agents": [{"name", "file", "shipped", "supervisor", "icon", "title", "description", "problems"}]}`); `catalogue.py skills` — 15 KB (`{"skills": [{"name", "file", "description", "user-invocable", "shipped"}]}`). It scans `.github/` for agents and skills only.
```json
{"agents": [{"name": "agf-analyst", "file": ".github/agents/agf-analyst.agent.md", "shipped": true, "supervisor": false, "icon": "📊", "title": "Business Analyst", "description": "Business Analyst : écrit les capabilities ...", "problems": []}]}
```
`vault_git.py status` — 0.21 s:
```json
{"in_repo": true, "branch": "main", "changed": ["inbox/cadrage-agf-studio-2026-10-20.md", "..."], "installation_changed": ["..."], "conflict_markers": [], "operation_in_progress": false, "identity": true}
```
(`changed` and `installation_changed` listed 41 paths at the time; they are working-tree changes only, not history.)
`check.py` — 1.04 s, the slowest: `{"findings": [{"rule": "glossary-avoid", "severity": "warning", "file": "product-knowledge/DESIGN.md", "line": 123, "message": "...", "fix": "..."}], "counts": {"error": 0, "warning": 13, "info": 0}, "checked": 56}`; exit code 1 when an error exists (a viewer must read stdout even on exit 1).
`entries.py verdict ftr-001` — 0.10 s: `{"feature": "ftr-001", "verdict": null, "acceptance_tests": null, "by": null, "date": null}` (the only read-only subcommand of `entries.py` besides `trace <sty-id>`; `decision`, `question`, `answer`, `drop`, `move`, `correct`, `adr` write).

Can Spring Boot call them? Yes, as a process: `ProcessBuilder("uv", "run", "<vault>/agf-method/scripts/links.py", ...)`, parse stdout JSON. Each call costs about 0.1 s of start-up (Python + vault scan); `check.py` about 1 s on 56 artefacts, growing with the vault. There is no long-running mode, so a screen that needs 10 lookups pays 1 s unless results are cached by git HEAD. Python 3.11+ and `uv` become runtime dependencies of the Spring Boot host (and of its container image; the current backend image is "Chainguard minimal, no shell" per `pom.xml`'s JGit comment). A Python dependency (embedding) is not possible; a shared `vault.py` import is only possible from Python.

What is missing for the viewer (to be raised as feedback to agf-method, not patched):
1. **A command listing every artefact** with `id`, `type`, `title`, `status`, `file`. The nearest is `links.py overview` (counts only) or `links.py requirements` (requirements only) or `resolve` (one ID at a time). `vl.Vault.artefacts` exists in `agf-method/scripts/vault.py` but has no CLI. Living documents have no ID, so they need a stable key.
2. **Git history of one artefact** (commits touching its file with date, subject, author, and a diff between two versions). `vault_git.py` has `status`, `save`, `init` only; nothing reads `git log` or `git diff`.
3. **The entries of one artefact as JSON.** `entries.py verdict` returns only the verdict; `links.py resolve <id>#dN` returns one entry's file/line, not its fields. The `Entry` objects (id, date, state, text, fields, line) exist in `vault.py` (`decisions_of`, `questions_of`, `history_entries`) but are not exposed.
4. **The links of one artefact both ways in one call.** `incoming` gives reverse links; outgoing links require reading the frontmatter and the type's link fields from `artefact.toml` (`vl.link_fields`), and body links (`id#dN`) are another source (`vl.find_links`). A global graph needs all edges at once: `incoming` per ID, i.e. N calls.
5. **Linked repositories as JSON** (`agf-method/config.toml` `[[repositories]]`: name, remote, branch, readonly). `resolve.py --config` returns the central configuration; I did not run it to confirm it includes `repositories` (not verified).
6. **A schema of statuses and link fields per type** for the badges and the graph: `resolve.py --artefact <type>` (stated in its docstring; not run here, so the exact shape is unverified).

### B4 · Gaps (as feedback bullets: see the end of this report)

The history and scripts do not fit a visual decision log in these ways: (a) no date and no actor for a move, so a timeline of decisions cannot show when a question was answered or a decision replaced; (b) duplicate IDs in a history file and no successor pointer on a replaced decision; (c) two entry grammars (artefact entries vs ADR blocks); (d) no CLI for entries, artefact list, git history, outgoing links or repositories; (e) the dates are local dates without time, while `trace` uses UTC.

## What the architect should decide

1. **Keep PostgreSQL or not.** Recommend no database for the first release: read the vault from disk (or a persistent clone) through the scripts, cache in memory keyed by git HEAD. Decide the persistence only if search, the global graph at scale or the chat need it.
2. **How the back end reads the vault.** Call agf-method scripts as processes (accepting Python 3.11 + `uv` on the host and ~0.1 s per call) versus reading files in Java for rendering only (cadrage §2.6 allows frontmatter parsing "for rendering only"). Decide the cache and the refresh trigger (button, file watch, webhook).
3. **Local folder, remote repository, or both.** The inherited code accepts only HTTPS GitHub/GitLab URLs and clones depth 1. A vault history view needs a full clone or a local path; decide where clones live and how a private remote is authenticated (an environment token replaces Vault).
4. **Authentication.** Ping Identity and the four roles are dropped by the cadrage's spirit; decide whether the first release has none (local use) or a lightweight login before any shared deployment.
5. **Who is shown as "author" and how.** Raw git name and e-mail, a pseudonym hash like `agf-method/logs/`, or a role (`Décidé par`). It is a privacy decision tied to the method's rule "people by role, never by name".
6. **Decision log data source.** Build the log from `product-delivery/history/*.md` plus the entries still in artefacts, joined with git commit dates, or wait for a method command that exposes entries, move dates and actors (feedback bullets below). Decide what the first release shows if the dates stay unavailable.
7. **Git history and diff engine.** JGit in the back end (log, diff, rename follow) versus shelling to `git`. Decide how file renames are followed (file names embed the ID and a slug) and the diff format sent to the front (unified diff versus word-level changes of the markdown).
8. **Statuses, types and link fields.** Read them from each type's `artefact.toml` (through `resolve.py --artefact`) rather than hard-coding: decide the contract between back and front (badge colour per status family: active / in progress / done / dropped).
9. **Graph.** Library choice for the local and global graph (none in the project), and whether edges are computed per request (N × `incoming`) or from one parse of frontmatter link fields; decide the handling of the five living documents that have no ID.
10. **Skeleton to keep.** Whether the hexagonal layout and ArchUnit rules stay; whether the Angular Material + token pipeline stays alongside the "Agentic Factory" design system (cadrage §2.8); the move of `app-shell`, the markdown renderer and the timeline component into a new structure; and the plan for the 30+ files dropped.

## Feedback bullets

- 2026-10-20 · - · method — A moved entry in `product-delivery/history/<name>.md` records no date of the move and no actor: the only date is the entry's creation date, the only role is the original author, so a visual decision log cannot show when or by whom a question was answered, dropped or a decision replaced — `agf-method/scripts/vault.py` `append_history` (lines 638-652), `product-delivery/history/prd.md` (`Origine : prd · dropped` blocks) — add the date and the role of the move to the `Origine` line, or a field written by `entries.py`.
- 2026-10-20 · - · method — IDs are not unique inside a history file: `q1` appears twice in `product-delivery/history/prd.md` (`corrected`, `dropped`) and in `product-delivery/history/jrn-001.md` (`corrected`, `corrected`), so a program that keys on the ID merges distinct states — `product-delivery/history/prd.md`, `product-delivery/history/jrn-001.md` — document the key (origin, reason, order) in `conventions.md`, or add a revision counter to the `Origine` line.
- 2026-10-20 · - · method — A replaced decision in the history carries no pointer to its replacement (the link lives only in the replacing decision's `Remplace` field), so showing "replaced by" needs a join across files — `product-knowledge/PRD.md` line 67 (`Remplace : prd#d1`) vs `product-delivery/history/prd.md` (`Origine : prd · replaced`) — write `Remplacée par : <ref>` on the history entry.
- 2026-10-20 · - · method — The artefact entries and the ADR blocks use two different grammars (`- **dN** · date · text` with `  - Champ : valeur`, versus `### adr-NNN · title` with `- **Champ :** valeur`), so a viewer needs two parsers for one decision log — `agf-method/scripts/entries.py` (`ADR_FIELDS`, `add_adr`) and `agf-method/scripts/vault.py` (`ENTRY_START_RE`, `adrs_of`) — expose both through one JSON command.
- 2026-10-20 · ? · method — No command lists the entries of an artefact as JSON, although `Entry` objects exist: `entries.py` has only `verdict` and `trace` as read-only subcommands, and `links.py resolve <id>#dN` returns file and line, not the fields — `uv run agf-method/scripts/entries.py --help`, `agf-method/scripts/vault.py` (`decisions_of`, `questions_of`, `history_entries`) — add `entries.py list <artefact> [--history]` returning `{id, kind, date, state, text, fields, origin, reason}`.
- 2026-10-20 · - · method — No command lists every artefact with id, type, title, status and path: `catalogue.py` lists agents and skills from `.github/`, not artefacts, and `links.py overview` returns counts only — `uv run agf-method/scripts/catalogue.py agents`, `uv run agf-method/scripts/links.py overview` — add an artefact listing (and a stable key for the five living documents that have no `id`).
- 2026-10-20 · - · method — Nothing reads git history for the viewer: `vault_git.py` offers `status`, `save` and `init`, and `status` returns working-tree changes only — `agf-method/scripts/vault_git.py` — add `history <id|path>` (commits touching the file, with date, subject, author) and a diff between two commits, with rename following.
- 2026-10-20 · - · method — Outgoing links and the full link graph take N calls: `links.py incoming` answers one ID at a time and outgoing links are not returned by any script — `uv run agf-method/scripts/links.py incoming ftr-001` — add `links.py graph` (all edges, with field name) and `links.py outgoing <id>`.
- 2026-10-20 · ? · method — The vault's declared code repositories (`[[repositories]]` in `agf-method/config.toml`) are read by `check.py` and `entries.py` but I found no command that prints them as JSON for a "linked repositories" screen; `resolve.py --config` may do it but I did not run it — `agf-method/config.toml`, `agf-method/scripts/resolve.py` docstring — confirm the shape of `resolve.py --config` or add `repositories` output.
- 2026-10-20 · ? · method — Every vault commit carries one git identity (one e-mail for 11 commits written by different skills), and the method's pseudonymisation rule covers `agf-method/logs/` only; a "who changed this" view would show the person who ran the agent, not the role that decided — `git log --format='%h %an %ad %s' -20`, `agf-method/scripts/logs.py` `author_hash`, `agf-method/help/privacy.md` — state in `conventions.md` whether git author fields may be shown and how a role maps to a commit.
- 2026-10-20 · + · method — The scripts are fast and self-contained for a process call: ten read-only commands ran in 0.09-0.21 s each (`check.py` 1.04 s on 56 artefacts) with PEP 723 headers and no installation step — `uv run agf-method/scripts/links.py overview` — keep the JSON shapes stable and versioned, since the viewer will depend on them.
- 2026-10-20 · ? · tooling — `check.py` exits with code 1 on any error finding while still printing a complete JSON object, so a caller that treats a non-zero exit as failure drops usable output; `links.py index` prints Markdown while its siblings print JSON — `agf-method/scripts/check.py` docstring, `uv run agf-method/scripts/links.py index` — document the exit-code contract for callers, and offer `--json` on `index`.
- 2026-10-20 · - · factory — The inherited back end cannot start without Ping Identity variables (no defaults in `application.yml`, OIDC issuer discovery at startup) and its `docker-compose.yml` has no Vault service despite `.env.example` and `application.yml` referring to one, so a minimal local run of the reference code needs a simulated IdP — `bmad-ihm:backend/src/main/resources/application.yml`, `bmad-ihm:docker-compose.yml`, `bmad-ihm:.env.example` — drop the OIDC client for agf-studio's first release, or give it a local profile.
