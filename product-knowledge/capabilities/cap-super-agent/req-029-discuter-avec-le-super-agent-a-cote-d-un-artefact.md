---
id: req-029
type: requirement
title: Discuter avec le super agent à côté d'un artefact
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-019
features:
  - ftr-002
replaces: null
adrs:
  - adr-024
---

# req-029 · Discuter avec le super agent à côté d'un artefact

## Requirement

Quand l'utilisateur ouvre la discussion depuis la page d'un artefact, le système doit afficher à côté de cet artefact une conversation avec le super agent.
Si le super agent ne peut pas répondre, alors le système doit le dire dans la conversation et laisser l'artefact lisible.

## Critères d'acceptation

### ac1 · La conversation s'ouvre à côté de l'artefact

```gherkin
Étant donné la page d'un artefact affichée
Quand l'utilisateur ouvre la discussion
Alors une zone de conversation avec le super agent s'affiche à côté de l'artefact
Et la page de l'artefact reste affichée
```

### ac2 · Un message reçoit une réponse

```gherkin
Étant donné la zone de conversation ouverte
Quand l'utilisateur envoie un message
Alors le message apparaît dans la conversation
Et une réponse du super agent apparaît à la suite
```

### ac3 · Le super agent ne répond pas

```gherkin
Étant donné la zone de conversation ouverte à côté de la page d'un artefact
Et un super agent qui ne peut pas répondre
Quand l'utilisateur envoie un message
Alors la conversation dit que le super agent ne peut pas répondre
Et la page de l'artefact reste lisible
```

## Hors périmètre

- Le runtime du super agent : voir `req-056` et `adr-024`.
- Ce que la discussion fait sur l'artefact : les agents lisent et écrivent les artefacts de l'espace (`cap-super-agent#d3`), voir `req-048` pour l'écriture et `req-049` pour la relecture et « OK ».

## Décisions

- **d1** · 2026-11-01 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par analyst (mandat du product owner)
  - Décidé par : analyst (mandat du product owner)
- **d2** · 2026-11-01 · Correction de référence : adr-024 est maintenue, règle regroupée (conteneur de session). Aucun comportement, critère ni statut ne change.
  - Raison : Consolidation des ADR autorisée par architecture#d65 ; correction de référence vivante uniquement (mission 73-B).
  - Décidé par : Architect (mandat du product owner)
