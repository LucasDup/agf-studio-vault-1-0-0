---
id: sty-048
type: story
title: "Le fichier OpenAPI du back end porte le contrat spaces"
status: draft
template_version: 4
requirements: []
depends_on: [sty-047]
role: builder
repositories: [agf-studio-back]
---

# sty-048 · Le fichier OpenAPI du back end porte le contrat spaces

## Description

Story de livraison sans requirement propre : elle ajoute au fichier OpenAPI du back end la route de la liste des espaces du compte connecté, à partir du fichier de contrat de la feature, après le contrat session qui modifie le même fichier `[hypothèse]`.

## Critères d'acceptation

1. **Le fichier OpenAPI décrit la route des espaces** (`sty-048#c1`)
   **Étant donné** le fichier de contrat `spaces` du dossier `contracts/` de la feature, évolution compatible
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit la liste des espaces du compte connecté, avec la forme de la réponse, les codes de réponse et la forme de l'erreur du fichier de contrat
   **Et** les routes déjà décrites sont inchangées
2. **Le fichier OpenAPI est valide** (`sty-048#c2`)
   **Étant donné** le fichier OpenAPI du back end
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide

## Limites

- À ne pas modifier : le fichier de contrat de la feature, qui reste la source de la forme du contrat.
- À ne pas modifier : les routes déjà décrites, dont celles du contrat session.

## Références

- adr-004 — le contrat d'une feature s'écrit d'abord dans son dossier
- contrat spaces (`spaces.yaml`) — liste des espaces du compte connecté
- `agf-studio-back:contracts/openapi.yaml` — le fichier à compléter

## Décisions

- **d1** · 2026-10-22 · Verdict global : bon — story de contrat claire, en chaîne après sty-047 sur le même fichier, critères vérifiables contre spaces.yaml.
  - Raison : Revue de conception du reviewer de ftr-007, contrat spaces relu.
  - Décidé par : reviewer
