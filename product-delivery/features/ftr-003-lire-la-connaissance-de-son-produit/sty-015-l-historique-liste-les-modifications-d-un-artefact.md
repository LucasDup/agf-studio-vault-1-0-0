---
id: sty-015
type: story
title: "L'historique liste les modifications d'un artefact"
status: draft
template_version: 3
requirements: [req-024]
depends_on: [sty-006, sty-010]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-015 · L'historique liste les modifications d'un artefact

## Description

Un product owner ouvre l'historique d'un artefact et lit ses modifications, de la plus récente à la plus ancienne, avec la date et l'auteur de chacune, tels que git les enregistre.

## Critères d'acceptation

- `req-024#ac1`
- `req-024#ac2`
- `req-024#ac3`
- `req-024#ac4`
- `req-024#ac5`

## Limites

- À ne pas modifier : la page de l'artefact, qui reste accessible quand le vault n'est pas un repository git.

## Références

- adr-019 — l'historique se lit par JGit sans jamais écrire
- contrat artifact-history (`artifact-history.yaml`) — historique d'un artefact
- `experience#sc6`, `experience#st12`, `experience#st23`, `design#cp7`

## Questions ouvertes

- **q1** · 2026-10-21 · open · Le suivi des renommages de JGit 6.10 (req-024#ac5) n'est pas vérifié, et l'auteur affiché sous pseudonyme ou non reste ouvert (architecture#q15). Quelle approche prendre si JGit ne suit pas le renommage ? [hypothèse] : vérifier dans le jar au début de la story.
  - Posée par : exécution headless
  - Responsable : architecte
  - Bloquante : non
