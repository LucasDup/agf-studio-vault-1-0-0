---
id: sty-004
type: story
title: "La route artifact est décrite dans le fichier OpenAPI"
status: draft
template_version: 3
requirements: []
depends_on: [sty-001]
role: builder
repositories: [agf-studio-back]
---

# sty-004 · La route artifact est décrite dans le fichier OpenAPI

## Description

Story de livraison sans requirement propre : elle ajoute au fichier OpenAPI du back end la route d'un artefact (frontmatter typé, corps markdown, statut, famille, fichier source), que les stories de la page lisent.

## Critères d'acceptation

1. **Le fichier OpenAPI décrit la route de l'artefact** (`sty-004#c1`)
   **Étant donné** le fichier de contrat `artifact` du dossier `contracts/` de la feature, évolution compatible
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit la route d'un artefact avec son frontmatter typé, son corps markdown, son statut, sa famille de pastille, son fichier source et la forme de l'erreur du fichier de contrat
2. **Le fichier OpenAPI reste valide** (`sty-004#c2`)
   **Étant donné** le fichier OpenAPI du back end avec la route de l'artefact
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide
   **Et** les routes déjà décrites n'ont pas changé

## Limites

- À ne pas modifier : le fichier de contrat de la feature, ni les autres routes du fichier OpenAPI.

## Références

- adr-036 — chaque feature écrit son fichier de contrat, le code reste la référence
- adr-035 — le back end envoie un type, un statut, une famille et des liens typés
- contrat artifact (`artifact.yaml`) — un artefact
