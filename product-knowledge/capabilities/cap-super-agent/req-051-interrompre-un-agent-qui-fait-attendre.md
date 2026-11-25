---
id: req-051
type: requirement
title: Interrompre un agent qui fait attendre
status: active
template_version: 1
kind: functional
provenance: null
slice: null
opportunities: []
features:
  - ftr-002
replaces: null
adrs: []
---

# req-051 · Interrompre un agent qui fait attendre

## Requirement

Tant qu'un agent travaille depuis plus de 10 s après un message, le système doit afficher dans la conversation un bouton « Interrompre » qui arrête l'agent sans rien fusionner, et une indication de progression tant qu'il n'a pas commencé à répondre.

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

## Décisions

- **d1** · 2026-11-01 · La phrase de l'exigence est alignée sur le livré et sur sc-010#st1 (« au-delà de 10 s ») : le bouton « Interrompre » est disponible dès que l'agent travaille depuis plus de 10 s, y compris pendant une longue réponse en cours, et l'indication de progression n'est affichée que tant que la réponse n'a pas commencé. Les critères ac1 à ac3 ne changent pas (rien avant 10 s ; indication et bouton après 11 s sans réponse ; l'interruption arrête l'agent sans fusion). Choix pris par la coordination à partir du livré, à confirmer par le product owner [hypothèse].
  - Raison : L'exigence interdisait implicitement d'interrompre une réponse longue déjà commencée, ce que le livré et sc-010 permettent.
  - Décidé par : analyst
- **d2** · 2026-11-01 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par analyst (mandat du product owner)
  - Décidé par : analyst (mandat du product owner)
