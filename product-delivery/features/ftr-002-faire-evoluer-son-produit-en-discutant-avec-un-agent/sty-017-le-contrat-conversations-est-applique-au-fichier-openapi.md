---
id: sty-017
type: story
title: "Le contrat conversations est appliqué au fichier OpenAPI du back end"
status: done
template_version: 1
requirements: []
depends_on: [spk-001]
role: builder
repositories: [agf-studio-back]
---

# sty-017 · Le contrat conversations est appliqué au fichier OpenAPI du back end

## Description

Story de livraison sans requirement propre : elle met dans le fichier OpenAPI du back end les routes de création, de liste et d'envoi de message d'une conversation, d'après le fichier de contrat de la feature, que les autres stories de la feature lisent.

## Critères d'acceptation

1. **Le fichier OpenAPI décrit les routes du contrat conversations** (`sty-017#c1`)
   **Étant donné** le fichier de contrat `conversations` de la feature, évolution compatible
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit les routes du contrat : création (`createConversation`, `POST …/spaces/{trigramme}/conversations`) et liste (`listConversations`, `GET`) des conversations d'un espace, lecture (`getConversation`, `GET …/conversations/{id}`) et changement d'état, abandon ou reprise (`updateConversation`, `PATCH …/conversations/{id}`), envoi d'un message (`sendMessage`, `POST …/messages`) et interruption de l'agent (`interruptAgent`, `POST …/interruptions`), avec les paramètres, la forme de la réponse et la forme de l'erreur du fichier de contrat
2. **Le fichier OpenAPI reste valide** (`sty-017#c2`)
   **Étant donné** le fichier OpenAPI du back end avec les routes de conversation
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide
   **Et** les routes déjà décrites ne changent pas

## À préserver

- À ne pas modifier : le fichier de contrat de la feature, qui reste la source de la forme du contrat.

## Références

- adr-004 — le fichier OpenAPI du back end (`agf-studio-back:contracts/openapi.yaml`) suit le contrat de la feature
- contrat conversations (`conversations.yaml`) — création, liste, envoi de message et interruption d'une conversation
- ftr-002#d2 — le résultat du spike conditionne le départ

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
- **d7** · 2026-10-21 · [déclaré] Le critère sty-017#c1 est reformulé : le contrat conversations a changé à la conception (ftr-002#q9) et le critère ne nommait ni la lecture, ni le changement d'état, ni la route d'interruption telle que le contrat la nomme.
  - Raison : ftr-002#q9 : l'interruption est POST …/interruptions, et la lecture, l'abandon et la reprise d'une conversation passent par la route …/conversations/{id} ; le critère cite maintenant ces routes, sans changer ce qu'il prouve (le fichier OpenAPI décrit les routes du contrat). Remplace la formulation de sty-017#d6, dont la raison employait un mot à éviter du glossaire.
  - Remplace : sty-017#d6
  - Décidé par : analyst
_1 décision remplacée, voir l'historique._

- **d8** · 2026-10-23 · Verdict global : bon — revue de spécification de ftr-002 (ftr-002#d23) : la story tient, ses critères se vérifient sans le code et suivent le contrat conversations ; il ne reste que des références périmées, constat faible.
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d9** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-002 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d10** · 2026-10-23 · Verdict global : bon (revue du code, tour 2, run code-reviewer-e1d1237d) : Réussite, tour 2. F1 non corrigé mais caduc : le delta retire puis remet les mêmes routes, sans changement au final, et ci/contract les exige parce que le contrat de la feature conversations.yaml, seul fichier de contrat, contient aussi /stream, /review et /merges. F1 passe donc en minor. F2 non corrigé, il reste minor. Bilan : 2 minors (découpage du contrat entre sty-017, sty-018 et sty-019 ; forme des réponses non testée).
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d11** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-23 · sandbox-product-20261023t140533z-ftr-002-build-sty-017/build-12 · agf-studio-back@fb3497d6b8e6f8902458fff48e1b49777dde30f8 · build passed, unit passed, contract passed, accessibility skipped, acceptance passed
