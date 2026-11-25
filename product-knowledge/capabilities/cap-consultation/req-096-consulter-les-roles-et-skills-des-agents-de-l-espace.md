---
id: req-096
type: requirement
title: Consulter les rôles et skills des agents de l'espace
status: proposed
template_version: 1
kind: functional
provenance: null
slice: null
opportunities: [opp-026]
features: [ftr-023]
replaces: null
adrs: []
---

# req-096 · Consulter les rôles et skills des agents de l'espace

## Requirement

Quand un membre consulte l'équipe d'agents de son espace, le système doit présenter les agents configurés, leur rôle et leurs skills à partir de la configuration effective de cet espace.

## Critères d'acceptation

### ac1 · Les agents correspondent à l'espace

```gherkin
Étant donné deux espaces avec des configurations d'agents différentes
Quand le membre consulte les agents de son espace
Alors seuls les agents effectifs de cet espace et leurs rôles sont présentés
```

### ac2 · Les skills d'un agent sont consultables

```gherkin
Étant donné un agent avec des skills déclarés
Quand le membre ouvre cet agent
Alors il voit les skills issus de sa configuration sans en inventer
```

### ac3 · Une configuration inaccessible est signalée

```gherkin
Étant donné une configuration d'agent impossible à lire
Quand le membre ouvre la vue des agents
Alors l'indisponibilité est explicite et aucun agent fictif n'est présenté
```

## Sources

- opp-026, demande du product owner du 2026-10-21, issue de src-002 [document].
- Les précisions de comportement sont une proposition de préparation et restent à valider avec la feature [hypothèse].

