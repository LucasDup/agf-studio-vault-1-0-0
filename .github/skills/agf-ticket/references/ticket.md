# Writing a ticket

Read by `agf-ticket` for a create or an update of a story, a spike or a bug.
Forked from `bmad-ticket/references/ticket.md`, without estimation, store, refinement levels, `risk` or `hitl`.

A ticket starts from what is known: what exists when it is done, how it will be verified, what must not change, and what is already decided.
Ask only what remains unsettled, offering a default for each, then write the file from the type's template (`../artefacts/<type>/template.md`).
Its comments say what each section holds; its `example.md` is the level of detail to match, not to copy.

## Each fact lives in one place

- The requirement owns the behaviour and its acceptance criteria; the feature owns the why, the expected outcome and the scope; the ticket owns what is specific to its slice.
  Reference the source, never duplicate it.
- A story is one slice of its feature: one working session, starting from the story, its feature and its requirements, plans and finishes it.
  It need not be user-visible on its own, the feature is the unit of value.
  Several stories can cover one requirement.
- A story cites a requirement's criterion as `req-<nnn>#ac<n> « <titre du critère> »`, with the criterion's title as it is when the story is written, and never copies it: `agf-method check` compares the title (`criterion-text-changed`).
  When it delivers only part of a criterion, it says which part in plain text, on the line after the citation.
- Story-only checks (migration, flag, roll-out, a failure path the requirement does not state, a binding decision) are local criteria `c1`, `c2`, cited as `sty-<nnn>#c1`, in French Gherkin.
  Each one opens with `N. **<titre>** (`sty-<nnn>#cN`)`, the ID in backticks right after the opening parenthesis (text may follow it, « (`sty-<nnn>#c3`, couvre `req-<nnn>#ac2`) »): `agf-method links criteria` reads only that form, and `agf-method check` warns with `criterion-unparsed` on a numbered bold item it cannot read (G-235).
  A draft with nothing to cite yet carries one `Vérifier :` line.
- Prerequisites are `depends_on`, stored on the waiting side, and never restated in the body.

## Rules the template cannot carry

- Every sentence is short, declarative, in common words and the product glossary's terms.
  When the user's text misses this, offer the rewrite with the reason: show what is missing, not only what is written.
- Criteria are checkable without having written the code: one behaviour per criterion, false before the ticket and true after it, at the level of behaviour, not mechanics.
  Cover the happy path, the boundaries and the failure cases that matter; usually 3 to 8 in all, more means split.
- References name the nearest document, not the documents behind it, by ID (`adr-003`, `jrn-001#s3`), never by path.
  Code is the one exception: a ticket may cite what it rests on as `<repo>:<path>`, one line per path saying what it shows, in « Références » only.
- A ticket that provides, consumes or applies an interface change cites it in References as « interface <nom> (`<fichier>`) — <opération ou topic> »: the interface's name, the file name in the feature's `contracts/` folder and what it concerns, never a path; an operation of a known interface is also written as a backticked citation `` `<interface>#<operationId>` ``, which `agf-method check` verifies against the spec (D112).
  No script reads this line.
  When the code cannot match the agreed change, the ticket raises a question on the feature (`agf-feature`, `agf-method entries question`) instead of deciding alone, and the architect answers it.
- No source-code path or snippet in the body: the builder reads the repository.
  A `<repo>:<path>` line in « Références » is not that; it points at the evidence and copies none of it.
  A snippet stays only when it is the decision itself, not an illustration of it.
- A user-facing ticket links its design in References; criteria stay functional, layout lives in the design.
  When the screens or the design exist, cite the screens, states and components the ticket touches by ID (`sc-002`, `sc-002#st4`, `design#cp1`), never a copy of the row; a state is cited with its screen, because its ID is local to it.
  With no design, record as an open question that the builder will guess the layout.
- Severity on a bug (P0 to P3), proposed with a one-line reason; the user's value wins.
- A bug carries a reproduction and a cause hypothesis, never a fix.
  Missing steps: ask; unclear: tighten until someone else could follow them.
  Run them when cheap; if the behaviour already holds, say so with evidence and create nothing.
  Criteria include the tests for the condition found and fixed, and name the other valid outcome: proof that no change is needed.
- A spike names the question, who waits on the answer and where it is recorded.
  Its supporting material (what was read, tried or measured) lives in the spike's body.
  Its answer is recorded as an ADR in the architecture, through `agf-architecture`, or as a decision of the spike (`agf-method entries decision`).
  When tickets of several features wait on the answer, it is a decision that the features adopt: record it in the architecture or the PRD, not inside one feature.
- Open questions and assumptions are entries written by `agf-method entries question`, never prose in the body.
  An assumption is offered to the user; confirmed, it becomes a decision; corrected, the ticket changes.
  A question that gates the start is blocking and is settled with the user before `ready`.
  Never resolve any of them by guessing.

## Refining an existing ticket

Read the ticket and open what it references.
With the user: confirm they still agree with it; check its description against the current requirements, criteria and references; find what is missing, unclear or wrong; settle the questions that prevent starting.
Preserve its identity and its status.
A `done` ticket is never reshaped to a newer template.

## Self-review before the user sees it

Read it back: size, wording, references that resolve, consistency with the requirements it cites, each fact in one place.
Fix what you find; mention changes to the user's intent.
Then run `agf-method check --paths <file>`.
