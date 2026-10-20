---
id: req-015
type: requirement
title: Lister les artefacts d'un vault par type, titre et statut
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

# req-015 · Lister les artefacts d'un vault par type, titre et statut

## Requirement

Tant qu'un vault est ouvert, le système doit lister ses artefacts, avec le type, le titre et le statut de chacun.

## Critères d'acceptation

### ac1 · Chaque artefact est listé

```gherkin
Étant donné un vault qui contient une feature « Relances » au statut draft et un requirement « Export » au statut proposed
Quand l'utilisateur ouvre ce vault
Alors la liste contient deux lignes
Et la première montre le type feature, le titre « Relances » et le statut draft
Et la seconde montre le type requirement, le titre « Export » et le statut proposed
```

### ac2 · Un document vivant sans ID est listé

```gherkin
Étant donné un vault dont le PRD n'a pas d'ID et porte le titre « Produit A » au statut draft
Quand l'utilisateur ouvre ce vault
Alors la liste contient une ligne de type prd, de titre « Produit A » et de statut draft
```

### ac3 · Un vault sans artefact

```gherkin
Étant donné un vault qui ne contient aucun artefact
Quand l'utilisateur ouvre ce vault
Alors la liste est vide
Et un message dit que le vault ne contient aucun artefact
```

## Hors périmètre

- Le tri, le filtre et la recherche dans la liste : aucune opportunity ne les demande.
- Choisir le vault que l'application ouvre (voir `cap-administration`).
