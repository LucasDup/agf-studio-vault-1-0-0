---
id: sty-005
type: story
title: "La route artifact-links est décrite dans le fichier OpenAPI"
status: draft
template_version: 3
requirements: []
depends_on: [sty-001]
role: builder
repositories: [agf-studio-back]
---

# sty-005 · La route artifact-links est décrite dans le fichier OpenAPI

## Description

Story de livraison sans requirement propre : elle ajoute au fichier OpenAPI du back end la route des liens sortants et entrants d'un artefact, que les stories des liens lisent.

## Critères d'acceptation

1. **Le fichier OpenAPI décrit la route des liens** (`sty-005#c1`)
   **Étant donné** le fichier de contrat `artifact-links` du dossier `contracts/` de la feature, évolution compatible
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit la route des liens d'un artefact avec les liens sortants, les liens entrants, le lien marqué introuvable et la forme de l'erreur du fichier de contrat
2. **Le fichier OpenAPI reste valide** (`sty-005#c2`)
   **Étant donné** le fichier OpenAPI du back end avec la route des liens
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide
   **Et** les routes déjà décrites n'ont pas changé

## Limites

- À ne pas modifier : le fichier de contrat de la feature, ni les autres routes du fichier OpenAPI.

## Références

- adr-036 — chaque feature écrit son fichier de contrat, le code reste la référence
- contrat artifact-links (`artifact-links.yaml`) — liens d'un artefact
