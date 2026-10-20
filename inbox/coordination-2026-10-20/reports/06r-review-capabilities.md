# Review 06r · Recut capabilities and proposed requirements of agf-studio

Reviewed: the seven live capabilities (`cap-consultation`, `cap-acces`, `cap-administration`, `cap-nfr` rewritten; `cap-navigation`, `cap-historique`, `cap-super-agent` new, `draft`), requirements req-015 to req-029 (all `proposed`), opportunities opp-013 to opp-020, against the PRD, the glossary, the cadrage, the method and the two checklists. Nothing was changed. File paths are relative to `product-knowledge/capabilities/`; line numbers are those of the file named.

Format: `[dimension] severity · title (location) — note. Correction: …` (severities: critique, élevée, moyenne, faible; per `agf-method/findings.md`).

## Verdict: accept with corrections

The cut is sound and the requirements are unusually good: every one is a single French EARS sentence on an observable behaviour, the Gherkin is testable, and most have an empty or failure path. No critical finding. Two things must be corrected before the walking skeleton can be built: the overview (« ce qui existe, ce qui est en cours, ce qui est prévu ») has no requirement, and the history and open-a-vault chains hide gaps (git history absent, living documents without ID, vault configuration). The other findings are wording and consistency.

## Findings

### Élevée

1. **[coverage] élevée · The overview has a capability line but no requirement** (`cap-navigation/capability.md:13` and `:29`)
   - « Un aperçu de ce qui existe, de ce qui est en cours et de ce qui est prévu, par type et par statut » is in cap-navigation's Intention and Inclut. No requirement of req-015 to req-029 expresses it, and the Réussite (line 15) does not mention it.
   - This is the first sentence of the product's purpose (PRD Finalité, opp-020: « voir la connaissance du produit, ce qui est en cours, ce qui est prévu »). `req-015` lists artefacts but its Hors périmètre rules out « le tri, le filtre et la recherche », so a product owner cannot see « ce qui est en cours » without scanning the whole list.
   - It is also a poor home: the overview is about counts per type and status, not about links.
   - Correction: add a requirement (counts per type and per status, plus a list filtered by status), and either move the overview line to `cap-consultation` or retitle cap-navigation; keep the line and the requirement in the same capability. `links.py overview` gives such counts (see the script outputs).

### Moyenne

2. **[boundaries] moyenne · « Open a vault » is split across three places and one capability has no requirement** (`cap-acces/capability.md:23`, `cap-administration/capability.md:26-27`, `cap-administration/req-028…md:20`)
   - `cap-acces` includes « l'ouverture de l'application et l'arrivée sur un vault » yet holds no live requirement (only the retired req-014); `cap-administration` includes « La configuration des vaults » yet its only requirement, req-028, is about choosing and opening one.
   - Each exclusion that points elsewhere has a matching inclusion at the target, except this one: `cap-acces` and `cap-consultation` send « le choix des vaults » to `cap-administration`, which includes only the configuration, not the choosing. Nothing at all expresses « configurer les vaults ».
   - Correction: in cap-administration write « Choisir et ouvrir un vault configuré » as an inclusion; drop « arrivée sur un vault » from cap-acces, or state that req-028 covers it. `cap-administration/capability.md` is also titled « Administration » while the Intention (line 13) says the product owner « configure » `[hypothèse]` and the cadrage names no administrator.

3. **[status] moyenne · Capabilities rewritten headless keep `active`** (`cap-consultation`, `cap-acces`, `cap-administration`, `cap-nfr`, each `capability.md:5`)
   - The capability checklist says `active` means « the shell was approved by an analyst ». The new Intention and boundaries replaced the approved ones through a headless run, while the three new capabilities correctly start `draft`.
   - `cap-acces` and `cap-nfr` have no live requirement and only open questions (cap-acces q4, cap-nfr q3 and q4).
   - Correction: set the four rewritten shells back to `draft` until the analyst approves them (or record that the analyst approved, in a decision).

