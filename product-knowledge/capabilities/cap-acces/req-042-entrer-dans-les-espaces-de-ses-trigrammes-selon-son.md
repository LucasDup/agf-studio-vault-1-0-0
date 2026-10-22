---
id: req-042
type: requirement
title: Entrer dans les espaces de ses trigrammes selon son habilitation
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
  - adr-041
  - adr-050
---

# req-042 · Entrer dans les espaces de ses trigrammes selon son habilitation

## Requirement

Tant qu'un utilisateur est connecté, le système doit lui montrer et lui laisser ouvrir seulement les espaces des trigrammes pour lesquels il a l'habilitation agf-studio.
Si l'utilisateur n'a l'habilitation agf-studio pour aucun trigramme, alors le système doit afficher un message qui dit qu'il faut demander cette habilitation.

## Critères d'acceptation

### ac1 · Seuls les espaces habilités sont visibles

```gherkin
Étant donné un utilisateur connecté habilité agf-studio pour le trigramme « ABC » et pas pour le trigramme « XYZ »
Quand il affiche la liste de ses espaces
Alors l'espace « ABC » est listé et s'ouvre
Et l'espace « XYZ » n'est pas listé
```

### ac2 · L'accès direct à un espace non habilité est refusé

```gherkin
Étant donné un utilisateur connecté qui n'a pas l'habilitation agf-studio pour le trigramme « XYZ »
Quand il tente d'ouvrir l'espace « XYZ » par son adresse
Alors l'espace « XYZ » ne s'ouvre pas
Et aucun contenu de cet espace n'est affiché
```

### ac3 · Aucune habilitation

```gherkin
Étant donné un utilisateur connecté qui n'a l'habilitation agf-studio pour aucun trigramme
Quand il arrive dans agf-studio
Alors aucun espace n'est affiché
Et un message dit qu'il faut demander l'habilitation agf-studio pour un trigramme
```

### ac4 · Le login se compare sans tenir compte de la casse

```gherkin
Étant donné un utilisateur connecté sous le login GitHub « dev-a », habilité pour « ABC » sous la forme « Dev-A »
Quand il affiche la liste de ses espaces
Alors l'espace « ABC » est listé et s'ouvre
```

### ac5 · Une habilitation retirée prend effet à la requête suivante

```gherkin
Étant donné un utilisateur connecté, dans l'espace « ABC », dont l'habilitation pour « ABC » vient d'être retirée
Quand il fait l'action suivante dans l'espace « ABC »
Alors un message dit qu'il faut demander l'habilitation agf-studio pour ce trigramme
Et aucun contenu de l'espace « ABC » n'est plus affiché
```

### ac6 · Un vault sans espace est fermé

```gherkin
Étant donné un vault déclaré qu'aucun trigramme n'utilise, la connexion étant active
Quand un utilisateur connecté tente de l'ouvrir par son adresse
Alors le vault ne s'ouvre pas
Et aucun contenu du vault n'est affiché
```

## Hors périmètre

- La connexion elle-même (voir req-041).
