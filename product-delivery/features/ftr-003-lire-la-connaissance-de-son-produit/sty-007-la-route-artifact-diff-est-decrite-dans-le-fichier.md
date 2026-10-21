---
id: sty-007
type: story
title: "La route artifact-diff est décrite dans le fichier OpenAPI"
status: draft
template_version: 3
requirements: []
depends_on: [sty-001]
role: builder
repositories: [agf-studio-back]
---

# sty-007 · La route artifact-diff est décrite dans le fichier OpenAPI

## Description

Story de livraison sans requirement propre : elle ajoute au fichier OpenAPI du back end la route du diff entre deux versions d'un artefact, écrite pour cette feature, que la story du diff lit.

## Critères d'acceptation

1. **Le fichier OpenAPI décrit la route du diff** (`sty-007#c1`)
   **Étant donné** le fichier de contrat `artifact-diff` du dossier `contracts/` de la feature, évolution compatible
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit la route du diff avec les deux versions à comparer, les segments ajoutés, retirés et gardés avec leur texte, et la forme de l'erreur du fichier de contrat
2. **Le fichier OpenAPI reste valide** (`sty-007#c2`)
   **Étant donné** le fichier OpenAPI du back end avec la route du diff
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide
   **Et** les routes déjà décrites n'ont pas changé

## Limites

- À ne pas modifier : le fichier de contrat de la feature, ni les autres routes du fichier OpenAPI.

## Références

- adr-036 — chaque feature écrit son fichier de contrat, le code reste la référence
- adr-019 — le diff s'envoie au front mot à mot
- contrat artifact-diff (`artifact-diff.yaml`) — diff entre deux versions
