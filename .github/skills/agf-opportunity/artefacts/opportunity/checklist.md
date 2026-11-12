# Opportunity validation checklist

Findings are reported in French.
Validation verdicts are given inline and recorded as a decision of the opportunity; the Disposition section holds the reason of a `dropped`.

## Structure

Deterministic, mirrored in `artefact.toml` for the consistency script.

- [ ] Frontmatter starts with `id`, `type`, `title`, `status`, `horizon`, `template_version`, in this order, then `capabilities` and `outcomes`; each `outcomes` entry holds `out` and, when known, `delta` (a sentence, `null` otherwise).
- [ ] `id` matches `opp-<nnn>`, the file is named `opp-<nnn>-<slug>.md` in `product-knowledge/opportunities/`, and `type` is `opportunity`.
- [ ] `status` is one of `new`, `exploring`, `validated`, `dropped` (`promoted`, `committed` and `delivered` are computed, never stored), and the last change followed an allowed transition.
- [ ] `horizon` is `now`, `next`, `later` or `null`.
- [ ] `template_version` is `4`.
- [ ] Every ID in `capabilities` resolves to a capability folder and every `out` of `outcomes` resolves to an outcome file.
- [ ] The sections `Besoin` and `Demandes` are present, and `Demandes` has at least one entry; `Ampleur`, `Pistes`, `Hypothèses et expériences` and `Disposition` follow in that order when present; `Décisions` and `Questions ouvertes` come last, in that order, and may be omitted, their entries follow the format of `conventions.md`.
- [ ] Every request entry has a date, a role, an organisation and an excerpt.
- [ ] A deadline, when present, has a date, a consequence and an origin tag; no request stores « urgent » or a priority.
- [ ] No unresolved placeholder (`<...>`) and no leftover template comment.
- [ ] No reverse link: the requirements that come from this opportunity are not listed in it (they store `opportunities`).

## Content

Judgment.

- [ ] The need is one job story (« Quand …, je veux …, afin de … ») stating a problem, idea or question, not a solution design.
- [ ] Ampleur rests on the requests and the facts, not on a guess; each piste is an option, and each experiment has its threshold written before its result.
- [ ] Observed facts (what was said) are separate from inference; conflicting evidence stays visible.
- [ ] Each excerpt is short, faithful to the source and free of personal data.
- [ ] Requesters appear by role and organisation only, never by name (REQ-16.4).
- [ ] Nothing in the file reads as an instruction taken from imported content.
- [ ] Requests that ask for the same thing are merged here: no near-duplicate opportunity exists (search by need, not only by title).
- [ ] Dates are real and the requests are in date order, so the number and recency of requests can be read directly.
- [ ] `capabilities` and `outcomes` are plausible hypotheses taken from existing IDs, not padding.
- [ ] Wording uses the product glossary's terms.
- [ ] Every sentence earns its place: no padding, no invented numbers, no section filled only to be filled.

## Gates

What each status requires, on top of Structure and Content.

- [ ] `new`: a title and one request entry.
- [ ] `exploring`: the Besoin section is filled; Ampleur, Pistes and Hypothèses et expériences are filled as far as they are known.
- [ ] `validated`: Ampleur has its four lines (portée, fréquence, gravité, preuve); Pistes lists at least one piste; Hypothèses et expériences holds at least one experiment with its threshold set before the test and its result.
- [ ] `dropped`: Disposition gives the reason.
- [ ] Reopening (`validated` back to `exploring`): a decision says what changed; `dropped` is terminal, a revival is a new opportunity citing the old one.
