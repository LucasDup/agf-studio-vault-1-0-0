# Changelog

All notable changes to agf-method, generated from the Conventional Commits by `agf-loop changelog`.
The format follows Keep a Changelog, and versions follow semantic versioning.

## [1.0.0] - 2026-11-20

A fresh start: agf-method ships as the Copilot CLI plugin `bpi-agf-method`, with an offline zip of the same tree, its skills check the plugin's version at their start, a vault is external only, and no 0.x vault is updated (every artefact type restarts at `template_version` 1); the gates of every artefact type are decided by script wherever a rule exists, the templates were reviewed for their text and length, the PRD carries the roadmap and the capability map, sources become digests in the inbox, and the routing test and a golden-path replay ran for the release.

### Added

- **artefacts**: restart every type at template_version 1
- **package**: ship no migration and no nouveautés section before 1.0.0
- **setup**: refuse to update a 0.x vault to 1.0.0 or later
- **inbox**: digests in inbox/digests/, digest-missing rule (G-303)
- **prd**: decide the active gate by script, no north-star line (G-313)
- **outcome**: decide the active and retired gates by script (G-314)
- **glossary**: no gate, check warns on its six rules (G-315)
- **templates**: group A templates and examples follow G-324 (G-324)
- **opportunity**: decide gates by script, drop Disposition (G-316)
- **opportunity**: template, example and skill follow G-324 (G-316)
- **capability**: gates, template and skill follow G-317 and G-324
- **links**: a capability is described once each line is covered (G-318)
- **requirement**: gate proposed and retired by script, take questions
- **requirement**: Gherkin Soit, read the statement from Énoncé
- **links**: coverage words, and the help for testers
- **requirement**: activate existing behaviour on a verified provenance
- **journey**: decide the journey's gates by script (G-319, G-324 C)
- **screen**: shared components as one screen, no prototype (G-287)
- **experience**: design and experience follow G-319 and G-324 C
- **help**: the UX examples follow their templates, the help follows
- **check**: report replaced adrs and unknown ids in more places
- **architecture**: gate versions and roles, drop ci from repositories
- **adr**: move accepted_on, decided_by, review_before to frontmatter
- **architecture**: apply G-324 group D text and G-280's cross-reference
- **transition**: feature gates by script, requirements active at done
- **links**: set-features refuses an active requirement, lists uncovered
- **tickets**: script-decided gates for the spike and the bug (G-323)
- **tickets**: tickets next lists draft and on-hold tickets (G-254)
- **transition**: decide a story's ready gates by script (G-323)
- **story**: template, example and checklist follow G-324, G-298, G-102
- **cli**: one --vault option on every command's top parser (G-237)
- **check**: frontmatter keys and order read from the template (G-240)
- **check**: section order, empty sections and table columns (G-240)
- **check**: the design's component rows carry cp<n> IDs (G-240)
- **links**: roadmap lines by horizon and two check rules (G-325)
- **links**: PRD capability map, D121 and its help page (G-326)
- **links**: the experience side delivered, by step and screen (G-320)
- **links**: the recipe's progress view (G-302)
- **release-check**: check a 0.x update as refused from 1.0.0
- **routing**: report and count the work done after a skill started
- **check**: cut digests by source section, check citations
- **skills**: one next step, visible approvals, close before next
- **skills**: hard rules at the top of feature, review, capability
- **package**: add the plugin manifest and the user README
- **tools**: add release_tree, the plugin release branch builder
- **package**: the wheel carries the shipped skills and reads them
- **setup**: ship no skill into the vault, Copilot loads the plugin
- **tools**: headless and acceptance load the plugin's skills
- **memlog**: init reports the open sessions, skills close them first
- **skills**: D124, one next step and what follows, declared tag
- **check**: report an empty Outcomes table as an information
- **transition**: decide the edge-case review gate by script
- **vault-git**: refuse a Conventional Commits message
- **resolve**: report the plugin, command and vault versions
- **skills**: stop on a version mismatch at activation
- **setup**: status reports the three versions
- **skills**: no model advice, two named working modes, check results
- **glossary**: D125 spoken type names in what an agent says
- **skills**: no step codes or skill IDs shown, glossary approved
- **resolve**: report the open sessions, so any skill closes them first
- **tools**: the release tool writes the offline zip
- **tools**: the release check checks the tree and the zip
- **tools**: release check runs the installers' offline command
- **setup**: agf-setup installs the command from its plugin folder
- **resolve**: the version check takes the plugin's version
- **release**: the skills pass the plugin's version, written at release
- **release**: the release check finds a version placeholder left
- **release**: push the plugin tag under its own name (D126)
- **release**: agf-method is its own plugin marketplace (D127)

### Fixed

- **setup**: status compares the distribution with the vault (G-271)
- **check**: read the interface table's three parser cases right
- **transition**: read the readiness snapshot at its decision's commit
- **layers**: the command-line contract checks sibling modules (G-334)
- **headless**: prepare the vault with git maintenance off (G-333)
- **transition**: a confirmation record or a verdict is no reason
- **links**: criteria returns the story's frozen copy
- **transition**: elided afin, routes that apply, placeholder line
- **skills**: scan templates, examples and gates; use glossary words
- **fixtures**: bring the golden-path vaults to the 1.0 shapes
- **acceptance**: read the journey Requirements cell by its header
- **vault**: only the transition's confirmation records are not a reason
- **hooks**: the API on with no URL is a config error, not a curl call
- **release-check**: install the 0.x vault the way 0.x takes it
- **release-check**: a failed install of the earlier release fails
- **skills**: every skill cites a digest's source-section anchor
- **entries**: today() honours AGF_METHOD_TODAY, as check and links do
- **tools**: the release wheel and check follow the plugin skills
- **check**: run python -m subprocesses with -P, off the vault's path
- **skills**: open sessions line avoids the promotion audit phrase
- **package**: the plugin's description uses the spoken names
- **setup**: reading the supervisor comes first in the block

### Changed

- **delivery**: G-327 planned (1.0.0 wave 1a)
- **delivery**: G-303, G-307 and G-327's second plan are planned
- **knowledge**: record D117, the 1.0.0 compatibility policy
- **glossary**: rename type product-glossary to glossary (G-327)
- **glossary**: ship the method glossary as method-terms.md (G-327)
- **tests**: format the lines the glossary renames shortened
- **decisions**: record D118, sources as inbox digests (G-303)
- **inbox**: remove the source type and inbox promote (G-303)
- **setup**: record D119, external mode only (G-307)
- **setup**: remove embedded mode from code and skills (G-307)
- **setup**: drop the 0.x-only setup steps (G-307)
- **cli**: read the version in vault.py so setup stops importing cli
- **french**: drop « le mode embedded » from the English-terms example
- **flows**: external mode only in flows, capabilities and golden path
- **delivery**: 1.0.0 wave 1 items done, G-333 and G-334 opened
- **delivery**: G-313, G-314 and G-315 planned (1.0.0 wave 2, group A)
- **help**: outcome help page and PRD skill rules (G-324)
- **delivery**: G-313, G-314 and G-315 done (1.0.0 wave 2, group A)
- **delivery**: G-316, G-317 and G-318 planned (1.0.0 wave 2, B1)
- **delivery**: G-316 and G-318 done (1.0.0 wave 2, B1)
- **delivery**: G-055 planned, G-317's second plan (1.0.0 wave 2, B2)
- **requirement**: activation asks no review line since G-317
- **delivery**: G-317, G-062 and G-055 done (1.0.0 wave 2, B2)
- **delivery**: G-319 and G-287 planned (1.0.0 wave 2, group C)
- **delivery**: G-319 and G-287 done (1.0.0 wave 2, group C)
- **delivery**: G-321 and G-281 items planned (1.0.0 wave 2, D1)
- **delivery**: the D2 plan joins G-321's and G-281's items
- **delivery**: group D's items done (1.0.0 wave 2)
- **delivery**: G-322's item planned (1.0.0 wave 2, group E)
- **feature**: follow G-324 group E, G-113 and G-130 lines
- **transition**: a done write needs an active requirement
- **delivery**: G-322's item done (1.0.0 wave 2, group E)
- **delivery**: G-323's item planned (1.0.0 wave 2, F2)
- **tickets**: the spike loses its role field (G-323)
- **tickets**: spike and bug text follow G-324's group F decisions
- **delivery**: G-298 amended, a story keeps a frozen criteria copy
- **delivery**: the F1 plan joins G-323's item
- **links**: a story's criteria copy is never read as a criterion
- **skills**: one verdict scale, and a role receives its story (G-045)
- **delivery**: G-323's item done (1.0.0 wave 2, group F)
- **delivery**: G-333 and G-334 planned (1.0.0 wave 2)
- **delivery**: G-333 and G-334 done (1.0.0 wave 2)
- **delivery**: G-237 planned, one --vault option (1.0.0 wave 2)
- **cli**: every caller passes --vault (G-237)
- **delivery**: G-237 done (1.0.0 wave 2)
- **delivery**: G-240 planned, structural rules first (1.0.0 wave 2)
- **delivery**: G-240's second plan
- **artefacts**: checklists hold judgement only (G-240)
- **delivery**: G-240 and G-324 done, wave 2 closed (1.0.0)
- **delivery**: wave 3 items planned in two lanes (1.0.0)
- **w2**: build the Étant donné absence check from two parts
- **help**: one focus per session and the two tracks (G-310, G-312)
- **help**: the recipe, each step's done, the next step offered (G-302)
- **skills**: the agent asks only what is missing (G-301)
- **skills**: taking over documents keeps their rationale (G-056)
- **help**: the architecture section is Stack technique
- **help**: K2 done is the PRD and its outcomes active (G-302)
- **contracts**: samples for the roadmap, delivered and progress models
- **delivery**: wave 3 items done, G-301 and G-056 await replays
- **check**: adr-dates, and remove the one-file architecture
- **skills**: D120 coherent, north star recommended, wave 3 views
- **delivery**: REQ-03.9's offline part planned (1.0.0 wave 4)
- **hooks**: no usage record carries the user's text
- **delivery**: the release check follows D117, planned
- **release-check**: say the update step follows D117 from 1.0.0
- **delivery**: the real 0.x refusal fix, planned
- **release-check**: the refusal holds for v0.4.0 and v0.16.0
- **delivery**: REQ-03.9's telemetry API moved to 1.1.0
- **delivery**: G-329's routing report, planned
- **knowledge**: D122, the plugin and its release branch
- **routing**: the stubs tell the agent to stop and write nothing
- **delivery**: session 1's evidence and G-335 to G-337
- **knowledge**: D122 settles the plugin's layout and tag
- **delivery**: session 1's fixes, planned
- **skills**: follow the one-step onboarding and digest anchors
- **delivery**: REQ-01.14's plugin layout and release tool, planned
- **package**: move the skills to package/skills
- **delivery**: REQ-01.14's skills from the plugin, planned
- **knowledge**: D123, an offline zip of the release tree
- **delivery**: G-338, the artefact types on one page, in 1.0.1
- **delivery**: the scripted replay's evidence on five gaps
- **knowledge**: D124, agf-feature writes its proposed requirements
- **delivery**: the replay's remaining fixes, planned
- **delivery**: replay 2's evidence, G-056 closed, G-339 opened
- **delivery**: G-339 and replay 2's fixes, planned
- **skills**: one onboarding next step, who decided a proposal
- **delivery**: file the pin lookup that depends on the cwd
- **delivery**: file the check that imports code from the vault
- **delivery**: date the second entry the day it was found
- **delivery**: pin lookups run per occurrence, entry fields
- **delivery**: agf-studio's two check entries become G-340, G-341
- **delivery**: G-340, planned
- **knowledge**: D125, French type names in what an agent says
- **knowledge**: a blank line before the open questions
- **delivery**: REQ-01.13's version check, planned
- **delivery**: G-340 closed
- **delivery**: the interactive session's fixes, planned
- **cli**: versions is a library module, not a command
- **tests**: format the recipe test
- **delivery**: REQ-01.14's offline zip and docs, planned
- **package**: install and update agf-method as a plugin
- the release recipe and what 1.0.0 ships as a plugin
- **delivery**: REQ-01.14's offline command and setup install, planned
- **delivery**: REQ-01.13 done, G-339 closed
- **delivery**: session 2's evidence; G-301, G-335, G-337 closed
- **delivery**: the version check without an outside path, planned
- **routing**: the 1.0.0 run, its fix measured, and its triage
- **delivery**: the 1.0.0 gate's routing and replay triaged
- **readme**: keep the 0.x history under the 1.0.0 notes
- **release**: 1.0.0 release log
- **delivery**: the Windows run moves to 1.0.1, the plugin test
- **decisions**: record D126, the release branch in agf-method
- **gaps**: record G-345, the install help's marketplace

## [0.16.1] - 2026-11-17

A reviewer verdict that drops lines of another story no longer makes the transition explain a refusal with no line, and `check` refuses a malformed `AGF_METHOD_TODAY`; the build leftovers are cleaned up (every `noqa` has its reason, the release-check test reuses the cached wheels); no artefact contract changes, no migration.

### Fixed

- **transition**: no refusal finding without a line of its own
- **check**: refuse a malformed AGF_METHOD_TODAY

