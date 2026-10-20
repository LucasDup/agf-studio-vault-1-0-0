---
id: req-029
type: requirement
title: Discuter avec le super agent à côté d'un artefact
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities:
  - opp-019
features:
  - ftr-002
replaces: null
adrs: []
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

- Ce requirement est pour plus tard : la discussion est dans le périmètre du PRD, mais hors de la première feature `[déclaré]` (`prd#d7`).
- Le runtime du super agent, qui revient à l'Architect (voir `prd#q10`).
- Ce que la discussion peut faire sur l'artefact, lire ou modifier : voir `cap-super-agent#q1`.
