---
id: req-019
type: requirement
title: Montrer le fichier source de chaque artefact
status: active
template_version: 3
kind: functional
provenance: null
opportunities:
  - opp-020
features:
  - ftr-003
replaces: null
adrs: []
---

# req-019 · Montrer le fichier source de chaque artefact

## Requirement

Quand le système affiche un artefact, dans la liste du vault ou sur sa page, il doit montrer le chemin du fichier source de l'artefact dans le vault.

## Critères d'acceptation

### ac1 · Dans la liste

```gherkin
Étant donné un artefact stocké dans `product-knowledge/opportunities/opp-013-exemple.md`
Quand la liste du vault s'affiche
Alors la ligne de cet artefact montre le chemin `product-knowledge/opportunities/opp-013-exemple.md`
```

### ac2 · Sur la page

```gherkin
Étant donné le même artefact
Quand sa page s'affiche
Alors la page montre le chemin `product-knowledge/opportunities/opp-013-exemple.md`
```

## Hors périmètre

- Ouvrir le fichier dans un éditeur ou le télécharger : le chemin s'affiche, rien d'autre.
- Montrer le chemin source est un choix `[document]` (`inbox/prd-suggestion.md`, section 7 : chaque élément montre sa source), pas une demande du product owner.

## Décisions

- **d1** · 2026-10-21 · Revue du code : passed au tour 2 (run code-reviewer-6bee5ead) : Réussi : aucun blocker ni major ; 2 minors (le cas 503 artifact-unavailable n'a pas de test, et chaque ouverture d'artefact parcourt et relit tout le vault). Les quatre captures correspondent à sc-004, st7, cp8 et cp16.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