### Changed

- **delivery**: scope 0.16.1, the build leftovers cleaned up
- **delivery**: 0.16.1 items planned
- give every noqa its reason, define a constant before use
- reuse cached runtime wheels in the release-check test
- **delivery**: the 0.16.1 backlog items are done

## [0.16.0] - 2026-11-17

The consistency check signals a review date that has passed, an entry citing an ID that does not exist or an inbox file is refused before anything is written, a done spike no longer activates a requirement, a reviewer verdict that confirms nothing says why, the breakdown moves a question that one story settles, and a review reports a fact that an open question elsewhere still asks; `ruff check` and the layer contracts run in the quality command; no artefact contract changes, no migration.

### Added

- **links**: list the open questions of the whole vault
- **review**: report a fact that an open question elsewhere still asks
- **check**: report entries past their review date
- **check**: report accepted adrs past their review date
- **breakdown**: move a feature question that one story settles

### Fixed

- **skills**: pass --by when answering or moving a question
- **transition**: explain a reviewer verdict that confirms nothing
- **transition**: only stories and bugs activate a requirement
- **entries**: return the history file a replacement writes
- **entries**: check links and evidence before writing an entry

### Changed

- **delivery**: 0.16.0 items planned
- **src**: close the ruff findings of the package
- **skills**: close the ruff findings of the skills' scripts
- **tools**: close the ruff findings of validate_skills
- **tools**: close the ruff findings of the other tools
- **tests**: close the ruff findings of the method's tests
- **tests**: close the ruff findings of the other tests
- **quality**: run ruff check in the quality command
- **quality**: enforce the layer contracts with import-linter
- **check**: pin the date where a vault must stay silent
- **delivery**: the 0.16.0 backlog items are done

## [0.15.0] - 2026-11-16

The supervisor reads and no longer writes, opens a conversation without a network call, and no longer takes a vault with artefacts for an empty one; the origin tags and the bringing in of a colleague's work are documented, delivered coverage counts only explicit citations, a contradicted line is never confirmed by a passing verdict, `rename` fixes the first heading, and the usage hooks run on macOS's Bash 3.2; no artefact contract changes, no migration.

### Added

- **hooks**: record Copilot CLI model calls, checkpoints, skill turns
- **logs**: usage prints consumption per session, skill and agent
- **codegraph**: command skeleton, codegraph extra and contracts
- **codegraph**: build, key and atomic publish of the code index
- **codegraph**: status and query, freshness checked before use
- **install**: codegraph extra in the installers; codegraph documented
- **breakdown**: read the code index first, fall back to Copilot (REQ-08.1)
- **architecture**: read the code index first at step 7 (REQ-07.5)
- **codegraph**: stop Graphify after a timeout and fail the build
- **agf-onboarding**: read the code index before an existing product's code
- **codegraph**: extract the contracts of a repository export
- **codegraph**: publish contracts.json, count it in report and status
- **codegraph**: join the contracts across declared repositories
- **codegraph**: add links and query --contract over the join
- **skills**: read the codegraph links as candidates
- **routing**: name each case's start vault and attached file
- **routing**: run each case on its fixture's vault, reset after it
- **routing**: trust the vault per session, attach files by mention
- **routing**: leave a case that needs a conversation out of the run
- **agents**: start the owner's skill at once, answer on content only
- **skills**: add three triggers to the prd and feature descriptions
- **check**: report a first heading that disagrees with the title
- **setup**: a version-only status for the supervisor's opening check

### Fixed

- **hooks**: skill turn is the current turn; one jq pass per CLI record set
- **logs**: usage ties go to the last skill; units, agents hardening
- **setup**: declare the optional exclude list of a repository entry
- **agf-breakdown**: a stale index is queried, not a fallback case
- **codegraph**: type the lock refusal, answer JSON when git is missing
- **agf-architecture**: the index findings decide which files are read
- **codegraph**: list a parser's own failure as unparsed, not a crash
- **codegraph**: kill Graphify's whole process group on timeout
- **codegraph**: a reported topic name may differ across releases too
- **codegraph**: stop calling an unresolved literal topic a placeholder
- **codegraph**: skip tsconfig files and Helm templates in contracts
- **routing**: reset a vault to its start ref, replace a spoiled one
- **routing**: check a conversation row's attached cell, fix two notes
- **transition**: count only explicit criterion citations as coverage
- **transition**: a contradicted line blocks the reviewer's confirmation
- **entries**: say what answer --decision and alternatives accept
- **hooks**: run the usage hooks on macOS Bash 3.2
- **ids**: rename rewrites the first heading
- **release**: the report before the nouveautés, answers kept
- **setup**: report a vault that already holds artefacts
- **agents**: the supervisor runs only read-only commands

### Changed

- REQ-03.8 done, record types and logs usage described
- REQ-03.8 keeps Shipped in, backlog check requires it
- **delivery**: REQ-03.8 is done in the 1.0.0 backlog
- D116, the code graph ships as agf-method codegraph with an optional extra
- **breakdown**: name agf-breakdown as the code graph consumer (REQ-15.1)
- the code graph index ships, layout and backlog say so (REQ-15.1-3)
- **code-graph**: name agf-architecture as the second consumer
- **delivery**: the breakdown consumer of the code graph is merged
- **hooks**: sync the late-skill turn test on the hook's poll
- **codegraph**: name agf-onboarding as the third consumer
- **codegraph**: the cache holds four files, contracts.json included
- close REQ-15.7, the contracts and the join shipped
- **codegraph**: ask each clone once for the commits it holds
- **delivery**: the last code graph plan of 1.0.0 is merged
- **routing**: run the shipped agents, the fixture keeps the stub skills
- **routing**: say which agents the first run measured
- **routing**: record the first full routing run in Copilot CLI
- **routing**: triage the first full routing run, update G-002, G-003
- **routing**: R34 accepts the supervisor or the onboarding
- **delivery**: G-002, G-003 after the fixture fix, close G-239
- **routing**: record the second full routing run in Copilot CLI
- **routing**: triage the second full run, update G-002, G-003
- **delivery**: file two findings of the second full routing run
- **scripts**: keep one owner for the three input forms
- **release**: one table for the selection of earlier releases
- **scripts**: delete four tests that a twin already proves
- **routing**: drop the repeated and count-pinning tests
- **scripts**: fold a setup twin and unhost a skip
- **brainstorming**: drop four tests the parity file or nothing needs
- **installer**: drop the Windows text pins and the zip repeats
- **memlog**: overlap the appends so a lost one fails
- **release-check**: keep the good half of the slow test, drop dead branch
- **entries**: two coexisting verdicts, the last is in force
- **tests**: remove the integration marker no test carries
- **skills**: drop the wording pins on skill rules
- **headless**: drop the wording pins and two duplicate tests
- **templates**: one generic version check, drop prose pins
- **templates**: restore the structure and rule tests deleted
- **release**: check how the package archive is extracted
- plans, coordination and reviews live under .agents/
- **delivery**: triage the inbox of 2026-11-13
- **delivery**: G-305 keeps the five origin tags and documents them
- **delivery**: scope 0.15.0 and 1.0.0, every gap reviewed for 1.0.0
- **delivery**: review gap batch 1, embedded mode to retire (G-307)
- **delivery**: review gap batch 2
- **delivery**: add G-308, a light opening check for the supervisor
- **delivery**: review gap batch 3
- **delivery**: review gap batch 4
- **delivery**: review gap batch 5, the artefact review grouped by theme
- **delivery**: artefact review theme 1, parts 1 to 4
- **delivery**: artefact review theme 1, sources as inbox digests
- **delivery**: the vault recipe step by step in G-302
- **delivery**: artefact review theme 2, product direction
- **delivery**: artefact review theme 2 done, K2 and K6 required
- **delivery**: artefact review theme 3, opportunity
- **delivery**: artefact review theme 4, capabilities
- **delivery**: artefact review theme 5, experience
- **delivery**: artefact review theme 6, architecture
- **delivery**: artefact review theme 7, feature
- **delivery**: G-057 kept for 1.0.0 after its measurement
- **delivery**: artefact review theme 8, tickets
- **delivery**: close G-304, every type's fields reviewed in its theme
- **delivery**: G-323 names the bug severities the type lists, P0 to P3
- **delivery**: G-273 for 1.0.0, the Next horizon empty
- **delivery**: open G-324, the template review
- **delivery**: G-324's shared template rules
- **delivery**: open G-325, the roadmap in the PRD
- **delivery**: open G-326, the capability map in the PRD
- **delivery**: open G-327, a fresh 1.0.0
- **delivery**: G-324, template group A decided
- **delivery**: G-324, the opportunity template decided
- **delivery**: G-324, the capability template decided
- **delivery**: G-324, the requirement template decided
- **delivery**: open G-328, a navigable knowledge graph, for later
- **delivery**: G-324, template group C decided
- **delivery**: G-324, template group D decided
- **delivery**: G-324, the feature template decided
- **delivery**: G-324, the story template decided; G-298 amended
- **delivery**: G-324, template group F decided, review complete
- **delivery**: drop G-273
- **delivery**: scope 0.16.0, the safety net before 1.0.0
- **delivery**: 0.15.0 items planned
- **transition**: a criterion named only in prose counts as covered
- **transition**: a passing verdict confirms a contradicted line
- **review**: a verdict never confirms a contradicted line
- **conventions**: an example and a rule for each origin tag
- **help**: a page on the origin tags and the starting statuses
- **help**: bring in a colleague's work after the merge
- four stale lines corrected
- **agents**: the hook tests run on macOS Bash 3.2
- **routing**: fail a read-only case whose session wrote to the vault
- **routing**: R14, R106 and R31 measured after the supervisor's fix
- **delivery**: the 0.15.0 backlog items are done

## [0.14.0] - 2026-11-09

The method lightened after the 0.13.0 review: a light capture path for an opportunity, a size guard measured in words of prose, a check that stops warning on recorded entries and on nested guillemets, and a setup that refuses a package whose code is ahead of its manifest; no artefact contract changes, no migration.

### Added

- **opportunity**: a light Capture rapide path (G-294)
- **check**: glossary-avoid skips recorded decisions and questions (G-296)
- **check**: count the size guard in words, entries apart (G-295)

### Fixed

- **vault**: a cited title holds one inner pair of guillemets (G-267)

### Changed

- **delivery**: open 0.14.0, the method lightened after the review (G-294..G-297, G-267)
- **opportunity**: name the light capture path in the map and help
- **release**: the manifest is never below the highest migration
- **migrate**: close the op list, drop the unused mkdir kind
- **knowledge**: the size cap in words in checklists and templates
- **delivery**: the 0.14.0 backlog items are done, G-297 as built
- **release**: 0.14.0 release log

## [0.13.0] - 2026-11-09

The product artefacts are reworked: the KPI becomes the outcome, the opportunity carries its discovery, the PRD holds its strategy and targets, a feature may deliver an opportunity, the architecture's interfaces become a map of the exchanges with other applications and the glossary holds the conceptual model; breaking, with a migration of existing vaults.

### Added

- **artefacts**: the outcome type replaces the kpi (G-288)
- **scripts**: the scripts read outcomes instead of kpis (G-288)
- **migrate**: 0.13.0 turns a vault's KPIs into outcomes (G-288)
- **opportunity**: validated status, horizon field, discovery sections
- **opportunity**: horizon check, committed and delivered computed
- **migrate**: 0.13.0 turns parked into exploring, horizon later
- **interfaces**: the scripts read the five columns and the Spec cell
- **interfaces**: links interactions and the granularity warning
- **migrate**: 0.13.0 renames the Interfaces columns and joins Spec
- **glossary**: optional Modèle conceptuel section, template v5
- **check**: warn glossary-entity for a model entity that is no term
- **migrations**: 0.13.0 raises a version-4 glossary to 5
- **vault**: read a block list of mappings and the out key of outcomes
- **opportunity**: outcomes entries with a delta, template version 5
- **migrate**: list-to-entries turns outcomes into entries in 0.13.0
- **check**: a per-route interface citation resolves to its row
- **feature**: add opportunity, budget_days and Solution at v8
- **transition**: gate ready on a validated opportunity and a budget
- **migrations**: give features opportunity, budget and Solution
- **prd**: Stratégie, Outcomes and Obligations at template version 4
- **check**: warn when the PRD's Outcomes table and the outcomes differ
- **links**: roadmap prints the targets and the opportunities by horizon
- **migrations**: raise a version-3 PRD to 4 and name the hand steps

### Fixed

- **migrate**: outcome-from-kpi stops when the PRD is missing (G-288)
- **migrate**: type the frontmatter lines of add-frontmatter
- **interfaces**: a Spec cell without a version keeps a stable form
- **check**: read model entities that start with a lowercase o
- **acceptance**: ids_in reads the out key of outcomes entries
- **vault**: one link-shape test for check and transition
- **migrations**: a provided Interfaces row gets — as other app
- **migrations**: a migrated active kpi is a draft outcome to define
- **transition**: append the Disposition line after the text there
- review round on Disposition, interface specs and reshape notes
- **check**: prd-outcome-indicator names a cell with no version
- **release-check**: update from each tag with that tag's fixtures
- **release-check**: the update matrix starts at 0.4.0

