---
id: sty-009
type: story
title: "L'aperçu compte les artefacts par type et statut"
status: done
template_version: 3
requirements: [req-030]
depends_on: [sty-002, sty-008, sty-032]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-009 · L'aperçu compte les artefacts par type et statut

## Description

Un product owner ouvre son vault et voit le nombre d'artefacts par type et par statut, regroupés en « en cours », « prévu » et « en vigueur », puis la liste des artefacts du statut qu'il choisit.

## Critères d'acceptation

- `req-030#ac1`
- `req-030#ac2` — la liste du statut choisi réutilise la liste de `sty-008`
- `req-030#ac3`
- `req-030#ac4`

## Limites

- À ne pas modifier : la liste des artefacts et son classement.

## Références

- contrat vault-overview (`vault-overview.yaml`) — aperçu d'un vault
- contrat artifact-list (`artifact-list.yaml`) — liste filtrée par statut
- `experience#sc2`, `experience#st4`, `experience#st5`, `design#cp15`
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
- **d8** · 2026-10-21 · Revue du code : passed au tour 2 (run code-reviewer-c4e408e0) : Validé : aucun blocker ni major. Un seul minor : le statut choisi n'est pas remis à zéro quand on passe d'un vault à un autre. Le back et le front couvrent req-030#ac1 à ac4, avec des tests, et les captures sont conformes à sc2, st5 et cp15.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d9** · 2026-10-21 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-21 · sandbox-product-20261021t122645z-ftr-003-build-sty-009/build-10 · agf-studio-acceptance@d83d51b5b21afd321410aacfe5a1b51a199e6a10, agf-studio-back@3f15bec980e1684f0c784d6a2f14d0afca82cea2, agf-studio-front@6d3ed589e0e6026b6bf5456614960a0a17e6cabe · build passed, unit passed, contract passed, accessibility passed, acceptance passed
