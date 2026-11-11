---
id: req-108
type: requirement
title: Montrer le titre de chaque feature dans la navigation de la livraison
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

# req-108 · Montrer le titre de chaque feature dans la navigation de la livraison

## Requirement

Quand le système affiche la section de livraison de l'arbre de navigation, il doit écrire pour chaque feature son titre avant son nom de dossier.
Si le titre d'une feature est illisible, alors le système doit écrire son nom de dossier seul.

## Critères d'acceptation

### ac1 · Le titre précède le nom de dossier

```gherkin
Étant donné la feature `ftr-003`, dans le dossier `ftr-003-lire-la-connaissance-de-son-produit`, titrée « Lire la connaissance de son produit »
Quand la section de livraison de l'arbre s'affiche
Alors `shell-tree-artifact-title` de cette feature écrit « Lire la connaissance de son produit »
Et il précède `shell-tree-artifact-name`, qui écrit `ftr-003-lire-la-connaissance-de-son-produit`
```

### ac2 · Chaque feature a son titre

```gherkin
Étant donné un espace de 28 features lisibles
Quand la section de livraison de l'arbre s'affiche
Alors chacune des 28 lignes porte un `shell-tree-artifact-title` non vide
```

### ac3 · Un titre illisible n'est pas inventé

```gherkin
Étant donné une feature dont le titre est illisible
Quand la section de livraison de l'arbre s'affiche
Alors sa ligne écrit le nom de dossier seul, sans `shell-tree-artifact-title`
Et la ligne s'ouvre comme les autres
```

## Sources

- Revue du premier usage par un product owner novice, 2026-10-31 (`src-014`, § 4 et § 6) [observé] : « des noms de dossiers dans le désordre, pas des titres ».
- `ftr-028` (« Terminé quand » 5) ; `req-076` pour l'arbre.

## Hors périmètre

- L'ordre et le regroupement par statut des features : non demandés par `ftr-028`.
- Les titres dans la recherche : `req-077`.
- Les IDs cités sur l'accueil : `req-106`.

## Décisions

- **d1** · 2026-11-05 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par analyst
  - Décidé par : analyst
- **d2** · 2026-11-11 · [déclaré] Ce requirement ne s'applique plus (product owner d'agf-studio, 2026-11-11) : l'arbre de navigation ne montre plus le titre d'une feature avant son nom de dossier, il écrit les dossiers tels que la liste de la méthode les renvoie. Le product owner : « the file tree on the left > I don't want intelligence from studio as it should read a clean file tree from method. » Les trois critères ac1, ac2 et ac3 sont suspendus ensemble, et sc-017#st20 avec eux. La règle revient quand la méthode fournit les noms d'affichage de l'arbre : demande déposée dans l'inbox de l'umbrella agf-factory (delivery/inbox/feedback.md, puce du 2026-11-11 « links artefacts renvoie une liste plate avec un path », commit db28527). Ce requirement reste active jusqu'à ce que sty-148 retire le comportement ; il est alors à retirer ou à remplacer.
  - Raison : Décision du product owner en session le 2026-11-11, qui précise prd#d54 pour l'arbre : « method contains the logic of what a vault is made of. » Les trois règles d'affichage propres à agf-studio (noms des racines et groupe « Autres artefacts », nom de fichier d'un document vivant, titre d'une feature) sont retirées maintenant et reviennent avec la méthode.
  - Décidé par : product owner d'agf-studio
