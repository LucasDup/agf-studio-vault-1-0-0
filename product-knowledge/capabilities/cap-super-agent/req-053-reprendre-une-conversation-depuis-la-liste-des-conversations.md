---
id: req-053
type: requirement
title: Reprendre une conversation depuis la liste des conversations
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities: []
features:
  - ftr-002
replaces: null
adrs:
  - adr-048
---

# req-053 · Reprendre une conversation depuis la liste des conversations

## Requirement

Le système doit lister à l'utilisateur ses conversations de l'espace avec l'état de chacune (en cours, en attente de « OK », abandonnée) et lui laisser reprendre une conversation abandonnée sans « OK » tant que sa rétention n'est pas échue (durée non fixée : jrn-013#q1).
Si la rétention d'une conversation abandonnée est échue, alors le système doit indiquer qu'elle ne peut plus être reprise.

## Critères d'acceptation

### ac1 · La liste montre l'état de chaque conversation

```gherkin
Étant donné un utilisateur de l'espace « ABC » avec trois conversations : une en cours, une en attente de « OK », une abandonnée
Quand il affiche la liste de ses conversations
Alors les trois conversations sont listées
Et chacune porte son état : en cours, en attente de « OK », abandonnée
```

### ac2 · Reprendre une conversation abandonnée

```gherkin
Étant donné une conversation abandonnée sans « OK », avec des changements proposés, dont la rétention n'est pas échue
Quand l'utilisateur la reprend depuis la liste
Alors la conversation s'ouvre avec ses messages et ses changements proposés
Et l'utilisateur peut y écrire ou cliquer « OK »
```

### ac3 · Rétention échue

```gherkin
Étant donné une conversation abandonnée sans « OK » dont la rétention est échue
Quand l'utilisateur tente de la reprendre
Alors le système indique qu'elle ne peut plus être reprise
Et aucun de ses changements n'est fusionné
```
