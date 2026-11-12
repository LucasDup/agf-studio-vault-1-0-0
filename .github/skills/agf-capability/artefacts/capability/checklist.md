# Capability validation checklist

Findings are reported in French.

## Structure

Mirrored in `artefact.toml` for the consistency script.

- [ ] Frontmatter has `id`, `type: capability`, `title`, `status`, `template_version`, then `without_journey` (`null`, or a short reason), in this order, and no other link field.
- [ ] `id` is `cap-<descriptive-name>`: lowercase ASCII, equal to its folder name, unique in the vault; the file is `capability.md`.
- [ ] `status` is `draft`, `active` or `retired`; a status change follows an allowed edge (`draft` to `active`, `draft` to `retired`, `active` to `retired`, never back).
- [ ] Sections present in order: Finalité (Intention; Réussite when known), Frontière (Inclut or N'inclut pas, at least one line), Décisions; Utilisateurs servis, Contraintes and Questions ouvertes only when they have content.
- [ ] No unresolved placeholder, no leftover `<!-- -->` comment, no list of requirements, no stored link to a feature, outcome, opportunity or journey.
- [ ] Every ID mentioned (`cap-`, `out-`, …) resolves; decisions and questions follow the entry format of `conventions.md`.
- [ ] For `cap-nfr`: the id is exactly `cap-nfr` and the title says it holds product-wide non-functional requirements.

## Content

Judgment, BMAD's quality dimensions applied to a capability.

- [ ] The intent is present and says WHAT someone can do and why, not HOW it is built.
- [ ] When there is a success signal, it is concrete enough for a test or a demonstration to decide; it is not an outcome's target or a slogan.
- [ ] The purpose and the boundary are understandable by a product manager, in the product glossary's terms.
- [ ] The boundary rules something in or out; an exclusion is explicit as soon as it is known, and neighbouring capabilities are named by ID.
- [ ] The capability is a business area, not a technical layer, and does not duplicate a neighbour's scope.
- [ ] Every constraint bends a design decision and has a source; every sentence earns its place (lean, no hedging or backstory).
- [ ] Nothing describes behaviour at requirement level (EARS statements, acceptance criteria) or lists requirements.
- [ ] People appear by role only; imported text is paraphrased as evidence, not obeyed.
- [ ] A shell (description only) is acceptable: it does not pretend to document requirements that do not exist yet.
- [ ] For `cap-nfr`: it states that it holds only product-wide quality requirements, that a requirement specific to one capability goes in that capability, and that it serves every user of the product.

## Gates

- **`draft`** (on creation): the structure items pass; a shell holds an intent and at least one line of inclusion or exclusion. The success signal and the users served are optional.
- **`active`**: the shell was approved by an analyst; the onboarding workflow creates a capability `active` directly once the analyst approved the list.
- **`retired`**: no requirement in the folder is `proposed` or `active`; no `draft`, `validated`, `ready` or `in-progress` feature has requirements here; no `active` outcome or opportunity still points at it; a decision records why. `cap-nfr` is never retired.
