---
id: sty-049
type: story
title: "Le fichier OpenAPI du back end porte le contrat space-gitlab-tokens"
status: draft
template_version: 4
requirements: []
depends_on: [sty-048]
role: builder
repositories: [agf-studio-back]
---

# sty-049 · Le fichier OpenAPI du back end porte le contrat space-gitlab-tokens

## Description

Story de livraison sans requirement propre : elle ajoute au fichier OpenAPI du back end la lecture et la saisie des deux jetons GitLab d'un espace, à partir du fichier de contrat de la feature, après le contrat spaces qui modifie le même fichier `[hypothèse]`.

## Critères d'acceptation

1. **Le fichier OpenAPI décrit la lecture et la saisie des jetons GitLab** (`sty-049#c1`)
   **Étant donné** le fichier de contrat `space-gitlab-tokens` du dossier `contracts/` de la feature, évolution compatible
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit la lecture de l'état des jetons et leur saisie, avec l'en-tête `ETag`, l'en-tête `If-Match`, les codes de réponse et la forme de l'erreur du fichier de contrat
   **Et** les routes déjà décrites sont inchangées
2. **Le fichier OpenAPI est valide** (`sty-049#c2`)
   **Étant donné** le fichier OpenAPI du back end
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide

## Limites

- À ne pas modifier : le fichier de contrat de la feature, qui reste la source de la forme du contrat.
- À ne pas modifier : les routes déjà décrites, dont celles des contrats session et spaces.

## Références

- adr-004 — le contrat d'une feature s'écrit d'abord dans son dossier
- adr-019 — les jetons GitLab sont chiffrés au repos
- contrat space-gitlab-tokens (`space-gitlab-tokens.yaml`) — état et saisie des jetons GitLab d'un espace
- `agf-studio-back:contracts/openapi.yaml` — le fichier à compléter

## Décisions

- **d1** · 2026-10-22 · Verdict global : bon — story de contrat claire, ETag et If-Match nommés ; réserve faible : le contrat source n'a pas de réponse pour un If-Match absent (ftr-007#d11), sans effet sur les critères de la story.
  - Raison : Revue de conception du reviewer de ftr-007, contrat space-gitlab-tokens relu.
  - Décidé par : reviewer