### Changed

- **loop**: pin agf-loop at the umbrella's 96d3937
- **release-check**: the git helper disables tag signing too
- fix stale statements, dead ADR links and a stray heading
- **delivery**: open G-292 and G-293 in 0.13.0, the interfaces map and the conceptual model, with D113
- **migrations**: open 0.13.0.toml with one region per gap of the release
- **outcome**: artefacts, skills, help and fixtures speak of outcomes
- **scripts**: the 0.13.0 op kinds and the outcome-measurement code
- **opportunity**: skills, help, fixtures, spec follow validated
- **d114**: add the evidence line to the opportunity decision
- **architecture**: the Interfaces table has five columns at template 8
- **spec**: REQ-07.29 and REQ-07.17 describe the map of exchanges
- **glossary**: name the conceptual model in skill, help and spec
- **delivery**: G-288, G-289, G-292 and G-293 are built in 0.13.0
- run CLI tests in-process, one subprocess per module entry
- build the installed and updated vaults once per module
- run the acceptance scenarios in-process in test_acceptance
- one parametrised test per cross-module CLI behaviour
- align the markers with the working loop, add a fast release twin
- run resolve and catalogue in-process, one subprocess each
- keep the module-scoped legacy build quiet about the tools
- **migrations**: open the G-290 and G-291 regions of 0.13.0.toml
- stop naming parked, KPI and shifted gates; French migration notes
- **feature**: record D115, an opportunity may lead to a feature
- **feature**: fix opp-<nnn> shape, align never-a-feature lines
- name the PRD strategy, the table's roles and links roadmap
- the PRD template is at version 4
- **delivery**: G-290 and G-291 are done in the 0.13.0 backlog
- **diagrams**: draw the 0.13.0 artefact model
- **release**: 0.13.0 release log

## [0.12.0] - 2026-10-30

A screenshot, export or PDF dropped in the inbox's captures folder reaches a factory run, a story can say which data the stack does not produce yet, and the repository moves to Python 3.14 with typed command answers and offline wheels.

### Added

- **contracts**: the command answers and the headless result as models
- **schema**: generate every schema from the models, checked by quality
- **inbox**: commit inbox/captures under a 5 MB rule, save .gitignore (G-233, G-236)
- **story**: a fixtures field; own criteria read with text after the ID (G-234, G-235)

### Changed

- **ruff**: pin agf-loop b1da9ff, adopt the factory's ruff.toml
- require Python 3.14
- apply ruff's safe fixes and format (partial, 560 findings remain)
- **ty**: pin ty 0.0.94 and commit the type baseline
- **delivery**: G-228, the pure domain behind one adapter (D41)
- **ruff**: re-pin agf-loop 77e8047, ruff.toml excludes Markdown
- **quality**: type check, lock check and skeleton check in the command
- run the quality stage on a python314 agent
- **delivery**: G-229, ruff check not yet in the quality command
- **delivery**: record the colleague team's SDD plugin as a reference clone
- **deps**: pydantic as a runtime dependency (D43)
- **contracts**: the commands answer through the models
- **contracts**: scripts.md, G-230 and the roadmap line
- **headless**: validate structured results through HeadlessResult
- **distribution**: bundle locked wheels for offline installation
- **distribution**: define the offline wheel directory contract
- **gaps**: close G-230 with its commits
- **install**: the installers try the document readers, then install offline
- **delivery**: G-233 to G-236, inbox captures, story fixtures, parsers
- **inbox**: name inbox/captures in the inbox skill and the vault readme
- **delivery**: open the 0.12.0 release, G-233 to G-236 target it

## [0.11.2] - 2026-10-28

The installers install the document readers of `agf-method convert` with the command, and a machine without them is told so.

### Fixed

- **installer**: install the wheel with its convert extra, fall back to the offline core (G-229)
- **convert**: say the document readers are not installed, install them in the headless image (G-229)

### Changed

- **delivery**: open the 0.11.2 release, G-229 targets it
- **convert**: the readers come with the command, tell the user when they are missing (G-229)

## [0.11.1] - 2026-10-28

The setup pre-configures the vault's VS Code settings, completing a team's own file without changing its values, and the artefacts' statuses and links are explained in the help.

### Added

- **setup**: create .vscode/settings.json when the vault has none (G-195)
- **setup**: ship chat.editing.autoAcceptDelay in the vault settings and document it (G-195)
- **setup**: auto-accept the agent's edits after 0.1 s in the vault settings (G-195)
- **setup**: complete an existing .vscode/settings.json and keep the team's values (G-195)
- **setup**: the installation save commits .vscode/settings.json in external mode (G-195)

### Fixed

- **setup**: never overwrite or truncate a settings file that is not read cleanly (G-195)

### Changed

- **setup**: describe the .vscode/settings.json setup creates (G-195)
- **setup**: list the settings file in the capabilities and refresh G-195
- **help**: complete the artefact links diagram and explain the links
- **help**: explain the statuses of the need and of the specification artefacts
- **help**: explain the statuses of the design and of the delivery artefacts
- **help**: index the status and link pages, promoted is computed
- **help**: fix the status pages after review (tickets, features, links diagram)
- **package**: rewrite the latest nouveautes sections for functional profiles
- **setup**: tell the user about a skipped or completed settings file (G-195)
- **delivery**: open the 0.11.1 release, G-195 and G-228 target it
- **setup**: narrow two optional values the type checker flagged

## [0.11.0] - 2026-10-24

The method's scripts are one command, `agf-method`, installed on the machine from a wheel the zip carries, and the loop's tools are the package `agf-loop`.

### Added

- **cli**: add the agf-method command over the modules
- **cli**: add agf-method install, the installers run it

### Fixed

- **cli**: agf-method install --help prints its own usage line

### Changed

- **delivery**: open G-226, the loop's tools are a copy
- **loop**: install agf-loop from the umbrella, drop the copy
- **delivery**: close G-226, the loop is the package agf-loop
- **delivery**: open G-227, the scripts are a copy in each vault
- **package**: move the scripts into src/agf_method, keep their mains
- **package**: make the project a wheel, tests import agf_method
- **zip**: carry the wheel, install it, drop the old scripts
- **tools**: run validate_skills in the project env
- **tools**: resolve the skills' script paths to the package modules
- **tools**: the old script path resolves to a package module
- **package**: the scripts are the agf-method command (D37)
- **package**: ignore the wheel folder of an unzipped package
- **package**: call agf-method <command> from skills and agents
- **tools**: SCR-01 checks agf-method commands, drop the path bridge
- **package**: the skills call the command, close G-227
- **tools**: install the agf-method command in the headless image
- **package**: the vault readme names the command to promote
- **delivery**: open the 0.11.0 release, G-226 and G-227 target it
- **package**: name the command a command, not a script

## [0.10.1] - 2026-10-23

A consumed interface's spec, cited as `interfaces/<file>` in a feature, is a valid file.

### Fixed

- **check**: a consumed spec in interfaces/ is a valid Fichier (G-225)

### Changed

- **delivery**: open G-225, a consumed spec in interfaces/ is refused
- **check**: interfaces/<file> resolves in the spec folder (G-225)
- **help**: interfaces/<fichier> is resolved in the architecture's spec folder
- **delivery**: the 0.10.1 backlog is done

## [0.10.0] - 2026-10-23

The architecture lists its repositories in a table and its interfaces, provided and consumed, with specs.

### Added

- **migrate**: rename-heading, reshape-table and files-to-rows (D112)
- **vault**: read a spec's operations and an Interfaces table (D112)
- **architecture**: repositories are a table, the type is retired (D112)
- **architecture**: Contrats become Interfaces (D112)
- **check**: consumed specs and checked operation citations (D112)
- **migrate**: 0.10.0 folds repositories into rows and renames Contrats

### Fixed

- **migrate**: reshape-table keeps an unnamed column and notes it (D112)
- **migrate**: files-to-rows gives a retired repository no row (D112)
- **links**: interfaces prints a spec's place, not a resolved path (D112)
- **vault**: table readers split on unescaped pipes (D112)

### Changed

- **delivery**: G-224, backlog and roadmap of 0.10.0
- **method**: D112, interfaces and operations in the glossary
- **method**: help and conventions for interface citations
- **method**: REQ-07.29 and the old names of D112 swept
- **scripts**: the operation line scan has known false positives (D112)
- **delivery**: the 0.10.0 backlog is done

## [0.9.2] - 2026-10-23

A ticket's recorded decisions may name the ADRs they were made under.

### Fixed

- **check**: a ticket's decisions may name replaced ADRs (G-223)

### Changed

- **delivery**: plan 0.9.2, decisions may name replaced ADRs (G-223)
- **delivery**: the 0.9.2 backlog is done
- **check**: a citation after a ticket decision is an error (G-223)
- **check**: the help names G-223 and the decision exception

## [0.9.1] - 2026-10-22

A vault from 0.3.x updates to the current version.

### Added

- **migrate**: add-frontmatter by glob, set a value, list files (G-221)
- **migrations**: 0.9.1 updates a pre-0.4.0 vault's frontmatter (G-221)

### Fixed

- **release-check**: extractall's filter only where Python has it (G-220)
- **setup**: status names the briefing while versions pend (G-222)
- **release-check**: the update matrix leaves out the legacy fixture

### Changed

- **delivery**: G-220, the test set on Linux and its redundant tests
- **check**: the outside-the-vault path is a sibling, not /tmp (G-220)
- **vault-git**: skip the case-rename refusal on a case-sensitive fs
- **script-calls**: drop the shipped-tree run, strict validation does it
- parametrise the one-literal families (G-220)
- **headless**: a leaked token value would now fail the test (G-220)
- **tests**: the headless fixture is prepared once per module (G-220)
- **release-check**: the old-Python test fails without the guard (G-220)
- **delivery**: G-220 names its three Linux failures and one fixture
- **delivery**: plan 0.9.1, a vault from 0.3.x updates (G-221, G-222)
- **setup**: a 0.3.0 vault updates to the current version (G-221)
- the update of a 0.3.x vault and the migration notes (G-221)
- **delivery**: G-220 ships with 0.9.1
- **delivery**: the 0.9.1 backlog is done

## [0.9.0] - 2026-10-22

The breaking changes, then brownfield and the rest.

**Breaking.** The templates of the opportunity (2 to 3), the requirement (3 to 4), the feature (5 to 6), the experience (5 to 6) and the spike (2 to 3) are bumped, and an updated vault shows `template-outdated` infos until its artefacts are brought up to date. The migration `0.9.0` rewrites every `Origine` line of the history files to carry the date and role of the move and a revision counter. A new artefact type `source` (trigram `src`, folder `product-knowledge/sources/`) is written by `inbox.py promote`, and the rule `evidence-in-inbox` is an error from `validated`, `ready`, `active`, `accepted`, `in-progress` and `done` on, so an artefact that still cites an inbox file as evidence needs that file promoted.

### Added

- **templates**: add brownfield parts to three templates (G-150)
- **ux**: brownfield rules in the design and journey references (G-151)
- **transition**: script gate lines and conditional review (G-149)
- **transition**: an active requirement may go back to proposed (G-219)
- **headless**: manual_gates items are {stories, line} objects (G-213)
- **opportunity**: horizon line, no cap on opportunities (G-152)
- **skills**: small thresholds for sources, KPI, capability (G-153)
- **spike**: optional role in the template, listed as owner (G-197)
- **experience**: cross-screen rules section in the template (G-215)
- **architecture**: one home for unfollowed standards, headless (G-156)
- **contracts**: rows take several files, a repo path, a feature (G-157)
- **inbox**: convert.py turns docx, pptx, xlsx and pdf into text (G-194)
- **agf-capability**: a review finding updates the requirement (G-158)
- **agf-breakdown**: the independent reader runs headlessly (G-159)
- **source**: a promoted source is an artefact (G-193)
- **inbox**: promote copies an inbox file into a source (G-193)
- **check**: evidence-in-inbox and source-replaced (G-193)
- **entries**: entries.py alone creates both sections (G-138)
- **history**: date, role and revision of a moved entry (G-146)
- **opportunity**: an opportunity holds open questions (G-141)
- **links**: citations lists who cites a criterion (G-169)
- **check**: warn when a cited criterion's text changed (G-169)
- **requirement**: an optional slice scopes the coverage rule (G-202)
- **transition**: an opportunity's disposition is written by set (G-172)
- **check**: warn on a parked or dropped opportunity with no disposition

### Fixed

- **convert**: four light libraries instead of markitdown (G-194)
- **example**: the carried-over decision goes to a new adr (G-181)
- **check**: a folder or a placeholder is no inbox citation (G-193)
- **source**: a kind and a label on each status (G-193, G-145)
- **links**: citations scans the vault once (G-169)

### Changed

