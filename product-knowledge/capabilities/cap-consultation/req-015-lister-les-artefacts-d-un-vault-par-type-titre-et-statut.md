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
features:
  - ftr-005
replaces: null
adrs: []
---

# req-015 · Lister les artefacts d'un vault par type, titre et statut

## Requirement

Tant qu'un vault est ouvert, le système doit lister ses artefacts, classés par type puis par titre, avec le type, le titre et le statut de chacun.

## Critères d'acceptation

### ac1 · Chaque artefact est listé

```gherkin
Étant donné un vault qui contient un requirement « Export » au statut proposed et une feature « Relances » au statut draft
Quand l'utilisateur ouvre ce vault
Alors la liste contient deux lignes
Et la feature « Relances » précède le requirement « Export », car le type feature précède le type requirement
Et la ligne de la feature montre le type feature, le titre « Relances » et le statut draft
Et la ligne du requirement montre le type requirement, le titre « Export » et le statut proposed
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

### ac4 · Deux artefacts du même type

```gherkin
Étant donné un vault qui contient deux requirements, « Export » et « Archive »
Quand l'utilisateur ouvre ce vault
Alors « Archive » précède « Export » dans la liste
```

## Hors périmètre

- Le tri choisi par l'utilisateur et la recherche dans la liste : aucune opportunity ne les demande.
- Le filtre par statut : il appartient à l'aperçu du vault (voir `req-030`).
- Choisir le vault que l'application ouvre (voir `cap-administration`).
