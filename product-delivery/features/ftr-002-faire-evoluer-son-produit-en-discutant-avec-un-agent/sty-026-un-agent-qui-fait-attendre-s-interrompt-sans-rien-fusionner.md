---
id: sty-026
type: story
title: "Un agent qui fait attendre s'interrompt sans rien fusionner"
status: draft
template_version: 3
requirements: [req-051]
depends_on: [sty-020, sty-023]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-026 · Un agent qui fait attendre s'interrompt sans rien fusionner

## Description

L'utilisateur voit une indication de progression et un bouton « Interrompre » quand l'agent met plus de 10 s à répondre, et l'interruption arrête l'agent sans rien fusionner, vers les trois critères de `req-051`.

## Critères d'acceptation

- `req-051#ac1`
- `req-051#ac2`
- `req-051#ac3`

1. **L'interruption arrête la session de l'agent** (`sty-026#c1`)
   **Étant donné** un agent qui travaille depuis plus de 10 s sans début de réponse
   **Quand** l'utilisateur clique « Interrompre »
   **Alors** la session de l'agent reçoit l'ordre d'arrêt et ne produit plus de réponse pour ce message
   **Et** la conversation reste ouverte pour un nouveau message
2. **Les changements déjà écrits restent à relire** (`sty-026#c2`)
   **Étant donné** une conversation interrompue dont l'agent avait déjà écrit un fichier
   **Quand** l'utilisateur ouvre la relecture
   **Alors** le fichier écrit est proposé comme les autres changements
   **Et** rien n'est fusionné sans « OK »

## Références

- adr-055 — le flux porte l'événement d'erreur et la fin
- contrat conversations (`conversations.yaml`) — route d'interruption
- `experience#sc10`
- req-039 — le seuil de temps de réponse, hors de cette story
