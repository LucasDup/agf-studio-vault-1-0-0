---
id: req-016
type: requirement
title: Ouvrir la page d'un artefact depuis la liste
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities:
  - opp-020
features: []
replaces: null
adrs: []
---

# req-016 · Ouvrir la page d'un artefact depuis la liste

## Requirement

Quand l'utilisateur choisit un artefact dans la liste, le système doit afficher la page de cet artefact, avec son titre et son type.
Si l'artefact demandé n'existe pas dans le vault, alors le système doit indiquer qu'aucun artefact ne correspond.

## Critères d'acceptation

### ac1 · La page de l'artefact s'affiche

```gherkin
Étant donné la liste d'un vault qui contient le requirement « Export »
Quand l'utilisateur choisit la ligne « Export »
Alors la page de cet artefact s'affiche
Et elle montre le titre « Export » et le type requirement
```

### ac2 · L'artefact demandé n'existe pas

```gherkin
Étant donné un identifiant qui ne correspond à aucun artefact du vault
Quand l'utilisateur ouvre l'adresse de la page de cet identifiant
Alors le système indique qu'aucun artefact ne porte cet identifiant
Et aucune page vide n'est affichée
```

## Hors périmètre

- Le frontmatter et le corps de la page (voir les requirements de `cap-consultation` qui les rendent).
