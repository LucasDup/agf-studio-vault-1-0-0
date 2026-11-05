---
id: sc-003
type: screen
title: "Liste des artefacts"
status: draft
template_version: 2
journeys: [jrn-007, jrn-008, jrn-009]
prototype: null
---

# sc-003 · Liste des artefacts

## Rôle

Parcourir les artefacts par type, titre et statut, chacun avec le chemin de son fichier source, et en ouvrir un (`req-015`, `req-019#ac1`)

## Accès depuis

La liste sous l'aperçu de sc-002 est l'organisation antérieure ; la cible utilise l'arbre et la recherche de sc-017 pour retrouver les artefacts (`experience#d19`).
Le filtre de statut reste dans sc-002 et affiche sc-003 au centre sous les comptes ; un accès « Tous les artefacts » ouvre la liste complète au centre sans la rétablir systématiquement sous l'accueil. Les identifiants existants sont conservés.

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Chargement | Message d'état « Chargement… » à la place du contenu `[hypothèse]` (vaut aussi pour les écrans sc-005 à sc-009) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Liste des artefacts | `artifact-list-items` |
| Groupe d'artefacts d'un type | `artifact-list-group` |
| En-tête repliable d'un groupe | `artifact-list-group-toggle` |
| Nombre d'artefacts d'un groupe | `artifact-list-group-count` |
| Nombre d'artefacts listés | `artifact-list-total` |
| Ligne d'artefact | `artifact-list-row` |
| Type d'une ligne | `artifact-list-row-type` |
| Titre d'une ligne | `artifact-list-row-title` |
| ID d'une ligne | `artifact-list-row-id` |
| Pastille de statut d'une ligne | `artifact-list-row-status` |
| Chemin du fichier source d'une ligne | `artifact-list-row-source-path` |
| Message d'un vault sans artefact | `artifact-list-empty-message` |

## Interactions

Un artefact ouvert depuis la liste rejoint les onglets centraux de sc-017 selon la même règle que l'arbre et la recherche.
Pour ftr-028 : le type et la pastille de statut d'une ligne s'écrivent comme la méthode installée les écrit et portent le contrôle d'explication de sc-017#st18, qui n'ouvre pas la ligne (`req-107#ac1`, `prd#d54`).
La recherche par titre et ID est portée par sc-017 ; la liste n'est plus la navigation exhaustive au bas de l'accueil (`experience#d19`).

## Décisions

- **d1** · 2026-10-21 · L'état sc-003#st1 (chargement) reste sur sc-003 et vaut aussi pour les écrans sc-005 à sc-009 ; le tag [hypothèse] de la migration est retiré.
  - Raison : Il vient d'un état qui nommait sc-003 et sc-005 à sc-009 `[observé]` (experience d'avant la migration, commit 66f9d50), avec la même phrase « Chargement… » à la place du contenu. sc-003 est le premier de ces écrans et sa liste est le contenu attendu le plus long à charger : l'état se lit juste ici, et la ligne cite les autres écrans. sc-001, sc-002 et sc-004 gardent leur propre chargement.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d2** · 2026-10-23 · L'ID d'une ligne de la liste, que la ligne de ftr-010 écrit en plus du type, du titre, du statut et du fichier source, a un identifiant de test : `artifact-list-row-id`.
  - Raison : Le juge de test de ftr-010 a marqué à clarifier req-073#ac3, dont le scénario lit l'ID d'une ligne (req-073#ac3) sans qu'aucun écran ne le déclare. Lire l'ID dans le texte de `artifact-list-row` ne dit pas quel texte est l'ID.
  - Décidé par : UX designer
- **d3** · 2026-11-05 · Le type et le statut d'une ligne de la liste s'écrivent comme la méthode installée les écrit et portent le contrôle d'explication de sc-017#st18, distinct de l'ouverture de la ligne ; aucun état ni identifiant propre à sc-003 ne s'ajoute.
  - Raison : prd#d54 et req-107#ac1 : les mots de la méthode et leur explication à la demande, au lieu d'une traduction (design#cp1 tel que précisé).
  - Décidé par : UX Designer, sur prd#d54
