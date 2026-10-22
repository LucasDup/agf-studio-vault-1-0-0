# Checklist: spike

Findings are reported in French. Run structure first, then content, then the gate of the target status.

## Structure (deterministic, mirrored in `artefact.toml`)

- [ ] Frontmatter keys in order: `id`, `type`, `title`, `status`, `template_version`, `requirements`.
- [ ] `id` matches `spk-<nnn>` in lowercase; `type` is `spike`; `template_version` is `3`.
- [ ] `status` is one of `draft`, `ready`, `in-progress`, `blocked`, `done`, `dropped`, and the change from the previous status is an allowed transition.
- [ ] `requirements` is a list (possibly empty) of existing `req-<nnn>` IDs, never paths.
- [ ] File name is `spk-<nnn>-<slug>.md`, in the feature folder or in `product-delivery/backlog/`.
- [ ] Sections present, in order: Description, Approche, Critères d'acceptation, Références; Décisions and Questions ouvertes only when not empty.
- [ ] `requirements` and `depends_on` are present (possibly empty); no `assignee`, `estimate`, `risk`, `parent`, tracker or date field.
- [ ] No Given/When/Then keywords in criteria: each criterion carries a `Vérification :` line.
- [ ] No template comments remain.

## Content (judgment)

- [ ] The Description is one sentence, a question, not a task or a solution.
- [ ] It names who waits on the answer (ticket IDs) and the decision the answer feeds.
- [ ] It is a spike and not a story: the output is knowledge, nothing shippable is built.
- [ ] The question is local to one feature; an unknown that several features adopt is routed to the architecture or the PRD instead.
- [ ] The Approach states a time box, steps proportionate to the question, and what a good-enough answer looks like.
- [ ] Options are compared on criteria that decide, not on every possible criterion.
- [ ] Criteria are load-bearing: each fails today and can only pass through this work; none restates the Approach.
- [ ] Each `Vérification :` says where the proof lives, concretely enough that someone else can find it.
- [ ] When tickets wait on it, the spike has an owner: an open blocking question names, as `Responsable`, the role of the person who starts it and says what must be settled; a story of a validated feature depends on a spike only then.
- [ ] One criterion records the answer where the waiting tickets will find it; one names who must accept it, by role.
- [ ] Requirement criteria are cited (`req-014#ac2`), never copied.
- [ ] No source-code path or snippet in the body; code evidence only as `<repo>:<path>` in Références, no names of people, no estimates.
- [ ] Terms match the product glossary.
- [ ] Prose is lean: every sentence earns its place.
- [ ] Questions and decisions follow the entry format of `conventions.md` and are local to the spike; nothing is settled by guessing; a `ready` or later spike has no open blocking question.

## Gates

- [ ] `ready`: the Structure and Content parts pass; the question, the waiting tickets, the time box and the good-enough answer are stated; every criterion has a `Vérification :` line; the analyst has reviewed the spike with the user; no requirement it cites has `provenance.verified` false.
- [ ] `in-progress`: the spike was `ready` (or `blocked`) and its work has started.
- [ ] `blocked`: an open question with `Bloquante : oui` names what blocks the spike, and its owner is who can unblock it.
- [ ] `done`: every criterion is verified and points to where the result lives; the answer is recorded where waiting tickets find it; the acceptors have accepted it; no question is open.
- [ ] `dropped`: a decision records why the spike is dropped (question no longer relevant, answered elsewhere).
