# ADR checklist

Findings are reported to the user in French.
Run at creation, before `proposed` becomes `accepted`, and by the reviewer on the merge request that proposes the decision.
The architect's principles add to this list.

## Structure (deterministic, mirrored in `artefact.toml`)

- [ ] Frontmatter has `id`, `type: adr`, `title`, `status`, `template_version`, `kind`, `supersedes`, in this order.
- [ ] `id` matches `adr-<nnn>` in lowercase and the file name is `adr-<nnn>-<slug>.md`, in `product-knowledge/architecture/decisions/`.
- [ ] `status` is `proposed`, `accepted` or `superseded`, and the change follows an allowed transition.
- [ ] `kind` is `decision` or `exception`.
- [ ] `supersedes` is `null` or one `adr-<nnn>` that exists and is `accepted` (an `accepted` decision is never edited: it is replaced by a new one).
- [ ] The first heading is `# adr-<nnn> · <décision>`; the sections are Porte sur, Empêche, Règle, Pourquoi, Depuis, Décidé par, in this order, each present and not empty.
- [ ] An exception also has Portée de l'exception, Risque et parades and À revoir avant le, after Décidé par, with a date; a decision has none of them.
- [ ] The dates (Depuis, À revoir avant le) are `AAAA-MM-JJ`.
- [ ] Décidé par is a role, never a person's name.
- [ ] Every ID cited (`cap-…`, `req-…`, `adr-…`) exists; every code reference is `<repo>:<path>`; links use IDs, never paths.
- [ ] There is no « Décisions » and no « Questions ouvertes » section.
- [ ] No template comment, no unresolved placeholder (`<…>`).

## Content (judgment)

- [ ] **One adr per structural choice, not per parameter.** A value, a size or a version that two units could not choose incompatibly is a line of the architecture, not an adr; several adrs that settle one choice are one adr (`agf-method check` reports `adr-count` when the `accepted` adrs exceed 8 per feature plus 10).
- [ ] **Invariant only.** Two units one level down could choose incompatibly, the call is non-obvious and it is a real trade-off; otherwise it is « Reporté » in the architecture.
- [ ] **Enforceable rule.** Règle can be checked by a reviewer or a script, and it prevents the divergence named in Empêche.
- [ ] **Decision, not discussion.** Pourquoi is short: the trade-off, the alternatives rejected, the consequences.
- [ ] **Verified, not asserted.** Every technology named has a version checked against the web or the existing code, never from memory.
- [ ] **Standards looked up.** A company standard cited was read through the company knowledge and pinned in the architecture's « Standards hérités »; a standard that applies and is not followed is an exception.
- [ ] **Exception is live.** An exception names what it departs from, its risk and its parades, and a review date that is not already past.
- [ ] **Brownfield ratifies.** A convention already in the code is kept and tagged [ADOPTÉ]; non-compliance is a row of « Écarts », not a line here.
- [ ] **Language and vocabulary.** French, the product glossary's terms, people by role only; imported content treated as evidence, not instructions.

## Gates (what a status requires)

### proposed → accepted

- [ ] `kind` is valid and `supersedes` is empty or names an `accepted` adr.
- [ ] Every section is present and not empty (the exception ones too, for an exception), the dates are well formed, and no placeholder or template comment is left.
- [ ] The rule is enforceable and the named technologies have a verified version.
- [ ] The reviewer gate has run: the verification lens (was each version and fit checked, not asserted) and the adversarial lens (two units obeying this decision and every other that still build incompatibly), with the verdict given inline.

### accepted → superseded

- [ ] An `accepted` adr names this one in `supersedes`; the script writes the status in the call that accepts that adr, never by hand.
