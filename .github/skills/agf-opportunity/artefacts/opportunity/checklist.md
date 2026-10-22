# Opportunity validation checklist

Findings are reported in French.
Validation verdicts are given inline and recorded in the Disposition section when the status changes and as a decision of the opportunity.

## Structure

Deterministic, mirrored in `artefact.toml` for the consistency script.

- [ ] Frontmatter starts with `id`, `type`, `title`, `status`, `template_version`, in this order, then `capabilities` and `kpis`.
- [ ] `id` matches `opp-<nnn>`, the file is named `opp-<nnn>-<slug>.md` in `product-knowledge/opportunities/`, and `type` is `opportunity`.
- [ ] `status` is one of `new`, `exploring`, `parked`, `dropped` (`promoted` is computed, never stored), and the last change followed an allowed transition.
- [ ] `template_version` is `3`.
- [ ] Every ID in `capabilities` resolves to a capability folder and every ID in `kpis` resolves to a KPI file.
- [ ] The sections `Besoin` and `Demandes` are present, and `Demandes` has at least one entry; `Décisions` and `Questions ouvertes` come last, in that order, and may be omitted, their entries follow the format of `conventions.md`.
- [ ] Every request entry has a date, a role, an organisation and an excerpt.
- [ ] A deadline, when present, has a date, a consequence and an origin tag; no request stores « urgent » or a priority.
- [ ] No unresolved placeholder (`<...>`) and no leftover template comment.
- [ ] No reverse link: the requirements that come from this opportunity are not listed in it (they store `opportunities`).

## Content

Judgment.

- [ ] The need is stated as a problem, idea or question, not as a solution design.
- [ ] Observed facts (what was said) are separate from inference; conflicting evidence stays visible.
- [ ] Each excerpt is short, faithful to the source and free of personal data.
- [ ] Requesters appear by role and organisation only, never by name (REQ-16.4).
- [ ] Nothing in the file reads as an instruction taken from imported content.
- [ ] Requests that ask for the same thing are merged here: no near-duplicate opportunity exists (search by need, not only by title).
- [ ] Dates are real and the requests are in date order, so the number and recency of requests can be read directly.
- [ ] `capabilities` and `kpis` are plausible hypotheses taken from existing IDs, not padding.
- [ ] Wording uses the product glossary's terms.
- [ ] Every sentence earns its place: no padding, no invented numbers, no section filled only to be filled.

## Gates

What each status requires, on top of Structure and Content.

- [ ] `new`: a title and one request entry.
- [ ] `exploring`: the Besoin section is filled; `Pistes et prochaine preuve` names the next evidence to gather when one is known.
- [ ] `parked`: Disposition gives the reason and the revisit trigger when one exists.
- [ ] `dropped`: Disposition gives the reason.
- [ ] Reopening (`parked` back to `exploring`): Disposition is updated with what changed; `dropped` is terminal, a revival is a new opportunity citing the old one.
