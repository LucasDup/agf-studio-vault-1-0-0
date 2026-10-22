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

Le système doit afficher la progression de l'espace comme la liste des types de la connaissance produit dans l'ordre de la méthode (PRD, KPI, glossaire du produit, capability, requirement, journey, design, experience, architecture, opportunity), chacun avec le compte de ses artefacts faits sur le total de ses artefacts qui ne sont ni retired ni dropped, lu sur les statuts à chaque lecture, puis, quand chaque type est au vert, afficher « Documentation complète » ; la progression ne doit empêcher ni une conversation ni la création d'une feature.
Si le vault ne se lit pas, alors le système doit dire que la progression est indisponible, sans marquer aucun type à faire.

## Critères d'acceptation

### ac1 · Un compte par type

```gherkin
Étant donné l'espace « ABC » dont le vault a un PRD active, 6 capabilities dont aucune active, et 50 requirements dont 30 prêts
Quand un membre de l'espace affiche la progression
Alors les dix types sont listés dans l'ordre PRD, KPI, glossaire du produit, capability, requirement, journey, design, experience, architecture, opportunity
Et la ligne PRD dit « PRD complet », la ligne capability « 0/6 » et la ligne requirement « 30/50 »
Et « Documentation complète » n'est pas affiché
```

### ac2 · Documentation complète

```gherkin
Étant donné l'espace « ABC » dont chacun des dix types a tous ses artefacts faits et au moins un artefact
Quand un membre de l'espace affiche la progression
Alors chaque type est au vert
Et « Documentation complète » est affiché
```

### ac3 · Un seul type manquant

```gherkin
Étant donné l'espace « ABC » dont chaque type est au vert sauf opportunity, qui n'a aucun artefact
Quand un membre de l'espace affiche la progression
Alors opportunity est marqué à faire
Et « Documentation complète » n'est pas affiché
```

### ac4 · La progression ne bloque rien

```gherkin
Étant donné l'espace « ABC » dont le type capability est à 0/6
Quand un membre ouvre une conversation avec le super agent, puis crée une feature
Alors la conversation s'ouvre
Et la feature est créée
```

### ac5 · Ce qui ne compte pas

```gherkin
Étant donné l'espace « ABC » dont une capability est retired, une opportunity dropped, et le design est un document vivant créé vide
Quand un membre de l'espace affiche la progression
Alors la capability retired et l'opportunity dropped ne sont comptées ni dans les faits ni dans le total
Et le design est compté à faire
```

### ac6 · Une progression indisponible

```gherkin
Étant donné un vault dont la lecture échoue ou dépasse le délai
Quand un membre de l'espace affiche la progression
Alors le système dit que la progression est indisponible
Mais aucun type n'est marqué à faire
```

### ac7 · La progression suit les fusions

```gherkin
Étant donné un membre qui affiche la progression, et un collègue qui fusionne une capability active dans l'espace
Quand la fusion est faite
Alors la ligne capability de la progression du membre compte cette capability
```

## Hors périmètre

- Ce qui rend un artefact fait suit son statut de fin de documentation : active pour PRD, KPI, glossaire, capability, journey, design, experience et architecture ; pour un requirement, active ou rangé dans une feature validated, ready ou in-progress ; pour une opportunity, promue ou dropped `[hypothèse]` (`ftr-004#d18`).
- Le guide de premier usage (voir req-046).