- **skills**: manual_gates items are objects in each skill (G-213)
- **inbox**: agf-inbox reads the converted text of a binary (G-194)
- **agents**: document the single-agent customisation (G-184)
- **catalogues**: one parity test set for brain and pick_methods (G-183)
- **feature**: add a carried-over decision to the example (G-181)
- **catalogues**: one argument shape for the parity test (G-183)
- **skills**: promote a source before citing it (G-193)
- **source**: count the source in the type list (G-193)
- **skills**: bring a source up to its template (G-193)
- **source**: pin the inbox no-rewrite and the warning statuses (G-193)
- **agf-inbox**: the skill writes digests and sources (G-193)
- **source**: incoming carries its version key (G-193, G-143)
- **skills**: split a feature, name the slices in the PRD (G-202)
- **skills**: skills that cite a criterion write its title (G-169)
- **criteria**: pin own-file, no-gain and case choices (G-169, G-202)
- **agf-feature**: a split requirement has one slice; null gain unknown
- **opportunity**: the script writes Disposition, the skill says so
- the src trigram and where the contracts live (G-193, G-169)
- **delivery**: the 0.9.0 backlog is done

## [0.8.6] - 2026-10-22

Install, update and the second round of checks.

### Added

- **setup**: paths from the manifest, unmapped citations listed (G-179)
- **check**: read status and role words against the glossary (G-167)
- **check**: flag stale questions after a recut (G-168)
- **check**: report real people's names in digests (G-155)

### Changed

- **release**: changelog header, copies and trial log items (G-178)
- **setup**: the installation paths come from the manifest (G-179)
- **delivery**: the release recipe names the version lines (G-178)
- **setup**: wrap the manifest write of the path test
- **checklists**: status and role words follow the glossary (G-167)
- **check**: pin the quiet cases of the word, recut, name rules (G-167)
- **delivery**: G-167 warns and G-168 lives in agf-breakdown
- **delivery**: the 0.8.6 backlog is done

## [0.8.5] - 2026-10-22

The read side for a UI.

### Added

- **vault-git**: history and diff of an artefact (G-144)
- **artefacts**: a kind and a label on every status (G-145)
- **scripts**: read-only JSON of the vault's artefacts and links (G-143)
- **ids**: patterns prints the regex of each type's ID (G-206)
- **links**: governing lists the adrs and features citing a cap (G-208)
- **ids**: rename gives a file the name of its corrected title (G-148)
- **links**: set-features groups requirements under a feature (G-174)
- **links**: overview lists unfeatured proposed requirements (G-205)
- **entries**: answer --partial keeps the question open (G-142)
- **capability**: without_journey marks a journeyless capability (G-154)

### Fixed

- **links**: governing lists every feature from validated onward (G-208)
- **ids**: next numbers count the shared history files (G-147)
- **ids**: rename takes --input in its three forms (G-148)

### Changed

- **links**: outgoing pins its id filter (G-143)
- **links**: the no-journey reason hides when journeys exist (G-154)
- **delivery**: G-172 moves to 0.9.0 with the opportunity template
- **delivery**: the 0.8.5 backlog is done

## [0.8.4] - 2026-10-22

The feature lifecycle and the breakdown.

### Added

- **breakdown**: design foundation story and page-whole lens (G-177)
- **ticket**: a ticket may cite code in Références only (G-161)
- **architecture**: the description names ADRs and repositories (G-185)
- **transition**: a ready feature goes back to draft (G-209)
- **transition**: a reviewer verdict confirms a story's lines (G-139)

### Fixed

- **review**: the overall verdict counts medium findings (G-163)
- **review**: a gate decision only where the spec review checked (G-186)
- **transition**: a dropped ticket does not block ready to draft (G-209)

### Changed

- **breakdown**: rule 1 admits contract and enabler stories (G-160)
- **breakdown**: name the report key of a business scenario (G-164)
- **breakdown**: check where each verification runs (G-187)
- **path**: headless order of features and meaning of depends_on (G-162)
- Merge build/breakdown-0-8-4: tree rule 1 admits enablers, scenario report keys, where a verification runs, the design foundation story and the page-whole lens, the headless order (G-160, G-164, G-187, G-177, G-162)
- Merge build/reviews-0-8-4: tickets cite code in their references, a severity floor for the lens, the architecture description names its three types, a gate decision only where the spec review checked (G-161, G-163, G-185, G-186)
- **agf-review**: the feature cites lines, a story takes a verdict
- Merge build/lifecycle-0-8-4: a ready feature goes back to draft, a reviewer verdict confirms a story lines (G-209, G-139)
- **delivery**: the 0.8.4 backlog is done

## [0.8.3] - 2026-10-22

The checks stop crying wolf and catch the real slips.

### Added

- **transition**: validated needs cited adrs accepted/reviewed (G-207)
- **check**: glossary-avoid skips code and quotes, shows context (G-134)
- **check**: warn on pre-D110 questions and empty contract Story (G-196)
- **check**: warn when a feature cites a replaced adr (G-173)
- **vault**: Entry.author reads Décidé par or Posée par (G-190)
- **check**: warn on code references to missing paths (G-133)
- **check**: warn when a table loses its shape (G-204)
- **check**: run the active repository placeholder line (G-180)
- **check**: define the struck-out criterion form and skip it (G-200)
- **check**: bound the adr granularity and report adr-count (G-203)

### Fixed

- **lint**: roles are checked and « porte » is avoided (G-214)
- **transition**: a cited superseded adr follows its chain (G-207)
- **check**: example ids and pending targets are not broken links (G-166)
- **vault**: testids_of reads its tables with table_rows (G-176)
- **links**: one struck-criterion form, report the legacy one (G-200)

### Changed

- Merge build/gates-0-8-3: validated needs the cited adrs accepted or reviewed, the lint checks roles and porte (G-207, G-214)
- Merge build/check-a-0-8-3: the glossary check skips code, paths and quotes, example ids and pending targets are not broken links, two new warnings, a replaced adr cited by a feature warns (G-134, G-166, G-196, G-173)
- Merge build/vault-0-8-3: one table reader, Entry.author (G-176, G-190)
- Merge build/check-b-0-8-3: code references checked, table shapes, the repository placeholder line, one struck-criterion form, the adr count (G-133, G-204, G-180, G-200, G-203)
- **delivery**: the 0.8.3 backlog is done

## [0.8.2] - 2026-10-22

The scripts never wait, race or ignore a key.

### Added

- **vault-git**: save --paths stages only the named files (G-216)
- **entries**: correct covers the slips the gap lists (G-135)
- **entries**: answer may cite an accepted adr (G-201)
- **entries**: batch input, id reservation and a write lock (G-136)
- **entries**: --help lists the JSON keys, unknown keys fail (G-188)
- **scripts**: --help lists the keys of logs, memlog, ids (G-188)
- **scripts**: --input takes -, an inline JSON or a file path (G-198)
- **setup**: check the git identity, agf-git offers to set it (G-198)

### Fixed

- **memlog**: init accepts session in its JSON input (G-217)
- **memlog**: init's key list knows session (G-188)
- **scripts**: --input - refuses a terminal instead of waiting (G-198)
- **headless**: blocked intent, here-document-only refusal (G-137, G-198)

### Changed

- Merge build/vault-git-0-8-2: save --paths stages the named files, memlog init takes session in its input (G-216, G-217)
- **conventions**: the dropped row names who closed a question (G-135)
- **vault**: the lock is released on an exception (G-136)
- Merge build/entries-0-8-2: correct widened, answer cites an adr, batch input with a write lock, --help lists the keys (G-135, G-201, G-136, G-188)
- **skills**: the here-document form in every Headless section (G-170)
- **headless**: the contract for unsectioned skills and callers (G-137)
- **skills**: the Headless key lists follow --help (G-170)
- Merge build/headless-0-8-2: --input - refuses a terminal, the here-document form in every Headless section, the headless contract for unsectioned skills and callers (G-198, G-170, G-137)
- **skills**: every --input line shows a runnable form (G-198)
- **skills**: the --input rule names the three forms (G-198)
- **scripts**: inline --input detects an array (G-198)
- Merge build/input-forms-0-8-2: --input takes -, a file or inline JSON, every skill line shows a runnable form, the git identity is checked (G-198)
- **delivery**: the 0.8.2 backlog is done

## [0.8.1] - 2026-10-22

The headless contract and the build gate lose their silent holes, the release tools stop tripping on their own output, and the super-agent briefs on an update.

### Added

- **setup**: record the briefed version, list the pending (G-199)
- **package**: ship nouveautes.md in plain business terms (G-199)
- **agents**: the super-agent briefs on an update first (G-199)
- **quality**: fail on an ignored fixture file (G-132)
- **release**: print the changelog block for nouveautes.md (G-212)
- **logs**: accept the captured event type (G-165)
- **check**: summary line first and --errors-only (G-189)
- **memlog**: --new-round starts a dated log on a closed name (G-171)

### Fixed

- **tools**: release check and acceptance accept briefed_version (G-199)
- **package**: nouveautes.md in the glossary's words (G-199)
- **tickets**: say the stories of blocks are always blocked
- **tools**: compare status and config by key, not whole (G-218)
- **release**: write the log last, after the checks pass (G-211)
- **check**: the --paths summary counts the paths only (G-189)
- **memlog**: the --path refusal names --session for a new round (G-171)

### Changed

- **delivery**: the global triage of 2026-10-21, gaps G-131 to G-197
- **build/triage-2026-10-21**: the global triage of 2026-10-21, gaps G-131 to G-197
- **delivery**: a script reading stdin never waits for ever (G-198)
- **build/triage-2026-10-21-b**: a script reading stdin never waits for ever (G-198)
- **setup**: share the quiet_tools fixture and answers_file helper
- **delivery**: the releases 0.8.1 to 0.9.0 of the triaged gaps
- **gates**: read gate sentences from artefact.toml, drop the type count
- **agents**: record the quality wall time and the inner loop
- **build/releases-2026-10-21**: the releases 0.8.1 to 0.9.0 of the triaged gaps
- **gates**: keep a lower bound on the shipped types, inner loop at 35 s
- **build/test-pass**: the test-set pass of agf-method (umbrella G-020)
- **gates**: keep a lower bound on the shipped artefact types
- **delivery**: add G-199, the update briefing (G-199)
- **knowledge**: the session-start briefing in flows, layout (G-199)
- **package**: nouveautes.md passes the glossary check (G-199)
- **build/version-briefing**: the super-agent briefs on a method update first, with the gaps and the news in business terms (G-199)
- **delivery**: triage of 2026-10-22, gaps G-200 to G-219
- **delivery**: re-cut 0.8.1 to 0.9.0, one theme per patch
- two build rules from the triage of 2026-10-22
- **skills**: five rule sentences from the triage of 2026-10-22
- **agf-git**: name the product owner's session in the push rule
- Merge build/triage-rules: the triage's rule sentences in five skills and the tickets docstring
- **skills**: the allowed grep form when no search tool exists (G-131)
- **headless**: the review verdict is the one allowed decision (G-140)
- **scripts**: where --vault goes (G-182)
- **agents**: two build lessons and the loop tests' place (G-192, G-175)
- Merge build/docs-0-8-1: the grep form, the verdict rule, --vault position, two build lessons (G-131, G-140, G-182, G-192, G-175)
- Merge build/tools-0-8-1: no hidden fixture, key-wise release comparisons, the log written last, the news block printed (G-132, G-218, G-211, G-212)
- **check**: assert the exact --paths summary (G-189)
- Merge build/scripts-0-8-1: the captured event, the check summary and --errors-only, a new round on a closed session (G-165, G-189, G-171)
- **delivery**: the 0.8.1 backlog is done

## [0.8.0] - 2026-10-21

The first breaking version: the architecture and the experience become folders of atomic artefacts (adr, repository, screen), and a vault migrates between versions through setup.py.

### Added

- **artefacts**: adr, repository and screen types (D111)
- **artefacts**: architecture and experience become folders (D111)
- **tools**: schema and lifecycle page know the three types (D111)
- **vault**: adr, screen and repository are artefacts (D111)
- **ids**: next adr and screen, repository names; no entries adr (D111)
- **transition**: accepting an adr supersedes the old one (D111)
- **check**: repository and screen pairing, adr files (D111)
- **links**: repositories command, screen test ids (D111)
- **lint**: lint_adr.py for one adr, the document lint apart (D111)
- **transition**: an adr's review verdict is a decision (D111)
- **setup**: migration engine, manifest copy after the migrations (D111)
- **migrations**: 0.8.0 moves folders, splits adrs and screens (D111)
- **fixtures**: seven vaults in folders, acceptance reads them (D111)
- **setup**: ship the changelog copy, check_copies guards it (D111)

### Fixed

- **transition**: superseded needs an accepted adr (D111)
- **tests**: studio-folders keeps its repository files (D111)
- **lint**: the diagram rule leaves the decisions section (D111)
- **check**: no repository pairing before the migration (D111)
- **setup**: anchor the repositories ignore line (D111)

### Changed

