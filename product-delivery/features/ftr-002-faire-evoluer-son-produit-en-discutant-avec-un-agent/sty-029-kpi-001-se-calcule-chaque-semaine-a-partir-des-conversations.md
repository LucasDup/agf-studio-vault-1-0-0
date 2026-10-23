---
id: sty-029
type: story
title: "kpi-001 se calcule chaque semaine à partir des conversations, avec un pseudonyme stable"
status: draft
template_version: 3
requirements: [req-054]
depends_on: [sty-020]
role: builder
repositories: [agf-studio-back]
---

# sty-029 · kpi-001 se calcule chaque semaine à partir des conversations, avec un pseudonyme stable

## Description

Les responsables du produit lisent kpi-001 pour chaque semaine calendaire, calculé sur les messages d'utilisateur des conversations, sans identité dans les données d'usage, vers les trois critères de `req-054`.

## Critères d'acceptation

- `req-054#ac1`
- `req-054#ac2`
- `req-054#ac3`

1. **Chaque message d'utilisateur porte le pseudonyme et le rôle** (`sty-029#c1`)
   **Étant donné** un utilisateur qui envoie un message dans une conversation
   **Quand** le message est enregistré
   **Alors** il porte le pseudonyme de l'utilisateur et son rôle
   **Et** il ne porte ni son identifiant ni son nom

## Références

- adr-050 — le pseudonyme est un HMAC à clé secrète, stable d'une session à l'autre
- adr-051 — le contenu des messages est chiffré
- cap-mesure-usage#d2 — la tranche locale ne compte que les conversations
- kpi-001
- ftr-002#d1 — les autres événements d'usage attendent la tranche partagée

## Décisions

- **d1** · 2026-10-21 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d3** · 2026-10-21 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d4** · 2026-10-21 · Each assumption is an open question offered to the user; no blocking question is open; every reference resolves.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d5** · 2026-10-21 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d6** · 2026-10-21 · The checklist passes, and for a story in a feature, the feature is not `dropped`.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d7** · 2026-10-23 · Verdict global : bon — revue de spécification de ftr-002 (ftr-002#d23) : la story tient, ses critères se vérifient sans le code et suivent le contrat conversations ; il ne reste que des références périmées, constat faible.
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
