# Artefact conventions

Rules shared by every artefact type in this folder.
Templates follow them and refer to this file instead of repeating it.
Model-facing: written in English; everything a user reads in an artefact is French.

## Placeholders, comments and titles

- Placeholders are written `<…>`, in French: `<titre>`, `<rôle>`.
- Model guidance sits in English `<!-- -->` comments and is removed when the artefact is written.
- The first heading of an artefact with an ID is `# <id> · <titre>` (`# ftr-002 · Relances automatiques des factures impayées`).
  Living documents (PRD, product glossary, architecture, design, experience) have no ID: their first heading is `# <titre>`.
  An `adr` and a `screen` have one: their first heading is `# <id> · <titre>` (`# adr-004 · Exception : l'export comptable lit la table des factures`).
- An optional section that does not apply is omitted, or says in one line why it does not apply; never "N/A".

## Frontmatter

- Keys in this order: `id` (absent for living documents), `type` (the artefact type, e.g. `requirement`), `title`, `status`, `template_version`, then the type's own fields, then its link fields; an `adr` ends with `accepted_on`, `decided_by` and `review_before` after its `supersedes`.
- Keys are English, lowercase, snake_case; status and other machine values are English.
- Every link field of the type is present, empty when unused (`[]` or `null`), so scripts and the model always find it.
- No dates and no authors: git has them; a view shows the role from the log, never a git author field.
  The one exception is the `adr`: `accepted_on` (written by `transition`), `decided_by` (a role) and `review_before` (a date, for an exception), because the decision's day and role are read by `check` and the gate.
- Before an artefact skill changes an artefact whose `template_version` is lower than its type's, it brings the artefact up to the current template first: every field and section of the template present, a status or field that no longer exists mapped to its successor or removed with a decision recording it, `template_version` raised.
  Then it makes its change; `agf-method check` reports the artefacts still outdated.
- A `done` artefact is the record: it is never reshaped to a newer template.

## Origin of evidence

Every fact used as evidence carries its origin.

| Origin | Frontmatter value | Tag in the body |
|---|---|---|
| Stakeholder claim (someone said it) | `stakeholder-claim` | `[déclaré]` |
| Document | `document` | `[document]` |
| Measurement | `measurement` | `[mesure]` |
| Direct observation (seen in use or read in the code) | `direct-observation` | `[observé]` |
| Inference (not confirmed) | `inference` | `[hypothèse]` |

Choose the tag by where the fact comes from, not by how sure it is:

- `[déclaré]`: a person said it, for example a product owner saying that approvals take three days; cite the role and the organisation, never the name.
- `[document]`: a written source says it, for example a digest cited by its path (`inbox/digests/report.pdf.md`) or a company standard `ck:<id>`, never an original in the drop area.
- `[mesure]`: a figure measured by a tool or a report, for example 4 % of payments failing last month in the monitoring.
- `[observé]`: seen in use or read in the code by the author, for example a button that is missing on the screen, or a rule found in `payment.py`.
- `[hypothèse]`: deduced with no source and not confirmed, for example « users probably prefer e-mail ».

A value the agent proposed and a person accepted is recorded as proposed by the agent, with its reason, and accepted by the person's role, tagged `[déclaré]`, never `[hypothèse]` (the person's acceptance is what makes it hold) and never as the person's own choice: the decision's text reads « proposé par l'agent, accepté par <rôle> » and `Décidé par` is the role of the person who accepted it; while nobody has accepted it, the value stays `[hypothèse]` and no `Décidé par` names a person.

A hypothesis the author keeps is a decision tagged `[hypothèse]`, never an open question (D110, `knowledge/implementation-plan.md`): a ticket cannot become `ready` with an open question.
An artefact does not rely on a hypothesis as if it were established; a source or an observation that confirms it replaces the tag.

**Supplied sources** (exports, workshop reports, e-mails, spreadsheets) often hold names and personal data, which the vault records only by role and organisation.
A source an artefact relies on is first digested by `agf-inbox`, which writes the anonymised digest in `inbox/digests/<nom>.md`, committed and never deleted; prose cites the digest by its path and the anchor of the source section, one of the digest's `###` subsections (`inbox/digests/report.pdf.md#chiffres`), never the original in the drop area.
`agf-method check` reports a cited `inbox/` path that is not an existing file under `inbox/digests/` (`digest-missing`); it warns `digest-citation-section` on a digest cited with no anchor, with an anchor that is none of its `###` subsections, or that does not exist.
A source that lives elsewhere (a wiki space, a shared folder, a mailbox, named by role) is cited by its title, its date and where it lives, with the short excerpt the artefact relies on, so it stands alone if the source moves.

