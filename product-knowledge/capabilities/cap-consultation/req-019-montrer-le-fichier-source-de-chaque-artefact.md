---
id: req-019
type: requirement
title: Montrer le fichier source de chaque artefact
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities:
  - opp-020
features:
  - ftr-005
replaces: null
adrs: []
---

# req-019 · Montrer le fichier source de chaque artefact

## Requirement

Quand le système affiche un artefact, dans la liste du vault ou sur sa page, il doit montrer le chemin du fichier source de l'artefact dans le vault.

## Critères d'acceptation

### ac1 · Dans la liste

```gherkin
Étant donné un artefact stocké dans `product-knowledge/opportunities/opp-013-exemple.md`
Quand la liste du vault s'affiche
Alors la ligne de cet artefact montre le chemin `product-knowledge/opportunities/opp-013-exemple.md`
```

### ac2 · Sur la page

```gherkin
Étant donné le même artefact
Quand sa page s'affiche
Alors la page montre le chemin `product-knowledge/opportunities/opp-013-exemple.md`
```

## Hors périmètre

- Ouvrir le fichier dans un éditeur ou le télécharger : le chemin s'affiche, rien d'autre.
- Montrer le chemin source est un choix `[document]` (`inbox/prd-suggestion.md`, section 7 : chaque élément montre sa source), pas une demande du product owner.
