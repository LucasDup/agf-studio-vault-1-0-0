---
id: req-022
type: requirement
title: Afficher le graphe local à côté d'un artefact
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities:
  - opp-014
features: []
replaces: null
adrs: []
---

# req-022 · Afficher le graphe local à côté d'un artefact

## Requirement

Quand le système affiche la page d'un artefact, il doit afficher à côté de lui un graphe local qui relie l'artefact aux artefacts auxquels il est relié, dans les deux sens.

## Critères d'acceptation

### ac1 · L'artefact et ses voisins

```gherkin
Étant donné un artefact A qui cite un artefact B, et un artefact C qui cite A
Quand la page de A s'affiche
Alors le graphe local contient trois points, A, B et C
Et un trait relie A à B et un trait relie C à A, dans le sens du lien
```

### ac2 · Aller à un voisin

```gherkin
Étant donné le graphe local de la page de A
Quand l'utilisateur choisit le point B
Alors la page de B s'affiche
```

### ac3 · Un artefact sans lien

```gherkin
Étant donné un artefact sans lien sortant ni entrant
Quand sa page s'affiche
Alors le graphe local contient un seul point, l'artefact lui-même
```

### ac4 · Un lien vers un ID absent du vault `[hypothèse]`

```gherkin
Étant donné un artefact A dont un champ de lien contient `ftr-901`, absent du vault
Quand la page de A s'affiche
Alors le graphe local contient un point « ftr-901 » marqué introuvable
Et un trait relie A à ce point
```

### ac5 · Deux champs qui lient la même paire

```gherkin
Étant donné un artefact A qui cite un artefact B dans deux champs de lien différents
Quand la page de A s'affiche
Alors un seul trait relie A à B
```

## Hors périmètre

- Les voisins des voisins : le graphe local montre les artefacts directement reliés `[hypothèse]`.
- Le graphe de tous les artefacts du vault (voir le requirement du graphe global de `cap-navigation`).
