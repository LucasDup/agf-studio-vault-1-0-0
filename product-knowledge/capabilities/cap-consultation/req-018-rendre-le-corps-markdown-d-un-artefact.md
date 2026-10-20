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
  - ftr-003
replaces: null
adrs: []
---

# req-018 · Rendre le corps markdown d'un artefact

## Requirement

Quand le système affiche la page d'un artefact, il doit rendre le corps markdown de l'artefact en texte mis en forme assaini, sans les symboles du markdown.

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

### ac4 · Du HTML ou un script dans le corps

```gherkin
Étant donné un corps markdown qui contient une balise de script, `<script>` suivie d'une instruction, et un texte « Besoin »
Quand la page de l'artefact s'affiche
Alors l'instruction ne s'exécute pas
Et le script n'est pas rendu comme un contenu actif : la page l'affiche comme du texte ou le retire
Et le texte « Besoin » s'affiche
```

## Hors périmètre

- Assainir le corps répond à la contrainte d'entreprise `ck:7-securite#7-5-securite-frontend-typescript` · `43cd2ce` `[document]` (pas d'affichage de HTML d'un contenu sans assainissement) ; il vient d'une revue cas limites, pas d'une demande du product owner.

- Le frontmatter, rendu par un autre requirement de `cap-consultation`.
- Éditer le corps à la main : ce sont les agents qui écrivent les artefacts (voir `cap-super-agent`).
- Source du besoin : « visualiser ce markdown, mais dans un outil très user friendly » `[déclaré]` (cadrage d'agf-studio, 2026-10-20), la demande de lire le frontmatter et le corps (opp-013).