- **skills**: agf-architecture stops calling entries adr (D111)
- **scripts**: the folder types and the one-file readers kept (D111)
- **folder-types**: studio-folders fixture and one-file readers (D111)
- **build/folder-types**: adr, repository and screen artefacts, the architecture and experience folders, core scripts (D111)
- **scripts**: check rules, repositories command, lint split (D111)
- **build/folder-checks**: check rules, links.py repositories and test ids, the adr lint, the adr verdict on the folder layout (D111)
- **skills**: agf-architecture writes the adr folder (D111)
- **skills**: agf-ux writes a file per screen (D111)
- **skills**: agf-ticket cites sc-nnn, acceptance by kind (D111)
- **skills**: agf-breakdown reads decisions and repositories (D111)
- **skills**: agf-feature carries a decision over as an adr (D111)
- **skills**: agf-capability adrs targets adr files (D111)
- **glossary**: screen, adr and repository terms and statuses (D111)
- **help**: the architecture and experience folders (D111)
- **knowledge**: trigrams adr and sc, REQ-07.17 done (D111)
- **build/folder-skills**: the artefact skills, the knowledge and the help on the folder layout (D111)
- **scripts**: migrations, migrated output, anchored ignore line (D111)
- **build/migration-engine**: the migration engine, the 0.8.0 migration, the fixtures in folders, the golden path (D111)
- **skills**: agf-setup shows the dry run, narrates the migration (D111)
- **capability-map**: REQ-01.6 done, shipped in 0.8.0 (D111)
- **briefs**: delete the architecture folder proposal, D111 cites it (D111)
- **build/setup-narration**: agf-setup narrates the update, the changelog copy, the proposal deleted (D111)
- **delivery**: the 0.8.0 backlog is done

## [0.7.0] - 2026-10-21

What the factory's first week of runs asked of the method: `ready` refuses a ticket with an open question, the breakdown counts contract and set-up stories apart and cuts a set-up story per empty repository, the contract table names the story that applies each change, three checks, the release check's early failure without a backlog, and the manifest's list of installed paths.

### Added

- **tickets**: next and status list each ticket's open questions
- **check**: a ticket citing a replaced adr is reported (G-120)
- **feature**: the contract table names the story that applies each change (G-123)
- **tickets**: each open question carries its author (G-119)
- **setup**: the vault's manifest lists the installed paths (G-122)
- **tickets**: a spike that blocks stories is listed with its owner (G-127)
- **links**: contracts <id> lists a feature's or a story's contract changes (G-123)
- **check**: a ready story depending on a draft ticket is reported (G-126)

### Fixed

- **transition**: ready refuses a ticket with an open question (G-118, D110)
- **check**: an adr's placeholders are findings on it, not a gate (G-121)
- **release-check**: a version without a backlog fails before the tag (G-128)
- **check**: a done ticket citing a replaced adr is history (G-120)
- **vault**: a table cell loses one pair of backticks, not all (G-123)

### Changed

- **delivery**: close the 0.6.10 release
- **build/release-close-0-6-10**: close the 0.6.10 release
- **build/tickets-open-questions**: next and status list each ticket's open questions
- **delivery**: plan 0.7.0 from the agf-studio stress test, gaps G-118 to G-130, D110
- **build/plan-0-7-0**: plan 0.7.0 from the agf-studio stress test, gaps G-118 to G-130, D110
- **breakdown**: the story column of the contract table is filled at the cut (G-123)
- **breakdown**: contract and set-up stories count apart from the cap (G-124)
- **breakdown**: a set-up story per empty repository (G-125)
- **breakdown**: a spike that blocks stories has an owner (G-127)
- **build/breakdown-rules**: the breakdown's counting, set-up, spike-owner and contract-column rules (G-123, G-124, G-125, G-127)
- **build/manifest-paths**: the vault's manifest lists the installed paths (G-122)
- **build/ready-rule**: ready refuses an open question (D110), the question's author and the blocking spikes in tickets.py (G-118, G-119, G-127)
- **knowledge**: the G-106 proposal, an architecture folder with adr, repository and screen artefacts and the migration between versions
- **build/contracts-link**: the contract table names the story that applies each change, links.py contracts (G-123)
- **build/architecture-folder**: the G-106 proposal, an architecture folder with adr, repository and screen artefacts and the migration between versions
- **delivery**: a same-day fix opens its gap before its branch (G-129)
- **build/release-gate**: the release check fails first without a backlog, a same-day fix opens its gap before its branch (G-128, G-129)
- **check**: a line break, not a literal backslash-n, in the docstring (G-126)
- **delivery**: plan 0.8.0, the architecture and experience folders and the migration between versions (D111)
- **build/check-rules**: a ticket citing a replaced adr, an adr's placeholders as findings, a ready story on a draft (G-120, G-121, G-126)
- **build/plan-0-8-0**: plan 0.8.0, the architecture and experience folders and the migration between versions (D111)
- **delivery**: the 0.7.0 backlog is done

## [0.6.10] - 2026-10-21

What the factory's return to design needs: the Product Manager can record a verdict on an `in-progress` feature, and the company-standard pin no longer matches a repository reference.

### Fixed

- **check**: anchor the company-standard pin on a token start
- **feature**: accept a verdict on an in-progress feature after a return to design

### Changed

- **delivery**: record G-113, no check on a feature relying on an undelivered capability
- **hooks**: skip before Bash 4 and fail at once without a marker
- **release-check**: mark the end-to-end test slow, name inner loop
- **installer**: share the macOS installer stubs across runs
- **installer**: merge the installer tests by what they vary
- **check**: parametrise the story and glossary-avoid tests
- **setup**: merge the question-states, living-docs and README tests
- **setup**: parametrise the broken-install status reports
- **skills**: gather the skill prose checks in test_skill_prose.py
- **headless**: fold result and contract checks into parameters
- **acceptance**: build chain and set-up vaults once, drop a duplicate
- **quality**: drop two quality-step duplicates and a magic number
- **helpers**: one git helper in agf_helpers.py for five script tests
- **helpers**: one git helper in tools_helpers.py for three tool tests
- **helpers**: fold the run and call wrappers into agf_helpers
- **agents**: say the hook tests skip on a shell older than Bash 4
- **review**: loose onboarding needle, accept block read in the test
- Merge build/method-test-trim: a smaller, faster test suite that skips the hooks on Bash 3
- first commit
- **build/ck-pin-pattern**: the company-standard pin starts a token
- **build/accept-in-progress**: the headless Accept records a verdict on an in-progress feature

## [0.6.9] - 2026-10-20

What the factory's build needs from the statuses: a blocked ticket restarts only once its question is closed, and a feature starts and ends through script lines.

### Added

- **transition**: a feature's start and end and a requirement's activation are script lines

### Fixed

- **transition**: a blocked ticket restarts only once its question is closed
- **transition**: keep a requirement's two review lines on activation

### Changed

- **delivery**: open G-111 and note its fix
- Merge build/unblock: a blocked ticket restarts only once its question is closed
- **delivery**: record D109 and the 0.6.9 backlog
- **delivery**: D109 keeps the requirement's review lines
- Merge build/gates-069: a feature's start and end are script lines

## [0.6.8] - 2026-10-20

The headless result accepts an empty string for the optional fields that do not apply, which a Copilot model that fills every property writes.

### Fixed

- **headless**: read an empty optional string of the result as absent

### Changed

- Merge build/empty-fields: an empty optional string of a headless result is read as absent
- **delivery**: commit the 0.6.8 backlog

## [0.6.7] - 2026-10-20

The repository's own tooling after the factory's first runs: a faster test suite, a glossary check that sees every word to avoid, and `check.py --paths` taking the history and inbox files a skill wrote.

### Added

- **check**: pass a history or inbox file given to --paths

### Fixed

- **validate_skills**: hide a glossary term only as a whole word
- **validate_skills**: allow the branch word only in the agf-git skill

### Changed

- Merge build/glossary-closing: whole-word glossary terms, history files in check --paths
- **delivery**: note the G-100 and G-101 fixes on main
- **hooks**: shorten the hooks' polling waits in the tests
- **release_check**: run the good and the broken release at once
- **quality**: run the tests in parallel with pytest-xdist
- **hooks**: write the late patch after the hook's first read
- **delivery**: note the G-093 fix and move it to Next
- Merge build/test-speed: tests run in parallel, shorter hook waits
- **delivery**: commit the 0.6.7 backlog

## [0.6.6] - 2026-10-19

What the factory's first runs found: a ticket that a workflow can set `blocked` through an open blocking question, and `vault_git.py save` on a rename that only changes the case of a file name.

### Added

- **transition**: a ticket is blocked by an open blocking question

### Fixed

- **vault_git**: save a rename that only changes the case of a name

### Changed

- Merge build/case-rename: save a rename that only changes the case of a name
- **delivery**: note the G-108 fix on main
- **delivery**: open G-109, a factory workflow cannot set a story blocked
- **headless**: say a refused question tool without naming one
- Merge build/blocked-gate: a ticket is blocked by an open blocking question
- **delivery**: commit the 0.6.6 backlog

## [0.6.5] - 2026-10-19

What the factory's step 3 needs from the method: a story's trace line written and read by a script, test IDs named in the experience and returned by a script, English verdict values the scripts take and return, and a `check.py` warning when a story lists the acceptance repository, and a headless `agf-ticket` that rewords one story check on request.

### Added

- **entries**: write and read a story's trace line
- **experience**: name the test IDs of a screen's elements
- **links**: return the test IDs of the experience's elements
- **entries**: take and return accepted and refused as the verdict
- **agf-feature**: pass accepted or refused as the verdict
- **check**: warn when a story lists the acceptance repository
- **agf-ticket**: reword one story check on a headless request

### Changed

- **delivery**: plan G-096, G-097 and G-098
- **delivery**: add G-104 and G-105
- **delivery**: drop G-105 and open G-106
- **story**: say what the scripts do for absent fields and the trace
- Merge build/trace-line: write and read a story's trace line (G-097)
- Merge build/experience-test-ids: test IDs of the experience's elements (G-096)
- **product-glossary**: drop the em dash from the titles
- Merge build/verdict-values: scripts take and return accepted and refused (G-098)
- Merge build/acceptance-repository: warn when a story lists the acceptance repository (G-104)
- **delivery**: commit the 0.6.5 backlog

## [0.6.4] - 2026-10-19

What the factory's step 2 needs from the method: the headless chain proven with a real model, a story that names its role and repositories, a verdict-only headless Accept whose verdict a script returns, and a read-only reference repository in `config.toml`.

### Added

- **setup**: declare a read-only repository in config.toml
- **headless**: add the accept intent to the result schema
- **agf-feature**: run the Product Manager's Accept headless
- **story**: add role and repositories to the story template
- **check**: validate a story's role and repositories
- **tickets**: return a story's role and repositories
- **agf-breakdown**: write a story's role and repositories
- **entries**: return the verdict in force of a feature
- **headless**: return the verdict and the accepted tests
- **agf-feature**: make the headless Accept verdict-only
- **agf-review**: cite each ready gate line the spec review confirms
- **tickets**: return null for a story's missing role and repositories

### Fixed

- **headless**: give the model a schema its API accepts
- **acceptance**: allow the promotion audit's history in the chain scope

### Changed

- plans merge with --no-ff, one merge commit per plan
- **knowledge**: put each capability under a level-2 heading
- **knowledge**: name the factory's agents in the PRD's users
- **delivery**: add G-102 and cite D13 in G-097 and G-098
- **delivery**: plan G-095 and G-099
- **setup**: document the read-only repository flag
- **headless**: record the headless Accept in what works today
- Merge build/readonly-repository: declare a read-only repository in config.toml
- Merge build/headless-accept: run the Product Manager's Accept headless
- **delivery**: plan G-094
- Merge build/story-role-repositories: a story names its role and repositories
- **headless**: record the first real chain run and its defects
- **delivery**: list the four defects of G-103 one by one
- Merge build/accept-verdict-only: a verdict-only headless Accept the workflow can read
- **tickets**: fix the workflow's gender in the docstring
- **delivery**: commit the 0.6.4 backlog

## [0.6.3] - 2026-10-19

Type, skill and agent names and technical terms are written in English (D90, D92), the living documents are named in uppercase, question states are English values, a feature's stories are confirmed in one go and a scope change keeps the feature validated, skills read shared files once per session and list requirements in one call, and the logs keep only what the vault defines.

### Added

- **transition**: confirm a feature's stories in one go
- **feature**: accept a feature's stories with one confirmation
- **breakdown**: keep the feature validated on a scope change
- **entries**: write question states and history reasons in English
- **setup**: rewrite French question states on update
- **vault**: name the living documents' files in uppercase
- **setup**: rename the living documents to uppercase on update
- **links**: list requirements in one call
- **skills**: read many requirements through the listing
- **agents**: show a voice change by the icon only
- **skills**: route a question's answer, drop or move to its skill
- **skills**: come back to the previous agent without announcing it
- **skills**: read the method's shared files once per session
- **validate**: flag the plural of a word to avoid
- **skills**: name types, skills and agents in English in descriptions and menus
- **skills**: follow the glossary in the skills' French text
- **artefacts**: follow the glossary in the product and requirement templates
- **artefacts**: follow the glossary in the UX and architecture templates
- **artefacts**: follow the glossary in the delivery templates
- **help**: name the types in English on the lifecycle page
- **scripts**: follow the glossary in the scripts' French messages

### Fixed

- **hooks**: log only the agents the vault defines
- **logs**: record a complete feedback and limit asks per week
- **routing**: judge the agent by the skill's owner
- **headless**: install uv from PyPI, not ghcr.io
- **skills**: end every path by saving and naming a next step
- **skills**: run scripts through uv only, one command per call
- settle the glossary sweep's loose ends
- **prd**: follow the glossary in two PRD references

