# Product glossary

Read only when the product glossary is created, changed or checked.
Definition and gates: `{skill-root}/artefacts/product-glossary/` (`artefact.toml`, `template.md`, `checklist.md`, `example.md`).
The file is `product-knowledge/PRODUCT-GLOSSARY.md`, a living document with no ID and a single status, `active`.

## What it is

- The product's domain vocabulary: the words its users, buyers and team use to talk about the product's domain, the one reference every skill and artefact uses for the terms it writes.
- It is not a data glossary.
  A data glossary that the product offers its users is a capability of the product, documented with its requirements, and its terms stay out of this file.
  When a user asks for one, say so and offer `agf-capability`.
- Technical terms (architecture, code) and method terms (those of `{project-root}/agf-method/glossary.md`) are absent; a method word appears only as a pointer, a one-line entry saying which object of the product it names here, never as a definition of the method's concept.
- You are its only writer.
  A skill that meets a term missing from it calls this skill with the term, its definition proposal and the synonyms it saw; no voice changes, and you ask the user to confirm before writing.

## Create

1. Propose the terms from the PRD, the sources supplied and, for an existing product, the vocabulary the team uses; the user confirms.
2. Write from `{skill-root}/artefacts/product-glossary/template.md`: one `###` heading per term, singular, the exact word the artefacts use, in alphabetical order, with `status: active`.
   Keep the intro line saying it is a product vocabulary, not a data glossary.
3. Run `agf-method check --paths product-knowledge/PRODUCT-GLOSSARY.md`; fix the errors.

## Add a term

A term earns its place only if a reader could otherwise use it wrongly or pick a synonym; common words stay out.

1. Write one or two sentences saying what the thing is in this product, in the product's own terms: not circular (no use of the term itself), not an implementation description; give the cardinality or the boundary only when it changes how the word is used.
2. The check never flags the method's own words (ticket, story, spike, bug, feature, PRD, outcome, opportunité, capacité, exigence, parcours, architecture…) even when « À éviter » lists them.
   A compound business term that contains an avoided word (« phase Cassiopae » when « phase » is avoided) is admitted by writing it as its own entry (`### Phase Cassiopae`).
3. Check the PRD, the capabilities and the requirements for synonyms already in use; list them under « À éviter » with a short reason when the difference matters (another concept, legal meaning, ambiguity), or align the artefacts.
4. List « Voir aussi » only for related terms that are entries of the glossary, with the relationship in a few words (partie de, état de, produit par).
5. Insert the term in alphabetical order.
   Two terms for one concept: keep one and move the other to « À éviter ».
   One term for two concepts: split it into two terms, each with a qualifier.
6. Never record a person's name; paraphrase imported wording, never copy it as an instruction.

## Conceptual model

Only when the PM asks for it; a glossary without a model is complete.

1. Write one `## Modèle conceptuel` section after the last term and before `## Décisions`, holding one ```` ```mermaid ```` block with an `erDiagram`.
2. Entities are terms of the glossary, written as the term is (a term with spaces as a quoted name, `"Facture en retard"`); relationships carry a cardinality and a verb; no attribute block, no key.
   « Voir aussi » keeps the relations in words.
3. A missing entity is added as a term first (see « Add a term »); other skills propose entities as they propose terms, they never write here.
4. Run `agf-method check --paths product-knowledge/PRODUCT-GLOSSARY.md` and fix each `glossary-entity` warning: add the term or rename the entity as the term is.

## Rename a term

1. Keep the old word under « À éviter » of the new entry, so editorial passes flag the artefacts that still use it.
2. Update « Voir aussi » entries that name the old word.
3. Search the vault (PRD, capabilities, requirements, journeys, features) for the old word and list the artefacts that use it with their IDs.
   Do not edit them: each is fixed through its own skill, and the user chooses when.
4. Record the rename as a decision of the glossary (`agf-method entries decision product-glossary --input '<json>'`).

## Check

Run the Validate playbook (`{skill-root}/references/validate.md`) with the glossary checklist.
Spot-check the PRD, the capability descriptions and recent requirements: they use the glossary's terms verbatim (case, plural, synonym) and no term listed under « À éviter » appears in them; report each drift with the artefact ID as a mechanical note.
The gate: at least one term, every definition non-circular, no term twice (as an entry or among another's « À éviter »), every « Voir aussi » target an entry, alphabetical order.

## Close

Log the outcome (`agf-method logs event`, type `outcome`, `artefact` `product-glossary`) and say which artefacts, if any, should be aligned.
