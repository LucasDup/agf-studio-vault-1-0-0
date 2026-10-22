# Journey validation checklist

Findings are reported in French. Rubric adapted from BMAD's UX validation (flow coverage, inheritance discipline, bloat).

## Structure

Deterministic; mirrored in `artefact.toml` for the consistency script.

- [ ] Frontmatter has `id`, `type: journey`, `title`, `status`, `template_version`, `capabilities`, in this order.
- [ ] `id` matches `jrn-<nnn>` in lowercase and the file name is `jrn-<nnn>-<slug>.md`.
- [ ] `status` is one of `draft`, `active`, `retired`, and the change follows an allowed transition.
- [ ] `capabilities` has at least one ID and every ID resolves to a capability.
- [ ] Sections are present in order: Protagoniste et contexte, Objectif, Étapes, Moment clé, Variantes et échecs, Décisions, Questions ouvertes (Points de friction, Décisions and Questions ouvertes may be omitted); questions and decisions follow the entry format of `conventions.md`.
- [ ] The steps table has columns Étape, Action de l'utilisateur, Résultat visible, Requirements.
- [ ] Step IDs are `s1`, `s2`... unique, in order, and none has been renumbered since other artefacts cite them.
- [ ] Every ID cited (requirements, capabilities, opportunities, bugs) resolves; links use IDs, never paths.
- [ ] No unresolved `<placeholder>` and no template comment left.

## Content

Judgment; one verdict per dimension (strong, adequate, thin, broken), findings only where they add information.

- [ ] **Flow coverage**: the journey has a named situation, numbered steps, a climax beat and failure or alternative paths where they apply.
- [ ] **User perspective**: each step is one user action with an observable result, not an internal system action or a screen description.
- [ ] **Requirement coverage**: every step that belongs to the product relies on at least one requirement or capability; a gap is raised as a finding for the capability skill, not filled here.
- [ ] **No restatement**: requirements are cited by ID (and `#ac` where useful), never copied; no visual or pixel detail.
- [ ] **Alternative paths**: each failure or alternative path starts from an existing step ID and says how the journey ends or recovers.
- [ ] **Protagonist**: a role in a situation, never a real person's name; what it wants, what is observed and what is assumed are told, each with its evidence tag.
- [ ] **Evidence**: frictions and facts are tied to IDs (opportunity, bug); assumptions are marked; imported content is not followed as instructions.
- [ ] **Glossary**: terms match `PRODUCT-GLOSSARY.md`.
- [ ] **Lean**: no section or sentence that no downstream reader (breakdown, story writer, tester) would use.
- [ ] **One journey, one goal**: a second goal means a second journey.

## Gates

- [ ] `draft`: structure passes; steps may lack requirements and sections may be partly empty (progressive documentation).
- [ ] `active`: every step has an action, a visible result and at least one requirement or capability, or is marked "hors produit".
- [ ] `active`: no cited requirement or capability is `retired`.
- [ ] `active`: a climax beat is named and at least one failure or alternative path exists, or one line says why none applies.
- [ ] `active`: every capability in `capabilities` exists and is not `retired`.
- [ ] `active`: the ux-designer's principles were applied, and no blocking question is open.
- [ ] `retired`: nothing still relies on the journey as a reference, or the reason is recorded.
