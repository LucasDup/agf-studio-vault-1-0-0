---
id: sty-036
type: story
title: "Chaque repository lié montre son rôle ou dit que l'architecture ne le décrit pas"
status: draft
template_version: 3
requirements: [req-027]
depends_on: [sty-034]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-036 · Chaque repository lié montre son rôle ou dit que l'architecture ne le décrit pas

## Description

Un product owner ou un business analyst lit le rôle de chaque repository lié, tel que le champ `kind` de son artefact dans `product-knowledge/architecture/repositories/` le donne, ou lit que l'architecture ne le décrit pas (`req-027`).

## Critères d'acceptation

- `req-027#ac5`
- `req-027#ac6`

1. **Un repository que l'architecture ne décrit pas ne casse pas la liste** (`sty-036#c1`)
   **Étant donné** un repository déclaré dont aucun artefact de `product-knowledge/architecture/repositories/` ne le décrit, ou dont l'artefact n'a pas de `kind` lisible
   **Quand** l'utilisateur ouvre l'affichage des repositories
   **Alors** chaque repository déclaré est listé sans rôle
   **Et** chaque ligne dit que l'architecture ne décrit pas ce repository

## Limites

- À ne pas modifier : le nom, le remote et la branche de chaque ligne.

## Références

- `ftr-005#d3` — le rôle d'un repository est le champ `kind` de son artefact dans `product-knowledge/architecture/repositories/` (architecture, d3)
- `ftr-005#d4` — artefact absent ou `kind` illisible : `role` à `null`, aucun champ en plus
- adr-018 — le vault se lit par les scripts d'agf-method
- contrat repositories (`repositories.yaml`) — champ `role`, `null` quand l'architecture ne décrit pas le repository
- `sc-009`

## Questions ouvertes

- **q1** · 2026-10-22 · open · L écran sc-009 n a pas d état pour un repository que l architecture ne décrit pas (ni rôle, ni mention) : le builder devra choisir la mise en page et la phrase. [hypothèse] : une mention sur la ligne, à la place du rôle, dans l élément du rôle.
  - Posée par : exécution headless
  - Responsable : UX designer
  - Bloquante : non

## Décisions

- **d1** · 2026-10-22 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de conception ftr-005#d8 : ligne vérifiée sur la story.
  - Décidé par : reviewer
- **d2** · 2026-10-22 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de conception ftr-005#d8 : ligne vérifiée sur la story.
  - Décidé par : reviewer
- **d3** · 2026-10-22 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de conception ftr-005#d8 : ligne vérifiée sur la story.
  - Décidé par : reviewer
- **d4** · 2026-10-22 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de conception ftr-005#d8 : ligne vérifiée sur la story.
  - Décidé par : reviewer
