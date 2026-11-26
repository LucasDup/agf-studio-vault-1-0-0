---
id: sty-074
type: story
title: Retrouver un artefact par son titre ou sa clé
status: done
template_version: 1
requirements: [req-077, req-086]
depends_on: [sty-073]
role: builder
repositories: [agf-studio-front]
---

# sty-074 · Retrouver un artefact par son titre ou sa clé

## Description

Le membre recherche localement dans les métadonnées de son espace et ouvre le résultat dans la lecture commune.

## Critères d'acceptation

- `req-077#ac1` « Trouver par fragment de titre »
- `req-077#ac2` « Trouver par fragment d'ID »
- `req-077#ac3` « Ne pas rechercher dans le corps »
- `req-077#ac4` « Aucun résultat »
- `req-077#ac6` « Normaliser et guider la saisie »
- `req-077#ac7` « Classer les résultats »
- `req-077#ac8` « Attendre et réessayer »
- `req-086#ac1` « Ouvrir et réutiliser un onglet »
  Complète la preuve de l'accès par recherche sur le même onglet que l'arbre et la liste.

Vérifier : jeu de titres et clés couvrant chacun des rangs, accents composés et décomposés, espaces et égalités, puis permutation de l'ordre reçu ; retarder et faire échouer la liste. Contrôler qu'aucun corps ni service de recherche distant n'est appelé. Démontrer résultat vers lecture sur le back end existant, filtre de statut actif compris.

## À préserver

- La recherche ne filtre ni ne réordonne silencieusement l'arbre ou l'aperçu ; elle ne change aucun contexte de conversation.

## Références

- ftr-012 ; sc-017 ; design#cp33 ; sc-004.
- agf-studio-front:src/app/artifacts/artifact-list.service.ts — chargement de la liste complète.
- agf-studio-front:src/app/artifacts/artifact-list.model.ts — titre et clé, sans corps dans la liste.

## Décisions

- **d1** · 2026-10-29 · Verdict global : excellent — revue indépendante de spécification ID04 : recherche bornée au titre et à la clé, classement, normalisation, états et ouverture commune vérifiables ; aucun constat propre à cette story. Aucun test d'exécution n'est déclaré.
  - Raison : [document] Huit critères lus dans req-077 et req-086 ; données disponibles dans artifact-list.model et service existant. La dépendance sty-073 est réelle ; recherche sous panneau masqué attribuée à sty-075. Les réponses simulées sont distinguées de la démonstration intégrée. La feature reste non acceptée.
  - Décidé par : reviewer
- **d2** · 2026-10-29 · Passage au statut ready confirmé pour les stories de ftr-012 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-01 · Preuves réunies pour done, passage différé : les critères req-077#ac1–ac4, ac6–ac8 et req-086#ac1 (accès par la recherche) sont couverts par des specs Karma (front main 90bf5b7 ; rapports 16r et 17f : fragments de titre et d'ID, regroupement et ordre, normalisation des accents composés et décomposés, résultat vide avec saisie conservée, aucun appel hors la liste unique, clic sur un résultat) et observés sur le vrai back end dans un navigateur (rapport 18 : regroupement, filtre de statut sans effet sur la recherche, réutilisation d'onglet). Ne bloque plus que la chaîne depends_on : sty-073 doit être done d'abord.
  - Raison : [observé] rapports 16r, 17f et 18 ; sous le mandat du product owner pour les lignes de gate des stories.
  - Décidé par : coordinateur (sous mandat du product owner)
- **d4** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par coordinateur (sous mandat du product owner)
  - Décidé par : coordinateur (sous mandat du product owner)
