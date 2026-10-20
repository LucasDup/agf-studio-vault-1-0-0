---
id: req-023
type: requirement
title: Afficher le graphe global des artefacts d'un vault
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities:
  - opp-015
features: []
replaces: null
adrs: []
---

# req-023 · Afficher le graphe global des artefacts d'un vault

## Requirement

Quand l'utilisateur demande le graphe global d'un vault ouvert, le système doit afficher un point par artefact du vault et un trait par lien entre deux artefacts.

## Critères d'acceptation

### ac1 · Un point par artefact, un trait par lien

```gherkin
Étant donné un vault de trois artefacts A, B et C, où A cite B et B cite C
Quand l'utilisateur demande le graphe global
Alors le graphe contient trois points et deux traits
Et un trait relie A à B et un trait relie B à C
```

### ac2 · Un artefact sans lien

```gherkin
Étant donné un vault de deux artefacts A et B sans aucun lien
Quand l'utilisateur demande le graphe global
Alors le graphe contient deux points isolés et aucun trait
```

### ac3 · Aller à un artefact

```gherkin
Étant donné le graphe global affiché
Quand l'utilisateur choisit le point de l'artefact A
Alors la page de A s'affiche
```

## Hors périmètre

- Filtrer le graphe par type ou par statut : aucune opportunity ne le demande.
- Enjeu faible : le product owner d'agf-studio le dit « plus pour le plaisir qu'autre chose » `[déclaré]` (opp-015), ce qui place ce requirement après ceux de la lecture.
