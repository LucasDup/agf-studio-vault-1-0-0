---
id: req-098
type: requirement
title: Déléguer un travail préparé à l'orchestrateur existant
status: proposed
template_version: 1
kind: functional
provenance: null
slice: null
opportunities: [opp-028]
features: [ftr-025]
replaces: null
adrs: []
---

# req-098 · Déléguer un travail préparé à l'orchestrateur existant

## Requirement

Quand un utilisateur confie un travail préparé à un agent, le système doit le transmettre à la factory existante et restituer son état, ses résultats et ses décisions attendues sans contourner ses prérequis.

## Critères d'acceptation

### ac1 · Le travail est retrouvé après envoi

```gherkin
Étant donné une feature dont les prérequis de la factory sont satisfaits
Quand l'utilisateur demande son exécution
Alors la demande retourne une référence d'exécution permettant d'en suivre l'état
```

### ac2 · Une répétition ne lance pas deux exécutions

```gherkin
Étant donné une demande dont l'envoi a déjà été accepté mais dont la réponse a été perdue
Quand l'utilisateur reprend cette même demande
Alors la même exécution est retrouvée sans second lancement
```

### ac3 · Une décision attendue n'est pas approuvée automatiquement

```gherkin
Étant donné une exécution arrêtée sur une décision manuelle
Quand le membre consulte son avancement
Alors la décision attendue et son responsable sont montrés sans la franchir
```

### ac4 · Un prérequis absent est explicite

```gherkin
Étant donné un travail que la factory ne peut démarrer
Quand l'utilisateur en demande l'exécution
Alors le refus cite le prérequis manquant sans prétendre que le travail tourne
```

## Sources

- opp-028, demande du product owner du 2026-10-21, issue de src-002 [document].
- Les précisions de comportement sont une proposition de préparation et restent à valider avec la feature [hypothèse].

