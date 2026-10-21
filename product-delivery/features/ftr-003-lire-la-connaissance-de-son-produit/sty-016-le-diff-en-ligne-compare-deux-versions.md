---
id: sty-016
type: story
title: "Le diff en ligne compare deux versions"
status: draft
template_version: 3
requirements: [req-025]
depends_on: [sty-007, sty-015]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-016 · Le diff en ligne compare deux versions

## Description

Un product owner choisit deux versions dans l'historique d'un artefact et lit leur diff en ligne, avec les passages ajoutés et retirés dans le texte de l'artefact et aucun signe de git.

## Critères d'acceptation

- `req-025#ac1`
- `req-025#ac2`
- `req-025#ac3`
- `req-025#ac4` — le changement de statut seul ; les autres champs du frontmatter attendent la réponse à `ftr-003#q1`
- `req-025#ac5`

## Limites

- À ne pas modifier : la liste des modifications de l'artefact.

## Références

- adr-019 — le diff s'envoie au front mot à mot
- contrat artifact-diff (`artifact-diff.yaml`) — diff entre deux versions
- `experience#sc6`, `experience#st13`, `experience#st24`, `design#cp6`, `design#cp14`
