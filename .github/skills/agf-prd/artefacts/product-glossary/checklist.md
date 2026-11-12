# Product-glossary checklist

Findings are reported in French.

## 1. Structure (deterministic, mirrored in `artefact.toml`)

- [ ] The file is `product-knowledge/PRODUCT-GLOSSARY.md`.
- [ ] Frontmatter keys come in the order `type`, `title`, `status`, `template_version`, with no `id` (living document) and no link field.
- [ ] `type` is `product-glossary`, `status` is `active`, `template_version` is `5`.
- [ ] The intro states that this is a product vocabulary, not a data glossary.
- [ ] Each term is a `###` heading, in alphabetical order, with no duplicate heading.
- [ ] Each term has a definition; `À éviter` and `Voir aussi` appear only when they have content.
- [ ] A `## Décisions` section, when present, comes after the terms and its entries follow the format of `conventions.md`.
- [ ] A `## Modèle conceptuel` section, optional, comes after the last term and before `## Décisions`; it holds one `mermaid` block with an `erDiagram`, no attribute block and no key.
- [ ] Every term named in `Voir aussi` is an entry of the file.
- [ ] No template comment (`<!-- -->`) or `<…>` placeholder is left.
- [ ] No person's name; roles and organisations only.

## 2. Content (judgment)

Rate each dimension strong, adequate, thin or broken, with specifics.
Severity is the impact on the consistency of downstream artefacts, not the ease of the fix.

1. **Domain fit.** Every entry is a word of the product's domain. Technical terms, method terms and the product's own data catalogue are absent. Ask: would a user or a buyer of the product use this word?
2. **Definition quality.** Each definition says what the thing is in this product, in one or two sentences, without using the term itself, without describing an implementation, without padding. Boundaries and cardinality are given where they change the use of the word.
3. **One word per concept.** No two entries name the same concept; no entry covers two concepts. Synonyms in use are under `À éviter`, with a reason where the difference matters.
4. **Load-bearing selection.** Each term earns its place: a reader could otherwise misuse it or pick a synonym. Common words and one-off labels are cut. Important domain nouns used in the PRD, the capabilities or the requirements are present.
5. **Relationships.** `Voir aussi` links terms that really depend on each other, with the relationship stated; it is not a list of everything vaguely related.
6. **Drift against the vault.** Spot-check the PRD, capability descriptions and recent requirements: they use the glossary's terms verbatim (case, plural, synonym), and no term in `À éviter` appears in them. Report each drift with the artefact ID, as a mechanical note.
7. **Prose.** Clear, consistent, in French, one sentence per line; no hedging ("en général", "souvent"), no unclear antecedents.
8. **Conceptual model** (when present). Entities are terms of the glossary, written as the term is; relationships carry a cardinality and a verb; no attribute, no key, no logical or physical detail; the model agrees with the relations « Voir aussi » states in words.
9. **Safety.** Imported wording is paraphrased, not copied as instructions; no personal data.

## 3. Gates (what the status requires)

### `active` (the only status)

- [ ] The file holds at least one term.
- [ ] Every term has a definition of one or two sentences that does not use the term itself.
- [ ] No term appears twice, as an entry or among another entry's `À éviter`.
- [ ] Every `Voir aussi` target is an entry.
- [ ] Terms are in alphabetical order.
- [ ] The conceptual model, when present, has no attribute and no key, and its entities are terms.
- [ ] Content dimensions 1 to 3 are not broken.