### Changed

- **knowledge**: record D93 to D97 for the 0.6.3 backlog
- **delivery**: plan wave 1 of the 0.6.3 backlog
- **knowledge**: record D98, read shared files once and list requirements
- **delivery**: mark G-076, G-077, G-084, G-090 and G-091 done
- **transition**: write the stories test's question state in English
- name English question states and uppercase living documents
- **delivery**: add G-092, artefact workflows are hard to find
- **delivery**: mark G-085 and G-086 done
- **delivery**: target G-092 at 0.6.3
- **delivery**: plan wave 2 of the 0.6.3 backlog
- **artefacts**: name each type's workflow in the index
- **delivery**: mark G-083, G-088 and G-092 done
- **delivery**: plan G-075
- **delivery**: record G-093, the slow test suite
- **delivery**: record G-094 to G-099 for the factory and move G-016 to Next
- **glossary**: rewrite the method glossary after D90 and D92
- state the English names rule in REQ-02.15 and AGENTS.md
- read template versions from artefact.toml
- **help**: follow the glossary in the entry and install pages
- **help**: follow the glossary in the other help pages
- **vault-readme**: follow the glossary
- delete the built glossary brief and mark G-075 done
- **delivery**: record G-100, the glossary check's blind spot

## [0.6.2] - 2026-10-19

The agents save the vault without asking, end every answer with a next step and write inbox digests from each document's content; the entries, check and memlog scripts lose their traps, and bytecode caches stay out of git.

### Added

- **memlog**: add show, and resume sessions with it
- **agents**: end every answer with a suggested next step
- **git**: save the vault at the end of each skill without asking

### Fixed

- **entries**: write the answer's text under an answered question
- **entries**: write a moved question in its target artefact
- **check**: take a folder in --paths as every artefact under it
- **check**: never flag the method's own words in the glossary check
- **inbox**: digest from the source and report absences as the source's
- **setup**: keep Python bytecode caches out of the vault's git

### Changed

- **delivery**: close the 0.6.1 release
- **delivery**: add the 0.6.1 release test results
- **delivery**: add G-069, bytecode caches committed into the vault
- **delivery**: triage the 0.6.1 logs and inbox into the 0.6.2 backlog, record D89 and D90
- **delivery**: split 0.6.2 into fixes and 0.6.3, templates follow D90
- **delivery**: record D91, the living documents' files in uppercase (G-085)
- **delivery**: record D92, English for names and technical terms (G-075, G-086)
- **knowledge**: brief the reviewed glossary for G-075 (D92)
- **delivery**: plan the 0.6.2 backlog in three build plans
- say that the agents save without asking (D89)
- **help**: run Copilot CLI with uv allowed, and no bash file writes
- **delivery**: close the 0.6.2 backlog items

## [0.6.1] - 2026-10-16

The setup no longer asks you to install VS Code or Copilot CLI, and the supervisor never installs one: either client is enough, and only the user installs or updates it, by hand.

### Fixed

- **setup**: never ask the user to install a client

### Changed

- **delivery**: archive the contract-first entry, answered in 0.6.0
- **knowledge**: show the design, the experience and the KPIs in the artefact links diagram
- **decks**: give the zip's download link in the installation deck
- **tests**: drop an unused noqa in the inbox root test
- knowledge/status.md becomes knowledge/capabilities.md
- cite the umbrella's compacted ADRs
- a light PRD and the loop's standard section
- **delivery**: add G-068 and the 0.6.1 backlog

## [0.6.0] - 2026-10-15

The factory's contracts and tests: a feature is `validated` before its breakdown and `ready` once broken down and accepted; a feature holds the change to the contracts it creates or changes, agreed by four roles (the umbrella's D23); the acceptance tests leave the vault for a repository of their own, and a script gives a story's criteria with their tags; criteria are written with the test team's grid; and each artefact type's workflow is shown in the help.

### Added

- **capability**: write criteria with the test team's grid
- **review**: trace edge cases in product artefacts
- **entries**: name the accepted commit of the acceptance tests
- **links**: give a story's criteria with their tags
- **feature**: validate before the breakdown, ready once accepted
- **check**: report a ready feature with no story or no verdict
- **feature**: hold contract changes in the feature
- **check**: check a feature's contract changes
- **architecture**: write and agree a feature's contract changes
- **tools**: generate the artefact lifecycle help page

### Fixed

- **artefacts**: use the glossary's words in the French gate texts

### Changed

- **check**: drop the acceptance folder of a feature
- **delivery**: mark G-063, G-064 and G-065 done in the 0.6.0 backlog
- **feature**: describe the validated and ready statuses
- **artefacts**: count validated features as open
- **feature**: follow the validated status in fixtures and golden path
- **delivery**: mark G-066 done in the 0.6.0 backlog
- **help**: point the conditions of passage to the lifecycle page
- **delivery**: mark REQ-07.28 and G-067 done in the 0.6.0 backlog

## [0.5.6] - 2026-10-15

The leftovers of the 0.5.4 build: the script's own messages in English, and the save and the installers tested; and three fixes from the bmad-ihm trial: what a ticket cites in the experience and the design, gate confirmations in French, the glossary check sparing the evidence tags.

### Added

- **tools**: add backlog.py, the one backlog view and its check
- **tools**: add release_close.py preflight and dry run
- **tools**: release_close.py closes gaps, requirements and roadmap
- **tools**: release_close.py writes the log summary and the changelog
- **tools**: release_close.py archives closed gaps by release
- **transition**: record one French decision per gate confirmation
- **artefacts**: give every gate line its French text
- **ux**: give the screens, states and components an ID
- **check**: resolve citations of screens, states and components

### Fixed

- **feature**: say the coverage gate covers proposed requirements only
- **release-close**: parse multi-ID headings, keep latest release, report git errors, trim trailing text
- **tools**: resolve archived gaps in the release log and backlog checks
- **check**: leave the evidence tags out of the glossary check
- **release-check**: copy the fixture into a product-delivery an old setup made

### Changed

- **delivery**: add the bmad-ihm digest and its candidates
- **delivery**: record the update from 0.5.4 in the 0.5.5 log
- **delivery**: add the bmad-ihm readability digest and its candidates
- **delivery**: add the coverage-gate candidate to the bmad-ihm readability digest
- **delivery**: triage the bmad-ihm candidates into G-054 to G-062
- **delivery**: close the eight gaps 0.4.0 shipped
- **delivery**: add three bmad-ihm findings to the feedback inbox
- **tools**: copy the umbrella's check_roadmap.py (closed gaps in releases/<version>/gaps.md)
- **method**: add the done status and the Shipped in field
- **capability-map**: mark the shipped requirements done with their release
- **roadmap**: cite the deferred requirements the backlog check found missing
- **tools**: run the backlog check in quality.py
- **tools**: cover a defer requirement missing from the roadmap
- **roadmap**: carry the ideas list's triggers into the requirements
- **delivery**: remove ideas.md, the roadmap and the requirements hold it
- **delivery**: fix the ideas.md citation of G-043 and the triage outcome
- **inbox**: log the factory's test approach and the reuse of agf-tester's skills
- **delivery**: describe closing a release with release_close.py
- **delivery**: move the closed gaps into their release's gaps file
- **delivery**: describe the gap lifecycle and the per-release gaps files
- **delivery**: archive G-007 in 0.2.2, the release current when it was closed
- **tools**: describe the gap move in scripts.md and test the dropped-gap move
- **delivery**: plan contract changes in 0.6.0 (REQ-07.28) and settle G-053 and G-054
- **inbox**: add the agf-tester skills digest and the maintainer's answers on the test approach
- **delivery**: triage the test approach into G-063 to G-067 and D86 to D88
- **delivery**: plan the five items of the 0.5.6 backlog
- **tools**: use the umbrella's shared loop tools in tools/loop/
- **vault-git**: cover a save after a tracked artefact is deleted
- **setup**: check the inbox move's rename strictly in git status
- **scripts**: write the vault_git.py usage text in English
- **artefacts**: describe the French gate texts and the one decision
- **delivery**: check contract changes without parsing them
- **delivery**: plan the six items of the 0.6.0 backlog
- **ux**: say how a ticket cites a screen, a state or a component
- point at the umbrella's ADRs in architecture/adr
- **scripts**: note that the glossary check spares the evidence tags
- **delivery**: close the five 0.5.6 backlog items and start its release log
- **delivery**: close the 0.5.6 release

## [0.5.5] - 2026-10-14

The UX designer's design and experience documents: how the product looks and how it behaves, written by `agf-ux` from the company's front-end standards, the flows staying in the journeys.

### Added

- **ux**: define the design and experience documents
- **scripts**: read the design and experience as living documents
- **ux**: write the design and experience from agf-ux

### Fixed

- **ux**: align the references and the design checklist with D85

### Changed

- **delivery**: add the 0.5.4 release log
- **delivery**: close the 0.5.4 gaps and update the status
- **knowledge**: bring back the design and experience documents for 0.5.6 (D85, REQ-07.19)
- **delivery**: plan the design and experience documents for 0.5.6
- **ux**: describe the design and experience in the help
- **delivery**: mark the design and experience documents done
- **delivery**: triage the inbox: feature lead time and starter capabilities deferred (REQ-07.26, REQ-07.27)
- **delivery**: ship the design and experience documents as 0.5.5, the 0.5.4 leftovers in 0.5.6

## [0.5.4] - 2026-10-13

One guided route to start a product, new or existing; an install that looks at its folder before it asks anything and offers to save itself; the inbox at the vault root; the Neurones token asked for with a guide; a Repositories section in the architecture; a feature that no longer waits for an opportunity; and model advice after the setup.

### Added

- **inbox**: move the inbox to the vault root and save it
- **inbox**: point the skills and the help at the root inbox
- **setup**: classify what the folder holds before the mode
- **setup**: move a folder's other content into the inbox
- **git**: save the installation's files and create the repository
- **setup**: ask the mode for a codebase and offer to save
- **neurones**: create the empty .env and flag a missing token
- **neurones**: offer a guide when the token is missing
- **feature**: start a feature from the change wanted
- **routing**: send a feature request to agf-feature
- **architecture**: add a Repositories section, template v3
- **architecture**: record each repository's role
- **onboarding**: one route to start a new or existing product
- **onboarding**: route both products to Démarrer un produit

### Fixed

- **inbox**: report only moves that succeeded, align the save scope
- **setup**: keep the model advice last and name the installation save
- **neurones**: answer no-token when .env cannot be written

### Changed

- **delivery**: add the 0.5.3 release log
- **delivery**: close the 0.5.3 gaps and update the status
- **delivery**: add G-047, the setup looks at the folder before it settles the mode
- **delivery**: plan 0.5.4 and triage the inbox of 2026-10-13
- **delivery**: plan G-049 and settle the installer's git init
- **delivery**: keep the installers' git init out of G-047's scope
- **inbox**: record D81, the inbox at the vault root
- **delivery**: mark G-049 done in the 0.5.4 backlog
- **delivery**: plan the rest of 0.5.4
- **setup**: record D82 and D83
- **delivery**: mark G-047, G-032 and G-051 done in the 0.5.4 backlog
- **neurones**: record token and espace Neurones
- **delivery**: mark G-048 and G-041 done and record G-041's trace
- **delivery**: mark G-050 done in the 0.5.4 backlog
- **onboarding**: record D84 and the route in the help
- **scripts**: drop the unused noqa in vault_git.py
- **delivery**: plan 0.5.5, drop released versions from the roadmap, close the 0.5.4 backlog
- **glossary**: say « mode externe » for the external mode

## [0.5.3] - 2026-10-12

The pilots' installation and first-use feedback: an install that cannot land in the wrong folder, a setup that asks nothing about repositories, a start that asks what kind of work comes next, a drop folder `product-delivery/inbox/` with digests for an existing product, per-request VS Code figures in logs that stay on the machine, and the conversations explained.

### Added

- **installer**: git init a folder that is not a repository
- **setup**: ask no repository question, drop the embedded mode wording
- **setup**: ask new product, existing one or discuss after the intro
- **help**: say when to open a new conversation, in help and after a save
- **hooks**: write a deduplicated request record per finished request
- **skills**: write an outcome event from five more skills
- **setup**: add logs and inbox lines to the .gitignore entries
- **setup**: create the inbox folder and report tracked logs
- **vault**: skip the inbox in checks, links and ID allocation
- **inbox**: add inbox.py to list dropped files and digest states
- **inbox**: add the agf-inbox skill and register it with the PM
- **inbox**: remind users they can drop files, finish the setup skill

### Fixed

- **setup**: refuse and report an install inside a vault folder

### Changed

