---
id: req-008
type: requirement
title: Un échec de capture de snapshot est visible de l'Auditeur dans l'audit trail
status: retired
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-002
features: []
replaces: null
adrs:
  - adr-018
---

# req-008 · Un échec de capture de snapshot est visible de l'Auditeur dans l'audit trail

## Requirement

Quand la capture du snapshot d'un artefact échoue, le système doit faire apparaître cet échec, avec sa date et le commit concerné, dans l'audit trail de l'artefact que consulte l'Auditeur.

## Critères d'acceptation

### ac1 · L'échec apparaît dans l'audit trail

```gherkin
Étant donné un événement de gouvernance sur l'artefact « docs/prd.md » au commit « a1b2c3d », reçu le 2026-10-01 à 10 h 00 UTC
Et une capture de snapshot qui échoue pour cet événement
Quand un Auditeur ouvre l'audit trail de l'artefact « docs/prd.md »
Alors l'audit trail contient une entrée « capture du snapshot échouée »
Et l'entrée porte le commit « a1b2c3d » et la date du 2026-10-01
```

### ac2 · Aucune entrée d'échec quand la capture réussit

```gherkin
Étant donné un événement de gouvernance sur l'artefact « docs/prd.md » dont le snapshot est capturé
Quand un Auditeur ouvre l'audit trail de l'artefact « docs/prd.md »
Alors l'audit trail ne contient aucune entrée « capture du snapshot échouée »
```

## Hors périmètre

- L'alerte envoyée à l'exploitation est couverte par `req-007`.

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
