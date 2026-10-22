---
id: sty-037
type: story
title: "L'application s'ouvre sur l'espace déclaré avec son aperçu"
status: draft
template_version: 3
requirements: [req-028]
depends_on: [sty-034]
role: builder
repositories: [agf-studio-front]
---

# sty-037 · L'application s'ouvre sur l'espace déclaré avec son aperçu

## Description

Un product owner ou un business analyst arrive dans son espace à l'ouverture de l'application, sans choisir de vault, et y trouve l'accès aux repositories liés (`req-028`, `req-027`).

## Critères d'acceptation

- `req-028#ac2`

1. **Aucun choix de vault n'est proposé** (`sty-037#c1`)
   **Étant donné** un espace déclaré dans la configuration du poste, dont le dossier est un vault
   **Quand** l'utilisateur ouvre l'application
   **Alors** l'écran « Choix du vault » ne s'affiche pas
   **Et** l'aperçu de l'espace est la première page affichée
2. **Les repositories liés s'ouvrent depuis l'espace** (`sty-037#c2`)
   **Étant donné** l'aperçu de l'espace déclaré affiché
   **Quand** l'utilisateur ouvre l'affichage des repositories
   **Alors** la liste des repositories liés de cet espace s'affiche

## Limites

- À ne pas modifier : la liste des artefacts, la page d'un artefact et son historique.

## Références

- adr-053 — l'espace de la tranche locale est déclaré dans la configuration du poste
- contrat vaults (`vaults.yaml`) — liste des vaults configurés, réduite à l'espace déclaré sans changer de forme
- `sc-001`, `sc-001#st1`, `sc-002`, `sc-009`
- `ftr-005#q5` — que s'ouvre-t-il quand le poste déclare zéro ou plusieurs espaces

## Questions ouvertes

- **q1** · 2026-10-22 · open · Que s ouvre-t-il quand la configuration du poste ne déclare aucun espace, ou en déclare plusieurs (ftr-005#q5, sc-001#st2) ? [hypothèse] : avec plusieurs espaces, le premier déclaré s ouvre ; sans espace, le message de sc-001#st2 s affiche.
  - Posée par : exécution headless
  - Responsable : business analyst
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
