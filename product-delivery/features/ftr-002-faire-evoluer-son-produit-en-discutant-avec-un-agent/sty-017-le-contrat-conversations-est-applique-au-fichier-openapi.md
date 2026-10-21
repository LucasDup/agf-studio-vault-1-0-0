---
id: sty-017
type: story
title: "Le contrat conversations est appliqué au fichier OpenAPI du back end"
status: draft
template_version: 3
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
   **Alors** il décrit les routes de création, de liste, d'envoi de message et d'interruption d'une conversation, avec les paramètres, la forme de la réponse et la forme de l'erreur du fichier de contrat
2. **Le fichier OpenAPI reste valide** (`sty-017#c2`)
   **Étant donné** le fichier OpenAPI du back end avec les routes de conversation
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide
   **Et** les routes déjà décrites ne changent pas

## Limites

- À ne pas modifier : le fichier de contrat de la feature, qui reste la source de la forme du contrat.

## Références

- adr-036 — le fichier OpenAPI du code suit le contrat de la feature
- contrat conversations (`conversations.yaml`) — création, liste, envoi de message et interruption d'une conversation
- ftr-002#d2 — le résultat du spike conditionne le départ
