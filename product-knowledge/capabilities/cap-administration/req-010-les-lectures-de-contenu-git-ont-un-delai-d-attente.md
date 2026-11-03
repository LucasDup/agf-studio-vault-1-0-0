---
id: req-010
type: requirement
title: Les lectures de contenu Git ont un délai d'attente et un coupe-circuit
status: retired
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-004
features: []
replaces: null
adrs:
  - adr-023
---

# req-010 · Les lectures de contenu Git ont un délai d'attente et un coupe-circuit

## Requirement

Quand une lecture de contenu sur le serveur Git d'un Projet ne reçoit pas de réponse dans le délai d'attente configuré, le système doit l'abandonner et la traiter comme échouée.
Si les lectures échouent de façon consécutive au-delà du seuil configuré, alors le système doit refuser les lectures suivantes sans appeler le serveur Git, pendant la durée d'ouverture configurée.

## Critères d'acceptation

### ac1 · Serveur Git sans réponse

```gherkin
Étant donné un délai d'attente configuré à 2 secondes
Et un serveur Git qui n'envoie aucune réponse
Quand le système lit le contenu d'un fichier à un commit
Alors la lecture est abandonnée au plus 3 secondes après son début
Et la lecture est traitée comme échouée
Et le traitement de l'événement qui l'a demandée se poursuit sans attendre davantage
```

### ac2 · Ouverture du coupe-circuit

```gherkin
Étant donné un seuil configuré à 3 échecs consécutifs
Et 3 lectures de contenu qui viennent d'échouer
Quand le système demande une quatrième lecture de contenu
Alors la quatrième lecture est refusée en moins d'une seconde
Et le serveur Git ne reçoit aucune requête pour cette lecture
```

### ac3 · Reprise après la durée d'ouverture

```gherkin
Étant donné un coupe-circuit ouvert avec une durée d'ouverture configurée à 60 secondes
Et un serveur Git de nouveau disponible
Quand 60 secondes se sont écoulées et que le système demande une lecture de contenu
Alors la lecture est envoyée au serveur Git
Et la lecture aboutit
```

## Hors périmètre

- Les autres appels sortants (service de signature, stockage WORM) ne sont pas couverts ici (voir `opp-004`).
- Les valeurs par défaut du délai, du seuil et de la durée d'ouverture ne sont pas fixées ici.

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
