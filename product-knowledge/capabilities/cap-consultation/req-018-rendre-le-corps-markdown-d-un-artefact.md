---
id: req-018
type: requirement
title: Rendre le corps markdown d'un artefact
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities:
  - opp-013
  - opp-020
features:
  - ftr-005
replaces: null
adrs: []
---

# req-018 · Rendre le corps markdown d'un artefact

## Requirement

Quand le système affiche la page d'un artefact, il doit rendre le corps markdown de l'artefact en texte mis en forme, sans les symboles du markdown.

## Critères d'acceptation

### ac1 · Titres, listes et gras

```gherkin
Étant donné un corps qui contient un titre `## Besoin`, une liste de deux éléments et un mot en gras
Quand la page de l'artefact s'affiche
Alors un intertitre « Besoin » s'affiche
Et une liste de deux éléments s'affiche
Et le mot s'affiche en gras
Et aucun des symboles `##`, `-` ou `**` n'est visible
```

### ac2 · Tableaux

```gherkin
Étant donné un corps qui contient un tableau markdown de deux colonnes et de deux lignes de données
Quand la page de l'artefact s'affiche
Alors un tableau de deux colonnes et de deux lignes de données s'affiche
```

### ac3 · Blocs de code

```gherkin
Étant donné un corps qui contient un bloc de code de deux lignes
Quand la page de l'artefact s'affiche
Alors les deux lignes s'affichent telles quelles, dans un bloc distinct du texte courant
```

## Hors périmètre

- Le frontmatter, rendu par un autre requirement de `cap-consultation`.
- Éditer le corps : agf-studio est une vue en lecture.
- Source du besoin : « visualiser ce markdown, mais dans un outil très user friendly » `[déclaré]` (cadrage d'agf-studio, 2026-10-20), la demande de lire le frontmatter et le corps (opp-013).
