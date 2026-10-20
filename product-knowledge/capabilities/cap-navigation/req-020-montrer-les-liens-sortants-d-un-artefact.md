---
id: req-020
type: requirement
title: Montrer les liens sortants d'un artefact
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities:
  - opp-014
features:
  - ftr-005
replaces: null
adrs: []
---

# req-020 · Montrer les liens sortants d'un artefact

## Requirement

Quand le système affiche la page d'un artefact, il doit lister les artefacts vers lesquels pointent les champs de lien de cet artefact, avec l'ID, le titre et le statut de chacun.
Si un champ de lien pointe vers un ID absent du vault, alors le système doit montrer cet ID marqué comme introuvable.

## Critères d'acceptation

### ac1 · Les artefacts visés sont listés

```gherkin
Étant donné un requirement dont le champ `opportunities` contient `opp-901` et `opp-902`
Quand la page de ce requirement s'affiche
Alors la liste des liens sortants contient deux lignes
Et chaque ligne montre l'ID, le titre et le statut de l'artefact visé
```

### ac2 · Un artefact sans lien

```gherkin
Étant donné un artefact dont tous les champs de lien sont vides
Quand sa page s'affiche
Alors la page dit que l'artefact n'a aucun lien sortant
```

### ac3 · Un lien vers un ID absent

```gherkin
Étant donné un artefact dont le champ `features` contient `ftr-901`, absent du vault, et dont le champ `opportunities` contient `opp-901`
Quand sa page s'affiche
Alors « ftr-901 » apparaît marqué comme introuvable
Et « opp-901 » apparaît avec son titre et son statut
```

## Hors périmètre

- Les liens entrants : ils se calculent, voir le requirement de `cap-navigation` qui les montre.
- Source du comportement : un lien s'écrit une seule fois, du côté qui dépend, par ID `[document]` (`agf-method/help/artefacts.md`, section Les liens).
