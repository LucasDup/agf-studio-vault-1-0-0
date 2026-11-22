---
id: sty-114
type: story
title: "Un membre reconnecté reprend la conversation d'une session fermée avec le jeton de sa nouvelle session"
status: in-progress
template_version: 4
requirements: [req-059]
depends_on: [sty-109, sty-103, sty-104, sty-105, sty-110]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-114 · Un membre reconnecté reprend la conversation d'une session fermée avec le jeton de sa nouvelle session

## Description

Quand la session d'un membre se ferme pendant un tour, le tour s'interrompt sans commit partiel et ce même membre, reconnecté, reprend la conversation avec le jeton de sa nouvelle session, vers `req-059`.

## Critères d'acceptation

- `req-059#ac7` « Une session fermée pendant un tour »

1. **Une autre session du même login n'est pas touchée** (`sty-114#c1`)
   **Étant donné** « dev-a » connecté deux fois, chaque session avec sa conversation
   **Quand** l'une des deux sessions se ferme
   **Alors** la conversation de l'autre session continue, avec son jeton

2. **Un autre membre ne reprend pas la conversation** (`sty-114#c2`)
   **Étant donné** la conversation d'une session fermée de « dev-a »
   **Quand** « dev-b », du même espace, tente de la reprendre
   **Alors** la reprise est refusée comme pour une conversation inconnue
   **Et** aucun conteneur n'est lancé

3. **La reprise rattache la conversation à la nouvelle session** (`sty-114#c3`)
   **Étant donné** « dev-a » reconnecté par une nouvelle session
   **Quand** il reprend la conversation de la session fermée
   **Alors** la conversation répond à la nouvelle session et plus à l'ancienne
   **Et** son travail approuvé et la branche de la conversation sont ceux d'avant la fermeture
   **Et** avant cette reprise, la liste des conversations de l'espace rend déjà à « dev-a » les conversations ouvertes de sa session fermée, jamais celles d'un autre membre ni d'une autre session encore active

4. **Le CLI relancé reçoit le jeton de la nouvelle session** (`sty-114#c4`)
   **Étant donné** « dev-a » reconnecté qui reprend la conversation
   **Quand** le conteneur du CLI est relancé
   **Alors** il reçoit le jeton de la nouvelle session par l'entrée standard, sans le porter dans sa configuration

5. **L'ancien jeton n'est plus dans aucun conteneur** (`sty-114#c5`)
   **Étant donné** la conversation reprise
   **Quand** les conteneurs de la conversation sont inspectés
   **Alors** aucun ne porte le jeton de la session fermée, ni dans son environnement ni dans sa configuration

## Limites

- À ne pas modifier : la fermeture d'une session par déconnexion, expiration ou nouvelle connexion, livrée par `ftr-007` (sty-053).
- À ne pas modifier : la rétention du pod, le commit de travail sur la ref `agf-studio/conv-{id}/draft` et la fermeture explicite d'une conversation (sty-104).
- La route de reprise du contrat v2 est décrite et non implémentée ; cette tranche s'appuie sur celle de sty-103 et sur le client de sty-105 et n'en écrit pas une seconde.

## Références

- sc-010#st3
- adr-005 — la fermeture d'une session efface son jeton et arrête ses conteneurs ; une conversation reprise relance un conteneur avec le jeton de la session qui la reprend
- adr-025 — le conteneur du CLI est le seul arrêté à la fermeture d'une session ; l'auxiliaire reste
- sty-103 — route de reprise (`POST resumptions`), dont l'admission reçoit le rattachement de session de cette tranche
- sty-104 — suspension du pod et fermeture explicite de la conversation
- interface conversations (`conversations-v2-connected-v1.json`) — règle `sessionRebinding` : liste et reprise d'une conversation de session fermée, appliquée par sty-110
- ftr-008#d14
- sty-105 — le client reprend, écrit, interrompt et ferme par les routes durables
- interface conversations (`conversations-v2.json`) — reprise d'une conversation durable
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeConversations.java` — `stopSession` interrompt les écrivains de la session fermée et marque l'ouverture « session-stopped »
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeRecords.java` — `requireSession` lie une conversation au hachage de la session qui l'a ouverte : une session révoquée ne la lit plus, une autre ne la retrouve pas
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeV2Controller.java` — aucune route de reprise n'y est écrite

## Décisions

- **d1** · 2026-11-05 · adr-030 et architecture#d117 (2026-11-05) nomment la ref de travail agf-studio/conv-{id}/draft ; le texte est aligné, le critère ne change pas.
  - Raison : [document] adr-030 (accepté) et architecture#d117 (2026-11-05) : la ref « wip » devient la ref agf-studio/conv-{id}/draft. Seul le vocabulaire du texte vivant change.
  - Décidé par : analyst
- **d2** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-008 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d3** · 2026-11-22 · « Une autre session encore active » du même membre (règle `sessionRebinding` du supplément `conversations-v2-connected-v1.json`, liste et reprise) s'entend d'une session que le back-end tient vivante en mémoire et qui n'est pas révoquée. Une conversation liée à une session ni révoquée ni tenue en mémoire, l'état que laisse un arrêt brutal du back-end, est rendue par la liste à son membre et reprise par lui, comme avant cette story (sty-103, sty-119).
  - Raison : [observé] Lu dans le code d'agf-studio-back (main 13b5406 et branche build/sty-114-reprise-session 736d3b9), non exécuté : les sessions de connexion vivent en mémoire (LoginSessions.entries) et la révocation d'une session n'est écrite que par RuntimeConversations.stopSession, à la déconnexion, à l'expiration ou à une nouvelle connexion ; un back-end qui s'arrête brutalement n'en écrit aucune. « La session qui la lie est révoquée », lu à la lettre, cacherait et refuserait à son propre membre toute conversation ouverte après un arrêt brutal, contre la reprise après un arrêt (sty-103) et la découverte par une session neuve (sty-119) déjà livrées. Limite : avec plusieurs instances du back-end, une session vivante sur une autre instance n'est pas vue ; la tranche locale n'en a qu'une. Le texte du supplément n'est pas modifié par cette décision.
  - Alternatives écartées : Le supplément à la lettre, avec une étape de démarrage qui révoque les sessions de l'exécution précédente : écartée, elle ajoute un mécanisme. Abandonner la règle et garder le comportement de main : écartée, deux sessions actives du même membre pourraient alors se prendre la conversation.
  - Décidé par : product owner (option par défaut proposée par le coordinateur, acceptée le 2026-11-22 ; écrite par le coordinateur)

## Questions ouvertes
