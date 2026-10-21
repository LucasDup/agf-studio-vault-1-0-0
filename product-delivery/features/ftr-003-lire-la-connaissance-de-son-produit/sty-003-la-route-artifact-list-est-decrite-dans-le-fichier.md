---
id: sty-003
type: story
title: "La route artifact-list est décrite dans le fichier OpenAPI"
status: draft
template_version: 3
requirements: []
depends_on: [sty-001]
role: builder
repositories: [agf-studio-back]
---

# sty-003 · La route artifact-list est décrite dans le fichier OpenAPI

## Description

Story de livraison sans requirement propre : elle ajoute au fichier OpenAPI du back end la route de la liste des artefacts d'un vault, que les stories de la liste et de l'aperçu lisent.

## Critères d'acceptation

1. **Le fichier OpenAPI décrit la route de la liste** (`sty-003#c1`)
   **Étant donné** le fichier de contrat `artifact-list` du dossier `contracts/` de la feature, évolution compatible
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit la route de liste des artefacts d'un vault avec les filtres par type et par statut, la forme de chaque artefact listé et la forme de l'erreur du fichier de contrat
2. **Le fichier OpenAPI reste valide** (`sty-003#c2`)
   **Étant donné** le fichier OpenAPI du back end avec la route de la liste
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide
   **Et** les routes déjà décrites n'ont pas changé

## Limites

- À ne pas modifier : le fichier de contrat de la feature, ni les autres routes du fichier OpenAPI.

## Références

- adr-036 — chaque feature écrit son fichier de contrat, le code reste la référence
- contrat artifact-list (`artifact-list.yaml`) — liste des artefacts d'un vault
