---
id: sty-019
type: story
title: "Le contrat conversation-review est appliqué au fichier OpenAPI du back end"
status: draft
template_version: 3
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
   **Alors** il décrit la route de lecture des changements proposés, par artefact touché, et la route de « OK » avec la forme de la réponse qui dit ce qui bloque
2. **Le fichier OpenAPI reste valide** (`sty-019#c2`)
   **Étant donné** le fichier OpenAPI du back end avec les routes de relecture
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide
   **Et** les routes déjà décrites ne changent pas

## Limites

- À ne pas modifier : le fichier de contrat de la feature, qui reste la source de la forme du contrat.

## Références

- adr-036 — le fichier OpenAPI du code suit le contrat de la feature
- adr-049 — « OK » lance les contrôles avant la fusion
- contrat conversation-review (`conversations.yaml`) — relecture des changements et « OK »
