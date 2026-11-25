---
id: req-094
type: requirement
title: Parcourir les liens entre éléments de code et artefacts
status: proposed
template_version: 1
kind: functional
provenance: null
slice: null
opportunities: [opp-024]
features: [ftr-021]
replaces: null
adrs: []
---

# req-094 · Parcourir les liens entre éléments de code et artefacts

## Requirement

Quand un membre ouvre le code graph d'un espace, le système doit présenter les liens documentés entre éléments de code et artefacts avec leur origine et leur révision, sans présenter un lien supposé comme vérifié.

## Critères d'acceptation

### ac1 · Un lien permet de retrouver sa preuve

```gherkin
Étant donné un élément de code lié à un artefact par une preuve identifiée
Quand le membre choisit ce lien
Alors il retrouve l'artefact, l'élément et la révision ayant fondé le lien
```

### ac2 · Une révision plus récente rend l'état explicite

```gherkin
Étant donné un lien établi sur une révision antérieure du repository
Quand une révision plus récente est disponible
Alors la vue indique que la preuve du lien porte sur une révision antérieure
```

### ac3 · Une absence de lien n'est pas une preuve de conformité

```gherkin
Étant donné un élément sans lien documenté
Quand le membre le consulte
Alors la vue indique l'absence de lien sans conclure que la connaissance est complète
```

## Sources

- opp-024, demande du product owner du 2026-10-21, issue de src-002 [document].
- Les précisions de comportement sont une proposition de préparation et restent à valider avec la feature [hypothèse].