4. **[traceability] moyenne · Opportunities still point to the old capabilities** (`opportunities/opp-014…md:6-9`, `opp-015…md:6-9`, `opp-016…md:6-9`, `opp-017`, `opp-018`, `opp-019`, `opp-020`)
   - `opp-014`, `opp-015` and `opp-016` list `cap-consultation`; their requirements live in `cap-navigation` (req-020 to req-023) and `cap-historique` (req-024, req-025). `opp-017`, `opp-018` and `opp-019` have `capabilities: []` although `cap-historique`, `cap-administration` and `cap-super-agent` now carry them. `opp-020` lists `cap-consultation`, but req-028 is in `cap-administration`.
   - The link is stored on the dependent side (the opportunity), so the reverse view of each new capability is empty.
   - Correction: fix the `capabilities` field of opp-014 to opp-020 through `agf-opportunity` (not by hand).

5. **[traceability] moyenne · Body rendering and source path hang on opp-020, which does not ask for them** (`req-018…md:9-11`, `req-019…md:9-11`, `req-015`, `req-016`)
   - opp-020 says « ouvrir un vault, le choisir, puis en lire les artefacts ». The cadrage line behind req-018 (« visualiser ce markdown, mais dans un outil très user friendly ») is in no opportunity; req-019 (file path on the list and on the page) comes from `inbox/prd-suggestion.md`, i.e. `[document]` evidence, not from a demand.
   - req-015 and req-016 are fair fits for opp-020 only through its `[hypothèse]` sentence.
   - Correction: add an opportunity for « lire un artefact dans un outil convivial » (body and source path), or cite opp-013 for req-018, and say in req-019 that it is a `[document]` choice (the checklist asks for « no feature without a demand »).

6. **[acceptance] moyenne · req-017 ac3 uses a status the type cannot have** (`req-017…md:45`)
   - « une feature et un requirement qui ont tous deux le statut active ». In `agf-method/glossary.md` (Statuts) `active` is not a feature status (feature: draft, validated, ready, in-progress, done, dropped).
   - Correction: take two types that share a status, e.g. a capability and a requirement both `active`, or a feature and a ticket both `draft`.

7. **[acceptance] moyenne · req-017 has no path for a frontmatter that cannot be rendered** (`req-017…md:20-56`)
   - Missing: an unknown status value, a missing `status`, malformed YAML and a file with no frontmatter. Also unsaid: what happens to scalar fields that are neither the status nor a link (`kind`, `template_version`): hidden, tags, or plain text? cap-consultation q4 leaves it open, but the requirement's ac1 already says « le type apparaît comme un tag », which is flagged `[hypothèse]` only in the capability.
   - Correction: add one criterion for a status without a defined colour (neutral pastille, text shown) and one for an artefact whose frontmatter does not parse; mark the type-as-tag line `[hypothèse]` in the requirement.

