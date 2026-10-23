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

Le système doit lister à l'utilisateur ses conversations de l'espace avec l'état de chacune (en cours, en attente de « OK », abandonnée) et lui laisser reprendre une conversation abandonnée sans « OK » tant que sa rétention de 7 jours, une valeur de configuration de la plateforme, n'est pas échue (`ftr-002#d14`, `jrn-013#d2`).
Quand l'utilisateur abandonne explicitement une conversation, le système doit la marquer abandonnée sans rien fusionner.
Si la rétention d'une conversation abandonnée est échue, alors le système doit indiquer qu'elle ne peut plus être reprise.
Si une conversation reste sans activité au-delà de la rétention de 7 jours, alors le système doit la marquer abandonnée (`ftr-002#d14`).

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

### ac4 · Abandonner explicitement une conversation

```gherkin
Étant donné une conversation en attente de « OK », avec des changements proposés
Quand l'utilisateur l'abandonne explicitement
Alors la conversation est listée abandonnée
Et aucun de ses changements n'est fusionné dans la branche principale du vault
Et l'utilisateur peut la reprendre tant que sa rétention de 7 jours n'est pas échue
```

### ac5 · Passage à abandonnée après la rétention d'inactivité

```gherkin
Étant donné une conversation en attente de « OK », avec des changements proposés, sans activité depuis plus de 7 jours
Quand la rétention d'inactivité est échue
Alors la conversation est listée abandonnée
Et aucun de ses changements n'est fusionné dans la branche principale du vault
```

## Décisions

- **d1** · 2026-10-23 · Constat de la revue de spécification de ftr-002 (élevé) : « aucune story ne produit une conversation abandonnée, ni par abandon explicite (req-053#ac4, non cité) ni après la rétention d'inactivité (ftr-002#d14) ». Ajout de req-053#ac5, passage à abandonnée après la rétention d'inactivité, et de la phrase EARS qui le porte. req-053#ac4 existe déjà et reste inchangé ; sa citation par une story relève de sty-028, hors de cette correction.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d26), exécution headless par le rôle analyst, le 2026-10-23.
  - Décidé par : analyst
