---
id: req-007
type: requirement
title: Un échec de capture de snapshot déclenche un signal d'alerte
status: retired
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-002
features: []
replaces: null
adrs: []
---

# req-007 · Un échec de capture de snapshot déclenche un signal d'alerte

## Requirement

Quand la capture du snapshot d'un artefact échoue, le système doit compter cet échec dans un signal d'alerte exposé à l'exploitation, dans les 15 minutes qui suivent l'échec.

## Critères d'acceptation

### ac1 · Contenu illisible chez le serveur Git

```gherkin
Étant donné un événement de gouvernance sur l'artefact « docs/prd.md » au commit « a1b2c3d »
Et un serveur Git qui ne renvoie pas le contenu de ce fichier à ce commit
Quand la capture du snapshot est tentée
Alors la capture est signalée comme échouée
Et 15 minutes plus tard le signal d'alerte indique un échec de capture de snapshot
```

### ac2 · Erreur interne pendant la capture

```gherkin
Étant donné un événement de gouvernance sur l'artefact « docs/prd.md » au commit « a1b2c3d »
Et une base de données qui refuse l'enregistrement du snapshot
Quand la capture du snapshot est tentée
Alors 15 minutes plus tard le signal d'alerte indique un échec de capture de snapshot
```

### ac3 · Capture réussie

```gherkin
Étant donné un événement de gouvernance sur l'artefact « docs/prd.md » au commit « a1b2c3d »
Et un serveur Git qui renvoie le contenu de ce fichier à ce commit
Quand la capture du snapshot est tentée
Alors le snapshot est enregistré
Et 15 minutes plus tard le signal d'alerte n'indique aucun échec de capture de snapshot
```

### ac4 · Rejeu d'un événement déjà capturé

```gherkin
Étant donné un événement de gouvernance dont le snapshot est déjà enregistré
Quand l'événement est rejoué par le fournisseur Git
Alors le signal d'alerte n'indique aucun nouvel échec de capture de snapshot
```

## Hors périmètre

- La visibilité de cet échec pour l'Auditeur dans l'historique de l'artefact est couverte par `req-008`.
- L'échec de la copie WORM du snapshot n'est pas couvert ici.

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
