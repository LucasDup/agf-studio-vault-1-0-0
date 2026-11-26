---
id: sty-073
type: story
title: Ouvrir depuis l'arbre un artefact rendu à son adresse
status: done
template_version: 1
requirements: [req-076, req-086]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-073 · Ouvrir depuis l'arbre un artefact rendu à son adresse

## Description

Un membre parcourt l'arbre alimenté par le back end existant et ouvre une lecture rendue à son adresse dans un onglet unique ; cette première tranche verticale installe la coque commune en reprenant les tokens et la typographie déjà présents.

## Critères d'acceptation

- `req-076#ac5` — Placement demandé par le product owner après le démarrage, sans modifier les anciens critères.

- `req-076#ac1` « Les trois sections »
- `req-076#ac2` « Replier puis déplier une section »
- `req-076#ac3` « Regrouper les seuls artefacts »
- `req-076#ac4` « Distinguer attente, erreur et absence »
- `req-086#ac1` « Ouvrir et réutiliser un onglet »
  L'arbre et la liste sont prouvés ici ; la recherche complète le même critère dans sty-074.
- `req-086#ac2` « Lire le document rendu »
- `req-086#ac3` « Suivre une adresse et revenir »
- `req-086#ac4` « Traiter la cible absente »

Vérifier : tests front avec réponses liste/détail contrôlées pour erreurs, absence et ordre ; démonstration intégrée sur le back end et un vault de test avec document vivant, liens et ancre. Vérifier précédent/suivant et une adresse rechargée ; ne pas déclarer la preuve intégrée acquise sur des réponses simulées seules.

## À préserver

- Conserver les accès existants à l'aperçu, à la liste filtrée, aux repositories, au journal et à l'historique ; ne pas introduire de conversation factice.

## Références

- ftr-012 ; sc-017 ; sc-003 ; sc-004 ; design#cp31 ; design#cp32 ; design#cp9.
- agf-studio-front:src/app/artifacts/artifact-list.model.ts — métadonnées déjà reçues.
- agf-studio-front:src/app/artifacts/artifact-page.component.ts — lecture rendue existante.
- agf-studio-front:src/app/app.routes.ts — adresses à conserver.
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/ArtifactListController.java — liste implémentée.
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/ArtifactController.java — détail implémenté.

## Décisions

- **d1** · 2026-10-29 · Verdict global : excellent — revue indépendante de spécification ID04, structure, tranche verticale, références, critères et vérification conformes pour la partie annoncée. Aucune confirmation de tests exécutés ni de mise à disposition.
  - Raison : [document] Lecture de req-076, req-086, sc-003/sc-004/sc-017, des modèles, services et contrôleurs cités. Huit critères, lecture rendue et adresses conservées ; tests contrôlés distingués de la démonstration intégrée. La précision arbre/liste sur req-086#ac1 est autorisée par le template story ; sty-074 complète la recherche. La feature doit encore être validée puis acceptée par le PM.
  - Décidé par : reviewer
- **d2** · 2026-10-29 · Passage au statut ready confirmé pour les stories de ftr-012 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-01 · Preuves réunies pour done, passage différé : toutes les clauses vérifiables sont couvertes par des specs Karma (front main 90bf5b7, 380 specs ; rapports 16r et 17f : arbre, documents vivants, réutilisation d'onglet, Précédent/Suivant, adresse rechargée, ancre, section ou artefact introuvable) et par une démonstration intégrée dans un vrai navigateur sur l'aperçu local (rapport 18, back d1a3d59 : mêmes clauses observées, dont Précédent/Suivant et le rechargement direct). Bloque encore : la rédaction de req-076#ac3 (« regroupés sous leur type puis leurs dossiers » alors que le code regroupe par dossiers source ; « Explications à venir » dépassé par les pages réelles de sty-077), à trancher par le product owner avant que la story puisse être déclarée conforme à son requirement.
  - Raison : [observé] rapports 16r, 17f et 18 ; sous le mandat du product owner pour les lignes de gate des stories, la rédaction d'un requirement restant à l'analyste et au product owner.
  - Décidé par : coordinateur (sous mandat du product owner)
- **d4** · 2026-11-01 · Exception acceptée sur la rédaction de req-076#ac3 : deux clauses du critère sont dépassées par des décisions postérieures du produit que le code suit. « Les autres artefacts restent regroupés sous leur type puis leurs dossiers » est remplacé par experience#d29 (2026-10-29 : navigation par dossiers sourcePath sans type synthétique, cinq living à la racine avec leur casse), ce que l'arbre livré fait (navigation.ts, specs « ignores type changes entirely when grouping the same immutable source paths ») ; « les trois entrées Méthode indiquent Explications à venir » est remplacé par ftr-011#d8 et la story sty-077 (pages Méthode réelles depuis la méthode installée). Les autres clauses du critère sont prouvées (rapports 16r, 17f, 18). La rédaction du requirement req-076 reste à aligner par l'analyste ; elle est notée pour le product owner.
  - Raison : [document] experience#d29, ftr-011#d8 ; [observé] rapports 16r, 17f, 18 ; sous le mandat du product owner pour les lignes de gate des stories.
  - Décidé par : coordinateur (sous mandat du product owner)
- **d5** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par coordinateur (sous mandat du product owner)
  - Décidé par : coordinateur (sous mandat du product owner)
