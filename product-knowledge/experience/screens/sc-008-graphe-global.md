---
id: sc-008
type: screen
title: "Graphe global"
status: draft
template_version: 2
journeys: [jrn-009]
prototype: null
---

# sc-008 · Graphe global

## Rôle

Parcourir tous les artefacts du vault et en ouvrir un

## Accès depuis

La navigation du vault `[hypothèse]`

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Vault sans lien | Un point par artefact, isolés, et aucun trait (`req-023#ac2`) |
| st2 | Lien vers un ID absent du vault | Un point « introuvable » relié à l'artefact qui cite l'ID (`req-023#ac4`) `[hypothèse]` ; `jrn-009#q1` reste à confirmer |
| st3 | Vault sans artefact | Message d'état « Ce vault ne contient aucun artefact. » ; aucun point ni trait (`req-023#ac6`) |
| st4 | Graphe très grand | Non décrit par les sources (`design#q12`, `experience#q23`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Graphe global | `global-graph` |
| Nœud du graphe global | `global-graph-node` |
| Message de vault sans artefact | `global-graph-empty-message` |
