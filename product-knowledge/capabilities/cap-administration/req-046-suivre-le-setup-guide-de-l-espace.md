---
id: req-046
type: requirement
title: Suivre le setup guidé de l'espace
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities: []
features:
  - ftr-004
replaces: null
adrs: []
---

# req-046 · Suivre le setup guidé de l'espace

## Requirement

Tant qu'un membre de l'espace n'a ni terminé ni sauté son guide de premier usage, le système doit lui montrer les étapes du branchement de l'espace (connexions, repositories liés, inbox, configuration, démarrage), chacune faite ou à faire selon l'état actuel de l'espace, dans l'ordre qu'il choisit, en ouvrant d'abord la première étape non faite.
Quand toutes les étapes sont faites, le système doit remplacer le guide par la progression de l'espace (`req-047`).

## Critères d'acceptation

### ac1 · Tout membre voit et fait chaque étape

```gherkin
Étant donné l'espace « ABC » dont les connexions ne sont pas faites, et un membre qui n'est pas tech lead
Quand il ouvre son guide
Alors les cinq étapes sont montrées, la première non faite ouverte
Et il peut faire l'étape des connexions comme n'importe quelle autre
```

### ac2 · Une étape faite pour l'espace l'est pour tous

```gherkin
Étant donné l'espace « ABC » où un membre a lié un repository
Quand un autre membre ouvre son guide
Alors l'étape des repositories liés est montrée comme faite
Et le guide ouvre la première étape non faite
```

### ac3 · Chaque membre peut sauter son guide

```gherkin
Étant donné un membre de l'espace « ABC » dont le guide s'est arrêté à l'étape configuration
Quand il saute son guide
Alors l'espace s'ouvre pour lui sans le guide
Et le guide des autres membres ne change pas
Et les étapes déjà faites restent faites
```

### ac4 · Un guide sauté se reprend

```gherkin
Étant donné un membre qui a sauté son guide
Quand il le choisit dans la navigation
Alors son guide s'ouvre sur la première étape non faite
```

### ac5 · Une étape redevient à faire

```gherkin
Étant donné l'espace « ABC » dont l'étape des connexions est faite
Quand le jeton du vault expire
Alors l'étape des connexions est montrée à faire dans le guide de chaque membre
```

### ac6 · Les étapes se font dans n'importe quel ordre

```gherkin
Étant donné un membre dont le guide a pour seules étapes faites les connexions
Quand il fait l'étape configuration avant l'étape inbox
Alors l'étape configuration est montrée faite
Et le guide ouvre l'étape repositories liés, la première non faite
```

### ac7 · Toutes les étapes faites

```gherkin
Étant donné l'espace « ABC » dont les cinq étapes sont faites
Quand un membre ouvre l'espace
Alors le guide ne s'affiche plus
Et la progression de l'espace s'affiche à sa place
```

### ac8 · Les connexions avec la connexion éteinte

```gherkin
Étant donné le poste avec la connexion éteinte, dont la configuration donne le jeton GitHub et les deux jetons GitLab, valides
Quand l'utilisateur ouvre son guide
Alors l'étape des connexions est montrée faite, sans saisie
Et si un jeton manque, l'étape est à faire et dit quelle variable de la configuration le donne
```

## Hors périmètre

- Le contenu des étapes de connexion et de choix des repositories (voir req-043 et req-044).
- Les faits qui rendent chaque étape faite sont ceux de `ftr-004#d16` `[déclaré]` (product owner d'agf-studio, 2026-10-22).
- L'étape « lier un espace Neurones », qui attend sa propre feature (`ftr-004#d15`).
- La progression de la documentation (voir req-047).
