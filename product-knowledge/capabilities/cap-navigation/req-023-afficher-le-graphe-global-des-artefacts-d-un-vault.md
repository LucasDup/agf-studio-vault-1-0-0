---
id: req-023
type: requirement
title: Afficher le graphe global des artefacts d'un vault
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-015
features: [ftr-016]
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

### ac4 · Un lien vers un ID absent du vault `[hypothèse]`

```gherkin
Étant donné un vault de deux artefacts A et B, où A cite B et cite aussi `ftr-901`, absent du vault
Quand l'utilisateur demande le graphe global
Alors le graphe contient un point « ftr-901 » marqué introuvable, en plus des points A et B
Et un trait relie A à ce point
```

### ac5 · Deux champs qui lient la même paire

```gherkin
Étant donné un vault de deux artefacts A et B, où A cite B dans deux champs de lien différents
Quand l'utilisateur demande le graphe global
Alors un seul trait relie A à B
```

### ac6 · Un vault sans artefact

```gherkin
Étant donné un vault qui ne contient aucun artefact
Quand l'utilisateur demande le graphe global
Alors le système dit que le vault ne contient aucun artefact
Et aucun point ni trait n'est affiché
```

## Hors périmètre

- Filtrer le graphe par type ou par statut : aucune opportunity ne le demande.
- Le product owner d'agf-studio dit le graphe global « plus pour le plaisir qu'autre chose » `[déclaré]` (opp-015).