8. **[acceptance] moyenne · req-016 ac2 assumes every artefact has an ID, and does not match its own title** (`req-016…md:37-40`)
   - « Étant donné un identifiant qui ne correspond à aucun artefact » — but living documents (PRD, glossary, design...) have no ID (`agf-method/help/artefacts.md`), and req-015 ac2 lists them. How a page for the PRD is addressed is unsaid.
   - The title is « depuis la liste », yet ac2 starts from an address typed by hand (« ouvre l'adresse de la page »), a technical notion.
   - Correction: split the missing-artefact criterion into its own requirement or reword it with « un artefact du vault » (by title or path), and add a criterion for opening a document without ID.

9. **[acceptance] moyenne · The history requirements ignore a vault that is not in git, and a renamed file** (`req-024…md:20`, `:41-47`)
   - ac3 covers a file « jamais enregistré dans git », but not a vault that is not a git repository at all (`vault_git.py init` exists precisely because that happens), nor a file whose name changed (titles move slugs; history by path is lost at the rename). Both are failure paths that matter for « qui a modifié ».
   - Correction: add ac4 (vault without git: say that no history is available, show the page anyway) and a line in Hors périmètre or a criterion for renames.

10. **[consistency] moyenne · req-024 fixes what cap-historique q2 leaves open** (`req-024…md:30` against `cap-historique/capability.md:50-53`, `req-024…md:52`)
    - ac1 says each line shows « l'auteur du commit », while Hors périmètre says « la façon de désigner l'auteur, nom du commit ou rôle » is `cap-historique#q2` and the method never names people.
    - Correction: ac1 should say « l'auteur de la modification » (value left to q2), and the Gherkin should assert a fictitious author field, not the commit's.

11. **[acceptance] moyenne · req-025 does not say whether the frontmatter is part of the diff** (`req-025…md:20-48`)
    - In this method the changes a product owner cares about most are status changes (`draft` → `active`), in the frontmatter. ac1 and ac2 show only a sentence of body text. If the frontmatter diff is shown as raw YAML, it contradicts req-017; if it is hidden, status changes are invisible.
    - Also unsaid: how the two versions are chosen from the list of req-024 (any two? consecutive?), and the first version of a file (no previous one).
    - Correction: one criterion on a status change shown as pastilles, one on the first version, and say in the statement that the two versions come from the list of req-024.

12. **[acceptance] moyenne · req-026 uses a question state the method does not have, and drops the origin** (`req-026…md:45-47`, `:20`)
    - ac3 « l'état close de la question »: the method's question states are `open`, `answered`, `dropped`, `moved` (`agf-method/glossary.md`, Statuts) and the history reasons are `replaced`, `corrected`, `kept`. « close » exists nowhere.
    - The statement lists date, text, role and replaced decision, but not the artefact the entry came from (every history entry starts with « Origine : prd · replaced »). A journal line without its artefact cannot be placed.
    - Correction: use the real values (`answered`, `dropped`, `moved`; reason `replaced`/`corrected`/`kept`) and add the origin artefact and the reason to the statement. The Source note could also name `links.py resolve <id>#<entrée>` (see feedback).

13. **[boundaries] moyenne · req-020 and req-017 both render link fields; the cap-historique journal promise is wider than req-026** (`req-017…md:37-40`, `req-020…md:20`, `cap-historique/capability.md:27`)
    - A link field renders as tags (req-017 ac2) and as a list of linked artefacts (req-020 ac1), both inside « la page d'un artefact », in two capabilities, with no rule on which wins.
    - cap-historique includes « les décisions et les questions d'un artefact et celles de `product-delivery/history/` » but req-026 lists only the history folder; the live entries of an artefact are covered by no requirement.
    - Correction: say in req-017 that link fields are shown by req-020 (or accept the double rendering in a sentence), and narrow the cap-historique line or add a requirement.

14. **[what-not-how] moyenne · req-021 states how the links are computed; req-027 and cap-administration read the file** (`req-021…md:20`, `req-027…md:55`, `cap-administration/capability.md:15`, `:27`)
    - « calculés au moment de l'affichage » is a how; the observable part is ac2 (a removed link disappears). `req-027` and `cap-administration` name `agf-method/config.toml` in the statement of the Réussite, while PRD d5 says a vault is read through the scripts, and `resolve.py --config` returns the repositories with `name`, `remote` and `branch` (see the script outputs).
    - Correction: drop the clause from req-021's statement; in req-027 and cap-administration say « les repositories que le vault déclare » and cite `resolve.py --config` as the `[observé]` source.

15. **[acceptance] moyenne · req-028 ac1 adds a behaviour the statement does not state; its failure path assumes a local folder** (`req-028…md:27-31`, `:45`; `cap-administration/capability.md:49`)
    - The statement is « Quand l'utilisateur choisit l'un des vaults configurés, ... ouvrir ce vault »; ac1 checks that vaults are « proposés par leur nom » when the application opens. The statement has no « proposer ».
    - ac3 « dont le dossier n'existe plus » presupposes a local path, while cap-administration q4 asks whether a vault is a local path or a git remote. A folder that exists but is not a vault (no `agf-method/`) has no criterion.
    - Correction: add the proposing to the statement (or remove ac1), word ac3 as « dont le vault est introuvable » and add the not-a-vault case.

### Faible

16. **[acceptance] faible · req-015 ac1 depends on an order nobody defined** (`req-015…md:27-31`). « la première ... la seconde » while the statement defines no order. Say « dans l'ordre du type, puis du titre », or reword ac1 without « première / seconde ».
17. **[acceptance] faible · Graph requirements leave out dangling links, double links and an empty vault** (`req-022…md`, `req-023…md:27-47`). req-020 shows a missing ID as « introuvable », but neither graph says whether it is a point. A link in two fields (`opportunities` and `features` to the same target) gives one trait or two. req-023 has no empty-vault criterion (req-015 ac3 has). Add one criterion each.
18. **[acceptance] faible · req-029 has no failure path** (`req-029…md:33-40`). If the super agent cannot answer, ac2 is silent. Acceptable while the requirement is « plus tard », but its title carries a scheduling note (« , plus tard ») that belongs in a feature, not in the requirement's title. Rename to « Discuter avec le super agent à côté d'un artefact ».
19. **[scope] faible · req-023's Hors périmètre gives a priority** (`req-023…md:52`). « ce qui place ce requirement après ceux de la lecture » orders the backlog; a requirement only says what the system does. Keep the `[déclaré]` quote, drop the ordering to the feature.
20. **[acceptance] faible · Real IDs are used as fictitious data** (`req-020…md:28`, `req-021…md:27`). `opp-013`, `req-015`, `req-016` are this vault's real IDs and ac1 of req-021 contradicts the real links (opp-013 is cited by req-017 only). Use clearly fictitious IDs.
21. **[evidence] faible · req-027 shows remotes** (`req-027…md:27-31`). A remote can embed a credential (`https://user:token@…`). The statement could say the remote is shown without credentials, or the Hors périmètre could say the case is out of scope; the cadrage is silent.
22. **[vocabulary] faible · Words from the avoid list in kept entries** (`cap-nfr/capability.md:44`, `cap-administration/capability.md:44`). « exigences non-fonctionnelles » (cap-nfr d1, kept) and « dépôt Git » (cap-administration d1 Raison). Entries are not rewritten once recorded (conventions), so only note it; new entries must use « requirements non-functional » and « repository ».
23. **[consistency] faible · cap-super-agent excludes the schedule, not a scope** (`cap-super-agent/capability.md:27`). « La première feature de lecture (voir cap-consultation, cap-navigation, cap-historique) » is not something the capability cannot do; it is what the PRD defers. Keep it as a Contrainte (line 32 says it) and use the exclusion line for « modifier un artefact » (q1) instead.

## Checks

1. **Capability map.**
   - Coverage of the PRD scope: artefact list, frontmatter, body, source path → cap-consultation; links, local and global graph → cap-navigation; history, inline diff, decision journal → cap-historique; linked repositories, open a vault → cap-administration; super agent → cap-super-agent; scope of reading by scripts, language, accessibility, speed → cap-nfr (no requirement yet: q3, q4). Gaps: the overview (finding 1) and the opening of a vault (finding 2).
   - Overlap: link rendering (finding 13), « arrivée sur un vault » (finding 2).
   - Exclusion/inclusion pairs: consultation → navigation ✓, → historique ✓, → administration (repositories) ✓, → administration (choosing a vault) partly (finding 2), → acces ✓ (included, with no requirement), → super-agent ✓; navigation → consultation ✓, → historique ✓; historique → consultation ✓; acces → administration partly, → consultation ✓; administration → consultation ✓.
2. **Requirements.** All 15 are one French EARS sentence (« Quand … », « Tant que … » for req-015; « Si … alors » for the failure path of req-016, 020, 025, 026, 028) with « le système doit ». All Gherkin use only Étant donné / Quand / Alors / Et. Links stored on the dependent side and reverse links computed: respected in req-020 and req-021 (`links.py --help` states it). Living documents without ID: respected in req-015 ac2, broken in req-016 ac2 (finding 8). Statuses per type: broken in req-017 ac3 (finding 6); correct elsewhere (req-015: feature `draft`, requirement `proposed`, PRD `draft`; req-017 ac1/ac4: requirement `active`/`retired`). Empty or failure paths present in req-015 ac3, 016 ac2, 020 ac2/ac3, 021 ac3, 022 ac3, 023 ac2, 024 ac3, 025 ac3, 026 ac4, 027 ac2, 028 ac3; missing where listed in findings 7, 9, 11, 17, 18.
3. **Coverage.** See the table. Every `new` opportunity is cited by at least one requirement; every requirement cites an opportunity whose title matches its need, except the weak fits of finding 5.
4. **Vocabulary.** Glossary terms used as written (« diff en ligne », « graphe local », « graphe global », « historique d'un artefact », « journal des décisions », « pastille de statut », « repository lié », « super agent »). No « opportunité », « coffre », « référentiel produit », « fonctionnalité », « mode intégré », « assistant » in the seven capabilities or the 15 requirements; only the two kept entries of finding 22. Statuses are English values everywhere in the new requirements (`active`, `retired`, `draft`, `proposed`); roles are capitalised (UX Designer, Architect, PM) in cap-consultation; « product owner » and « business analyst » are lowercase because they name users, not agents.
5. **Evidence.** `[observé]` claims verified: `vault_git.py --help` lists only `status`, `save`, `init` (req-024, cap-historique q1) ✓; `links.py incoming` exists (req-021) ✓; `[[repositories]]` with `name`, `remote`, `branch` in `agf-method/config.toml` (req-027, cap-administration) ✓ and `resolve.py --config` returns the same; « recherche "accessibilité" sans résultat » (cap-nfr) ✓ (no hit in `agf-method/company-knowledge/`); the « performance » hit is a code-review list in the front-end constraints ✓. No person's name in the capabilities, requirements or opportunities (`grep -rniE "philparis|<noms>"` → no hit). The only name-like string in the vault is the remote handle in `agf-method/config.toml`, which is the vault's own data.

## Coverage table

| Opportunity | Requirements | Capability of the requirements | `capabilities` field of the opportunity |
|---|---|---|---|
| opp-013 Lire le frontmatter en tags et pastilles | req-017 | cap-consultation | cap-consultation ✓ |
| opp-014 Artefacts reliés, graphe local | req-020, req-021, req-022 | cap-navigation | cap-consultation ✗ |
| opp-015 Graphe global | req-023 | cap-navigation | cap-consultation ✗ |
| opp-016 Historique et diff en ligne | req-024, req-025 | cap-historique | cap-consultation ✗ |
| opp-017 Journal des décisions | req-026 | cap-historique | `[]` ✗ |
| opp-018 Repositories liés | req-027 | cap-administration | `[]` ✗ |
| opp-019 Discuter avec le super agent | req-029 | cap-super-agent | `[]` ✗ |
| opp-020 Ouvrir un vault | req-015, req-016, req-018, req-019, req-028 | cap-consultation (4), cap-administration (1) | cap-consultation ~ |

All eight are cited (`links.py overview` lists opp-013 to opp-020 as promoted). Not covered by any requirement: the overview (finding 1), the configuration of vaults (finding 2), the connection (cap-acces q4), and the non-functional qualities (cap-nfr q3, q4).

## Gaps of the walking skeleton (open a vault, list, read one artefact with frontmatter, links and history)

| Step | Expressed by | Gap |
|---|---|---|
| Open a vault | req-028 | No « configurer / désigner un vault » requirement (cap-administration q4); « not a vault » and « local path or remote » cases; the cap-acces « arrivée sur un vault » is unowned |
| See what exists, is in progress, is planned | — | Overview counts and status filter: no requirement (finding 1) |
| List artefacts | req-015, req-019 | Order undefined (16); no filter by type or status (excluded by Hors périmètre, needed by the overview); no path for an unreadable file |
| Open one artefact | req-016 | Living documents without ID (8) |
| Frontmatter | req-017 | Unrenderable frontmatter, unknown status, scalar fields (7); ac3 invalid status (6) |
| Body | req-018 | No empty body or broken markdown criterion (minor) |
| Links | req-020, req-021, req-022 | How the link fields are known and read (no script returns outgoing links, see feedback); dangling link in the graph (17); double rendering (13) |
| History | req-024, req-025 | Vault not in git, renamed file (9); frontmatter in the diff, first version, how versions are picked (11); author wording (10) |
| Error states | req-016 ac2, req-020 ac3, req-028 ac3 | No general « vault unreadable midway » or « script failure » criterion; the PRD says reading goes through scripts, so a script exit code 1 or 2 has no visible behaviour |

## Script outputs

`uv run agf-method/scripts/check.py` (whole vault, 82 files checked; 13 warnings, 0 errors, none in the seven capabilities or the 15 requirements):

```
{"findings": [{"rule": "size", "severity": "warning", "file": "product-knowledge/ARCHITECTURE.md", "line": null, "message": "360 lignes, au-dessus des 300 lignes que doit viser un architecture", "fix": "resserrer le document"},
 {"rule": "glossary-avoid", "severity": "warning", "file": "product-knowledge/DESIGN.md", "line": 123, "message": "mot à éviter selon le product glossary : « assistant »", "fix": "employer le terme du glossaire"},
 {"rule": "glossary-avoid", "severity": "warning", "file": "product-knowledge/EXPERIENCE.md", "line": 36, ...},
 {... EXPERIENCE.md lines 91, 135, 136, 137, 138, 217, 218 — same message ...},
 {"rule": "glossary-avoid", "severity": "warning", "file": "product-knowledge/journeys/jrn-005-raccorder-un-nouveau-projet-a-la-plateforme.md", "line": 28, ...},
 {... jrn-005 lines 51, 55 — same message ...}],
 "counts": {"error": 0, "warning": 13, "info": 0}, "checked": 82}
```

(The elided entries have the same rule, severity and message as the full one above them.) The « assistant » warnings come from the new glossary term « Super agent », which lists « assistant » under « À éviter »: DESIGN, EXPERIENCE and jrn-005 still carry the old direction (journeys jrn-001 to jrn-006 are `draft`, not retired; see feedback).

`uv run agf-method/scripts/links.py overview`:

```
{"counts": {"architecture": {"draft": 1}, "capability": {"active": 4, "draft": 3, "retired": 5}, "design": {"draft": 1}, "experience": {"draft": 1}, "feature": {"dropped": 4}, "journey": {"draft": 6}, "opportunity": {"dropped": 12, "new": 8}, "prd": {"draft": 1}, "product-glossary": {"active": 1}, "requirement": {"proposed": 15, "retired": 14}, "story": {"dropped": 6}},
 "blocking_questions": [{"artefact": "design", "id": "design#q1", "file": "product-knowledge/DESIGN.md", "line": 171, "text": "Le design system de l'entreprise (Propulsion 8.1.0, déclaré obligatoire pour toute UI dans ck:6-developpement-frontend-angular@7599d1c) n'est pas utilisé : ... Le produit relève-t-il de ce standard ? Si oui, quelle exception acter, avec sa raison et une date de revue, ou quelle migration prévoir ?"}],
 "validated_features": [], "ready_features": [], "promoted_opportunities": ["opp-013", "opp-014", "opp-015", "opp-016", "opp-017", "opp-018", "opp-019", "opp-020"], "tickets_to_start": []}
```

Reading: 4 `active` + 3 `draft` capabilities (the seven reviewed) and 5 `retired`; 15 `proposed` requirements; 8 `new` opportunities, all promoted; no `validated` or `ready` feature (the next step is `agf-feature`). `design#q1` is a blocking question still `open`; PRD d6 says the exception answers it and the UX Designer confirms.

Contracts consulted: `links.py --help` (commands `incoming`, `resolve`, `criteria`, `overview`, `requirements`, `testids`, `index`; « Les liens ne sont stockés que du côté qui dépend »); `vault_git.py --help` (`status`, `save`, `init` only); `resolve.py --config` (returns `mode`, `repositories` with `name`, `remote`, `branch`, `vault_root`, `code_roots`, `problems`).

## Feedback bullets

- 2026-10-20 · - · method — no script reads the git history of a file, so cap-historique q1 and req-024 depend on a script that does not exist (`vault_git.py` lists `status`, `save`, `init` only) — `uv run agf-method/scripts/vault_git.py --help` — add a `history <path>` and a `diff <path> <rev> <rev>` command to `vault_git.py`, or open the gap in the umbrella's inbox as decision 3 of the cadrage asks
- 2026-10-20 · ? · method — no script returns the outgoing links of an artefact or the list of link fields, only `incoming` and `resolve`, so a product reading links by the scripts must parse the frontmatter itself — `uv run agf-method/scripts/links.py --help` (cap-navigation, req-020) — add an `outgoing <id>` command that gives the link fields and the resolved titles and statuses
- 2026-10-20 · ? · method — `links.py resolve <id>#<entrée>` already returns a history entry's file and line, which suits req-026, but the requirement's source note cites only `conventions.md` — `req-026…md:62`, `links.py --help` — let `agf-capability` name the script contract it leans on, as it did for `links.py incoming` in req-021
- 2026-10-20 · - · method — after a recut, the opportunities keep the old `capabilities` links (opp-014 to opp-016 and opp-020 to cap-consultation, opp-017 to opp-019 empty) while their requirements are in other capabilities — `product-knowledge/opportunities/opp-014…md:6-9` against `req-020…md:9-11` — let the capability skill report the opportunities to re-point, or have `check.py` flag an opportunity whose requirements are all in another capability
- 2026-10-20 · - · method — a headless rewrite leaves a capability `active` although the checklist says `active` means « approved by an analyst » — `cap-consultation/capability.md:5` and `.github/skills/agf-capability/artefacts/capability/checklist.md` (Gates) — have the skill reset a rewritten shell to `draft`, or record the analyst's approval in a decision
- 2026-10-20 · - · method — the requirements invent state words (« close », a feature `active`) that the statuses table of `agf-method/glossary.md` does not have — `req-026…md:47`, `req-017…md:45` — add to the requirement checklist a line « every status or state named in a criterion exists for that type », and have `check.py` test status values named in Gherkin
- 2026-10-20 · + · method — the headless `agf-capability` run kept to the EARS shape, wrote a failure or empty path for most requirements, used `[observé]` only with a `--help` output that exists, and put the open questions in the capabilities with a role as the owner — `product-knowledge/capabilities/cap-historique/`, `req-024…md:53` — keep this pattern
- 2026-10-20 · ? · factory — stale artefacts of the old direction survive next to the new ones: six `draft` journeys (jrn-005 « raccorder un nouveau projet »), the 360-line ARCHITECTURE, DESIGN and EXPERIENCE with « assistant » — `uv run agf-method/scripts/check.py` (13 warnings) and `links.py overview` — plan the recut of the journeys, design and experience (`agf-journey`, `agf-ux`, `agf-architect`) before the features are written
