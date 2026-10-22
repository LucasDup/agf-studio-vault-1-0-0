# Journey: key flows, steps and requirement links

Read by `SKILL.md` before creating or updating a journey.
Forked from `bmad-ux`'s Key Flows guidance (protagonist, numbered steps, climax, failure path): the flows live in journeys, never in the experience document (D85).
Everything written into the artefact is French.

## Have a real session told

1. Ask for a lived session, not an ideal: who, in which situation, with what in hand, for what outcome.
2. The protagonist is a role in a situation (« gestionnaire d'une TPE, lundi matin, une facture est en retard »), never a first name or a real person; it is told in the « Protagoniste et contexte » section: what the role wants, what is observed, what is assumed, each with its origin tag.
3. Mirror verbatim the names the sources define (functions, screens, product glossary terms).
4. Ask open questions ("and then?", "what does she see at that point?"); never invent the missing step, record it as an open question.

## Cut into steps

- One action per step, numbered `s1`, `s2`… in order; an ID cited elsewhere (`jrn-004#s3`) never changes: a new step takes the next free number, nothing is renumbered.
- « Action de l'utilisateur » is from the user's side; « Résultat visible » is what the user observes, not what the system does inside and not a described screen.
- A step the system performs alone says « aucune, le système agit ».
- The « Origine » column gives each step its origin tag and, when it is not obvious, its source in a few words; a step with no source is `[hypothèse]`.
- The climax is the step where the protagonist gets the value of the journey: bold in the table, and « Moment clé » says in one or two sentences why it matters to them.

## Link the journey and each step

- `capabilities` lists the capabilities the journey goes through (at least one).
- The « Requirements » column lists what the step relies on: a requirement (`req-014`, or `req-014#ac2 « Envoyée »` for one acceptance criterion, with its title as it is when the step is written) or a capability (`cap-relances`) when no requirement is written yet.
- A requirement is cited, never copied.
- A step outside the product writes « hors produit » instead of a requirement.
- A step with neither requirement nor capability is a finding: tell the user, keep the journey `draft` and write no requirement here.
- Every requirement or capability cited exists and is not `retired`; a `proposed` requirement is fine.

## Alternative and failure paths

- Each starts from a step ID (`s3`) and says what the user does or sees instead, then how the journey recovers, is abandoned or ends, with the requirements concerned.
- Cover at least cancellation, error and the main variant of the normal path; when none applies, one line says why.

## Points de friction

- Optional section: today's friction, each with its evidence by ID (`opp-nnn`, `bug-nnn`, requirement) and its origin tag.
- Proposed improvements belong in a feature, not in the journey.

## One goal, one journey

A second goal is a second journey.
No visual description (colours, layout, components): that is design, outside v0.
