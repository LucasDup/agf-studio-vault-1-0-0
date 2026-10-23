---
id: sty-027
type: story
title: "La conversation s'affiche à côté de l'artefact ou en page entière, avec l'artefact comme contexte de l'agent"
status: ready
template_version: 3
requirements: [req-029, req-048]
depends_on: [sty-020]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-027 · La conversation s'affiche à côté de l'artefact ou en page entière, avec l'artefact comme contexte de l'agent

## Description

Depuis la page d'un artefact, l'utilisateur ouvre la conversation en panneau à côté de l'artefact, la passe en page entière sans perdre ses messages, et l'agent prend l'artefact lu comme celui sur lequel agir, vers `req-029#ac1`, `req-048#ac2` et `req-048#ac3`.

## Critères d'acceptation

- `req-029#ac1`
- `req-048#ac2`
- `req-048#ac3`

1. **Le panneau ne masque pas l'artefact** (`sty-027#c1`)
   **Étant donné** la conversation ouverte en panneau à côté de la page d'un artefact
   **Quand** l'utilisateur lit l'artefact et écrit dans la conversation
   **Alors** la page de l'artefact reste lisible à côté du panneau

## Références

- `sc-010`
- `sc-004`
- adr-056 — le message affiche la voix prise par le super agent
- contrat conversations (`conversations.yaml`) — la conversation porte l'artefact de départ

## Questions ouvertes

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
- **d7** · 2026-10-21 · La page d'un artefact (sc-004) est livrée par ftr-003 avant le panneau (sty-010 est done) ; le panneau de conversation se construit sur cette page [déclaré] (product owner d'agf-studio, 2026-10-21)
  - Raison : Répond à sty-027#q1.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d8** · 2026-10-23 · Verdict global : bon — revue de spécification de ftr-002 (ftr-002#d23) : la story tient, ses critères se vérifient sans le code et suivent le contrat conversations ; il ne reste que des références périmées, constat faible.
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d9** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-002 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
