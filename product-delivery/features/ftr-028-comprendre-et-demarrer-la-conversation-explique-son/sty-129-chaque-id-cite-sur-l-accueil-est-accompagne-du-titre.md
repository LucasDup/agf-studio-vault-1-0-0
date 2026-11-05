---
id: sty-129
type: story
title: "Chaque ID cité sur l'accueil est accompagné du titre de son artefact"
status: in-progress
template_version: 4
requirements: [req-106]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-129 · Chaque ID cité sur l'accueil est accompagné du titre de son artefact

## Description

Cette story écrit à côté de chaque ID cité dans une invitation de l'accueil le titre de son artefact, lu dans le catalogue du vault déjà servi par la liste des artefacts, et laisse seul l'ID inconnu ou au titre illisible, vers req-106.

## Critères d'acceptation

- `req-106#ac1` « Une invitation à reprendre nomme son artefact »
- `req-106#ac2` « Une question citée nomme l'artefact qu'elle bloque »
- `req-106#ac3` « Un ID inconnu reste un ID »
- `req-106#ac4` « Un ID connu au titre illisible reste un ID lié »

## Limites

- À ne pas modifier : la sélection des invitations, leur ordre et leur ouverture (`req-082`).
- À ne pas modifier : les IDs cités dans le corps d'un artefact ou d'une conversation (`req-018`, `req-081`).
- Le titre est celui de l'artefact tel que le catalogue le donne, jamais réécrit ni complété.

## Références

- sc-002#st12 — ID cité, titre connu ou non ; identifiants `vault-home-ref-id`, `vault-home-ref-title`
- prd#d54 — le titre est celui de l'artefact, lu dans le catalogue de la méthode
- `agf-studio-front:src/app/artifacts/vault-overview.component.html` — invitation de reprise qui écrit aujourd'hui le titre de la question seul
- `agf-studio-front:src/app/artifacts/resumption.service.ts` — invitations lues, avec le texte de la question qui cite les IDs
- `agf-studio-front:src/app/artifacts/artifact-hyperlinks.ts` — reconnaissance existante d'un ID dans un texte
- `agf-studio-front:src/app/artifacts/artifact-list.service.ts` — catalogue des artefacts avec leur titre

## Décisions

- **d1** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-028 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
