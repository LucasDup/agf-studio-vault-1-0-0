# Review 08r · Architecture of agf-studio

Reviewed: `product-knowledge/ARCHITECTURE.md` (490 lines, `draft`; adr-013 to adr-025 new; adr-001 to adr-003, adr-009 to adr-012 superseded; adr-005, 006, 008 kept) against the cadrage (section 2), the PRD (d4 to d7, q10, q11), the live capabilities and the 16 `proposed` requirements (req-015 to req-030), `EXPERIENCE.md`, `DESIGN.md`, analyses 03 and 07a, the code `repositories/bmad-ihm/`, the scripts' contracts and the company-knowledge pins. I ran the three lenses the headless run could not: the checklist walker (`validate.md`), the verification lens and the adversarial lens (`reviewer-gate.md`). Nothing was changed. Line numbers are those of `ARCHITECTURE.md` unless a file is named.

Format: `[dimension] severity · title (location) — note. Correction: …` (severities: critique, élevée, moyenne, faible; per `agf-method/findings.md`).

## Verdict: accept with corrections

The paradigm, the retirement of the proof chain, the decision to read the vault through the scripts and to say where that is provisional (adr-018, adr-020, adr-022), and the open questions are strong and honest: every decision has all its fields, every `bmad-ihm:` path exists, every pinned standard resolves, and every version taken from the code matches it. No critical finding.

It should not become `active` before five high findings are closed: (1) the HTTP contract has no fixed shape although the two parts are built separately; (2) the HEAD-keyed cache contradicts acceptance criteria and breaks on a working tree with uncommitted changes (the vault itself is in that state right now); (3) adr-005, adr-006 and adr-008 stay in force and contradict adr-014 and adr-017; (4) adr-022 builds outgoing links from body citations while incoming links come from a script that ignores them; (5) the deviation from the company's Java, Spring Boot and Angular standards is a question, not the `exception` decision that the checklist requires.

## Findings

### Élevée

1. **[adversarial · contracts] élevée · The HTTP contract names routes but no shape, and the two parts are built separately** (`:14`, `:362-374`)
   - Line 14: « Deux parties construites séparément (back end, front end) ne se rencontrent que par l'API HTTP ». Line 364: « Le contrat HTTP est le code des controllers » and « les noms et les formes sont fixés par les requirements cités, pas par le code ». But no requirement fixes a JSON shape: req-025 says « diff en ligne », not whether the response is an array of `{op, text}` segments, HTML, or `+`/`-` lines; req-022/023 say « points » and « traits », not the node and edge fields; req-024/026 do not say the field names of an entry (date, author, role, state, replaced-by). There is no OpenAPI file (`bmad-ihm:backend/pom.xml` has no springdoc; checked), and the `{ "data": … }` envelope is a `[hypothèse]` (`:359`, `architecture#q19`).
   - Two units that obey every decision to the letter (back end writes `diff: [{kind:"added"…}]`, front end reads `segments`) build incompatibly; `check.py` cannot catch it because it never reads a contract's content.
   - Correction: a new decision « le contrat HTTP est un fichier OpenAPI dans bmad-ihm, écrit avant les controllers et le client du front » (`:362` template: « the contract itself lives in the code repository »), listed as the `Emplacement` of each contract row; fix at least the diff, graph, history, decision-log and error shapes.

2. **[adversarial · cache] élevée · A cache keyed by HEAD contradicts the freshness the requirements demand, and is stale on any uncommitted edit** (`:215`, `:323`, `:360`; `req-021#ac2`, `req-027#ac3`, `EXPERIENCE.md:153`)
   - adr-014: « un cache en mémoire, clé par le HEAD git du vault, remplace les tables d'index ; un HEAD nouveau vide le cache ». adr-023 reads HEAD at start-up, on « actualiser » and on an interval. But (a) the method's agents write files and commit only with the user's consent (`vault_git.py save`), so the working tree is routinely ahead of HEAD: `git status` of this vault shows modified artefacts now; edits then never change HEAD, the cache never empties, while the scripts (`links.py incoming`, `resolve.py`) read the disk and return fresh data: the page mixes cached frontmatter with fresh links. (b) `req-021#ac2` (« Quand la page s'affiche de nouveau, un lien retiré a disparu ») and `req-027#ac3` (« ouvre de nouveau … la liste contient les deux repositories ») require re-reading on every open; `EXPERIENCE.md:153` says « Chaque ouverture d'un écran relit le vault ». With a cache that lives until HEAD changes or the interval ends, those criteria fail.
   - Correction: key the cache on HEAD plus the working-tree state (`git status --porcelain` digest, or the newest modification time under `product-knowledge/` and `product-delivery/`), and state the freshness rule in the decision (« chaque ouverture revérifie la clé ; l'action « actualiser » ne sert qu'au recalcul forcé »). Cheap: a `git status` call, not a script call per artefact.

