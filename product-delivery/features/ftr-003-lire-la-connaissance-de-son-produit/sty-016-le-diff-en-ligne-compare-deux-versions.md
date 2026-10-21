---
id: sty-016
type: story
title: "Le diff en ligne compare deux versions"
status: in-progress
template_version: 3
requirements: [req-025]
depends_on: [sty-007, sty-015, sty-032]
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
- **d4** · 2026-10-21 · Each assumption is an open question offered to the user; no blocking question is open; every reference resolves.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d5** · 2026-10-21 · The checklist passes, and for a story in a feature, the feature is not `dropped`.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d6** · 2026-10-21 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de conception de ftr-003 (ftr-003#d10) : le contrat revu par l architecte porte ce que les critères demandent, la ligne tient pour cette story.
  - Décidé par : reviewer
- **d7** · 2026-10-21 · Passage au statut ready confirmé pour les stories de ftr-003 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)

## Questions ouvertes

- **q1** · 2026-10-21 · open · Le scénario TC-sty-016-04 (req-025#ac4, un changement de statut affiché en deux pastilles) ne peut pas être automatisé : l'expérience (sc6) ne définit aucun test ID pour les pastilles de changement de statut, et le tester ne crée pas de test ID. Faut-il ajouter à sc6 un test ID pour le bloc des pastilles et un par pastille (le builder les posera ensuite), ou prouver req-025#ac4 autrement ?
  - Posée par : coordinateur (délégation du product owner, 2026-10-21)
  - Responsable : ux
  - Bloquante : oui
