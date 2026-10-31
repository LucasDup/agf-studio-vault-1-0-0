# Design: inherit, then differ

Read by `SKILL.md` before creating or updating the design (`product-knowledge/DESIGN.md`).
Forked from `bmad-ux`'s DESIGN.md guidance (elicit never impose, inherit from the UI system, specify only the delta), with the tokens as body tables (D85).
Everything written into the artefact is French.

## What each section holds

- « Marque et style »: the « Socle » line (the interface system the product builds on), then the visual posture in a few sentences: what the product is, the impression it gives, what it deliberately is not.
- « Couleurs », « Typographie », « Mise en page et espacements », « Élévation et profondeur », « Formes »: token tables; a token inherited from the system says « héritée ».
  Omit a section the system's defaults cover and nothing cites.
- « Composants »: the visual spec of each component the product adds or changes (anatomy, tokens, visual states); components taken unchanged are listed in one line.
  Each row has an ID `cp<n>` in its first column (`design#cp1`): the next free number at the end, never renumbered.
- « À faire, à éviter »: hard visual rules, each a real temptation.

## Inherit, then differ

1. Name the interface system first.
   Consult `agf-company-knowledge` (search, then read the useful section) for the company design system; a standard that was read is pinned as `ck:<id>` with its version, and a pin is verified with `agf-method company-knowledge get <id> --pin <version> --no-text`.
   A product that does not use a mandatory company design system does not record the deviation here: it is an `exception` adr of the architecture, listed in its « Standards hérités » (`agf-architecture`); the design cites that adr by ID.
   A point the corpus does not cover is « non documenté », never filled from memory.
2. Record only what the product changes or adds; never restate the system's defaults.
3. A short design is right when the product differs little from its system.

## Tokens

- Tokens are table rows, never frontmatter; a product token is kebab-case with its group prefix (`couleur-`, `police-`, `espace-`, `rayon-`, `ombre-`), an inherited one keeps the system's name.
- Brownfield: a token that already exists in the code keeps the code's name (`md-sys-color-primary`), without the group prefix; the prefixes apply only to a token the product creates.
- An inherited token is listed by name with « héritée » and no value; never restate the system's value.
- Each colour has a « Jamais pour » (what it must not mean); each colour pair that carries text states its contrast target.
  When the sources do not say what a colour must not mean, the cell reads « non précisé par les sources »: never an invented rule tagged `[hypothèse]`.
- The experience and the components cite tokens by name, in backticks: every cited token is defined here.

## Never invent a value

- Never propose a colour, a font or a direction the user or a source does not carry; a missing value is an open question (`agf-method entries question design`).
- A brand guide, mock-up or screenshot is evidence, cited by title, date and place; keep the decisions drawn from it, not the image.
- Look only: behaviour, states and wording belong to the experience, flows to the journeys.
- Write the design before the experience when neither exists.
