---
id: req-091
type: requirement
title: Rédiger un texte réutilisable à partir des sources du vault
status: proposed
template_version: 1
kind: functional
provenance: null
slice: null
opportunities: [opp-022]
features: [ftr-019]
replaces: null
adrs: []
---

# req-091 · Rédiger un texte réutilisable à partir des sources du vault

## Requirement

Quand un membre demande un texte à partir de la connaissance du produit, le système doit lui fournir un brouillon qui cite ses sources et distingue ce que le vault ne documente pas, sans l'envoyer à un tiers.

## Critères d'acceptation

### ac1 · Les faits sont sourcés

```gherkin
Étant donné un vault qui documente le résultat d'une feature
Quand le membre demande un brouillon d'e-mail sur ce résultat
Alors le brouillon cite les artefacts utilisés et peut être copié
```

### ac2 · Une information absente reste explicite

```gherkin
Étant donné une date de livraison absente du vault
Quand le membre demande un texte qui mentionne cette date
Alors le brouillon indique que la date n'est pas documentée
```

### ac3 · Le brouillon reste privé à la demande

```gherkin
Étant donné un brouillon terminé
Quand le membre le consulte
Alors aucun e-mail ni message externe n'est envoyé
```

## Sources

- opp-022, demande du product owner du 2026-10-21, issue de src-002 [document].
- Les précisions de comportement sont une proposition de préparation et restent à valider avec la feature [hypothèse].

