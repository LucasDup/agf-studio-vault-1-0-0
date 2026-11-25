---
id: req-092
type: requirement
title: Consulter l'avancement des features depuis la connaissance du produit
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

# req-092 · Consulter l'avancement des features depuis la connaissance du produit

## Requirement

Quand un membre demande l'avancement du produit, le système doit présenter les features et leurs états à partir du vault en distinguant ce qui est terminé, en cours et encore à préparer.

## Critères d'acceptation

### ac1 · Les états viennent du vault

```gherkin
Étant donné des features done, in-progress et draft
Quand le membre demande l'avancement
Alors la réponse distingue ces trois états et cite les features correspondantes
```

### ac2 · Une date absente n'est pas inventée

```gherkin
Étant donné une feature sans échéance documentée
Quand le membre demande sa date de livraison
Alors la réponse indique que cette date n'est pas documentée
```

### ac3 · Une feature reste consultable

```gherkin
Étant donné une feature citée dans l'avancement
Quand le membre ouvre sa référence
Alors son artefact s'affiche dans l'espace courant
```

## Sources

- opp-022, demande du product owner du 2026-10-21, issue de src-002 [document].
- Les précisions de comportement sont une proposition de préparation et restent à valider avec la feature [hypothèse].

