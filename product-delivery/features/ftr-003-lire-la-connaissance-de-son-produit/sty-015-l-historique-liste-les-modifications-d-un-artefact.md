---
id: sty-015
type: story
title: "L'historique liste les modifications d'un artefact"
status: in-progress
template_version: 3
requirements: [req-024]
depends_on: [sty-006, sty-010, sty-032]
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
- **q2** · 2026-10-21 · open · merged agf-studio-back, agf-studio-front, agf-studio-acceptance but sty-015 cannot be set done: open-question: question sty-015#q1 is open
  - Posée par : exécution headless
  - Responsable : pilote métier
  - Bloquante : oui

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
- **d7** · 2026-10-21 · Passage au statut ready confirmé pour les stories de ftr-003 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
