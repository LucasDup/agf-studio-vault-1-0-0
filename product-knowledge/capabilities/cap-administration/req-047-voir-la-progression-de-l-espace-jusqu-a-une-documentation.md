---
id: req-047
type: requirement
title: Voir la progression de l'espace jusqu'à une documentation complète
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities: []
features:
  - ftr-004
replaces: null
adrs: []
---

# req-047 · Voir la progression de l'espace jusqu'à une documentation complète

## Requirement

Le système doit afficher la progression de l'espace comme la liste des types de la connaissance produit dans l'ordre de la méthode (PRD, KPI, glossaire du produit, capability, requirement, journey, design, experience, architecture, opportunity), chacun marqué fait s'il a au moins un artefact et à faire sinon, puis, quand chaque type a au moins un artefact, afficher « Documentation complète » ; la progression ne doit empêcher ni une conversation ni la création d'une feature.

## Critères d'acceptation

### ac1 · Types faits et à faire

```gherkin
Étant donné l'espace « ABC » dont le vault a un PRD et des KPI, et aucun artefact des autres types
Quand un membre de l'espace affiche la progression
Alors les dix types sont listés dans l'ordre PRD, KPI, glossaire du produit, capability, requirement, journey, design, experience, architecture, opportunity
Et PRD et KPI sont marqués faits, les huit autres à faire
Et « Documentation complète » n'est pas affiché
```

### ac2 · Documentation complète

```gherkin
Étant donné l'espace « ABC » dont le vault a au moins un artefact de chacun des dix types
Quand un membre de l'espace affiche la progression
Alors « Documentation complète » est affiché
Et une conversation avec le super agent peut s'ouvrir
```

### ac3 · Un seul type manquant

```gherkin
Étant donné l'espace « ABC » dont le vault a au moins un artefact de chaque type sauf opportunity
Quand un membre de l'espace affiche la progression
Alors opportunity est marqué à faire
Et « Documentation complète » n'est pas affiché
```
