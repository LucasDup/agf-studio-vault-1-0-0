---
id: req-076
type: requirement
title: Naviguer dans un arbre Méthode, Product Knowledge et Product Delivery
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-011]
replaces: null
adrs: []
---

# req-076 · Naviguer dans un arbre Méthode, Product Knowledge et Product Delivery

## Requirement

Tant qu'un espace est ouvert, le système doit présenter à gauche un arbre dépliable séparant Méthode, Product Knowledge et Product Delivery, avec les artefacts du vault dans leur section respective et les entrées Équipe des agents, Artefacts et cycles de vie, Personnalisation dans Méthode.

## Critères d'acceptation

### ac1 · Les trois sections

```gherkin
Étant donné un espace contenant une capability dans product-knowledge et une feature dans product-delivery
Quand l'utilisateur ouvre cet espace
Alors l'arbre présente Méthode, Product Knowledge et Product Delivery
Et la capability est accessible sous Product Knowledge
Et la feature est accessible sous Product Delivery
Et Méthode présente Équipe des agents, Artefacts et cycles de vie et Personnalisation
```

### ac2 · Replier puis déplier une section

```gherkin
Étant donné la section Product Knowledge dépliée
Quand l'utilisateur la replie puis la déplie
Alors ses artefacts sont à nouveau accessibles dans l'arbre
Et les sections Méthode et Product Delivery restent accessibles
```

## Sources

- Navigation retenue le 2026-10-29, `experience#d19`, coque `sc-017` [document].

## Hors périmètre

- Hiérarchie interne détaillée et place des accès au graphe, à l'historique et aux repositories : `experience#q14`.
- Le contenu explicatif de Méthode est un comportement distinct.

