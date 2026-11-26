---
id: sty-128
type: story
title: "Chaque chiffre de l'accueil dit ce qu'il compte"
status: done
template_version: 1
requirements: [req-104]
depends_on: [sty-124, sty-125]
role: builder
repositories: [agf-studio-front]
---

# sty-128 · Chaque chiffre de l'accueil dit ce qu'il compte

## Description

Cette story écrit avec chaque tuile et chaque compte de l'accueil l'unité et les statuts qu'il additionne, ou son type et son statut, avec les statuts que le back end annonce et les libellés de la méthode installée, vers req-104.

## Critères d'acceptation

- `req-104#ac1` « Une tuile dit ce qu'elle compte »
- `req-104#ac3` « Un compte par type dit son type et son statut »

## À préserver

- À ne pas modifier : le regroupement des statuts en « en cours », « prévu » et « en vigueur » et la disposition des tuiles (`req-030`, `req-072`).
- À ne pas modifier : le chiffre lui-même ; la somme des statuts annoncés est prouvée côté back end par `req-104#ac2`.
- Le front n'écrit aucune liste de statuts par groupe : il écrit celle que le back end annonce (`prd#d54`).

## Références

- sc-002#st11 — chiffres expliqués ; identifiants `vault-home-count-tile`, `vault-home-count-tile-scope`, `vault-home-type-status-count`
- ftr-028#d13 — le statut est écrit par son libellé, le type tel que la méthode l'écrit
- ftr-028#d15 — nom accessible au singulier et pour zéro ; mise en forme du nombre propre au front
- req-104#d2 — décision d'alignement des libellés
- interface vault-overview (`openapi.yaml`) — `getVaultOverview`, groupes avec leurs statuts (sty-124)
- `agf-studio-front:src/app/artifacts/vault-overview.component.html` — tuiles et comptes par type de l'accueil
- `agf-studio-front:src/app/artifacts/vault-overview.model.ts` — groupes lus aujourd'hui sans leurs statuts

## Décisions

- **d1** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-028 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d2** · 2026-11-06 · Preuves et exceptions pour le passage à done. [observé] Front (agf-studio-front, commit 501089d, fusionné en a45d35a) : req-104#ac1 (4 tests) et #ac3 (2 tests) prouvés dans vault-overview-scope.spec.ts ; l'attente du texte de la tuile de req-030#ac4 dans vault-page.component.spec.ts:109 est mise à jour (« en cours 1 artefact »). Portes sur main après la fusion : profil compact 1473 tests, profil large 13, ci/lint 0, ci/build 0 (bundle initial 1,00 Mo). Revue indépendante R8 : fusionner, aucun P0 ni P1. Conception : GroupCount.statuses est un champ optionnel (string[]) ; vault-home-count-tile-scope écrit « artefacts » et les libellés de méthode des statuts (le premier type qui définit l'id l'emporte, un id inconnu est gardé) ; noms accessibles au singulier et au zéro selon req-104#d1 (tuile à zéro : « aucun artefact n'a le/les statut(s) X » ; par type : « Aucun artefact de type X au statut Y »). Exceptions acceptées [déclaré] : (R8 P2) le mot du type est mis au pluriel par une heuristique du front (`s`, sauf s'il finit par `s` ou `x`) pour obtenir « 20 requirements » de req-104#ac3 ; [hypothèse] cela s'écarte de ftr-028#d13 « le type tel que la méthode l'écrit », au product owner ou au designer UX de trancher ; aria-label posé sur des éléments li (P3).
  - Raison : Passage à done après fusion de front a45d35a sur main, après revue indépendante R8.
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d3** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
