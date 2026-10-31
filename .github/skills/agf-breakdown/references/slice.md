# Découpage

Cuts a `validated` feature into stories, spikes and bugs.
The user's preference on how to cut comes first; the rules below are the default.
Everything the user reads is French and follows `{project-root}/agf-method/glossary.md`.

The feature is the unit of change: its folder `product-delivery/features/ftr-<nnn>-<slug>/` holds its tickets, and the requirements are the source the tickets are cut from.
A ticket is one slice that a single working session, starting from the ticket, its feature and its requirements, plans and finishes.
A story is an implementation slice sequenced to reach the feature's "done when" checks, not necessarily a user-visible slice: an enabler, or work a person must do, is a story too.

## Learn the product first

1. Start from the feature and its requirements (`agf-method links requirements --feature <ftr-nnn>`; open a requirement's file only to read its criteria in full): why, expected outcome, scope, "done when" checks, and each requirement's acceptance criteria.
   Read the personas and journeys the requirements rely on when the work is user-facing.
2. Read the architecture: `ARCHITECTURE.md`, the decisions folder (`product-knowledge/architecture/decisions/`, where only the `accepted` decisions bind and a `superseded` one is history), and the repositories with `agf-method links repositories` (name, remote, `kind`, stack, contracts, CI and test commands, so a set-up story reads them instead of guessing); then the code: greenfield or brownfield, one repository or several, team, service and screen boundaries, vocabulary.
   Read the areas the slices will touch, enough to draw slices that do not collide.
3. Read the code of every declared repository with Copilot's search and read tools, and cite what you found as `<repo>:<path>`.
   Work that reads a lot and returns a little (learning a repository, a long document) runs in a subagent that returns a compact summary; when subagents are unavailable, say so and continue inline.
4. For each verification a ticket will claim (a test command, a build, a pipeline job), check where it can run: read the repository's CI file and the test command from `agf-method links repositories`, and compare the services the tests need (a database, a vault, a queue) with those the CI job provides.
   A verification that cannot run where the ticket claims is rewritten to one that can, or the ticket carries an open question naming the missing service; never claim a check that its CI cannot run.
5. Tell the user what you read and what you concluded, including which repositories are empty (see "Empty repositories"); ask what is wrong or missing and whether there are other references.
6. Where a requirement contradicts the code or the architecture, say which one and what each says, and offer to write it as an open question of the feature (`agf-method entries question`); never settle it silently.

## Empty repositories

For each declared repository that is not `readonly` and that the feature changes, decide whether it holds code to extend.
Look at its clone in the vault's `repositories/<name>` (external mode; in embedded mode the application repository is the vault root) and at its entry in `{project-root}/agf-method/config.toml`.
A repository is empty when its clone holds no source beyond the version-control files, a README or a licence, or only a bare starter without the stack the architecture's « Pile technique » names.
When the clone is absent, do not guess: put an open question on the first story of that repository (the clone is missing, so its state is unknown) and go on.
An empty repository gets one set-up story first, before the tracer bullet; every behaviour story of that repository lists it in `depends_on`.

## Ask the questions that decide the split

Use what is already known.
Ask only the questions that change the split: what is first worth demoing; what is least certain; what the first piece will teach about the rest; whether the user already has a cut in mind; how the team usually cuts.
Group related questions and say which answer you would pick and why.
When the user states how their team cuts, follow it; offer to save it with `agf-customize` only if it is a standing rule.

## Cut the feature

Plan the whole feature, not only its next ticket.
Draft one set, in build order, before any ticket is written.

- **Tracer bullet first.** The first ticket is the thinnest slice that crosses every layer the feature touches and can be demonstrated; it teaches what the rest depends on.
- **Parallel work.** Draw slices along boundaries that do not collide (different services, screens, modules), so two people or two sessions can work at once; name which tickets can run in parallel.
- **Deferred scope.** What the feature's scope puts out stays out; a cut-down version of a requirement is written as a deferred scope, with the reason, never silently dropped.
- **Cover everything.** Every acceptance criterion of every functional requirement, and every non-functional requirement, that names the feature is cited by at least one ticket.
  A ticket cites a criterion as `req-<nnn>#ac<n> « <titre du critère> »` (the title as it is when the ticket is written, which `agf-method check` compares), never restates it, and says in plain text which part it delivers when it delivers only part.
  A check the requirements do not state (migration, flag, roll-out, a failure path) is a story-only criterion `c<n>`.
  When a criterion counts business scenarios (« les 5 cas de facturation »), the ticket names the key of the verification report that identifies one scenario (a test case's name or ID in the test report), so the count is checked in the report and a scenario is never mapped by guesswork.
- **Prerequisites.** Each ticket lists in `depends_on` the tickets that must be done before it can start (`sty-`, `spk-`, `bug-<nnn>`): only a real dependency, not the build order.
- **Interface changes.** For each row of the feature's « Évolutions d'interface », the first ticket of the feature, after any set-up story, is a story « appliquer l'évolution de l'interface <nom> », in the repository that owns a provided interface (the repository its `Emplacement` in `## Interfaces` starts with) or, for a consumed one, in the repository that calls it (inferred like any story's repository).
  Every story that provides or consumes that interface lists it in `depends_on`.
  The stories cite the change in « Références » as « interface <nom> (`<fichier>`) — <opération ou topic> », the file name only, never a path, and the operation as a backticked `` `<interface>#<operationId>` `` when the spec has one (`agf-method check` verifies it).
  A feature with « Aucune. » has no such story.
- **Set-up slice.** A recognised kind of story: `role: devops`, `repositories: [<that one repository>]`, a delivery-only story that says so in its description and cites no requirement criterion.
  Its criteria are the stack's observable start as the architecture's « Pile technique » names it, for instance a Spring Boot skeleton that serves `/v3/api-docs`, or an Angular skeleton with its `package.json` and a passing `ng build` (examples only: use the stack of the architecture).
  Done when the repository builds and starts as that stack says, with nothing of the feature in it; behaviour comes in the stories that depend on it.
  It counts apart from the cap of eight behaviour stories.
- **Design foundation.** When the product's design (« Marque et style ») names an interface system and the feature builds screens, the first front story is a delivery-only enabler: it installs the tokens, the typography and the navigation shell in the front repository's global styles, and every screen story depends on it.
  A feature whose front already carries that foundation has no such story; the check is the global stylesheet, read as `<repo>:<path>`.
- **Verification.** Each ticket says how it will be checked: the criteria it cites, its own criteria, or one `Vérifier :` line for a draft.
- **Unknowns.** An unknown that must be settled before building is put to the user: answer it now, record it as an open question of the tickets it affects (blocking when it gates the start), or cut a spike when they ask for one.
  A spike is written only when the question gates work and a person must settle it; an unknown that touches several features is a decision for the architecture or the PRD, not a spike.
- **Spike owner.** The factory builds stories only, so a spike needs a named owner at the cut.
  A spike has no `role` field today, so the owner is an open blocking question on the spike (`agf-method entries question`), with a person's role as `Responsable` (« product owner », « architect ») and a text that says what must be settled.
  A story of a validated feature depends on a spike only when that owner is named; otherwise the story carries the open question itself, or the spike is not cut.
- **Bugs.** A bug is cut only for a known defect the feature must fix on the way; it cites the requirement it breaks.
- **Delivery-only ticket.** A migration, flag or set-up with no requirement says so and why in its description.
- **Size.** Past eight behaviour stories, offer to split the feature first; interface stories (one per row of « Évolutions d'interface ») and set-up stories count apart from that cap and are listed apart in the draft, and no feature decision needs to restate the exception; a split is a new feature through `agf-feature`, with the requirements moved, never a hidden second set.

Present the draft with, for each ticket, the type and title, the criteria it cites, its prerequisites, what exists when it is done and how it is verified.
Name the tracer bullet, the parallel work and the deferred scope.
With the approval question, ask once whether the user wants to change a description, a prerequisite or a reference on any ticket.
A note holds only what the user said, in their words.

## When the picture changes

When delivered work changes the picture, revisit the whole remaining set with the user.
Update tickets that are not started in place, keeping their IDs, through `agf-ticket`; do not rewrite a `done` or `in-progress` ticket as a new one.
Run the set check of `validate.md` on the revised set before the user approves it, and record the reason as a decision of the feature.
A ticket that is no longer needed is dropped through `agf-ticket` with its reason, never deleted.