3. **[standing decisions] élevée · adr-005, adr-006 and adr-008 stay in force and contradict the new decisions** (`:43`, `:102-149`, `:475` (q18))
   - adr-005 (« Règle : … la revue de gouvernance a lieu dans le produit … un rejet pose un status_override sur artifact_index ») is the opposite of adr-017 (« Le produit n'approuve, ne rejette et ne contrôle aucun acteur »). adr-008 (« La demande de modification … vit en base », `source_type = native`) contradicts adr-014 (« Le back end ne persiste rien ») and adr-017. adr-006 (« le seul appel d'écriture est la publication d'un commentaire sur un commit ») contradicts Conventions (`:360` « Aucune mutation »). adr-005 « Porte sur » `cap-validation` and `cap-journal-preuve` (both `retired`) and `cap-consultation` (live), so it binds a live capability to an approval flow.
   - Line 43 says they « décrivent le code hérité » and q18 asks whether they are replaced, owner Architect, non-blocking. The checklist says standing decisions are compatible with each other; a builder reading adr-005 or adr-008 alone has no marker saying they are dead. Unit A follows adr-008 and persists a change request; unit B follows adr-014 and persists nothing.
   - Correction: new decisions that replace them (adr-005 and adr-008 by adr-017; adr-006 narrowed to « le produit n'écrit jamais dans un repository » by a decision that also removes the GitHub App `Contents: Write` permission), then drop q18. Also add to each superseded block (adr-001 to adr-004, adr-007, adr-009 to adr-012) the line « Remplacée par adr-0NN » the template does not give: today only `:42` carries the information (the block itself says `Remplace : aucune` and a live Règle).

4. **[adversarial · links] élevée · Outgoing links include body citations, incoming links do not, and the capability asks the question** (`:306-316` (adr-022), `req-020`, `req-021`, `cap-navigation/capability.md:48` (q1))
   - adr-022: outgoing links come from « ses champs de lien typés … et des citations id#dN de son corps »; incoming links « sont ceux de links.py incoming », which (`links.py --help`) is « par un champ de lien ». So if `req-015` cites `prd#d2` in its body, the page of `req-015` lists `prd` as outgoing, and the page of `prd` never lists `req-015`; the local graph (« dans les deux sens ») and the global graph disagree depending on which side builds the edge. `req-020`/`req-021` both say « champ de lien », and `cap-navigation#q1` (do mentions count as links?) is still open. The decision answers an open question of the product owner without saying so.
   - Correction: decide one rule. If mentions do not count (the method's: « les liens sont des champs de lien », `agf-method/help/artefacts.md`), drop the `id#dN` citations from adr-022; if they should, say it is a proposal against `cap-navigation#q1`, give them their own edge kind, and add a symmetric incoming rule (computed by the back end, provisional like adr-018).

5. **[standards] élevée · The deviation from the company standards is a question, not an `exception` decision, and the dates have passed** (`:31-35`, `:198-208`, `:450` (q12), `:455` (q14))
   - The pinned standards say Java 25 « Version unique — aucune alternative acceptée », Spring Boot 4.x (`ck:3-developpement-backend-java#3-1-stack-technique@636d758`, read: `3-developpement-backend-java.md:7-9`), Angular 19.x, TypeScript 5.8, Node 24 (`ck:6…@7599d1c`). adr-013 keeps Java 21, Spring Boot 3.5.3 and Angular 20.3. The checklist says: « a standard that applies and is not followed is an `exception` decision » with scope, risk and « À revoir le ». The run opens q14 instead.
   - q12 quotes the planning's own dates: Spring Boot 3.5 open-source support ends 2026-06-30, Angular 20 on 2026-11-28. Today is 2026-10-20: by the architecture's own text, Spring Boot 3.5 has been out of open-source support for four months and Angular 20 follows in five weeks. These dates were not re-verified by the run (« non vérifié ») or by me; they should be before anything is built on them. The cadrage says « conservés pour l'instant » `[déclaré]`, which authorises the choice, not the missing record.
   - Correction: an `exception` decision for adr-013 (Scope: stack; Risk: end of support; À revoir le: before the first feature; owner: product owner) or a migration decision; q12 « À revoir le 2026-11-20 » is later than the Angular date.

### Moyenne

6. **[adversarial · git] moyenne · A vault without `.git` has no HEAD for the cache, but adr-019 says it still reads** (`:215`, `:275`, `:409`)
   - The Mermaid diagram says « Vault : dossier avec .git »; adr-019 says « un vault qui n'est pas un repository git n'a aucun historique, et l'artefact reste lisible »; adr-014 keys everything on « le HEAD git » and reads « un dossier local ». `vault_git.py init` exists because vaults start without git. Unit A (cache) cannot compute a key; unit B (history) is fine.
   - Correction: one sentence in adr-014: key = HEAD + working-tree digest when there is a repository, a modification-time digest when there is not (fixes finding 2 too).

7. **[security · scripts] moyenne · User-supplied IDs and vault names reach a command line, and the « local only » default is not the code's** (`:263`, `:335`, `:130-131` of `application.yml`)
   - adr-018 says « seuls des ID et des options fixes » go on the command line, but the ID comes from the URL (`{key}`), the vault from `{vault}` (mapped to `--vault`/a path). Nothing validates them: `GET …/artifacts/--help` or a vault name that traverses a path would reach `uv run … links.py incoming <key>` or `--vault`. Required: an ID pattern or a type name check before any call, `--` before positionals, vault names resolved only from the configured list.
   - adr-024: « Il n'écoute que l'adresse locale par défaut ». The code has no `server.address` (`bmad-ihm:backend/src/main/resources/application.yml:130-131` sets only `server.port`), and Spring Boot's default is every interface, so the rule is asserted, not true, and « Pas encore respectée par » (`:340`) does not list it.
   - Correction: add both rules to the Règle (`server.address=127.0.0.1` set in the application's own configuration; ID and vault validation) and to « Pas encore respectée par ».

8. **[adversarial · graph] moyenne · « Un seul passage » for the global graph hides a choice between N script calls and a second reader of the links** (`:312`, `:263`)
   - `links.py incoming` answers « pour un ID à la fois » (adr-022 says so). Building the graph in one pass therefore means either N calls (about 0.06 s each when warm, measured: `links.py incoming opp-013` 0.059 s; 82 artefacts is about 5 s, and `check.py` 1.05 s) or reading all frontmatter in Java and computing the reverse side there, which is the second implementation of the link rule that adr-018 forbids. The decision says neither.
   - Correction: choose: « N appels, en parallèle borné, une seule fois par HEAD », or declare the Java pass a provisional second reader with its feedback trace, like the other temporary reads.

9. **[contracts · traceability] moyenne · The decision log goes beyond its requirement and mixes two dates** (`:282-292`, `:372`, `req-026`)
   - adr-020 reads « les sections Décisions et Questions ouvertes des artefacts, les adr de l'architecture et les fichiers de product-delivery/history/ »; req-026 lists « les entrées de `product-delivery/history/` » only. And « la date d'un déplacement vient du commit git qui a ajouté le bloc » while `req-026#ac1`/`ac2` sort by the date written in the entry (every entry line starts with its date, e.g. `**d1** · 2026-10-20`). Two units: one sorts by entry date, the other by the commit of the move.
   - Correction: either extend req-026 (through `agf-capability`) or cut adr-020 to the history files; say which date is displayed and which sorts (the entry's own date, the commit date as an extra column).

10. **[contracts · traceability] moyenne · Contract rows bundle routes, and a contract with no requirement** (`:366-374`)
    - Each row of `## Contrats` groups two to three routes, but `check.py` (`contract-unknown`) and the skill (`SKILL.md:126`: « Contrat » in the feature is its exact name) treat a row as the unit a feature cites. Two features changing `…/links` and `…/graph` would both touch one cell; the name to cite is a 200-character cell.
    - `POST /api/v1/vaults/{vault}/refresh` (`:373`) has no requirement and no screen (no « actualiser » in `EXPERIENCE.md`).
    - `check.py` and `entries.py verdict` are listed in adr-018 and the last row (`:263`, `:374`) with no consumer: no requirement shows a validation result or a verdict.
    - Correction: one row per route, with a short name (`vaults`, `artifact-links`…); give `refresh` a requirement or cut it; cut `check.py` and `entries.py verdict` from the scripts the back end calls.

11. **[contracts · coverage] moyenne · Missing parameters and fields in the contract** (`:369-370`, `req-019`, `req-030`)
    - `req-030` lists « les artefacts du statut qu'il choisit » and groups « en cours », « prévu », « en vigueur »; the list route has no `status` or `type` parameter and the overview route returns « comptes par type et par statut » without the three groups (the mapping is `experience#q17`). `Reporté` (`:438`) says « la liste se filtre en mémoire sur le cache »: in the back end or the front end is not said.
    - `req-019#ac2` needs the source path on the page; the detail route (`:370`) lists « frontmatter typé, corps markdown, statut, famille » but not the file.
    - `{vault}` has no definition: the vault is « un dossier » or « une liste de dossiers » (`:414`); the name that identifies it (two folders with the same last name) and `cap-administration#q4` (how a vault is designated) are open.
    - Correction: add `?status=`, `?type=` and the groups (or a stated front-end rule), the source path in the detail, and a vault key rule.

12. **[verification · image] moyenne · The « ni shell » claim contradicts the Dockerfile it cites; Python, uv and a timeout are undecided** (`:416`, `:392`, `:360`)
    - Line 416: « L'image du back end n'a ni shell ni Python (`bmad-ihm:backend/Dockerfile` …) ». The Dockerfile's runtime image is `cgr.dev/chainguard/jre:openjdk-21-dev` with the comment « Tag "-dev" conservé (busybox/wget) pour permettre le HEALTHCHECK » (`backend/Dockerfile`): it has a busybox shell and `wget`, no Python. The conclusion (Python 3.11 and uv must be added) holds; the premise does not.
    - uv is « version non fixée » (`:392`), so the « every named technology has a verified version » gate (checklist, draft → active) fails for the runtime that every page needs. No timeout value or concurrency bound is given for the processes (`:360` only says « dépasse son délai »): ten concurrent page loads start 100+ processes; `check.py` takes 1.05 s each. A cold `uv run` in an image without a populated uv cache or network is not measured (the 0.06 s figure is warm).
    - Correction: fix the premise, pin Python's minor version and uv (the scripts require `>=3.11`, PEP 723 header, `links.py:3`), bound the processes (pool size, timeout in configuration), and measure a cold start in the image.

13. **[no gaps below] moyenne · A persistent clone is allowed in adr-014 and deferred in « Reporté »** (`:215`, `:275`, `:439`, `:280`)
    - adr-014 and adr-019: « un dossier local ou … un clone complet persistant sur disque »; « Reporté »: « Le clonage d'un vault distant par le produit … la première livraison lit un dossier qui existe déjà »; `GitCloneAdapter` is a depth-1 clone that « refuse un dossier local » (`:280`). Who creates and updates the clone, with which credential, decides what `{vault}` is: a deferred item that lets two units diverge.
    - Correction: remove « ou un clone complet persistant » from adr-014's Règle until the deferred decision is made.

14. **[evidence] moyenne · Some `Pourquoi` cite a source that is not the one tagged `[déclaré]`** (`:228`, `:240`, `:252`, `:300`, `:204`, `:216`)
    - adr-015, adr-016 and adr-017 rest on decision 3 of the cadrage (correct) and then say « proposition du coordinateur … sur la décision 5 du cadrage »: copied boilerplate, decision 5 is about the technical base.
    - adr-021: « Brief de la coordination, décisions 6 et 12 [déclaré] » tags the coordinator's brief as `[déclaré]` (reserved for the cadrage); the brief is not in the vault, so the evidence cannot be read; the six families are the design's, and the design says they are a `[hypothèse]` against a design-system rule (`design#q10`).
    - adr-014: `[déclaré]` on « Décision 5 », whose text only lets the architect decide what to keep; « no database » is the coordinator's proposal. All adr-013 to adr-025 say « à confirmer par le product owner » yet carry `Décidé par : exécution headless`: acceptable for a `draft`, but the confirmation is a gate before `active`.
    - Correction: fix the cross-references, retag adr-021 `[document]` with a path or `[hypothèse]`, and list in the architecture which adr await the product owner (one question).

15. **[verification] moyenne · Libraries and checks left asserted** (`:276`, `:384`, `:394`)
    - The JGit « FollowFilter » claim (« documenté jusqu'à JGit 6.0 … non vérifié pour 6.10 ») is cheap to settle: it is a class of the artifact already in the build (`org.eclipse.jgit:6.10.0.202406032230-r`, `pom.xml:99`); open the jar.
    - The word diff « est à écrire » (`:276`): no library or algorithm is named in the stack table (nor the graph library, `:394`), yet a decision (adr-019) fixes the payload. A reviewer applying « proven technology for stability » flags both.
    - Correction: verify JGit in the jar, name a diff library (or accept the cost in the decision), and move the graph library to a dated open question rather than prose.

### Faible

16. **[vocabulary] faible · Stale or avoided words** (`:192`, `:41-43`, `:445`, `:451`)
    - adr-012 « Le statut de validation du glossaire du produit est ce signal » (`:192`): the term left the glossary (`PRODUCT-GLOSSARY.md` d1); the sentence now points at nothing. Inherited decisions use « dépôt » (`:58`-`:192`, avoided: « repository »); they are quoted text, so only note it. q1, q12 are owned by « sponsor », a role of the old direction; the product has a product owner d'agf-studio.
17. **[coverage] faible · Capability map** (`:419-432`)
    - Seven live capabilities, all present: `cap-acces`, `cap-administration`, `cap-consultation`, `cap-navigation`, `cap-historique`, `cap-super-agent`, `cap-nfr` (the five `retired` are rightly left out). Two weak governances: `cap-administration` (listing repositories, stripping credentials from the remote, opening a vault) has no decision on the credential rule that the contract promises (« remote sans credential », `:368`); `cap-nfr` is « transverse » governed by adr-013/014/024, none of which carries the French interface, keyboard access or speed. `cap-consultation` does not mention `req-030` (overview) in its governance. The Standards table omits `ck:7-securite#7-5-securite-frontend-typescript@43cd2ce`, which the experience cites for the sanitised rendering of the markdown body.
18. **[scripts] faible · PRD d5 names scripts the architecture does not discuss** (`:263`). `catalogue.py` (`agents|skills`: lists the agents and skills, not artefacts) and `vault_git.py` (`status|save|init`) are in PRD d5 « quand ils existent »; the architecture is silent on both. One line saying « catalogue.py et vault_git.py ne servent pas la lecture » closes the question.
19. **[structure] faible · adr-021 duplicates the design** (`:299`). The six families and their statuses are written in full in `DESIGN.md:131-138`; the checklist says « no duplication »; if the design changes, the decision silently disagrees. Point to `design#cp1` and keep only the rule « famille calculée par le back end, statut inconnu = famille neutre ».
20. **[contract] faible · Ten calls per page** (`:263`). The artefact page needs `resolve` (artefact), `resolve.py --artefact <type>`, `incoming`, one `resolve` per outgoing link (title and status are required by `req-020#ac1`) and, for the experience's panel, the graph. At 0.06 s warm this is about 0.7 s for ten links: acceptable, but only with the `resolve.py --artefact` result cached (it is static per type) and the per-link `resolve` batched; not said.

## Checks

### 1 · The decisions

- **Fields.** All 25 decisions carry `Type`, `Porte sur`, `Empêche`, `Règle`, `Pourquoi`, `Depuis`, `Décidé par`, `Remplace`, `Pas encore respectée par` (the lint passes: 0 findings).
- **Sources.** See finding 14. adr-013 to adr-025 all state the proposal is « à confirmer par le product owner »; `[déclaré]` is right for adr-015, 016, 017 (decision 3), adr-018 and 022 (decision 6, PRD d5) and adr-013 (decision 5, for the Angular/Spring Boot part), doubtful for adr-014 and wrong for adr-021.
- **`Remplace` pointers.** adr-014 → adr-001, adr-015 → adr-002, adr-016 → adr-003, adr-017 → adr-009, adr-021 → adr-012, adr-023 → adr-011, adr-024 → adr-010 are all correct, and line 42 repeats them with `adr-004 → adr-005` and `adr-007 → adr-008`. The superseded blocks do not say so themselves (finding 3).
- **Kept decisions.** adr-005, 006 and 008 are not consistent with a product that has no approval flow (finding 3).

### 2 · Requirement-to-contract table (16 `proposed` requirements)

| Requirement | Contract (route) | Gap |
|---|---|---|
| req-015 list | `GET /vaults/{vault}/artifacts` | no order, no `type` / `status` parameters |
| req-016 open one | `GET …/artifacts/{key}` | not-found shape = `problem+json` (convention, shape not fixed) |
| req-017 frontmatter | same (`frontmatter typé`, `famille`) | typed fields: name of each field of a link not fixed |
| req-018 body | same (`corps markdown`) | who renders and sanitises is the front end (`EXPERIENCE.md:75`), not said here |
| req-019 source path | list only | missing from the detail route (finding 11) |
| req-020 outgoing | `GET …/artifacts/{key}/links` | title and status need a `resolve` per link; body citations (finding 4) |
| req-021 incoming | same | freshness (finding 2) |
| req-022 local graph | `GET …/artifacts/{key}/graph` | node and edge shape not fixed (finding 1) |
| req-023 global graph | `GET /vaults/{vault}/graph` | shape; one pass or N calls (finding 8); size |
| req-024 history | `GET …/artifacts/{key}/history` | author shape (`architecture#q15`); non-git vault answer |
| req-025 diff | `GET …/diff?from=&to=` | what `from` and `to` are (commit ids?), response shape (finding 1) |
| req-026 decision log | `GET /vaults/{vault}/decisions` | wider than the requirement; two dates (finding 9) |
| req-027 repositories | `GET /vaults/{vault}/repositories` | rule that strips credentials not in any decision |
| req-028 vaults | `GET /api/v1/vaults` | vault key undefined (finding 11) |
| req-029 super agent | none | correct: out of the first delivery (`:431`, `architecture#q16`) |
| req-030 overview | `GET …/overview` | groups and status filter missing (finding 11) |

Contracts with no requirement: `POST …/refresh`; the script outputs of `check.py` and `entries.py verdict` (finding 10).

### 3 · Fit with « read through agf-method's scripts » (PRD d5)

| Need | Source | Named as temporary, with feedback? |
|---|---|---|
| Incoming links, req-021 | `links.py incoming` (script) | not temporary |
| Title, type, status of a target; entry line | `links.py resolve` (script) | not temporary |
| Overview counts, req-030 | `links.py overview` (script, counts by type and status) | not temporary; the three groups are added by the back end |
| Repositories, req-027 | `resolve.py --config` returns `repositories` with `name`, `remote`, `branch` (checked) | adr-018 lists `resolve.py --config` but `cap-administration` text still says « lus dans `agf-method/config.toml` » |
| Statuses, transitions, link fields, req-017/020 | `resolve.py --artefact <type>` (checked: returns `statuses`, `transitions`, `links`) | not temporary; the status family is a gap (adr-021: « un champ par statut dans artefact.toml ») |
| List of all artefacts, req-015 | none | temporary: adr-018 « à titre provisoire, chaque lecture est nommée ainsi dans le code » ✓ |
| Outgoing links, req-020 | frontmatter parse, `resolve.py --artefact` for the field names | provisional by adr-022; the body-citation part is not (finding 4) |
| Graph, req-022/023 | frontmatter parse plus `incoming` | provisional by adr-022 ✓, but ambiguous (finding 8) |
| History, diff, req-024/025 | JGit (`vault_git.py` has no read command) | provisional by adr-018 and adr-019; the gap is a feedback ✓ |
| Decision log, req-026 | file reading (no script returns entries as JSON) | provisional by adr-020 ✓ (the date of a move is not written: gap filed) |

The decision is sound where it applies: each temporary read is named, and the gap is written as a feedback for agf-method. What is missing is the feedback trace in the architecture itself: adr-018 says the gaps « sont déposées dans les feedbacks du rapport d'analyse 03 », a file outside the vault (`/private/tmp/…/03-analysis-code-and-history.md`) that the architecture cannot cite durably; the gap register of the umbrella (`delivery/gaps.md`, per `cap-historique#q1`) is the right target.

### 4 · The adversarial pairs

| # | Unit A obeys | Unit B obeys | Incompatibility |
|---|---|---|---|
| P1 | adr-014/023: cache until HEAD changes | `req-021#ac2`, `req-027#ac3`: fresh at each open; the agents edit without committing | stale pages, or links (fresh from scripts) disagreeing with frontmatter (cached) — finding 2 |
| P2 | adr-014: cache keyed by HEAD | adr-019: a vault without git is readable | no key to compute — finding 6 |
| P3 | Back end sends the diff as it likes (adr-019: « mot à mot ») | Front end renders what `req-025#ac2` says (no `+/-`, `@@`) | different JSON shapes, discovered at integration — finding 1 |
| P4 | adr-022: outgoing from fields and `id#dN` citations | adr-022: incoming from `links.py incoming` (fields only) | `A → B` listed on A, not on B; local and global graphs disagree — finding 4 |
| P5 | adr-008: change proposals persisted, adr-005: `status_override` | adr-014: nothing persisted; adr-017: no state decided | a live decision requires a table that a live decision removes — finding 3 |
| P6 | adr-020: sort and date by the commit of the move | `req-026#ac1/ac2`: date written in the entry | different order of the same journal — finding 9 |
| P7 | adr-018: scripts called with IDs | the route accepts any `{key}` | an ID starting with `--` becomes an option — finding 7 |
| P8 | adr-018: Python and uv in the image | the image is the cgr `-dev` JRE (busybox, no Python) built by `backend/Dockerfile` | the container cannot start a script — acknowledged at `:416`, but the premise is wrong and nothing blocks a shared deploy — finding 12 |
| P9 | `{vault}` = a folder name | two vaults whose folders have the same name, or a clone (adr-014) | route key collides; deferred clone decides — findings 11, 13 |

URIs with artefact IDs against the company's UUID rule are the one pair the run found itself (`architecture#q19`): correctly asked, but the answer is already forced, since the vault has no UUID. The convention row (`:358`) could record it as an exception to `ck:2-architecture#2-3-conception-d-api-rest` now.

### 5 · Versions

| Technology | Version in the document | Source checked | Status |
|---|---|---|---|
| Java | 21 | `backend/pom.xml:21` (`<java.version>21`), `backend/Dockerfile` (`maven:3.9-eclipse-temurin-21`) | verified from the code; company standard is 25 (finding 5) |
| Spring Boot | 3.5.3 | `backend/pom.xml:10` (parent) | verified from the code; support end asserted from the planning (q12), not re-verified |
| JGit | 6.10.0 | `backend/pom.xml:99` (`6.10.0.202406032230-r`) | verified from the code; `FollowFilter` fit asserted-unverified (finding 15) |
| Caffeine | managed by Spring Boot 3.5.3 | `backend/pom.xml:69-70` (no version) | present in the code; number not stated |
| ArchUnit | 1.4.1 | `backend/pom.xml:22` | verified from the code |
| Maven (build image) | 3.9 | `backend/Dockerfile` | verified from the code |
| Angular | 20.3 | `frontend/package.json` (`^20.3.0`, `^20.3.26`) | verified from the code (floor of a caret range; the lock file holds the resolved version) |
| Angular CDK, Material | 20.2 | `frontend/package.json` (`^20.2.14`) | verified from the code |
| TypeScript | 5.9 | `frontend/package.json` (`~5.9.2`) | verified from the code |
| marked | 15.0 | `frontend/package.json` (`^15.0.12`) | verified from the code |
| Node.js (build image) | 22 | `frontend/Dockerfile` (`node:22-slim`) | verified from the code |
| Python | 3.11 or more | `agf-method/scripts/links.py:3` (`requires-python = ">=3.11"`) | verified from the scripts |
| uv | « version non fixée » | none; the local machine has uv 0.13.3 | **asserted, not pinned** (finding 12) |
| Diff library, graph library | none named | none | **not chosen** (finding 15) |

Pinned company standards, checked with `company_knowledge.py get <id> --pin <hash> --no-text`: all seven return `"changed": false`: `2-architecture#2-1-architecture-hexagonale-java@4853a77`, `2-architecture#2-3-conception-d-api-rest@a02aa42`, `3-developpement-backend-java#3-1-stack-technique@636d758`, `6-developpement-frontend-angular@7599d1c`, `7-securite#7-6-oidc-oauth2@6630f5f`, `7-securite#7-2-cryptographie@6e987c9`, and (cited by `EXPERIENCE.md:18`, not by the architecture) `7-securite#7-5-securite-frontend-typescript@43cd2ce`. This corrects the `07r` review, which could not confirm that last pin by grepping the files.

### 6 · Size and readability

490 lines against the 300 target (`check.py` warning). What can leave without losing a decision:
- The nine superseded decisions (adr-001, 002, 003, 004, 007, 009, 010, 011, 012) are 9 × 12 = 108 lines; their replacement is written in `:42` and in the `Remplace` of the new ones. Moving them to `product-delivery/history/architecture.md` (`entries.py adr` / `history_only` exist) keeps the records and brings the file to about 380.
- adr-005, 006 and 008 (36 lines) go the same way once they are superseded (finding 3): about 345.
- adr-021's list of six families duplicates the design (finding 19); `Pile technique` repeats the list of removed dependencies (`:378`) that adr-014 already names; `Questions ouvertes` are 47 lines of which q12, q14, q18, q19, q20 repeat arguments already in the decisions. A trim of the `Pourquoi` of adr-013 to adr-025 (many exceed ten lines of argument) gets below 300.
- Not to move: the Contrats, the Carte, the Reporté and the open questions that still decide something.

The « Carte capabilities → architecture » matches the seven live capabilities exactly (finding 17 for its weak links).

### 7 · People and vocabulary

No person's name (`grep -nE "<noms>"` → no hit). Glossary words as fixed: « diff en ligne », « graphe local », « graphe global », « historique », « journal des décisions », « pastille », « repository lié », « super agent » (not used here). Statuses as English values (`draft`, `validated`, `blocked`, …). Avoided words: none in the new decisions; « dépôt » only in the inherited ones (finding 16).

## Script outputs

`uv run agf-method/scripts/check.py --paths product-knowledge/ARCHITECTURE.md`:

```
{"findings": [{"rule": "size", "severity": "warning", "file": "product-knowledge/ARCHITECTURE.md", "line": null, "message": "490 lignes, au-dessus des 300 lignes que doit viser un architecture", "fix": "resserrer le document"}], "counts": {"error": 0, "warning": 1, "info": 0}, "checked": 1}
```

`uv run .github/skills/agf-architecture/scripts/lint_architecture.py product-knowledge/ARCHITECTURE.md`:

```
{
  "ok": true,
  "file": "ARCHITECTURE.md",
  "total_findings": 0,
  "by_severity": {},
  "findings": []
}
```

Commands run through `uv run --directory <vault root>` (no `cd`). Also run: `links.py requirements --status proposed` (16 requirements, req-015 to req-030), `resolve.py --artefact feature` (statuses, transitions, link fields `kpis` and `depends_on`), `resolve.py --config` (repositories with `name`, `remote`, `branch`), `check.py --help` (the `contract-*` rules), `vault_git.py --help` (`status`, `save`, `init`), `catalogue.py --help` (`agents`, `skills`), timing: `links.py incoming` 0.059 s, `links.py overview` 0.063 s, `check.py` 1.053 s (warm).

## Feedback bullets

- 2026-10-20 · + · method — the headless `agf-architecture` run gave all 25 decisions their nine fields, recorded each gap of the inherited code under « Pas encore respectée par », wrote every temporary read as such in adr-018 and adr-020, and every `bmad-ihm:` path and pinned standard resolves — `lint_architecture.py` (0 findings), `company_knowledge.py get … --pin … --no-text` (7 × `changed: false`) — keep this pattern for a pivot
- 2026-10-20 · - · method — the review gate cannot run headless (no subagents, no web), so the verification and adversarial lenses were left to a separate review, and the architecture reached `draft` with unchecked versions and without an OpenAPI decision — `ARCHITECTURE.md:450` (« non vérifié »), `.github/skills/agf-architecture/references/reviewer-gate.md` — let the skill write the lenses it could not run as an open question, or run them as a second headless pass before the commit
- 2026-10-20 · - · method — a superseded decision keeps its live Règle and says `Remplace : aucune`; only a prose line (`:42`) says it is dead, so a reader of the block alone follows a dead rule — `ARCHITECTURE.md:54-197` — let `entries.py adr` move a decision to the history when a later one replaces it, or add a « Remplacée par » line to the template
- 2026-10-20 · ? · method — the `## Contrats` table is the unit a feature cites (`check.py` `contract-unknown`, `SKILL.md:126`), but the template invites one row for several routes, so the cited name is a whole cell — `ARCHITECTURE.md:366-373` — say in the template that a row is one contract with a short name, and let `check.py` warn on a row with more than one route
- 2026-10-20 · - · method — no script gives the list of artefacts, the outgoing links, the whole link graph, the history of a file or the entries of a history file as JSON; the architecture works around five gaps in the back end — `uv run agf-method/scripts/links.py --help`, `vault_git.py --help`, `ARCHITECTURE.md:263` — add `links.py list`, `links.py outgoing <id>`, `links.py graph`, and a history and entries reader, or file the gaps in `delivery/gaps.md` of the umbrella
- 2026-10-20 · - · factory — the company stack (Java 25, Spring Boot 4.x, Angular 19.x) and the product's kept stack (Java 21, Spring Boot 3.5.3, Angular 20.3) differ and the planning's own end-of-support dates (2026-06-30, 2026-11-28) are past or near, with no `exception` decision — `ARCHITECTURE.md:31-35`, `:450`, `:455` — have `agf-architecture` write the `exception` decision (scope, risk, review date) whenever a pinned standard is not followed, instead of an open question
- 2026-10-20 · ? · tooling — the architecture assumes `uv run` starts a script in about 0.1 s; measured 0.06 s warm, 1.05 s for `check.py`, but a cold start inside a container image with no uv cache and no network is not measured — `time uv run agf-method/scripts/links.py overview` — measure it in the image before adr-018 becomes `active`
- 2026-10-20 · - · method — my `07r` bullet that said `entries.py decision` cannot record who decided was wrong: it takes `by` in its JSON input (`{text, reason, by, …}`), so « Décidé par : exécution headless » on a product owner's decision is the skill's choice, not a script limit — `uv run agf-method/scripts/entries.py --help` — let `agf-ux` and `agf-architecture` pass `by` = « product owner » when the cadrage says the product owner decided
