---
id: req-106
type: requirement
title: Nommer chaque ID cité sur l'accueil par son titre
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-032
features: [ftr-028]
replaces: null
adrs: []
---

# req-106 · Nommer chaque ID cité sur l'accueil par son titre

## Requirement

Quand le système cite sur l'accueil d'un espace l'ID d'un artefact connu du catalogue, il doit écrire son titre à côté de l'ID.
Si l'ID n'est pas connu du catalogue, alors le système doit l'écrire seul, sans lien.
Si l'ID est connu mais que son titre est illisible ou vide, alors le système doit l'écrire seul, avec son lien.

## Critères d'acceptation

### ac1 · Une invitation à reprendre nomme son artefact

```gherkin
Étant donné une invitation de reprise (`req-082`) qui cite `ftr-011`, dont le titre est « Se repérer et reprendre le travail »
Quand l'accueil s'affiche
Alors `vault-home-ref-id` écrit « ftr-011 » et `vault-home-ref-title` écrit « Se repérer et reprendre le travail », dans la même invitation
```

### ac2 · Une question citée nomme l'artefact qu'elle bloque

```gherkin
Étant donné une invitation dont la question cite `ftr-007` et `architecture#q29`
Quand l'accueil s'affiche
Alors chaque ID cité de la ligne est suivi du titre de son artefact
Et le titre de `architecture#q29` est celui de l'architecture
```

### ac3 · Un ID inconnu reste un ID

```gherkin
Étant donné une invitation qui cite l'ID `ftr-999`, absent du catalogue
Quand l'accueil s'affiche
Alors `vault-home-ref-id` écrit « ftr-999 » sans `vault-home-ref-title` ni lien
Et aucun titre n'est inventé
```

### ac4 · Un ID connu au titre illisible reste un ID lié

```gherkin
Étant donné une invitation qui cite `ftr-011`, connu du catalogue, dont le titre est vide ou illisible
Quand l'accueil s'affiche
Alors `vault-home-ref-id` écrit « ftr-011 » avec son lien, sans `vault-home-ref-title`
Et aucun titre n'est inventé et le reste de l'invitation s'affiche
```

## Sources

- Revue du premier usage par un product owner novice, 2026-10-31 (`src-014`, § 2 et § 3) [observé] : la première question cite sty-055, ftr-007 et architecture#q29, « il faut cliquer pour savoir de quoi il s'agit ».
- `ftr-028` (« Terminé quand » 3), `prd#d54` (le titre est celui de l'artefact, lu dans le catalogue de la méthode, jamais réécrit).

## Hors périmètre

- Les IDs cités dans le corps d'un artefact : `req-081` pour la conversation, `req-018` pour le rendu.
- La réécriture de la question elle-même, écrite par exemple en jetons GitLab : c'est le contenu du vault.
- La livraison dans la navigation : `req-108`.

## Décisions

- **d1** · 2026-11-05 · Un ID connu du catalogue dont le titre est illisible ou vide s'écrit seul, avec son lien, sans titre inventé : phrase ajoutée à l'énoncé et critère ac4.
  - Raison : Texte du product owner d'agf-studio du 2026-11-05 (ftr-028#d15), constat faible R12 de la revue ftr-028#d7.
  - Décidé par : Analyst
- **d2** · 2026-11-05 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par analyst
  - Décidé par : analyst
