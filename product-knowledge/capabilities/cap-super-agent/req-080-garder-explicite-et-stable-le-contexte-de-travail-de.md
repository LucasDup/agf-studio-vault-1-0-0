---
id: req-080
type: requirement
title: Garder explicite et stable le contexte de travail de la conversation
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-011]
replaces: null
adrs: []
---

# req-080 · Garder explicite et stable le contexte de travail de la conversation

## Requirement

Tant qu'une conversation est ouverte, le système doit afficher son contexte de travail et le conserver lors de la consultation d'autres artefacts, son changement résultant uniquement d'une action explicite de l'utilisateur.

## Critères d'acceptation

### ac1 · Consulter sans déplacer le contexte

```gherkin
Étant donné une conversation travaillant sur la capability A et son contexte affiché
Quand l'utilisateur consulte l'artefact B dans un autre onglet
Alors la conversation indique toujours la capability A comme contexte de travail
```

### ac2 · Changer explicitement de contexte

```gherkin
Étant donné une conversation sans modification en attente travaillant sur la capability A
Quand l'utilisateur demande explicitement de travailler sur la capability B
Alors le contexte affiché de la conversation devient la capability B
```

## Sources

- Choix du 2026-10-29 : `experience#d21` [document].

## Hors périmètre

- Geste de changement, conversation sans artefact, contexte multi-artefacts et changement avec des modifications en attente : sc-010#q1.

