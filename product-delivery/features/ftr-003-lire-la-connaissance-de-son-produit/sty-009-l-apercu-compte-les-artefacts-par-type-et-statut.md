---
id: sty-009
type: story
title: "L'aperçu compte les artefacts par type et statut"
status: draft
template_version: 3
requirements: [req-030]
depends_on: [sty-002, sty-008]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-009 · L'aperçu compte les artefacts par type et statut

## Description

Un product owner ouvre son vault et voit le nombre d'artefacts par type et par statut, regroupés en « en cours », « prévu » et « en vigueur », puis la liste des artefacts du statut qu'il choisit.

## Critères d'acceptation

- `req-030#ac1`
- `req-030#ac2` — la liste du statut choisi réutilise la liste de `sty-008`
- `req-030#ac3`
- `req-030#ac4`

## Limites

- À ne pas modifier : la liste des artefacts et son classement.

## Références

- contrat vault-overview (`vault-overview.yaml`) — aperçu d'un vault
- contrat artifact-list (`artifact-list.yaml`) — liste filtrée par statut
- `experience#sc2`, `experience#st4`, `experience#st5`, `design#cp15`
- `req-037` — seuils d'ouverture d'une page
