---
id: sty-011
type: story
title: "Le frontmatter s'affiche en tags et en pastilles"
status: draft
template_version: 3
requirements: [req-017]
depends_on: [sty-010]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-011 · Le frontmatter s'affiche en tags et en pastilles

## Description

Un product owner lit le frontmatter d'un artefact en tags et en pastille de statut à code couleur, sans YAML ; le back end envoie le type, le statut et la famille de pastille, le front les rend.

## Critères d'acceptation

- `req-017#ac1`
- `req-017#ac2`
- `req-017#ac3`
- `req-017#ac4`
- `req-017#ac5`
- `req-017#ac6`

## Limites

- À ne pas modifier : le corps de l'artefact, rendu par une autre story.

## Références

- adr-035 — statuts, types et familles de pastille
- contrat artifact (`artifact.yaml`) — frontmatter typé et famille de pastille
- `experience#sc4`, `experience#st21`, `experience#st22`, `design#cp1`, `design#cp2`
- `req-038` — accessibilité : le statut ne se lit pas par la couleur seule
