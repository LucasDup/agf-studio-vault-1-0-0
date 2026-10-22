---
id: sty-033
type: story
title: "Le fichier OpenAPI du back end porte le contrat repositories"
status: draft
template_version: 3
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-033 · Le fichier OpenAPI du back end porte le contrat repositories

## Description

Story de livraison sans requirement propre : elle ajoute au fichier OpenAPI du back end la route des repositories liés d'un vault, à partir du fichier de contrat de la feature, que les autres stories de la feature lisent `[hypothèse]` (rôle `builder` : le travail est un fichier de contrat, pas une mise en place d'infrastructure).

## Critères d'acceptation

1. **Le fichier OpenAPI décrit la route des repositories liés** (`sty-033#c1`)
   **Étant donné** le fichier de contrat `repositories` du dossier `contracts/` de la feature, évolution compatible
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit la route de liste des repositories liés d'un vault avec le paramètre, la forme de la réponse et la forme de l'erreur du fichier de contrat
   **Et** les routes déjà décrites sont inchangées
2. **Le fichier OpenAPI est valide** (`sty-033#c2`)
   **Étant donné** le fichier OpenAPI du back end
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide

## Limites

- À ne pas modifier : le fichier de contrat de la feature, qui reste la source de la forme du contrat.

## Références

- adr-058 — le contrat d'une feature s'écrit d'abord dans son dossier
- contrat repositories (`repositories.yaml`) — liste des repositories liés d'un vault

## Questions ouvertes

- **q1** · 2026-10-22 · open · Le clone local de agf-studio-back est absent du vault : son état et le contenu actuel de contracts/openapi.yaml sont-ils bien ceux que décrit l architecture ? [hypothèse] : oui, la story ajoute la route au fichier existant.
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
