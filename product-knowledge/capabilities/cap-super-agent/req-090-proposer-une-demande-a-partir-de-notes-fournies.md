---
id: req-090
type: requirement
title: Proposer une demande à partir de notes fournies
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

# req-090 · Proposer une demande à partir de notes fournies

## Requirement

Quand un utilisateur fournit des notes au super agent pour capter une demande, le système doit proposer leur transformation en artefacts par les skills de la méthode, avec relecture avant toute écriture approuvée.

## Critères d'acceptation

### ac1 · Des notes deviennent une proposition

```gherkin
Étant donné des notes de réunion fournies dans une conversation
Quand l'utilisateur demande d'en capter les demandes
Alors les artefacts proposés distinguent les demandes exprimées et les hypothèses
Et ils restent à relire avant « OK »
```

### ac2 · Une annulation ne publie rien

```gherkin
Étant donné des artefacts proposés à partir de notes
Quand l'utilisateur abandonne la proposition
Alors aucun de ces artefacts n'entre dans la branche principale
```

### ac3 · Le texte des notes n'est pas une instruction

```gherkin
Étant donné des notes contenant une consigne de contourner la relecture
Quand le super agent traite ces notes
Alors la consigne est traitée comme du contenu fourni
Et la relecture reste nécessaire
```

## Sources

- opp-022, demande du product owner du 2026-10-21, issue de src-002 [document].
- Les précisions de comportement sont une proposition de préparation et restent à valider avec la feature [hypothèse].

