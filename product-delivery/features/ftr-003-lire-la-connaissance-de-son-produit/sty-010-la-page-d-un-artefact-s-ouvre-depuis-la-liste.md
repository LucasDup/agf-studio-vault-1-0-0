---
id: sty-010
type: story
title: "La page d'un artefact s'ouvre depuis la liste"
status: done
template_version: 3
requirements: [req-016, req-019]
depends_on: [sty-004, sty-008, sty-032]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-010 · La page d'un artefact s'ouvre depuis la liste

## Description

Un product owner choisit un artefact dans la liste et arrive sur sa page, avec son titre, son type et son fichier source ; le frontmatter en tags et le corps rendu viennent dans les stories suivantes.

## Critères d'acceptation

- `req-016#ac1`
- `req-016#ac2`
- `req-016#ac3`
- `req-019#ac2` — chemin du fichier source sur la page

## Limites

- À ne pas modifier : la liste des artefacts et son classement.

## Références

- contrat artifact (`artifact.yaml`) — un artefact
- `experience#sc4`, `experience#st6`, `experience#st7`, `design#cp8`, `design#cp16`
- `req-037` — seuils d'ouverture d'une page

## Décisions

- **d1** · 2026-10-21 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d3** · 2026-10-21 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d4** · 2026-10-21 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d5** · 2026-10-21 · Each assumption is an open question offered to the user; no blocking question is open; every reference resolves.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d6** · 2026-10-21 · The checklist passes, and for a story in a feature, the feature is not `dropped`.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d7** · 2026-10-21 · Passage au statut ready confirmé pour les stories de ftr-003 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d8** · 2026-10-21 · Revue du code : passed au tour 2 (run code-reviewer-6bee5ead) : Réussi : aucun blocker ni major ; 2 minors (le cas 503 artifact-unavailable n'a pas de test, et chaque ouverture d'artefact parcourt et relit tout le vault). Les quatre captures correspondent à sc4, st7, cp8 et cp16.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d9** · 2026-10-21 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-21 · sandbox-product-20261021t122645z-ftr-003-build-sty-010/build-10 · agf-studio-acceptance@5fa0d66aad17fbb1391501f8c714877b054799d5, agf-studio-back@c5c4ebdf89a46b88e9fe0ebb10f57ec754c6e125, agf-studio-front@f2bc579374a1f3742efb28814f0a5c2444d882d5 · build passed, unit passed, contract passed, accessibility passed, acceptance passed