**Company standards** read through the company knowledge are `[document]` evidence, cited as a pin: `ck:<id>` and its version (`ck:7-securite#7-2-cryptographie@6e987c9`), never copied.
They are not links between artefacts and are not stored in frontmatter; the architecture lists them in "Standards hérités", other artefacts cite them in their provenance or constraints (`knowledge/company-knowledge.md`).

## Decisions and questions (REQ-16.7)

Decisions and questions are entries inside the artefact they concern, in its `## Décisions` and `## Questions ouvertes` sections.
They are written only by the entries script, through the artefact's skill; the model never writes or numbers them by hand.
The script also creates the two sections, « Décisions » first and « Questions ouvertes » second, with the first entry: a skill that writes an artefact leaves them out, and a missing one is inserted in that order.
The artefact holds only what is in force: an answered, dropped, moved or replaced entry leaves it for the shared history (below).

**Where they exist**

| Section | Types |
|---|---|
| `## Décisions` | every type (feature, PRD, capability, requirement, outcome, opportunity, journey, design, experience, screen, product glossary, story, spike, bug) except the architecture and the `adr`, which hold none (an architecture decision is itself an artefact) |
| `## Questions ouvertes` | opportunity, feature, PRD, architecture, design, experience, screen, capability, requirement, outcome, journey, story, spike, bug |

**IDs and citations**

