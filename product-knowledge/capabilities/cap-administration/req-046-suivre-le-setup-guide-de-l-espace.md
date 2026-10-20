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

Tant que le setup de l'espace n'est ni terminé ni sauté, le système doit guider les membres de l'espace pas à pas, d'abord par les connexions que fait le tech lead, puis par les étapes collectives (repositories liés, inbox, configuration, démarrage), en montrant chaque étape faite comme faite pour tous les membres et en reprenant à la première étape non faite.

## Critères d'acceptation

### ac1 · Les connexions précèdent les étapes collectives

```gherkin
Étant donné l'espace « ABC » dont les connexions ne sont pas faites
Quand un membre de l'espace ouvre le setup
Alors l'étape des connexions est proposée au tech lead
Et les étapes repositories liés, inbox, configuration et démarrage suivent, dans cet ordre
```

### ac2 · Une étape faite l'est pour tous

```gherkin
Étant donné l'espace « ABC » où un membre a fait l'étape des repositories liés
Quand un autre membre de l'espace ouvre le setup
Alors l'étape des repositories liés est montrée comme faite
Et le setup reprend à l'étape inbox
```

### ac3 · Le setup peut être sauté

```gherkin
Étant donné l'espace « ABC » dont le setup s'est arrêté à l'étape configuration
Quand un membre de l'espace saute le setup
Alors l'espace s'ouvre sans le tutoriel
Et les étapes déjà faites restent faites
```

## Hors périmètre

- Le contenu des étapes de connexion et de choix des repositories (voir req-043 et req-044).
- La progression de la documentation après le setup (voir req-047).
