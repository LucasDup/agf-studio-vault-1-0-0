---
id: req-095
type: requirement
title: Exposer par MCP les mêmes lectures autorisées que le front
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: [opp-025]
features: [ftr-022]
replaces: null
adrs: []
---

# req-095 · Exposer par MCP les mêmes lectures autorisées que le front

## Requirement

Quand un membre lit le produit par MCP, le système doit lui donner les mêmes données de l'espace que les lectures du front autorisées à son identité, avec les mêmes restrictions d'accès.

## Critères d'acceptation

### ac1 · La lecture est équivalente

```gherkin
Étant donné un membre autorisé et un état donné du vault
Quand il demande par MCP une donnée visible dans le front
Alors la donnée et ses références correspondent à celles du front pour le même état
```

### ac2 · Un espace non autorisé reste fermé

```gherkin
Étant donné un membre sans accès à un espace
Quand il en demande les données par MCP
Alors l'accès est refusé sans révéler de donnée de cet espace
```

### ac3 · Une source indisponible reste indisponible

```gherkin
Étant donné une lecture de source indisponible dans le front
Quand le membre demande cette lecture par MCP
Alors le résultat dit l'indisponibilité sans inventer de contenu
```

## Sources

- opp-025, demande du product owner du 2026-10-21, issue de src-002 [document].
- Les précisions de comportement sont une proposition de préparation et restent à valider avec la feature [hypothèse].

## Décisions

- **d1** · 2026-11-03 · [déclaré] Le requirement reste proposed et conserve son périmètre ainsi que ses liens. Sa livraison MCP est reportée avec ftr-022 et ne fait pas partie des travaux à démarrer, conformément à ftr-022#d1 et prd#d53 ; sa reprise attend une décision explicite du product owner.
  - Raison : Le product owner demande de mettre le MCP de côté pour le moment ; ce report ne retire pas le besoin ni ses critères.
  - Décidé par : analyst
