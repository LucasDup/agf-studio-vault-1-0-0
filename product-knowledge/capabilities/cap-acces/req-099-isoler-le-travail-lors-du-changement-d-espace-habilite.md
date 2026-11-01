---
id: req-099
type: requirement
title: Isoler le travail lors du changement d'espace habilité
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-026]
replaces: null
adrs: [adr-022, adr-025]
---

# req-099 · Isoler le travail lors du changement d'espace habilité

## Requirement

Quand un membre change d'espace, le système doit lui donner uniquement les données et les actions permises dans l'espace choisi et refuser tout accès après retrait de son habilitation.

## Critères d'acceptation

### ac1 · Le changement respecte l'espace choisi

```gherkin
Étant donné un membre habilité à deux espaces contenant des artefacts de même ID
Quand il ouvre successivement ces espaces
Alors les données, conversations et états de lecture correspondent à l'espace courant
```

### ac2 · Un espace interdit reste inaccessible

```gherkin
Étant donné un membre habilité au premier espace seulement
Quand il demande directement une donnée du second espace
Alors la demande est refusée sans donnée du second espace
```

### ac3 · Le retrait est appliqué

```gherkin
Étant donné un membre dont l'habilitation vient d'être retirée
Quand il effectue sa requête suivante vers cet espace
Alors la requête est refusée et aucun nouveau changement n'est publié
```

## Sources

- prd#d51, les deux rôles de l'espace ; adr-022, espaces étanches [document].
- Le périmètre précis du viewer reste prd#q25 ; ces critères constituent une proposition à confirmer [hypothèse].

