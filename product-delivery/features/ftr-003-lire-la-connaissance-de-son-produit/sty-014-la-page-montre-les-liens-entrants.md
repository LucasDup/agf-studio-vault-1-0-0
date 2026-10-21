---
id: sty-014
type: story
title: "La page montre les liens entrants"
status: done
template_version: 3
requirements: [req-021]
depends_on: [sty-013, sty-032]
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
- **d6** · 2026-10-21 · Passage au statut ready confirmé pour les stories de ftr-003 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d7** · 2026-10-21 · Revue du code : passed au tour 2 (run code-reviewer-4dde1e1a) : Passed, round 2: no blocker or major. Two minors: the incoming links process is not really stopped when the service gives up on it, and the loading message is announced twice. The five screenshots match sc5, st9, cp4 and cp13.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d8** · 2026-10-21 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-21 · sandbox-product-20261021t145038z-ftr-003-build-sty-014/build-8 · agf-studio-back@fabf527bffeaeaa7e75882522fc42f37914b158f · build passed, unit passed, contract passed, accessibility passed, acceptance passed
