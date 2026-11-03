---
id: req-011
type: requirement
title: Une copie WORM en échec transitoire est retentée avant d'être signalée
status: retired
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-001
  - opp-004
features: []
replaces: null
adrs:
  - adr-013
---

# req-011 · Une copie WORM en échec transitoire est retentée avant d'être signalée

## Requirement

Quand la copie WORM d'une entrée du journal d'approbations échoue pour une cause transitoire (erreur réseau, délai dépassé, erreur du serveur de stockage), le système doit retenter la copie, avec une attente croissante entre les tentatives, jusqu'au nombre de tentatives configuré.
Si toutes les tentatives échouent, alors le système doit consigner l'échec avec l'identifiant de l'entrée et la dernière erreur reçue.

## Critères d'acceptation

### ac1 · Réussite à la deuxième tentative

```gherkin
Étant donné 3 tentatives configurées
Et un stockage WORM qui répond par une erreur serveur à la première tentative puis accepte la deuxième
Quand le système copie l'entrée « evt-200 » du journal d'approbations
Alors la référence de la copie est enregistrée une seule fois
Et aucun échec de copie n'est consigné pour l'entrée « evt-200 »
```

### ac2 · Attente croissante

```gherkin
Étant donné 3 tentatives configurées, avec une première attente de 500 millisecondes multipliée par 2 à chaque tentative
Et un stockage WORM qui répond par une erreur serveur à chaque tentative
Quand le système copie l'entrée « evt-201 » du journal d'approbations
Alors la deuxième tentative a lieu 500 millisecondes après la première
Et la troisième tentative a lieu 1 seconde après la deuxième
```

### ac3 · Toutes les tentatives échouent

```gherkin
Étant donné 3 tentatives configurées
Et un stockage WORM qui répond par une erreur serveur à chaque tentative
Quand le système copie l'entrée « evt-202 » du journal d'approbations
Alors le stockage WORM reçoit 3 tentatives
Et un seul échec de copie est consigné, avec l'identifiant de l'entrée « evt-202 » et la dernière erreur reçue
Et aucune référence de copie n'est enregistrée pour l'entrée « evt-202 »
```

### ac4 · Cause non transitoire

```gherkin
Étant donné 3 tentatives configurées
Et un stockage WORM qui refuse l'écriture pour un défaut d'autorisation
Quand le système copie l'entrée « evt-203 » du journal d'approbations
Alors le stockage WORM reçoit une seule tentative
Et un échec de copie est consigné pour l'entrée « evt-203 »
```

## Hors périmètre

- Le signal d'alerte sur les entrées sans copie WORM est couvert par `req-005`.
- Le choix de refuser ou non l'Approbation en cours quand la copie échoue définitivement n'est pas fixé ici.

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
