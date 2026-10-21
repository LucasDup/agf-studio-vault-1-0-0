---
id: sc-003
type: screen
title: "Liste des artefacts"
status: draft
template_version: 1
journeys: [jrn-007, jrn-008, jrn-009]
prototype: null
---

# sc-003 · Liste des artefacts

## Rôle

Parcourir les artefacts par type, titre et statut, chacun avec le chemin de son fichier source, et en ouvrir un (`req-015`, `req-019#ac1`)

## Accès depuis

Sous l'aperçu de sc-002 `[hypothèse]`

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Chargement | Message d'état « Chargement… » à la place du contenu `[hypothèse]` (écrans d'origine : sc-003, sc-005, sc-006, sc-007, sc-008, sc-009) [hypothèse] |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Liste des artefacts | `artifact-list-items` |
| Ligne d'artefact | `artifact-list-row` |
| Type d'une ligne | `artifact-list-row-type` |
| Titre d'une ligne | `artifact-list-row-title` |
| Pastille de statut d'une ligne | `artifact-list-row-status` |
| Chemin du fichier source d'une ligne | `artifact-list-row-source-path` |
| Message d'un vault sans artefact | `artifact-list-empty-message` |
