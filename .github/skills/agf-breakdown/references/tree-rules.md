# Ticket tree rules

The rules the breakdown follows for the tickets of one feature.
They are checked on every draft set (`validate.md`) and by the scripts after writing.

## Where tickets live

- A ticket is one file `<id>-<slug>.md` in its feature's folder `product-delivery/features/ftr-<nnn>-<slug>/`; a ticket with no feature lives in `product-delivery/backlog/` and is not cut by this workflow.
- The feature is given by the folder, never by a field.
- IDs are allocated by `agf-ticket` (`agf-method ids next`); the breakdown never invents or numbers one.
- A ticket's file is its only record: there is no breakdown file, no plan file and no store.

## Status

- The six statuses are `draft`, `ready`, `in-progress`, `blocked`, `done`, `dropped`, changed only through `agf-ticket` (`agf-method transition set`).
- The breakdown leaves stories `draft`: a story becomes `ready` only once its feature is `ready` with an acceptance in force, which the Accept intent of `agf-feature` brings about (`agf-method transition` refuses it before); it writes spikes and bugs `ready` once their checklist passes; a ticket with a blocking question stays `draft`, and so does one citing a requirement whose `provenance.verified` is false (`agf-method transition` refuses `ready`: a person confirms the behaviour first).
- The breakdown never sets a ticket `in-progress`, `blocked` or `done`; the feature becomes `ready` through `agf-feature` (Accept), once the coverage check passes and the acceptance is recorded.

## Prerequisites (`depends_on`)

- Stored on the waiting ticket, listing only tickets of the same feature or of the backlog; the reverse view is computed by `agf-method tickets status --feature <ftr-nnn>`.
- A ticket can start when every prerequisite is `done` or `in-progress`; a `blocked` prerequisite counts as not started.
- No cycle, no unknown ID, no prerequisite that is `dropped`: `agf-method tickets status` reports them in `problems`; fix `depends_on` and run it again.
- Write a prerequisite before the ticket that waits on it, so its ID exists.

## Set check, the rules

A draft set passes when:

1. Its first ticket is the tracer bullet, with no prerequisite other than a spike that gates it, the set-up story of its repository, an interface story (« appliquer l'évolution de l'interface ») or a named enabler story; these come ahead of the tracer bullet and the tracer bullet may depend on them.
   An enabler story is a delivery-only story that names what the tracer bullet cannot run without (a start-up script, a CI service) and says so in its description; it cites no criterion and counts apart from the cap of eight behaviour stories.
2. Every ticket is one slice that a single session can finish; a ticket with more than about eight criteria is split.
3. Every acceptance criterion of the feature's functional requirements, and every non-functional requirement naming the feature, is cited by at least one ticket, as `req-<nnn>#ac<n> « <titre du critère> »`.
4. No criterion is copied: each is cited once and written in its requirement.
5. Every `depends_on` names a ticket of the set or of the backlog, with no cycle, and each dependency is real (the later ticket cannot start without the earlier result).
6. Tickets that can run in parallel do not depend on each other and do not touch the same area.
7. Every ticket says how it is verified.
8. Deferred scope is named and none of it is in a ticket; every feature scope item is in a ticket or in the deferred scope.
9. When the design names an interface system and the feature builds screens, a story installs its tokens, typography and navigation shell, and every screen story lists it in `depends_on`.
