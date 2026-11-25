---
id: req-108
type: requirement
title: Montrer le titre de chaque feature dans la navigation de la livraison
status: retired
template_version: 1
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
- **d3** · 2026-11-11 · [déclaré] Ce requirement est retiré (product owner d'agf-studio, 2026-11-11) : l'arbre ne montre plus le titre d'une feature avant son nom de dossier, jusqu'à ce que la méthode fournisse les noms d'affichage de l'arbre. Le product owner : « the file tree on the left > I don't want intelligence from studio as it should read a clean file tree from method. » Il reste `active` tant que le comportement existe dans le code : sty-148 le retire, et à sa clôture `agf-method transition set req-108 retired` s'applique (comportement supprimé par une story `done`). sc-017#st20 cesse de s'appliquer avec lui. Demande déposée dans l'inbox de l'umbrella agf-factory (delivery/inbox/feedback.md, puce du 2026-11-11 « links artefacts renvoie une liste plate avec un path », commit db28527).
  - Raison : Le comportement entier est retiré, non suspendu en place : req-108#d2 disait à tort que ses critères ne s'appliquaient plus alors que le requirement restait actif sans échéance.
  - Remplace : req-108#d2
  - Décidé par : product owner d'agf-studio
_1 décision remplacée, voir l'historique._

- **d4** · 2026-11-11 · Passage à retired : ligne « Either replaced by an `active` requirement (that requirement names it in `replaces`), or every feature in `features` is `dropped`, or the behaviour was removed by a `done` feature. » tient par sa troisième branche : le comportement est retiré par la story done sty-148, comme req-108#d3 le prévoit, et la relecture indépendante R03 constate que l'arbre n'écrit plus le titre d'une feature avant son nom de dossier (sty-148#c2, spec du dossier de feature sans élément de titre). Ligne « The file is kept, never deleted. » tient : le fichier reste. Verdict du reviewer, consigné par l'exécution headless depuis la revue R03 ; le retrait lui-même est la décision du product owner, req-108#d3.
  - Raison : Le comportement est supprimé par sty-148, done ; le retrait est décidé par req-108#d3.
  - Décidé par : reviewer
- **d5** · 2026-11-11 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
