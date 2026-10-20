---
id: req-049
type: requirement
title: Relire les changements et les valider par OK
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

# req-049 · Relire les changements et les valider par OK

## Requirement

Quand un agent propose des changements dans une conversation, le système doit les afficher en diff en ligne, un par artefact touché, et ne les fusionner dans la branche principale du vault que lorsqu'un participant de la conversation clique « OK », avec l'identité de ce participant.

## Critères d'acceptation

### ac1 · Un diff en ligne par artefact touché

```gherkin
Étant donné une conversation où l'agent propose de modifier le requirement « Export » et la capability « Consultation »
Quand les changements sont proposés
Alors un diff en ligne est affiché pour « Export » et un autre pour « Consultation »
Et la branche principale du vault est inchangée
```

### ac2 · « OK » fusionne avec l'identité de celui qui clique

```gherkin
Étant donné une conversation de l'espace « ABC » avec deux participants, « dev-a » qui l'a ouverte et « dev-b » invité
Et des changements proposés par l'agent
Quand « dev-b » clique « OK »
Alors les changements sont fusionnés dans la branche principale du vault
Et l'historique de chaque artefact touché indique « dev-b » comme auteur du changement
```

### ac3 · Rien n'est fusionné sans « OK »

```gherkin
Étant donné une conversation avec des changements proposés par l'agent
Quand aucun participant ne clique « OK » et la conversation est quittée
Alors aucun changement n'est fusionné dans la branche principale du vault
```

## Hors périmètre

- Le refus de fusion en cas de conflit ou d'erreur de contrôle (voir req-050).
