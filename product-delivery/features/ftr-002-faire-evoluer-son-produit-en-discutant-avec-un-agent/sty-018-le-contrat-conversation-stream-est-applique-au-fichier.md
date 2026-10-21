---
id: sty-018
type: story
title: "Le contrat conversation-stream est appliqué au fichier OpenAPI du back end"
status: draft
template_version: 3
requirements: []
depends_on: [sty-017]
role: builder
repositories: [agf-studio-back]
---

# sty-018 · Le contrat conversation-stream est appliqué au fichier OpenAPI du back end

## Description

Story de livraison sans requirement propre : elle met dans le fichier OpenAPI du back end la route en flux d'une conversation, d'après le fichier de contrat de la feature, que les autres stories de la feature lisent ; elle suit sty-017 parce que les deux changent le même fichier de contrat.

## Critères d'acceptation

1. **Le fichier OpenAPI décrit la route en flux** (`sty-018#c1`)
   **Étant donné** le fichier de contrat `conversations` de la feature, évolution compatible du contrat conversation-stream
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit la route du flux d'une conversation, ses événements (début, fragment de texte, appel d'outil résumé, changements proposés, fin, erreur) et la forme de l'erreur du fichier de contrat
2. **Le fichier OpenAPI reste valide** (`sty-018#c2`)
   **Étant donné** le fichier OpenAPI du back end avec la route en flux
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide
   **Et** les routes déjà décrites ne changent pas

## Limites

- À ne pas modifier : le fichier de contrat de la feature, qui reste la source de la forme du contrat.

## Références

- adr-036 — le fichier OpenAPI du code suit le contrat de la feature
- adr-055 — la réponse arrive en flux, par Server-Sent Events
- contrat conversation-stream (`conversations.yaml`) — flux des événements d'une conversation
