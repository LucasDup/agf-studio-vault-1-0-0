---
id: req-041
type: requirement
title: Se connecter avec son compte GitHub d'entreprise
status: proposed
template_version: 1
kind: functional
provenance: null
slice: null
opportunities: []
features:
  - ftr-001
replaces: null
adrs:
  - adr-003
---

# req-041 · Se connecter avec son compte GitHub d'entreprise

## Requirement

Quand un utilisateur se connecte à agf-studio, le système doit l'authentifier par son compte GitHub d'entreprise, sans mot de passe propre à agf-studio.
Si le compte GitHub n'appartient pas à l'organisation GitHub de l'entreprise, alors le système doit refuser la connexion sans montrer aucun espace.

## Critères d'acceptation

### ac1 · Un membre de l'organisation se connecte

```gherkin
Étant donné un utilisateur dont le compte GitHub « dev-a » appartient à l'organisation GitHub de l'entreprise
Quand il se connecte à agf-studio avec ce compte
Alors il est connecté sous l'identité « dev-a »
Et aucun mot de passe propre à agf-studio ne lui est demandé
```

### ac2 · Un compte hors de l'organisation est refusé

```gherkin
Étant donné un utilisateur dont le compte GitHub « ext-b » n'appartient pas à l'organisation GitHub de l'entreprise
Quand il tente de se connecter à agf-studio avec ce compte
Alors la connexion est refusée avec un message qui dit que le compte n'appartient pas à l'organisation
Et aucun espace ni aucun trigramme n'est affiché
```

## Hors périmètre

- Les espaces que l'utilisateur connecté peut ouvrir (voir req-042 et son habilitation par trigramme).
