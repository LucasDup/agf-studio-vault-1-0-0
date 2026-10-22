---
id: sty-036
type: story
title: "Chaque repository lié montre son rôle ou dit que l'architecture ne le décrit pas"
status: done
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
- **d6** · 2026-10-22 · Un repository que l'architecture ne décrit pas est listé sans rôle, avec sur sa ligne la mention « L'architecture ne décrit pas ce repository. » (phrase en [hypothèse]), dans l'élément `linked-repositories-row-role-missing` ; les autres lignes gardent leur rôle dans `linked-repositories-row-role`, comme sc-009#st2 le décrit.
  - Raison : sc-009#st2 (Repository que l'architecture ne décrit pas) donne désormais l'état, la phrase et l'identifiant de test que sty-036#q1 réclamait ; la phrase reste une [hypothèse] de l'écran. Ce qui renverserait la phrase : une autre formulation de l'UX designer dans sc-009.
  - Décidé par : UX designer
_2 décisions remplacées, voir l'historique._

- **d8** · 2026-10-22 · Verdict global : excellent. Revue de conception ftr-005#d24 : story inchangée depuis sty-036#d7 ; c1 limite l'absence de rôle au repository non décrit, les Références citent architecture#d3, req-027#d2 et ftr-005#d16, la mention suit sc-009#st2. Aucun constat.
  - Raison : Revue de conception de la factory avant l'Accept, cinquième passe.
  - Remplace : sty-036#d7
  - Décidé par : reviewer
- **d9** · 2026-10-22 · Passage au statut ready confirmé pour les stories de ftr-005 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d10** · 2026-10-23 · Revue du code : passed au tour 1 (run code-reviewer-e68a8787) : Réussite : aucun retour. Le front affiche le rôle, ou la mention de sc-009#st2 avec ses data-testid, sans toucher au nom, au remote ni à la branche. Les tests back (rôles, kind absent, nul, vide ou illisible) et front couvrent req-027#ac5, req-027#ac6 et sty-036#c1, et les trois captures sont conformes à sc-009#st2.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d11** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-22 · sandbox-product-20261022t220938z-ftr-005-build-sty-036/build-4 · agf-studio-back@80126012968a8f995da2999cbcb32219b92dd84f, agf-studio-front@1d1f2342d549da9668f5cb1d00fd3e21de9b2c21 · build passed, unit passed, contract passed, accessibility passed, acceptance passed
