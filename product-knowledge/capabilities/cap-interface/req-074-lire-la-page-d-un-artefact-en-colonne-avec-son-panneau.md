---
id: req-074
type: requirement
title: Lire la page d'un artefact en colonne, avec son panneau de liens à côté
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-010]
replaces: null
adrs: []
---

# req-074 · Lire la page d'un artefact en colonne, avec son panneau de liens à côté

## Requirement

Quand l'utilisateur ouvre la page d'un artefact, le système doit montrer son titre une seule fois, une ligne de repères, son corps dans une colonne de lecture et le panneau de ses liens à côté de cette colonne.

## Critères d'acceptation

### ac1 · Le titre n'apparaît qu'une fois

```gherkin
Étant donné un artefact `req-017` dont le corps commence par la ligne « # req-017 · Rendre le frontmatter en tags et en pastilles de statut »
Quand sa page s'affiche
Alors le titre « Rendre le frontmatter en tags et en pastilles de statut » apparaît une seule fois, en `h1`
Et l'ID `req-017` apparaît dans la ligne de repères, en JetBrains Mono
```

### ac2 · La ligne de repères

```gherkin
Étant donné la page d'un artefact
Quand elle s'affiche
Alors une ligne sous le titre montre le tag du type, la pastille du statut, l'ID et le chemin du fichier source, dans un même bloc
Et le tag du type et la pastille ne se confondent pas : le tag a des coins de 4 px, la pastille des coins en pilule
```

### ac3 · La colonne de lecture et le panneau forment un groupe

```gherkin
Étant donné une fenêtre de 1440 px de large
Quand la page d'un artefact s'affiche
Alors le corps occupe 72 caractères de large au plus
Et le panneau des liens est à droite du corps, séparé de lui par 24 px
Et le corps et le panneau forment un groupe de 1200 px au plus, centré dans la fenêtre
```

### ac4 · Le panneau reste en vue

```gherkin
Étant donné la page d'un artefact dont le corps est plus haut que la fenêtre
Quand l'utilisateur fait défiler le corps
Alors le panneau des liens reste visible dans la fenêtre
```

### ac5 · Les blocs de code se lisent en entier

```gherkin
Étant donné un artefact dont un critère gherkin tient en une ligne de plus de 100 caractères
Quand sa page s'affiche
Alors la ligne passe à la ligne dans le bloc de code
Et aucun texte du critère n'est coupé ni caché derrière un défilement horizontal
```

### ac6 · La hiérarchie des titres du corps

```gherkin
Étant donné un artefact dont le corps a des titres de deux et trois niveaux
Quand sa page s'affiche
Alors les titres de deuxième niveau sont en `h2` à 22 px dans la police des titres
Et les titres de troisième niveau sont en gras, plus petits que `h2` et plus grands que le texte courant, dans la police de lecture `[hypothèse]`
```

## Sources

- Retour du product owner sur l'interface et audit de l'interface construite, 2026-10-23 (`src-009`) [observé] : titre en double, critères gherkin coupés à droite, 450 px vides entre le corps et le panneau
- Design : cp2, cp4, cp9, cp13, cp16 ; `design#d8` [hypothèse]

## Hors périmètre

- Le contenu de la page : tags, pastilles, corps rendu et fichier source (`req-017`, `req-018`, `req-019`), liens sortants et entrants (`req-020`, `req-021`).
- Ouvrir l'artefact lié depuis une ligne de lien : une ligne de lien ne s'ouvre pas (`experience#d10`).
- Le graphe local dans le panneau : `req-022`, `ftr-006`.

## Décisions

- **d1** · 2026-10-23 · Verdict global : bon (revue du code, tour 2, run code-reviewer-cfe1f4e4) : Réussi. Retours du tour 1 : F1 corrigé (la ligne `# …` n'est retirée que si elle répète le titre ou l'ID ; « # Besoin » reste en h2, et le test req-017#ac6 est revenu à `# Besoin`), F2 corrigé (libellé « Fichier source : » rétabli, visible sur la capture), F3 non corrigé (minor). Il reste 2 minors : les jetons h3 hors du tableau de DESIGN.md, et un libellé en `<small>` qui n'utilise pas le jeton `--small-size`.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d2** · 2026-10-23 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
