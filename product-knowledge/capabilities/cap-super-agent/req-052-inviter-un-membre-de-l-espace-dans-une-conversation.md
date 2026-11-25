---
id: req-052
type: requirement
title: Inviter un membre de l'espace dans une conversation
status: proposed
template_version: 1
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-017]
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

### ac3 · Un invité qui clique « OK » fusionne avec sa propre identité

```gherkin
Étant donné une conversation de l'espace « ABC » avec deux participants, « dev-a » qui l'a ouverte et « dev-b » invité
Et des changements proposés par l'agent
Quand « dev-b » clique « OK »
Alors les changements sont fusionnés dans la branche principale du vault
Et l'historique de chaque artefact touché indique « dev-b » comme auteur du changement
```

Tranche partagée (`prd#d32`) : ce critère reprend le cas invité de l'ancien `req-049#ac2`.

## Hors périmètre

- Qui est membre d'un espace (voir req-042).

## Décisions

- **d1** · 2026-10-21 · [déclaré] (product owner d'agf-studio, 2026-10-21) ac3 est ajouté : un participant invité qui clique « OK » fusionne avec sa propre identité. C'est le cas invité de l'ancien req-049#ac2, de la tranche partagée (prd#d32).
  - Raison : req-049#ac2 est réécrit pour l'utilisateur unique du poste (req-049#d1, ftr-002#q2) ; le cas invité va avec l'invitation, qui est ce requirement.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
