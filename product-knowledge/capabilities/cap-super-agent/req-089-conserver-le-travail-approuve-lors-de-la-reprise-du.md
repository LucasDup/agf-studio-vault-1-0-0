---
id: req-089
type: requirement
title: Conserver le travail approuvé lors de la reprise du runtime
status: proposed
template_version: 1
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-015]
replaces: null
adrs: [adr-018, adr-019, adr-024, adr-025]
---

# req-089 · Conserver le travail approuvé lors de la reprise du runtime

## Requirement

Quand le runtime d'une conversation redémarre, le système doit retrouver le dernier travail approuvé et rendre explicite le résultat de sa publication avant de reprendre les modifications.
Si le travail ne peut être récupéré ou publié, alors le système doit signaler cette situation sans annoncer une réussite.

## Critères d'acceptation

### ac1 · Le travail approuvé est retrouvé

```gherkin
Étant donné une conversation dont un commit approuvé attend sa publication
Quand le back end redémarre puis reprend cette conversation
Alors le commit approuvé est publié une seule fois sur sa branche de conversation
Et le travail non approuvé reste distinct du travail approuvé
```

### ac2 · Une publication impossible est visible

```gherkin
Étant donné une conversation dont le travail approuvé ne peut pas être publié
Quand le système tente sa récupération après un redémarrage
Alors il indique la cause et ne déclare pas la publication réussie
Et une perte non récupérable est indiquée explicitement
```

### ac3 · Une ancienne session ne reprend pas les écritures

```gherkin
Étant donné une conversation reprise après un redémarrage
Quand une commande de son ancienne génération arrive
Alors elle est refusée sans modifier le travail de la génération courante
```

## Sources

- adr-024 et adr-025, règles de reprise et de publication, acceptées le 2026-11-01 [document].

## Hors périmètre

- La rétention des conversations abandonnées appartient à req-053.

