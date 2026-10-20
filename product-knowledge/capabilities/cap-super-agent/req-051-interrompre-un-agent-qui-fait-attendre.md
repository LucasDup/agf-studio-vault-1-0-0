---
id: req-051
type: requirement
title: Interrompre un agent qui fait attendre
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities: []
features:
  - ftr-002
replaces: null
adrs: []
---

# req-051 · Interrompre un agent qui fait attendre

## Requirement

Tant qu'un agent n'a pas commencé à répondre depuis plus de 10 s après un message, le système doit afficher dans la conversation une indication de progression et un bouton « Interrompre » qui arrête l'agent sans rien fusionner.

## Critères d'acceptation

### ac1 · Rien avant 10 s

```gherkin
Étant donné un utilisateur qui vient d'envoyer un message à l'agent
Quand l'agent commence à répondre 6 s après le message
Alors ni l'indication de progression ni le bouton « Interrompre » ne sont affichés
```

### ac2 · Progression et bouton au-delà de 10 s

```gherkin
Étant donné un utilisateur qui vient d'envoyer un message à l'agent
Quand 11 s passent sans début de réponse
Alors une indication de progression est affichée
Et le bouton « Interrompre » est affiché
```

### ac3 · Interrompre arrête l'agent sans fusion

```gherkin
Étant donné un agent sans début de réponse depuis 15 s, dans une conversation avec des changements déjà proposés
Quand l'utilisateur clique « Interrompre »
Alors l'agent s'arrête et la conversation le dit
Et aucun changement n'est fusionné dans la branche principale du vault
```

## Hors périmètre

- Le seuil de temps de réponse des agents (voir req-039 dans cap-nfr).
