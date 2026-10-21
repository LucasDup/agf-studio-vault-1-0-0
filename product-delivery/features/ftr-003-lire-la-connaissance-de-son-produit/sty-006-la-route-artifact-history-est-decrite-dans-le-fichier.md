---
id: sty-006
type: story
title: "La route artifact-history est décrite dans le fichier OpenAPI"
status: draft
template_version: 3
requirements: []
depends_on: [sty-001]
role: builder
repositories: [agf-studio-back]
---

# sty-006 · La route artifact-history est décrite dans le fichier OpenAPI

## Description

Story de livraison sans requirement propre : elle ajoute au fichier OpenAPI du back end la route de l'historique d'un artefact (identifiant, date, auteur et objet de chaque modification), que la story de l'historique lit.

## Critères d'acceptation

1. **Le fichier OpenAPI décrit la route de l'historique** (`sty-006#c1`)
   **Étant donné** le fichier de contrat `artifact-history` du dossier `contracts/` de la feature, évolution compatible
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit la route de l'historique d'un artefact avec l'identifiant, la date, l'auteur et l'objet de chaque modification et la forme de l'erreur du fichier de contrat
2. **Le fichier OpenAPI reste valide** (`sty-006#c2`)
   **Étant donné** le fichier OpenAPI du back end avec la route de l'historique
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide
   **Et** les routes déjà décrites n'ont pas changé

## Limites

- À ne pas modifier : le fichier de contrat de la feature, ni les autres routes du fichier OpenAPI.

## Références

- adr-036 — chaque feature écrit son fichier de contrat, le code reste la référence
- adr-019 — l'historique se lit par JGit
- contrat artifact-history (`artifact-history.yaml`) — historique d'un artefact
