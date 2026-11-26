---
id: sty-019
type: story
title: "Le contrat conversation-review est appliqué au fichier OpenAPI du back end"
status: done
template_version: 1
requirements: []
depends_on: [sty-018]
role: builder
repositories: [agf-studio-back]
---

# sty-019 · Le contrat conversation-review est appliqué au fichier OpenAPI du back end

## Description

Story de livraison sans requirement propre : elle met dans le fichier OpenAPI du back end les routes de relecture et de « OK » d'une conversation, d'après le fichier de contrat de la feature, que les autres stories de la feature lisent ; elle suit sty-018 parce que les deux changent le même fichier de contrat.

## Critères d'acceptation

1. **Le fichier OpenAPI décrit les routes de relecture et de « OK »** (`sty-019#c1`)
   **Étant donné** le fichier de contrat `conversations` de la feature, évolution compatible du contrat conversation-review
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit la route de lecture des changements proposés, par artefact touché et à une révision (`getReview`, `GET …/review`), la route de « OK » sur la révision relue (`approveAndMerge`, `POST …/merges`) et la route de lecture d'une fusion demandée (`getMerge`, `GET …/merges/{mergeId}`), avec la forme de la réponse qui dit ce qui bloque, c'est-à-dire la cause typée d'une fusion bloquée et celle d'un refus
2. **Le fichier OpenAPI reste valide** (`sty-019#c2`)
   **Étant donné** le fichier OpenAPI du back end avec les routes de relecture
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide
   **Et** les routes déjà décrites ne changent pas

## À préserver

- À ne pas modifier : le fichier de contrat de la feature, qui reste la source de la forme du contrat.

## Références

- adr-004 — le fichier OpenAPI du back end (`agf-studio-back:contracts/openapi.yaml`) suit le contrat de la feature
- adr-024 — « OK » lance les contrôles avant la fusion
- contrat conversation-review (`conversations.yaml`) — relecture des changements et « OK »

## Décisions

- **d1** · 2026-10-21 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d3** · 2026-10-21 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d4** · 2026-10-21 · Each assumption is an open question offered to the user; no blocking question is open; every reference resolves.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d5** · 2026-10-21 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d6** · 2026-10-21 · [déclaré] Le critère sty-019#c1 est reformulé : « OK » est POST …/merges suivi de GET …/merges/{mergeId}, et la réponse qui dit ce qui bloque est la cause typée de la fusion ou du refus (ftr-002#q9).
  - Raison : ftr-002#q9 : le contrat conversations fait de « OK » une fusion asynchrone sur la révision relue, lue par getMerge ; le critère cite maintenant ces routes, sans changer ce qu'il prouve (le fichier OpenAPI décrit les routes de relecture et de « OK »).
  - Décidé par : analyst
- **d7** · 2026-10-23 · Verdict global : bon — revue de spécification de ftr-002 (ftr-002#d23) : la story tient, ses critères se vérifient sans le code et suivent le contrat conversations ; il ne reste que des références périmées, constat faible.
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d8** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-002 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d9** · 2026-10-23 · Verdict global : bon (revue du code, tour 1, run code-reviewer-bf96c4f7) : Validé, sans retour : le diff ajoute seulement les deux tests de contrat sty-019#c1 et sty-019#c2. Les routes getReview, approveAndMerge et getMerge, ainsi que les schémas Review, ArtifactChange et Merge, étaient déjà dans contracts/openapi.yaml et sont identiques au fichier de contrat conversations de la feature.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d10** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-23 · sandbox-product-20261023t140533z-ftr-002-build-sty-019/build-3 · agf-studio-back@7eae829eb47bcd0a1c87a718409d4639ebbc1d86 · build passed, unit passed, contract passed, accessibility skipped, acceptance passed
