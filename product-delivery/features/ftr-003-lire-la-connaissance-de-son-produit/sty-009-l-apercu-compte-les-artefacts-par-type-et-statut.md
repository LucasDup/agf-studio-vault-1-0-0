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
- **d5** · 2026-10-21 · Each assumption is an open question offered to the user; no blocking question is open; every reference resolves.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d6** · 2026-10-21 · The checklist passes, and for a story in a feature, the feature is not `dropped`.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
