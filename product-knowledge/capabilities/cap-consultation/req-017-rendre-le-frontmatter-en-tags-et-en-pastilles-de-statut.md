---
id: req-017
type: requirement
title: Rendre le frontmatter en tags et en pastilles de statut
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities:
  - opp-013
features: []
replaces: null
adrs: []
---

# req-017 · Rendre le frontmatter en tags et en pastilles de statut

## Requirement

Quand le système affiche la page d'un artefact, il doit rendre son frontmatter en tags et en pastille de statut à code couleur, et non en YAML.

## Critères d'acceptation

### ac1 · Le statut est une pastille, le type est un tag

```gherkin
Étant donné un artefact dont le frontmatter porte `type: requirement` et `status: active`
Quand la page de l'artefact s'affiche
Alors le statut « active » apparaît dans une pastille de statut
Et le type « requirement » apparaît comme un tag
Et aucune ligne `clé: valeur` ni aucun séparateur `---` du YAML n'est visible au sommet de la page
```

### ac2 · Un champ de lien donne un tag par ID

```gherkin
Étant donné un artefact dont le champ `opportunities` contient `opp-013` et `opp-014`
Quand la page de l'artefact s'affiche
Alors deux tags apparaissent, « opp-013 » et « opp-014 »
```

### ac3 · Le code couleur est le même pour tous les types

```gherkin
Étant donné une feature et un requirement qui ont tous deux le statut active
Quand leurs pages s'affichent
Alors leurs pastilles de statut ont la même couleur
```

### ac4 · Deux statuts ont deux couleurs

```gherkin
Étant donné deux requirements, l'un au statut active et l'autre au statut retired
Quand leurs pages s'affichent
Alors leurs pastilles de statut ont deux couleurs différentes
```

## Hors périmètre

- Les couleurs elles-mêmes (voir `cap-consultation#q3`) et la liste des champs rendus en tags (voir `cap-consultation#q4`) : elles relèvent du design.
