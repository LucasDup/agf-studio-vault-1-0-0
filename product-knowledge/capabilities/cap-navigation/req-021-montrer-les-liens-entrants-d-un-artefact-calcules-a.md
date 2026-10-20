---
id: req-021
type: requirement
title: Montrer les liens entrants d'un artefact, calculés à la lecture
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

# req-021 · Montrer les liens entrants d'un artefact, calculés à la lecture

## Requirement

Quand le système affiche la page d'un artefact, il doit lister les artefacts dont un champ de lien pointe vers lui, calculés au moment de l'affichage, avec l'ID, le titre et le statut de chacun.

## Critères d'acceptation

### ac1 · Les artefacts qui pointent vers celui-ci sont listés

```gherkin
Étant donné `opp-013` cité dans le champ `opportunities` de deux requirements, `req-015` et `req-016`
Quand la page de `opp-013` s'affiche
Alors la liste des liens entrants contient deux lignes, `req-015` et `req-016`
Et chaque ligne montre l'ID, le titre et le statut de l'artefact
```

### ac2 · Un lien retiré disparaît de la liste

```gherkin
Étant donné `req-016` modifié pour ne plus citer `opp-013`
Quand la page de `opp-013` s'affiche de nouveau
Alors la liste des liens entrants ne contient plus que `req-015`
```

### ac3 · Aucun lien entrant

```gherkin
Étant donné un artefact qu'aucun champ de lien ne cite
Quand sa page s'affiche
Alors la page dit qu'aucun artefact ne pointe vers lui
```

## Hors périmètre

- Écrire un lien entrant dans l'artefact visé : les liens inverses ne sont jamais stockés.
- Source du comportement : les liens inverses se calculent à la lecture `[document]` (`agf-method/help/artefacts.md`, section Les liens) ; `links.py incoming <id>` expose les artefacts qui pointent vers un ID par un champ de lien `[observé]` (`links.py --help`).