- The ID of a retired capability is never reused: a revived area is a new capability.
- Local IDs `d1`, `d2`… and `q1`, `q2`…: the highest in the artefact and its history plus one, never reused or renumbered.
- Cited as `<artefact id>#d3`, `<artefact id>#q1` (`ftr-002#d3`, `sc-006#d1`); in living documents, `prd#d3`, `architecture#q1`, `design#d1`, `experience#q2`.
- An architecture decision is an artefact with its own ID, `adr-<nnn>`; a screen is `sc-<nnn>`; a repository is its declared name (a row of the architecture's `## Repositories`), which is not a link pattern: it is found in a story's `repositories` field and in `<repo>:<path>` references.
- An interface is a row of the architecture's `## Interfaces`, found by its name, which is not an ID. One of its operations is cited between backticks as `` `<interface>#<operationId>` ``, or `` `<interface>#<METHOD> <path>` `` when the spec has no operationIds (`` `gitlab-api#POST /projects/{id}/merge_requests` ``); the name may hold spaces, and the bare name cites the whole interface.
  `agf-method check` verifies the operation against the spec (`interface-operation`). The citation belongs in a story, a spike, a bug, a feature or the architecture; a capability and a requirement name an interface and never one of its operations.
  Read the operations with `agf-method links interfaces --name <interface>`, never from memory.
- Rows of a table carry an ID in their first column and are cited the same way: a journey's steps `jrn-001#s3`, a screen's states `sc-006#st4` (local to the screen), the design's components `design#cp1`.
  Number in order, add new rows at the end with the next free number, never renumber: a ticket may cite the ID.
  A full rewrite of the design or the experience does not restart the `cp`, `sc` and `st` numbering: new items continue.
- Test tag of a criterion: its ID with `#` replaced by `-` (`#` starts a comment in Gherkin), prefixed with `@`: `req-014#ac2` gives `@req-014-ac2`, `sty-005#c1` gives `@sty-005-c1`, a requirement cited whole `@req-020`, a story `@sty-005`.
  An acceptance scenario carries its criterion's tag and its story's tag, under one Gherkin `Rule:` per criterion.
  The tests live in the acceptance repository, never in the vault (D86); `agf-method links criteria <sty-id>` gives a story's criteria with their tags.

**Decision entry**

```markdown
- **d1** · 2026-09-22 · <décision en une phrase>
  - Raison : <pourquoi>
  - Alternatives écartées : <options et pourquoi>
  - Remplace : <ftr-002#d3>
  - À revoir le : <AAAA-MM-JJ>
  - Décidé par : <rôle>
  - Verdict : acceptée | refusée
  - Tests d'acceptation : <repository>@<commit>
```

`Alternatives écartées`, `Remplace`, `À revoir le`, `Verdict` and `Tests d'acceptation` are optional.
`Verdict` is allowed only on a decision of a `feature`, after `Décidé par`; the file shows the French words, while `agf-method entries` takes and returns `accepted` or `refused` (D105); the verdict in force is the latest, since a later decision replaces the earlier one (`Remplace`).
`Tests d'acceptation` is allowed only with a `Verdict`, right after it: the acceptance repository's name (as declared in the vault, lowercase), `@`, and the accepted commit (7 to 40 lowercase hexadecimal characters); no script checks that either exists (D86).
A decision is in force until a later decision, possibly in another artefact, names it in `Remplace`; the script then moves the replaced entry to the history.
An override is a decision that replaces another; a review verdict is recorded as a decision.
A decision is load-bearing when it changes what the artefact says, binds later work or records a gate's verdict; only load-bearing decisions are written in the artefact.
Any other choice goes to the history only (`"history_only": true` in the script's input).

**Question entry**

```markdown
- **q1** · 2026-09-22 · open · <question formulée pour qu'une personne puisse y répondre>
  - Posée par : <rôle>
  - Responsable : <rôle>
  - Bloquante : oui | non
  - À revoir le : <AAAA-MM-JJ>
```

| State | Label | Extra line |
|---|---|---|
| open | `open` | none |
| answered | `answered` | `Réponse : <id>#d<n>` (the decision that answers it), then `Texte de la réponse : <the decision's text>` |
| dropped | `dropped` | `Raison : <pourquoi>`, then `Fermée par : <qui>` when the closer is named |
| moved | `moved` | `Déplacée vers : <id>#q<m>` (the new open question in the target) |

A decision may answer several questions (one `answer` per question).
A decision that answers only part of a question is recorded with `agf-method entries answer … --partial`: the question stays `open` and gains `Réponse partielle : <id>#d<n>[, …]`; it is closed by a later `answer` without `--partial`, or dropped.
A moved question is first written in its target as a new open question `q<m>`, with the same date, text and fields and a field `Venue de : <artefact>#q<n>`; the target must take questions.
The script gives an answered, dropped or moved question its new state and extra line and moves it to the history, so `## Questions ouvertes` holds open questions only.
The answer becomes a decision of the artefact only if it is load-bearing.
`À revoir le` is optional, and `agf-method check` reports as information a decision or an open question whose date has passed.
A blocking open question stops a feature becoming `validated` or `ready` and the PRD becoming `active`; any open question stops a feature, a story, a spike or a bug becoming `done`.
A question blocks only the artefact it sits in: a question that must hold back another artefact is asked in that artefact, or moved there (`moved`).

**The shared history**

- One committed file per piece of work, `product-delivery/history/<name>.md`, where `<name>` is the memlog's session name (an artefact ID, `prd`, `architecture`, or `<YYYY-MM-DD>-<slug>`).
  It is not an artefact (no type, no ID), is written only by the scripts, and holds the same entries in the same format, each preceded by its origin line `Origine : <artefact id> · <reason> · <date> · <role> · r<n>`, the reason being `answered`, `dropped`, `replaced`, `moved`, `corrected` or `kept`.
  The date is the move's, the role is the one that caused it (the `by` of the decision, of the closing or of the correction; `--by` on `answer` and `move`), `-` for either when unknown (a line written before 0.9.0 has both as `-`), and `r<n>` counts the times the entry ID was written in this file, so `<file>#<entry>@r<n>` is unique.
  A replaced decision carries `Remplacée par : <id>#d<n>`, the decision that replaced it.
- A move writes the history first and the artefact second, so an interruption never loses an entry.
- Under `## Décisions` the artefact shows the decision in force and, where decisions were replaced, one line « n décision(s) remplacée(s), voir l'historique ».
- Entry IDs are unchanged by a move and never reused; citations such as `prd#d3` or `ftr-002#q1` keep resolving, because the consistency check looks in the history too.
  An entry is in exactly one of the artefact and its history.
- While an artefact is `draft`, its author may correct her own entry's text (`agf-method entries correct <id>#<entry>`); the earlier text goes to the history as `corrected`.
  From `validated`, `ready` or `active` on, an entry changes only by replacement.
- The promotion audit sorts the session log itself and asks the user at most one question, about the entries it cannot place, with a one-line summary of the rest.
- The promotion audit (REQ-16.8) adds a third outcome for a memlog entry: kept in the history (`agf-method memlog keep`, reason `kept`).
- Gates and the open-question rules read the artefact only.

## One focus per session

A session states its one focus at its start: a recipe step (`help/path.md`) or an artefact.
A topic outside the focus is never followed: it is recorded as an open question on the artefact in focus and listed at the end of the session (`agf-method links questions`).
When the focus reaches its « done », the agent says so, stops and names the next step of the recipe.

## The one exception to the owner's skill writing a living document

Only the owner's skill writes a living document, with one exception: the generated capability map of the PRD, written by `agf-method links index --into-prd` (D121), which `agf-prd` and `agf-capability` run after any change to a capability or a requirement.

## Questions to the user

When a skill has several questions for the user, it asks one per turn, never a list.
Each question shows the user's place and what remains, in French: « Question 3 sur 6 », and, when the count is not known, what is still to cover (« il reste les utilisateurs et le périmètre »).
The challenge stays: a vague answer is probed once, and an inference is confirmed (« je suppose que…, c'est bien ça ? »), not asked again from zero.
A skill states what the vault and the conversation already answer and asks only what is missing: a point they fully answer is closed with no question.
« Prochaine étape » is a statement, never a question: it is left out while a series of questions goes on and given once when the work stops.
The fast path of a skill is the exception: it batches the gaps by the user's choice.

## Finaliser un artefact : passe essentielle et passes optionnelles

Un skill qui finalise un artefact (PRD, feature, capability) le fait en deux temps, et le dit à l'utilisateur en une phrase : la passe essentielle suffit à avoir un artefact utilisable, chaque autre passe est facultative et peut attendre.

**Passe essentielle**, dans cet ordre :

1. La checklist du type.
2. Une revue : le skill review en revue critique (`adversarial`), au format de `findings.md`, dont le verdict est consigné comme une décision de l'artefact ; pas toute la série des revues.
   Pour une feature, la revue est la chasse aux cas limites (`edge-case-hunter`), avant `validated` ; l'utilisateur lit ce nom, le modèle l'identifiant.
3. Le tri des questions ouvertes (les bloquantes se résolvent une par une, les autres sont reportées avec un responsable et `À revoir le`), des tags `[hypothèse]` et des notes pour le responsable.
4. L'audit de promotion : chaque entrée du session log est capturée dans un artefact, gardée dans l'historique ou écartée, puis l'événement `captured` est consigné (REQ-16.8).
   Rien d'important ne reste seulement dans le session log.
5. Le statut (`active` ou `validated`) par `agf-method transition`, puis `agf-method check`.

**Passes optionnelles**, proposées une à une après la passe essentielle, chacune un point d'arrêt que l'utilisateur peut sauter : le reste de la revue, la réconciliation des entrées, le product glossary et les outcomes (PRD), le polissage.

Pour un premier PRD, une première feature ou une première capability (jamais `active` ou `validated` auparavant), la passe essentielle ne présente que les constats critiques, les autres attendent une passe ultérieure.
Sinon, le tri par gravité de `findings.md` s'applique.

## Statuses and gates

Statuses, transitions and gates are in each type's `artefact.toml`.
Every gate line starts with `[script]` (a script decides it) or `[review]` (a judgment does, confirmed by a person and recorded as a decision).
Each type's `artefact.toml` also holds `[artefact.gates_fr]`: the same status keys as `gates`, each a list of the same length and order, with the French sentence of each line, without its tag.
The English line stays the key everywhere (`to_confirm`, the `confirmed` input of `agf-method transition`, the script checks); the French text is what the user reads.
When a transition confirms at least one `[review]` line, `agf-method transition` records one decision in French that names the target status and lists the French texts of the lines confirmed, in the order of the gates; it records none when no line is confirmed.
A reviewer's decision in a factory vault confirms a line when it cites the English line or its French text.
Each status has a `kind` and a French display `label` in `[artefact.status.<status>]`: `initial` (the status a new artefact starts in, exactly one per type), `in-force` (alive and in use, including every working status), `closed` (finished: `done`) and `withdrawn` (given up or replaced: `dropped`, `retired`, `superseded`); a viewer reads them from `agf-method resolve --artefact`, while files and sentences keep the English value (D92).
`retired` and `dropped` are terminal: to revive something, create a new artefact that cites the old one.
Files are never deleted.
