---
id: req-043
type: requirement
title: Saisir les jetons GitLab de l'espace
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
  - adr-048
---

# req-043 · Saisir les jetons GitLab de l'espace

## Requirement

Quand le tech lead saisit les jetons GitLab de l'espace, le système doit masquer la saisie, enregistrer un jeton de lecture et d'écriture sur le vault et un jeton de lecture seule sur le code, et ne plus jamais réafficher leur valeur.
Si le jeton du code donne un droit d'écriture, alors le système doit refuser ce jeton sans rien enregistrer.
Si GitLab refuse un jeton, alors le système doit nommer le jeton refusé avec la raison donnée par GitLab, sans rien enregistrer.

## Critères d'acceptation

### ac1 · Deux jetons valides sont enregistrés sans être réaffichés

```gherkin
Étant donné le tech lead de l'espace « ABC » sur l'étape des connexions GitLab
Quand il saisit un jeton de lecture et d'écriture sur le vault et un jeton de lecture seule sur le code, puis enregistre
Alors les caractères saisis sont masqués pendant la saisie
Et les deux jetons sont enregistrés pour l'espace « ABC »
Et à la réouverture de l'étape, aucune valeur de jeton n'est affichée
```

### ac2 · Un jeton du code avec droit d'écriture est refusé

```gherkin
Étant donné le tech lead de l'espace « ABC » sur l'étape des connexions GitLab
Quand il saisit pour le code un jeton qui donne un droit d'écriture, puis enregistre
Alors le système refuse ce jeton en disant qu'il doit être en lecture seule
Et aucun des deux jetons n'est enregistré
```

### ac3 · Un jeton refusé par GitLab

```gherkin
Étant donné le tech lead de l'espace « ABC » sur l'étape des connexions GitLab
Quand il saisit pour le vault un jeton que GitLab refuse comme expiré, puis enregistre
Alors le système indique que le jeton du vault est refusé, avec la raison « expiré »
Et aucun des deux jetons n'est enregistré
```

### ac4 · Un jeton du vault sans droit d'écriture est refusé

```gherkin
Étant donné le tech lead de l'espace « ABC » sur l'étape des connexions GitLab
Quand il saisit pour le vault un jeton qui ne donne que la lecture, puis enregistre
Alors le système refuse ce jeton en disant qu'il doit permettre l'écriture sur le vault
Et aucun des deux jetons n'est enregistré
```

### ac5 · Un jeton du vault qui n'ouvre pas le repository du vault est refusé

```gherkin
Étant donné le tech lead de l'espace « ABC », dont le vault est déclaré sur un repository GitLab
Quand il saisit pour le vault un jeton qui ne donne pas accès à ce repository, puis enregistre
Alors le système refuse ce jeton en nommant le repository du vault
Et aucun des deux jetons n'est enregistré
```

### ac6 · Le jeton du code se juge sur ses portées

```gherkin
Étant donné l'espace « ABC » dont le vault ne déclare aucun repository de code
Quand le tech lead saisit pour le code un jeton dont les portées permettent d'écrire, puis enregistre
Alors le système refuse ce jeton en disant qu'il doit être en lecture seule
Et aucun des deux jetons n'est enregistré
```

### ac7 · Deux saisies en même temps

```gherkin
Étant donné deux membres de l'espace « ABC » qui ont ouvert l'écran des jetons GitLab
Quand le premier enregistre ses jetons, puis le second enregistre les siens
Alors l'enregistrement du second est refusé avec un message qui dit que les jetons ont changé depuis l'ouverture de l'écran
Et les jetons du premier restent enregistrés
```

### ac8 · Un jeton qui ne se déchiffre plus

```gherkin
Étant donné l'espace « ABC » dont un jeton a été chiffré avec une clé qui n'est plus celle du poste
Quand un membre ouvre l'écran des jetons GitLab
Alors ce jeton est montré comme à saisir de nouveau
Mais il n'est pas montré comme présent
```

### ac9 · Un jeton vide

```gherkin
Étant donné le tech lead de l'espace « ABC » sur l'étape des connexions GitLab
Quand il enregistre un jeton vide ou fait seulement d'espaces
Alors le système demande un jeton, sans appel à GitLab
Et rien n'est enregistré
```

## Hors périmètre

- L'avertissement avant l'expiration d'un jeton enregistré (voir req-045).
