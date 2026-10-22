---
id: req-045
type: requirement
title: Être prévenu avant l'expiration d'un jeton GitLab
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities: []
features:
  - ftr-001
  - ftr-007
replaces: null
adrs:
  - adr-052
---

# req-045 · Être prévenu avant l'expiration d'un jeton GitLab

## Requirement

Le système doit montrer aux membres de l'espace la date d'expiration de chaque jeton GitLab de l'espace et, dès que l'échéance d'un jeton entre dans le délai d'avertissement (non fixé : experience#q28), les prévenir avec un accès direct au remplacement de ce jeton.

## Critères d'acceptation

### ac1 · La date d'expiration est visible

```gherkin
Étant donné l'espace « ABC » dont le jeton du vault expire le 2027-03-01
Quand un membre de l'espace consulte les connexions GitLab de l'espace
Alors la date d'expiration « 01/03/2027 » est affichée pour le jeton du vault
```

### ac2 · Un jeton proche de l'échéance déclenche l'avertissement

```gherkin
Étant donné l'espace « ABC » dont le jeton du code entre dans le délai d'avertissement
Quand un membre de l'espace ouvre l'espace « ABC »
Alors il est prévenu que le jeton du code expire, avec sa date d'expiration
Et l'avertissement donne un accès direct au remplacement du jeton du code
```

### ac3 · Pas d'avertissement hors du délai

```gherkin
Étant donné l'espace « ABC » dont aucun jeton n'entre dans le délai d'avertissement
Quand un membre de l'espace ouvre l'espace « ABC »
Alors aucun avertissement d'expiration n'est affiché
```

### ac4 · Un jeton expiré

```gherkin
Étant donné l'espace « ABC » dont le jeton du vault a expiré hier
Quand un membre de l'espace ouvre l'espace « ABC »
Alors il est prévenu que le jeton du vault a expiré, avec sa date d'expiration
Et l'avertissement donne un accès direct au remplacement du jeton du vault
```

### ac5 · Un jeton sans date d'expiration

```gherkin
Étant donné l'espace « ABC » dont le jeton du code n'a pas de date d'expiration
Quand un membre de l'espace consulte les connexions GitLab de l'espace
Alors « Sans expiration » est affiché pour le jeton du code
Et aucun avertissement n'est affiché pour ce jeton
```

## Hors périmètre

- La saisie du jeton de remplacement (voir req-043).
