---
id: req-016
type: requirement
title: Ouvrir la page d'un artefact depuis la liste
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-020
features:
  - ftr-003
replaces: null
adrs: []
---

# req-016 · Ouvrir la page d'un artefact depuis la liste

## Requirement

Quand l'utilisateur choisit un artefact dans la liste, le système doit afficher la page de cet artefact, avec son titre et son type.
Si l'artefact choisi n'existe plus dans le vault, alors le système doit indiquer qu'aucun artefact ne correspond.

## Critères d'acceptation

### ac1 · La page de l'artefact s'affiche

```gherkin
Étant donné la liste d'un vault qui contient le requirement « Export »
Quand l'utilisateur choisit la ligne « Export »
Alors la page de cet artefact s'affiche
Et elle montre le titre « Export » et le type requirement
```

### ac2 · L'artefact n'existe plus dans le vault

```gherkin
Étant donné la liste d'un vault affichée, qui contient le requirement « Export »
Et ce requirement retiré du vault depuis l'affichage de la liste
Quand l'utilisateur choisit la ligne « Export »
Alors le système indique qu'aucun artefact ne correspond à « Export »
Et aucune page vide n'est affichée
```

### ac3 · Un document vivant sans ID

```gherkin
Étant donné un vault dont le PRD n'a pas d'ID et porte le titre « Produit A »
Quand l'utilisateur choisit la ligne de type prd
Alors la page du PRD s'affiche, désigné par son type
Et elle montre le titre « Produit A » et le type prd
```

## Hors périmètre

- Le frontmatter et le corps de la page (voir les requirements de `cap-consultation` qui les rendent).

## Décisions

- **d1** · 2026-10-21 · Revue du code : passed au tour 2 (run code-reviewer-6bee5ead) : Réussi : aucun blocker ni major ; 2 minors (le cas 503 artifact-unavailable n'a pas de test, et chaque ouverture d'artefact parcourt et relit tout le vault). Les quatre captures correspondent à sc-004, st7, cp8 et cp16.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
