---
id: sty-011
type: story
title: "Le frontmatter s'affiche en tags et en pastilles"
status: done
template_version: 3
requirements: [req-017]
depends_on: [sty-010, sty-032]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-011 · Le frontmatter s'affiche en tags et en pastilles

## Description

Un product owner lit le frontmatter d'un artefact en tags et en pastille de statut à code couleur, sans YAML ; le back end envoie le type, le statut et la famille de pastille, le front les rend.

## Critères d'acceptation

- `req-017#ac1`
- `req-017#ac2`
- `req-017#ac3`
- `req-017#ac4`
- `req-017#ac5`
- `req-017#ac6`

## Limites

- À ne pas modifier : le corps de l'artefact, rendu par une autre story.

## Références

- adr-035 — statuts, types et familles de pastille
- contrat artifact (`artifact.yaml`) — frontmatter typé et famille de pastille
- `experience#sc4`, `experience#st21`, `experience#st22`, `design#cp1`, `design#cp2`
- `req-038` — accessibilité : le statut ne se lit pas par la couleur seule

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
- **d8** · 2026-10-21 · Revue du code : passed au tour 3 (run code-reviewer-e8f09d63) : Validé : aucun blocker ni major. Le diff couvre req-017#ac1 à ac6, et les six captures sont conformes à cp1, cp2 et sc4. Il reste 3 minors : le titre d'un frontmatter illisible peut reprendre la valeur YAML cassée, la marque de la pastille neutre utilise une couleur hors jetons, et des noms de classe sont écrits en entier au lieu d'être importés.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d9** · 2026-10-21 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-21 · sandbox-product-20261021t122645z-ftr-003-build-sty-011/build-20 · agf-studio-acceptance@3a8bdf7c4a73a53b6955d9bc0d42c0b4570c9592, agf-studio-back@565de9223ba55caa83052609ec81814521b5a9f6, agf-studio-front@2c344f9317f2257dc0926109af90576fca82039f · build passed, unit passed, contract passed, accessibility passed, acceptance passed