- **delivery**: add the intranet feedback session digest
- **delivery**: triage the feedback inbox, add G-034 to G-041 and REQ-07.22 to REQ-07.24, plan 0.5.3
- **delivery**: triage the feedback inbox, add G-042 to G-044 to 0.5.3
- **delivery**: add the bankpower-management-api digest and its candidates
- **delivery**: add the agent output contract candidate to the bankpower digest
- **delivery**: triage the bankpower digest, add G-045 and G-046
- **delivery**: record the log review in G-044
- **delivery**: plan G-034, G-035, G-036, G-038 and G-042 of 0.5.3
- **delivery**: align the G-035, G-036 and G-042 criteria with the plans
- **setup**: describe the inside-a-vault-folder refusal in the contract
- **delivery**: mark G-034, G-035, G-036, G-038 and G-042 done in 0.5.3
- **delivery**: drop G-037, the instructions block already does it
- **design**: record D79 (the inbox) and D80 (logs not committed)
- **design**: drop the logs export from D80, pilots hand the logs over
- **delivery**: narrow G-044 to what the hooks can see
- **delivery**: plan G-043 and G-044 of 0.5.3
- **logs**: describe the local logs and the request record
- **scripts**: describe the new setup entries, folder and status key
- **delivery**: mark G-043 and G-044 done, REQ-07.22 leaves ideas

## [0.5.2] - 2026-10-12

The macOS install and update as simple as Windows': a double-click installer, `installer-agf-method.command`, that installs git, `uv` and jq with Homebrew and sets up the vault.

### Added

- **installer**: add the macOS installer-agf-method.command (G-033)
- **installer**: ship the macOS installer executable in the zip
- **setup**: name brew install in the macOS prerequisite hints
- **release-check**: check the macOS installer in the zip

### Fixed

- **installer**: make the macOS installer's zprofile edits, folder checks and drag-and-drop reading robust

### Changed

- **delivery**: add a feedback remark on bulk inputs and an inbox
- add the agf-method installation deck
- **delivery**: plan 0.5.2 with G-033, the macOS installer
- **delivery**: freeze the G-033 plan, mark the item planned
- **installer**: document the macOS installer in the help and flows
- **release-check**: reuse the zip path returned by build_zip
- stop claiming the macOS installer behaves exactly like the .bat
- **delivery**: mark the G-033 item done
- **delivery**: add the 0.5.2 release log
- **delivery**: close G-033
- **installer**: name the Windows and macOS installers after their platform

## [0.5.1] - 2026-10-12

The pilot's UX feedback: « repository » instead of « dépôt de code », an agent that offers to save the work in git on the main branch and names no branch, and a README that presents the agents first.

### Added

- **package**: say repository instead of dépôt, in the glossary and in what the user reads
- **package**: the agent offers to save the work for the user, no one is asked to commit
- **vault-git**: save on the checked-out branch, with no work branch
- **package**: the agent saves in git on the main branch and names no branch

### Changed

- **readme**: say how to install from a checkout
- **readme**: say that install needs --apply and what follows
- **delivery**: triage the feedback inbox, add G-029 to G-031 to 0.5.1 and G-032
- **package**: rework the vault README: agents first, a PRD excerpt, a fuller Subvia example, saving done by the agent
- **delivery**: mark the 0.5.1 items done
- **delivery**: add the 0.5.1 release log
- **knowledge**: record D78, the agents always save on the main branch, and close G-029 to G-031
- **tests**: format the vault_git test

## [0.5.0] - 2026-10-12

The feature accepted for build before its stories become `ready`, acceptance tests as `.feature` files in the feature's folder, a first PRD, feature or capability finalized in an essential pass and optional passes, and questions asked one at a time.

### Added

- **check**: check the acceptance tests of a feature
- **entries**: let a feature decision carry an acceptance verdict
- **transition**: gate a story's ready on its feature's acceptance
- **agf-feature**: add the Accept intent
- **agf-prd**: finalize in an essential pass and optional passes
- **skills**: finalize features and capabilities in two passes
- **skills**: ask one question at a time and show the place

### Fixed

- **check**: report malformed story tags, read a BOM, document --paths
- **agf-feature**: make Accept set the stories ready, not the breakdown
- **transition**: name the refusal's cause and refuse an empty verdict
- **agf-feature**: set stories ready through agf-ticket on Accept
- **agf-feature**: set stories ready whenever the verdict is acceptée
- **agf-prd**: triage hypothesis tags and owner notes in the essential pass
- **skills**: keep the promotion audit in the essential pass

### Changed

- **knowledge**: delete the built 0.4 artefact model brief
- **delivery**: plan the vault viewer design for 0.5.0 (G-029)
- **delivery**: keep only the vault viewer brief, built elsewhere
- **knowledge**: record D76 and D77, the acceptance verdict and the acceptance folder
- **delivery**: plan the 0.5.0 builds for G-025 to G-028
- **knowledge**: describe the acceptance folder of a feature
- **delivery**: mark the acceptance folder done in the 0.5.0 backlog
- **knowledge**: describe the feature acceptance verdict
- **e2e**: add the acceptance step and verdict to the golden path
- **e2e**: add routing rows for the two Accept requests
- **agf-feature**: state that Accept is interactive only
- **story**: add the verdict line to the To ready checklist
- **delivery**: mark the feature acceptance done in the 0.5.0 backlog
- **knowledge**: describe the two-pass finalize and paced questions
- **conventions**: write the essential and optional passes once
- **skills**: put the paced-questions citation on its own line
- **agf-prd**: say headless runs every finalize pass
- **status**: name the nine skills that pace their questions
- **delivery**: mark two-pass finalize and paced questions done

## [0.4.0] - 2026-10-11

The artefact model reworked around requirements first, a guided onboarding of an existing product, gates the factory can pass (tagged `script` or `review`), a shared history of decisions and questions, and the daily vault snapshot. It breaks 0.3.0 vaults with no migration (D75).

### Added

- **package**: move the artefact templates to version 2
- **check**: report an outdated template_version
- **package**: bring outdated artefacts up to date when a skill changes them
- **logs**: write a daily vault snapshot with logs.py snapshot
- **logs**: take the snapshot after each feedback and outcome event
- **journey**: cite capabilities and drop the persona type
- **capability**: add a draft status and a lighter shell
- **links**: show the coverage of each capability in the index
- **onboarding**: guide the documentation path and lighten the PRD gate
- **opportunity**: compute promoted and let a requirement record its opportunities
- **transition**: activate requirements from done tickets and report replaced ones
- **feature**: group requirements and drop the opportunities link
- **ticket**: add the blocked status
- **artefact**: tag every gate line script or review
- **transition**: decide script lines and return only review lines
- **setup**: add the factory vault setting and the headless gate contract
- **entries**: move answered, dropped and replaced entries to the history
- **check**: resolve entry references in the shared history
- **memlog**: keep what is worth sharing in the history at the audit

### Fixed

- **tools**: copy check_roadmap again, skip only <repo>:<ID> citations
- **package**: keep the duty line from breaking numbering and the done-ticket rule
- **logs**: make the snapshot tests portable and document the git date limit
- **package**: drop the persona row from the vault README
- **knowledge**: align the spec with the requirements-first checks
- **skills**: say to_confirm in the headless gate paragraphs
- **artefact**: tag the gate lines added by the sibling plans
- **entries**: handle history_only with replaces and list the keep choice

### Changed

- **product**: gather what comes in under product/inbox
- **repo**: remove archive/, cite removed files at tag v0.3.0
- **repo**: move design/ to knowledge/, product/ to delivery/
- **repo**: describe the knowledge and delivery split, re-render flow
- **repo**: apply the review of the README, AGENTS and delivery map
- **knowledge**: bring the status up to 0.3.0
- **delivery**: close 0.3.0 on the roadmap, carry G-016 and G-002/3 over
- **delivery**: say what G-002 still needs, name 1.0.0 in the ideas
- **tools**: take check_roadmap from the umbrella, skip <repo>: IDs
- **delivery**: point to the umbrella's working loop
- **delivery**: say the roadmap's horizons summarise ideas.md
- **knowledge**: map the artefact model and its evidence for 0.4
- **knowledge**: add the user's feedback to the 0.4 artefact brief
- **knowledge**: record the progressive-documentation, capability, journey and opportunity verdicts in the 0.4 brief
- **knowledge**: make an opportunity become requirements, not a feature, in the 0.4 brief
- **knowledge**: add the requirement, feature, ticket, persona and other verdicts to the 0.4 brief
- **knowledge**: settle the 0.4 verdicts, drop the persona type in the brief
- **knowledge**: add the cross-cutting topics of the 0.4 artefact review to the brief
- **knowledge**: settle the cross-cutting topics of the 0.4 artefact review
- **knowledge**: write the decision log of the 0.4 artefact review
- **delivery**: add two factory feedback entries for v0.6 to the inbox
- **knowledge**: record D71 to D75 from the 0.4 artefact review
- **delivery**: commit 0.4.0 with five new gaps and retarget G-005, G-012, G-018
- **knowledge**: draw the 0.4.0 artefact model and point the backlog at it
- **delivery**: plan the 0.4.0 template version duty (G-023)
- **delivery**: plan the 0.5.0 vault snapshot (G-024, REQ-03.10)
- **delivery**: add G-025 and G-026 to 0.5.0 from the factory's D15 and D16
- **delivery**: mark the 0.4.0 template version duty done (G-023)
- **delivery**: triage the feedback inbox, add G-027 and G-028 to 0.5.0 and REQ-07.21
- **delivery**: plan the vault snapshot build (G-024)
- **delivery**: plan the four remaining 0.4.0 items
- **knowledge**: specify the vault snapshot's triggers and format
- **package**: describe the vault snapshot in the privacy help
- **delivery**: mark the vault snapshot done in the 0.5.0 backlog
- **package**: open the vault README with what the method does for POs and analysts
- **knowledge**: drop personas and describe the guided onboarding
- **knowledge**: describe the requirements-first flow and update the fixtures
- **knowledge**: describe the tagged gates and the factory vault
- **knowledge**: describe the shared history of decisions and questions
- **delivery**: mark the 0.4.0 backlog items done
- **knowledge**: replace the artefact model diagram with the 0.4.0 model

## [0.3.0] - 2026-10-11

Headless mode for the 11 skills of the feature path, an automated routing test, and agents that save the vault's progress with the user's yes.

### Added

- **tools**: check that package copies match their design source
- **logs**: record a structure summary with each feedback
- **tools**: read the routing cases from the routing test
- **tools**: run the routing cases through Copilot CLI and score them
- **release**: run the routing test from the release check on request
- **tools**: check that failed release-log items cite a gap
- **headless**: add the headless contract and its result schema
- **headless**: prepare the run vault and check the inputs
- **headless**: run a session through the SDK and check its result
- **headless**: add the Headless section to four skills
- **headless**: add the Headless section to three more skills
- **headless**: add the Headless section to the last four skills
- **tools**: check the Headless sections of the skills
- **headless**: chain headless runs on one vault
- **acceptance**: add the headless chain scenario
- **headless**: add the container image and the chain gate item
- **tools**: check the roadmap against the release backlogs
- **tools**: list unfinished backlog items in the release log
- **scripts**: add vault_git.py to save the vault's progress safely
- **skills**: add agf-git, run by the supervisor
- **skills**: offer to save at the end of the artefact skills

### Fixed

- **package**: align the three copies that drifted from their design source
- **logs**: write the structure summary as a list the vault reader parses
- **headless**: avoid the word « vault » in the Headless sections

### Changed

- **design**: record D68 and D69, the headless status and credit rules
- **design**: record D70, the agents look after the vault's git
- **product**: digest the intranet PRD test and queue 7 remarks
- **quality**: run the copy check with the other checks
- **design**: add the structure summary to REQ-03.5 and the layout
- **help**: say that a feedback records the structure of the vault
- **scripts**: drop the duplicate routing row left by the rebase
- **product**: record G-018, what an opportunity is and feeds
- **product**: move the release logs under product/releases
- **product**: move design/backlog.md to product/ideas.md
- **product**: move the insights under product/feedback
- **product**: define the version roadmap and the release backlog
- **product**: plan 0.3.0 and 1.0.0 as release backlogs
- **repo**: drop the submodules, keep references in inbox/sources
- **design**: archive the built vault README brief
- **design**: let agf-git save progress with consent (D70)
- **product**: mark the G-017 item of the 0.3.0 backlog done
- **agents**: replace the objective with how work flows
- **readme**: make the README a map of the repository

## [0.2.3] - 2026-10-10

A one-step installation, a French README in every installed vault, and agents that hand over to each other.

### Added

- **package**: name Neurones everywhere, explain its token, rename the success KPI
- **package**: let an agent start the responsible agent's skill itself
- **setup**: refuse an older package and report what an apply removes
- **installer**: ask only the folder and end on one message
- **setup**: default to external mode and ask only for the repositories
- **setup**: end the installation on a choice between a presentation and starting
- **package**: ship a French README with the installed vault

### Fixed

- **check**: skip an avoided word inside a longer glossary term
- **setup**: ask for the project URL in plain words and link the remote

### Changed

