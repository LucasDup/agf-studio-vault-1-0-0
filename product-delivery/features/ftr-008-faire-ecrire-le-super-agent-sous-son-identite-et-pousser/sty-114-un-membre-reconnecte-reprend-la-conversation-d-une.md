---
id: sty-114
type: story
title: "Un membre reconnecté reprend la conversation d'une session fermée avec le jeton de sa nouvelle session"
status: draft
template_version: 4
requirements: [req-059]
depends_on: [sty-109, sty-104, sty-105]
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
- À ne pas modifier : la rétention du pod, le commit de travail sur la branche `wip` et la fermeture explicite d'une conversation (sty-104).
- La route de reprise du contrat v2 est décrite et non implémentée ; cette tranche s'appuie sur celle de sty-104 et sur le client de sty-105 et n'en écrit pas une seconde.

## Références

- sc-010#st3
- adr-005 — la fermeture d'une session efface son jeton et arrête ses conteneurs ; une conversation reprise relance un conteneur avec le jeton de la session qui la reprend
- adr-025 — le conteneur du CLI est le seul arrêté à la fermeture d'une session ; l'auxiliaire reste
- sty-104 — suspension, reprise et fermeture explicite de la conversation
- sty-105 — le client reprend, écrit, interrompt et ferme par les routes durables
- interface conversations (`conversations-v2.json`) — reprise d'une conversation durable
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeConversations.java` — `stopSession` interrompt les écrivains de la session fermée et marque l'ouverture « session-stopped »
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeRecords.java` — `requireSession` lie une conversation au hachage de la session qui l'a ouverte : une session révoquée ne la lit plus, une autre ne la retrouve pas
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeV2Controller.java` — aucune route de reprise n'y est écrite

## Questions ouvertes

- **q1** · 2026-11-03 · open · La route de reprise du contrat v2 (POST /api/v2/conversations/{id}/resumptions, « obtenir identité/jetons actuels, fence et reprise selon ADR025 ») n'est pas écrite dans le back end, et une conversation est liée au hachage de la session qui l'a ouverte (RuntimeRecords.requireSession) : une session révoquée ne la lit plus et une autre ne la retrouve pas. Qui rattache la conversation à la nouvelle session du même pseudonyme et remet son jeton au CLI relancé : sty-104 (reprise), sty-105 (client) ou cette story ? La story s'appuie sur la route de sty-104 et ne l'écrit pas [hypothèse].
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : oui
