---
id: req-052
type: requirement
title: Inviter un membre de l'espace dans une conversation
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

# req-052 · Inviter un membre de l'espace dans une conversation

## Requirement

Quand un participant d'une conversation invite un membre de l'espace, le système doit faire de ce membre un participant qui voit toute la conversation, messages antérieurs à l'invitation compris, et peut y écrire.

## Critères d'acceptation

### ac1 · L'invité voit toute la conversation et peut écrire

```gherkin
Étant donné une conversation de l'espace « ABC » ouverte par « dev-a », qui contient déjà 5 messages
Et « dev-b » membre de l'espace « ABC »
Quand « dev-a » invite « dev-b » dans la conversation
Alors « dev-b » voit les 5 messages
Et « dev-b » peut écrire un message dans la conversation
```

### ac2 · Seul un membre de l'espace peut être invité

```gherkin
Étant donné une conversation de l'espace « ABC »
Et « dev-c » qui n'est pas membre de l'espace « ABC »
Quand un participant cherche « dev-c » pour l'inviter
Alors « dev-c » n'est pas proposé
Et « dev-c » n'a pas accès à la conversation
```

## Hors périmètre

- Qui est membre d'un espace (voir req-042).
