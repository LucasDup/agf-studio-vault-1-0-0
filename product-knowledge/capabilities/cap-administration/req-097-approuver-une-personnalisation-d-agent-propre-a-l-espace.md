---
id: req-097
type: requirement
title: Approuver une personnalisation d'agent propre à l'espace
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: [opp-027]
features: [ftr-024]
replaces: null
adrs: []
---

# req-097 · Approuver une personnalisation d'agent propre à l'espace

## Requirement

Quand un utilisateur demande une personnalisation d'agent, le système doit la faire proposer par les skills de la méthode avec son périmètre d'application, puis l'appliquer à cet espace seulement après relecture et « OK ».

## Critères d'acceptation

### ac1 · La personnalisation est relue

```gherkin
Étant donné une demande d'instructions propres à l'équipe
Quand le super agent propose la personnalisation
Alors les changements et les agents concernés sont présentés avant « OK »
```

### ac2 · Les autres espaces restent inchangés

```gherkin
Étant donné deux espaces utilisant le même agent générique
Quand un utilisateur approuve une personnalisation dans le premier
Alors la configuration du second reste inchangée
```

### ac3 · L'abandon ne change pas l'agent

```gherkin
Étant donné une personnalisation proposée
Quand l'utilisateur abandonne la proposition
Alors la configuration effective de l'agent reste inchangée
```

## Sources

- opp-027, demande du product owner du 2026-10-21, issue de src-002 [document].
- Les précisions de comportement sont une proposition de préparation et restent à valider avec la feature [hypothèse].

