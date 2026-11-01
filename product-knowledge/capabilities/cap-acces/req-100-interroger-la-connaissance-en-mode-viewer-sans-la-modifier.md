---
id: req-100
type: requirement
title: Interroger la connaissance en mode viewer sans la modifier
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

# req-100 · Interroger la connaissance en mode viewer sans la modifier

## Requirement

Tant qu'un membre a le rôle viewer, le système doit lui permettre de lire et d'interroger la connaissance autorisée de l'espace sans modifier les artefacts, les credentials ou les repositories liés, ni approuver des changements.

## Critères d'acceptation

### ac1 · Une question laisse le vault inchangé

```gherkin
Étant donné un viewer autorisé à lire la connaissance
Quand il interroge le super agent sur un artefact
Alors il reçoit une réponse sourcée et la branche principale reste inchangée
```

### ac2 · Une écriture est refusée côté serveur

```gherkin
Étant donné un viewer qui demande directement une modification, une saisie de credential, un lien de repository ou une approbation
Quand le serveur traite sa demande
Alors la demande est refusée sans effet
```

### ac3 · La consultation suit l'habilitation

```gherkin
Étant donné un viewer dont l'accès à l'espace est retiré
Quand il demande une nouvelle lecture ou pose une question
Alors l'accès est refusé sans contenu de l'espace
```

## Sources

- prd#d51, les deux rôles de l'espace ; adr-022, espaces étanches [document].
- Le périmètre précis du viewer reste prd#q25 ; ces critères constituent une proposition à confirmer [hypothèse].