- **releases**: add the 0.2.2 release log
- record the 0.2.2 pilot release
- move the golden path to testing/
- move the release logs to releases/<version>/
- archive the finished briefs and rename the roadmap to backlog
- add the inbox and describe the new repository layout
- say where built briefs go
- **product**: add the feedback inbox and the triage procedure
- **product**: seed the gap register
- list product/ in the repository layout
- **product**: apply the review of the inbox and the gap register
- drop the next branch convention
- **product**: version the gaps and settle the pending release items
- **design**: defer the editing of an active requirement as REQ-07.20
- **product**: triage the inbox into gaps G-008 to G-016
- **product**: cite the commit that closes G-013
- **product**: add the product status
- **product**: add the product roadmap
- **product**: list the status and the roadmap in the layout
- **product**: add the insights procedure
- **product**: add the digest of the pilot kick-off
- **product**: queue the kick-off candidates for the triage
- **product**: report the glossary-avoid false positive
- **product**: correct the glossary-avoid false positive count
- **design**: record the headless mode decisions
- **headless**: add the spike runner and its Docker image
- **headless**: run the agf-feature spike and write it up
- **design**: add REQ-04.10 headless skills and plan G-016
- **design**: renumber the headless decisions and open two questions
- **headless**: correct the spike findings after review
- **routing**: add the handover cases for G-013
- **product**: record the live check of G-013 in VS Code
- slim AGENTS.md to the decisions in force
- **help**: say a persona is a lean role profile, not a biography
- **design**: drop the journey citation from the feature and story examples
- **product**: add G-017, the agents look after the vault's git, and settle the README
- **design**: record D62, the one-step installation and external by default
- **help**: keep the presentation to what the method certainly does
- **design**: brief the README of an installed vault
- **package**: write the README text of an installed vault
- **agents**: make D2 the diagram convention for team docs
- **package**: add the links between artefacts to the README
- **package**: draw the README schema as design and planning boxes
- **package**: show the artefact links as a D2 diagram in the README
- **package**: shrink the artefact links diagram and add the PRD links
- **package**: lay the artefact links out wide and show them smaller
- **package**: stack the artefact links again and name the PRD box
- **package**: thin the arrows of the artefact links diagram
- **package**: link opportunities to capabilities in the artefact diagram
- **package**: reduce the font and the size of the artefact diagram
- **design**: export the artefact diagram in full resolution
- **design**: note the two sizes of the artefact diagram
- **package**: set the artefact diagram font to 14 px
- **design**: add REQ-01.15, the README of an installed vault
- **product**: close the gaps fixed in 0.2.3

## [0.2.2] - 2026-10-09

The editor client never blocks an installation, and VS Code is found outside the PATH.

### Fixed

- **scripts**: find the editor clients and never block on them
- **setup**: show only the prerequisites to act on
- **package**: find VS Code outside the PATH in the installer

### Changed

- **releases**: add the 0.2.1 release log
- record the 0.2.1 pilot release
- **releases**: record the 0.2.1 Windows test

## [0.2.1] - 2026-10-09

The Windows installer, joining a vault from it, and an external vault with no code repository.

### Added

- **tools**: add the release check
- **package**: add the Windows installer
- **package**: join a vault from the Windows installer
- **tools**: check joining an installed vault
- **tools**: check an external install with no repository

### Fixed

- **scripts**: check sh on Windows and name the Scoop commands
- **scripts**: accept an external vault with no code repository

### Changed

- record the 0.1.0, 0.1.1 and 0.2.0 pilot releases
- **releases**: add the 0.2.0 release log
- **design**: make the release check a release step
- **releases**: record the 0.2.0 release check
- **help**: install on Windows with one double-click
- **help**: join a vault from the Windows installer
- **setup**: start an external vault with no code repository

## [0.2.0] - 2026-10-09

The feature path: features, tickets, breakdown, review and the next opportunity.

### Added

- **artefacts**: ship the feature and ticket definitions
- **scripts**: fork BMAD's tickets.py for next and status
- **scripts**: wire tickets and features into the vault scripts
- **scripts**: add ID renumbering and capability renaming
- **scripts**: check pinned company standards
- **skills**: add agf-scaffold
- **agf-scaffold**: add the skill and agent templates
- **skills**: fork bmad-ticket into agf-ticket
- **agf-ticket**: add the ticket and validation references
- **skills**: fork bmad-ticket slicing into agf-breakdown
- **agf-breakdown**: add the slicing references
- **agf-review**: fork word_metrics.py
- **skills**: fork bmad-review into agf-review
- **agents**: add the agf-dev agent
- **skills**: add the agf-next-opportunity workflow
- **agf-next-opportunity**: add the ranking reference
- **skills**: add agf-feature
- **agf-feature**: add the outcome and validation references

### Fixed

- **scripts**: give ids.py next the --feature option for tickets
- **skills**: align breakdown, feature and next-opportunity with design
- **tools**: match whole criterion IDs in the acceptance coverage
- **scripts**: skip malformed entries when numbering
- **scripts**: never remove what the package does not hold
- **scripts**: fail loudly on unknown IDs and unreadable tickets
- **scripts**: report a partial Confluence crawl
- **scripts**: never overwrite a feedback entry
- **scripts**: cite only proposed requirements in coverage
- **skills**: write agf-scaffold in English
- **artefacts**: recopy the spike checklist
- **tools**: keep ruff out of the reference sources

### Changed

- **tools**: add the B, C and D acceptance checks
- **fixtures**: add the factura-after-b, -c and -e vaults
- **fixtures**: add the subvia-after-b and -d vaults
- **help**: describe the feature path, tickets and review
- **help**: describe scaffolding a team's skills and agents
- **agents**: order the menu items as in triggers.md
- **tools**: check that skills call scripts as they are built
- **tools**: check the glossary's words to avoid in shipped French
- **tools**: warn on French instructions in skills
- **tools**: refuse to build the zip from a dirty package
- **scripts**: prove transition.py writes only the status
- **help**: describe the 0.2.0 git path without version numbers
- **tools**: check formatting with ruff
- **golden-path**: move the Factura journey after the bug
- record the ticket cap and pin ruff
- **tools**: pin the update scenario's versions

## [0.1.1] - 2026-10-09

The build decisions reviewed after the pilot release.

### Added

- **artefacts**: give every artefact a decisions section
- **scripts**: print JSON from brain.py and pick_methods.py
- **scripts**: create cap-nfr with ids.py

### Changed

- **tools**: read the structural keys from the inventories
- **design**: record the accepted build decisions
- read the package version from the manifest

## [0.1.0] - 2026-10-09

First release, for the pilot teams.

### Added

- add company HTML design system
- **agents**: add the 0.1.0 agent sources and the shared template
- **schemas**: ship the agent, skill, artefact and config schemas
- **scripts**: fork BMAD's resolver as resolve.py
- **scripts**: report invalid overrides and list surfaces
- add the shared findings format
- **scripts**: add the Confluence reader
- **scripts**: convert Confluence pages to Markdown
- **company-knowledge**: ship the enterprise constraints as received
- **scripts**: add company_knowledge.py
- **skills**: add agf-company-knowledge
- **hooks**: adapt the company usage hooks to the vault log
- **scripts**: add logs.py for events, feedback and author
- **skills**: add agf-feedback
- **artefacts**: ship the 0.1.0 artefact definitions
- **scripts**: add vault.py, the one reading of the vault
- **scripts**: add ids.py to allocate IDs and file names
- **scripts**: add entries.py for decisions and questions
- **scripts**: add transition.py for status changes
- **scripts**: add agents.py, the agent generator
- **scripts**: add catalogue.py
- **scripts**: add setup.py status
- **scripts**: add setup.py setup, planned then applied
- **skills**: add agf-setup
- **scripts**: add check.py, the consistency check
- **scripts**: add links.py for reverse links and overviews
- **scripts**: fork BMAD's memlog as the session log
- **skills**: fork bmad-prd into agf-prd
- **agf-prd**: add the PRD, KPI and glossary references
- **skills**: add agf-capability
- **agf-capability**: add the requirement and validation references
- **skills**: fork bmad-architecture into agf-architecture
- **agf-architecture**: fork lint_spine.py as the validator
- **agf-architecture**: add the reviewer gate and validation
- **skills**: add agf-ux
- **agf-ux**: add the journey and validation references
- **skills**: add agf-opportunity
- **agf-opportunity**: add the capture and validation references
- **agf-brainstorming**: fork brain.py and translate its catalogue
- **skills**: fork bmad-brainstorming into agf-brainstorming
- **skills**: fork bmad-forge-idea into agf-forge
- **agf-elicitation**: fork pick_methods.py and translate methods
- **skills**: fork bmad-advanced-elicitation into agf-elicitation
- **skills**: fork bmad-party-mode into agf-party-mode
- **skills**: fork bmad-customize into agf-customize
- **skills**: add the agf-onboarding workflow
- **agf-onboarding**: add the extraction and brownfield references

### Fixed

- **skills**: write the merged skills' instructions in English
- **tools**: run the quality steps without stdin
- **hooks**: exit 0 and continue when jq is missing

### Changed

- refine method requirements and design decisions
- refine customization and HTML theme requirements
- refine v0 scope and code knowledge requirements
- organize design artifacts under design/
- ignore local clones, tool dirs and OS files
- **design**: move design system under design/
- **design**: lock templates, defer research attributes
- **design**: review requirements for v0 scope
- **design**: add design process and vault layout
- record agent, supervisor and v0 scope decisions
- rewrite README for the design phase
- add git and changelog conventions
- **design**: settle v0 artefact types, IDs and layout
- **design**: record Graphify review and code-graph brief
- **design**: add the 13 v0 artefact type definitions
- list design/artefacts in the repository layout
- **design**: inline Graphify evidence, fix step 7 indent
- **design**: drop gitignored path from step 7 evidence
- **design**: settle memlog, sessions and living documents
- **design**: apply step 4 rules to the artefact templates
- describe the approach and repository contents in README
- **design**: generate shipped agent files from source and custom
- **design**: inventory BMAD scripts for step 5
- ignore bmad-method under its lowercase name
- **design**: make KPIs optional, add opportunity deadlines
- **design**: settle scripts inventory, config and override merge
- **design**: rework the code-graph brief
- **design**: rebuild the code graph as a local cache with contracts
- **design**: close step 5 with flows, hooks and prerequisites
- **design**: add a coverage check to the feature breakdown
- **design**: list design steps by ID and add the golden-path check
- **design**: record the VS Code check of the code graph
- **design**: settle skill outcomes in the usage log and script names
- **design**: complete the French pass (steps 6 and 7)
- describe the pieces being built and the progress so far
- **design**: finalise the code-graph brief after the prototype
- **design**: defer v1 items to the roadmap
- name the workflows each agent runs and the French pass
- **design**: load the method glossary through persistent_facts
- **design**: defer the whole code graph to v1
- **design**: add the roadmap built from the deferred requirements
- **design**: put the reworked code graph on the v1 roadmap
- **design**: read code without a graph in the French pass
- **design**: write the v0 golden path (step 8)
- **design**: design the default company knowledge (step 10)
- **design**: add the enterprise constraints as the default company knowledge
- **design**: align artefact examples with the golden path
- **design**: add a Confluence reader script (REQ-17.4)
- **design**: add the implementation plan (step 11)
- **design**: add a step completion check prompt
- **design**: settle the golden path questions that shape the build
- **design**: wire the company knowledge into the architect
- **design**: record what the pilot must answer and its constraints
- **design**: drop the user-invocable check from skill validation
- pin BMAD and ai-workspace as submodules under sources
- **design**: close step 11 with pilots, release and support
- **design**: ship the corpus from its owners, not the repo root
- **design**: run CI on Jenkins, the company standard
- align the README with the v0 scope
- **design**: use the Jenkins wording in REQ-16.7
- **design**: keep shipped scripts in LF with a .gitattributes block
- **design**: ask the feedback question once after onboarding
- **design**: rework the implementation plan after its final review
- **golden-path**: add the update flow and the extra skills
- **design**: ship only built skills in 0.1.0, no stubs
- re-pin BMAD at 4f61d4e7, the revision the design cites
- **design**: move ideation and customize into 0.1.0, record BMAD forks
- **design**: defer consumption records from the usage log
- **design**: build the outdated-template check with the first change
- **french**: merge three help topics into artefacts.md
- **design**: limit the .gitattributes block to the bash hooks
- **design**: make company knowledge search a simple grep
- **design**: check company standard pins from 0.2.0
- **design**: print the capabilities overview on request
- **design**: check generated agents with three states, no hash
- **design**: move the HTML validation report to the roadmap
- **design**: drop the KPI guardrails field
- **golden-path**: align with the 0.1.0 scope and the simplifications
- **design**: fix small inconsistencies found by the BMAD review
- **design**: settle the build plans' scope and git workflow
- **design**: ship the artefact conventions and run script validators
- add the package skeleton and the dev tooling
- **tools**: fork BMAD's skill and file-reference validators
- run the quality checks on Jenkins
- **tools**: add the zip builder and the changelog generator
- **tools**: check shipped definitions against the schemas
- **tools**: write the fork recipe for skills
- give the shared test helpers unique module names
- **help**: write the method, agents and artefacts topics
- **help**: write the install, git, customization and privacy topics
- **routing**: add the routing test vault
- **design**: record the Copilot CLI hook spike
- **tools**: add the acceptance checker with Factura A checks
- **fixtures**: add the factura-after-a vault
- **fixtures**: add the subvia-after-a vault
- **tools**: add the setup, update, E and F checks
- run the acceptance checker on every fixture
- sort the manifest's skills
- **agents**: record the build phase, layout and conventions
- **agents**: separate the glossary terms from the words to avoid
- **package**: remove redundant .gitkeep files

