---
id: sty-010
type: story
title: "La page d'un artefact s'ouvre depuis la liste"
status: draft
template_version: 3
requirements: [req-016, req-019]
depends_on: [sty-004, sty-008]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-010 · La page d'un artefact s'ouvre depuis la liste

## Description

Un product owner choisit un artefact dans la liste et arrive sur sa page, avec son titre, son type et son fichier source ; le frontmatter en tags et le corps rendu viennent dans les stories suivantes.

## Critères d'acceptation

- `req-016#ac1`
- `req-016#ac2`
- `req-016#ac3`
- `req-019#ac2` — chemin du fichier source sur la page

## Limites

- À ne pas modifier : la liste des artefacts et son classement.

## Références

- contrat artifact (`artifact.yaml`) — un artefact
- `experience#sc4`, `experience#st6`, `experience#st7`, `design#cp8`, `design#cp16`
- `req-037` — seuils d'ouverture d'une page
