---
id: sty-036
type: story
title: "Chaque repository lié montre son rôle ou dit que l'architecture ne le décrit pas"
status: draft
template_version: 3
requirements: [req-027]
depends_on: [sty-034]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-036 · Chaque repository lié montre son rôle ou dit que l'architecture ne le décrit pas

## Description

Un product owner ou un business analyst lit le rôle de chaque repository lié, tel que le champ `kind` de son artefact dans `product-knowledge/architecture/repositories/` le donne, ou lit que l'architecture ne le décrit pas (`req-027`).

## Critères d'acceptation

- `req-027#ac5`
- `req-027#ac6`

1. **Un repository que l'architecture ne décrit pas ne casse pas la liste** (`sty-036#c1`)
   **Étant donné** un repository déclaré dont aucun artefact de `product-knowledge/architecture/repositories/` ne le décrit, ou dont l'artefact n'a pas de `kind` lisible
   **Quand** l'utilisateur ouvre l'affichage des repositories
   **Alors** ce repository est listé sans rôle
   **Et** sa ligne dit que l'architecture ne décrit pas ce repository
   **Et** les autres repositories gardent leur rôle

## Limites

- À ne pas modifier : le nom, le remote et la branche de chaque ligne.

## Références

- `architecture#d3`, `req-027#d2` — le rôle d'un repository est le champ `kind` de son artefact dans `product-knowledge/architecture/repositories/`
- `ftr-005#d16` — artefact absent ou `kind` absent ou vide : `role` à `null`, aucun champ en plus
- `sc-009#st2`, `sty-036#d6` — la mention sur la ligne d'un repository que l'architecture ne décrit pas
- adr-018 — le vault se lit par les scripts d'agf-method
- contrat repositories (`repositories.yaml`) — champ `role`, `null` quand l'architecture ne décrit pas le repository
- `sc-009`

## Questions ouvertes

## Décisions

- **d1** · 2026-10-22 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de conception ftr-005#d8 : ligne vérifiée sur la story.
  - Décidé par : reviewer
- **d2** · 2026-10-22 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de conception ftr-005#d8 : ligne vérifiée sur la story.
  - Décidé par : reviewer
- **d3** · 2026-10-22 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de conception ftr-005#d8 : ligne vérifiée sur la story.
  - Décidé par : reviewer
- **d4** · 2026-10-22 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de conception ftr-005#d8 : ligne vérifiée sur la story.
  - Décidé par : reviewer
- **d5** · 2026-10-22 · Revue de conception de ftr-005, seconde passe après la reprise, sur sty-036 seulement (lentilles adversarial et edge-case-hunter ; angles développeur, UX designer, product manager, architecte) : verdict bon. Dimensions : développeur mince ; UX designer correcte ; product manager correcte ; architecte correcte. Constat critique de ftr-005#d14 corrigé : la story lit le rôle dans le champ kind de l'artefact repository de product-knowledge/architecture/repositories/. Constats. Moyenne : sty-036#c1 part d'un repository déclaré non décrit puis dit que « chaque repository déclaré est listé sans rôle », ce qui, lu à la lettre dans un vault où un autre repository est décrit, contredit req-027#ac5 cité par la même story (correction : « Alors ce repository est listé sans rôle Et sa ligne dit que l'architecture ne le décrit pas », les autres gardant leur rôle) ; les Références attribuent à ftr-005#d3 la règle « le rôle est le champ kind » et à ftr-005#d4 « artefact absent ou kind illisible », alors que ces deux décisions parlent encore de la section ou table « Repositories » (correction : citer architecture#d3 et req-027#d2, ou faire mettre à jour ftr-005#d4 par agf-feature). Faible : la story ne dit plus que la lecture du kind se fait sans script d'agf-method, donc provisoire au sens d'adr-018 et nommée telle dans le code, comme le demandait ftr-005#d3 (correction : une ligne dans Limites, ou dire quel script renvoie le kind). sty-036#q1 reste une question ouverte non bloquante.
  - Raison : Revue de conception de la factory avant l'Accept, passe limitée aux artefacts de la reprise (req-027, sty-036) ; aucune correction appliquée par le relecteur, les constats sont à reprendre par agf-ticket.
  - Décidé par : reviewer
- **d6** · 2026-10-22 · Un repository que l'architecture ne décrit pas est listé sans rôle, avec sur sa ligne la mention « L'architecture ne décrit pas ce repository. » (phrase en [hypothèse]), dans l'élément `linked-repositories-row-role-missing` ; les autres lignes gardent leur rôle dans `linked-repositories-row-role`, comme sc-009#st2 le décrit.
  - Raison : sc-009#st2 (Repository que l'architecture ne décrit pas) donne désormais l'état, la phrase et l'identifiant de test que sty-036#q1 réclamait ; la phrase reste une [hypothèse] de l'écran. Ce qui renverserait la phrase : une autre formulation de l'UX designer dans sc-009.
  - Décidé par : UX designer
