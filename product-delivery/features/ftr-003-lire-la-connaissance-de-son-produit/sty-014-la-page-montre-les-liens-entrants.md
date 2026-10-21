---
id: sty-014
type: story
title: "La page montre les liens entrants"
status: draft
template_version: 3
requirements: [req-021]
depends_on: [sty-013]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-014 · La page montre les liens entrants

## Description

Un product owner voit, dans le panneau latéral de la page d'un artefact, les artefacts dont un champ de lien pointe vers lui, calculés à la lecture, avec l'ID, le titre et le statut de chacun.

## Critères d'acceptation

- `req-021#ac1`
- `req-021#ac2`
- `req-021#ac3`
- `req-021#ac4`

## Limites

- À ne pas modifier : les liens sortants et le reste de la page, qui s'affichent même quand les liens entrants sont indisponibles.

## Références

- adr-022 — les liens entrants sont ceux de `links.py incoming`
- contrat artifact-links (`artifact-links.yaml`) — liens entrants
- `experience#sc5`, `experience#st9`, `design#cp4`, `design#cp13`

## Décisions

- **d1** · 2026-10-21 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d3** · 2026-10-21 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d4** · 2026-10-21 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d5** · 2026-10-21 · The checklist passes, and for a story in a feature, the feature is not `dropped`.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
