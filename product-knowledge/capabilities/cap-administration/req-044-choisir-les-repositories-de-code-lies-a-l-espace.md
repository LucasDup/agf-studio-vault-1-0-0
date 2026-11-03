---
id: req-044
type: requirement
title: Choisir les repositories de code liés à l'espace
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-018
features:
  - ftr-001
replaces: null
adrs:
  - adr-018
---

# req-044 · Choisir les repositories de code liés à l'espace

## Requirement

Quand un utilisateur de l'espace choisit les repositories de code de l'espace, le système doit lui proposer les repositories que le vault déclare, chacun avec son rôle lu dans l'architecture, et ne lier à l'espace que ceux qu'il a choisis.

## Critères d'acceptation

### ac1 · Les repositories déclarés sont proposés avec leur rôle

```gherkin
Étant donné un vault qui déclare les repositories « front » et « api », dont l'architecture donne les rôles « interface » et « services »
Quand un membre de l'espace ouvre le choix des repositories de l'espace
Alors « front » est proposé avec le rôle « interface »
Et « api » est proposé avec le rôle « services »
```

### ac2 · Seuls les repositories choisis sont liés

```gherkin
Étant donné un vault qui déclare les repositories « front » et « api »
Quand un utilisateur de l'espace choisit seulement « api » et valide
Alors « api » est un repository lié de l'espace
Et « front » n'est pas un repository lié de l'espace
```

## Hors périmètre

- Les jetons GitLab qui donnent accès au code (voir req-043).
