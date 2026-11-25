---
id: req-047
type: requirement
title: Voir la progression de l'espace jusqu'à une documentation complète
status: retired
template_version: 1
kind: functional
provenance: null
slice: progression-documentation
opportunities: []
features: [ftr-027]
replaces: null
adrs:
  - adr-015
  - adr-023
  - adr-025
---

# req-047 · Voir la progression de l'espace jusqu'à une documentation complète

## Requirement

Le système doit afficher la progression de l'espace comme la liste des types de la connaissance produit dans l'ordre de la méthode (PRD, KPI, glossaire du produit, capability, requirement, journey, design, experience, architecture, opportunity), lue sur les statuts à chaque lecture : la ligne d'un document vivant (PRD, glossaire du produit, design, experience, architecture) dit « complet » ou « à faire », la ligne d'un type compté (KPI, capability, requirement, journey, opportunity) dit « faits/total », le nombre de ses artefacts faits sur le total de ceux qui ne sont ni retired ni dropped, ou « à faire » quand ce total est nul ; quand chaque ligne est au vert, c'est-à-dire chaque document vivant complet et chaque type compté avec autant de faits que de total, le système doit afficher « Documentation complète » ; la progression ne doit empêcher ni une conversation ni la création d'une feature.
Là où le remote du vault se lit avec le jeton du vault, le système doit compter dans la progression un artefact fusionné sur un autre poste dans les 60 s qui suivent sa fusion.
Si le vault ne se lit pas en 10 s, alors le système doit dire que la progression est indisponible, sans marquer aucun type à faire.

## Critères d'acceptation

### ac1 · Un compte par type

```gherkin
Étant donné l'espace « ABC » dont le vault a un PRD active, 6 capabilities dont aucune active, et 50 requirements dont 30 faits
Quand un membre de l'espace affiche la progression
Alors les dix types sont listés dans l'ordre PRD, KPI, glossaire du produit, capability, requirement, journey, design, experience, architecture, opportunity
Et la ligne PRD dit « complet », la ligne capability « 0/6 » et la ligne requirement « 30/50 »
Et « Documentation complète » n'est pas affiché
```

### ac2 · Documentation complète

```gherkin
Étant donné l'espace « ABC » dont chaque document vivant est complet, et chaque type compté a au moins un artefact, tous faits
Quand un membre de l'espace affiche la progression
Alors chaque ligne est au vert
Et « Documentation complète » est affiché
```

### ac3 · Un seul type manquant

```gherkin
Étant donné l'espace « ABC » dont chaque ligne est au vert sauf opportunity, qui n'a aucun artefact
Quand un membre de l'espace affiche la progression
Alors la ligne opportunity dit « à faire »
Et « Documentation complète » n'est pas affiché
```

### ac4 · La progression ne bloque rien

```gherkin
Étant donné l'espace « ABC » dont le type capability est à 0/6
Quand un membre ouvre une conversation avec le super agent, puis crée une feature
Alors la conversation s'ouvre
Et la feature est créée
```

### ac5 · Ce qui ne compte pas

```gherkin
Étant donné l'espace « ABC » dont une capability est retired, une opportunity dropped, et le design est un document vivant créé vide
Quand un membre de l'espace affiche la progression
Alors la capability retired et l'opportunity dropped ne sont comptées ni dans les faits ni dans le total
Et la ligne design dit « à faire »
```

### ac6 · Une progression indisponible

```gherkin
Étant donné un vault dont la lecture échoue ou dépasse 10 s
Quand un membre de l'espace affiche la progression
Alors le système dit que la progression est indisponible
Mais aucun type n'est marqué à faire
```

### ac7 · La progression suit les fusions

```gherkin
Étant donné l'espace « ABC » dont le remote du vault se lit, un membre qui affiche la progression, et un collègue d'un autre poste qui fusionne une capability active dans l'espace
Quand la fusion est faite
Alors, dans les 60 s qui suivent la fusion, la ligne capability de la progression du membre compte cette capability
```

### ac8 · Un type dont tous les artefacts sont exclus

```gherkin
Étant donné l'espace « ABC » dont les deux seules opportunities sont dropped
Quand un membre de l'espace affiche la progression
Alors la ligne opportunity dit « à faire »
Et « Documentation complète » n'est pas affiché
```

### ac9 · Une opportunity faite est citée par un requirement non retired

```gherkin
Étant donné l'espace « ABC » dont l'opportunity « opp-A » est citée par un requirement proposed, l'opportunity « opp-B » n'est citée que par un requirement retired, et l'opportunity « opp-C » n'est citée par aucun requirement, aucune n'étant dropped
Quand un membre de l'espace affiche la progression
Alors la ligne opportunity dit « 1/3 »
```

## Hors périmètre

- Ce qui rend un artefact fait suit son statut de fin de documentation : active pour PRD, KPI, glossaire, capability, journey, design, experience et architecture ; pour un requirement, active ou rangé dans une feature validated, ready ou in-progress ; pour une opportunity, listée dans `promoted_opportunities` de `uv run agf-method/scripts/links.py overview`, c'est-à-dire citée par un requirement qui n'est pas retired (`promoted` est calculé, jamais un statut écrit ; `ftr-004#d25`) ; une opportunity dropped n'est comptée ni dans les faits ni dans le total (ac5).
- Le délai de lecture de 10 s est celui des appels aux scripts d'agf-method (`adr-015`) ; le délai de 60 s suit `adr-023` (remote relu au moins toutes les 30 s, progression relue par le front toutes les 30 s).
- Le guide de premier usage (voir req-046).

## Décisions

- **d1** · 2026-10-29 · Mission 21 : la référence de gouvernance adr-015 est maintenue, règle regroupée après sa supersession par la méthode ; aucun comportement, critère ni statut du requirement ne change.
  - Raison : adr-015 conserve les choix de déploiement et la borne des scripts d’adr-015 ; correction de référence vivante uniquement. Les anciennes stories done et les décisions historiques ne sont pas réécrites.
  - Décidé par : analyst
- **d2** · 2026-11-01 · À la demande explicite du coordinateur [déclaré], req-047 appartient uniquement à ftr-027, tranche progression-documentation ; son comportement, ses neuf critères et ses contraintes restent inchangés.
  - Raison : Séparation de la progression et de la mise en route afin de préparer leur construction parallèle sans abandon du critère de fraîcheur distante.
  - Décidé par : exécution headless
- **d3** · 2026-11-01 · Verdict global : excellent — précision, observabilité et périmètre solides ; les neuf critères distinguent les types absents, exclus, les opportunities promues, la complétude, l'indisponibilité et la fraîcheur distante. Le droit d'ouvrir une conversation reste celui du membre : la progression ne l'élargit pas. Aucun critère n'est retiré.
  - Raison : Revue indépendante demandée par le coordinateur ; checklist requirement et lecture des ADR-015/023/025, puis lentilles adversarial et edge-case-hunter. Les chemins techniques de lecture conditionnelle, d'accès et de cohérence de révision sont explicités dans le contrat de ftr-027, pas comme nouveaux comportements produit.
  - Décidé par : reviewer
- **d4** · 2026-11-06 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par analyst
  - Décidé par : analyst
- **d5** · 2026-11-12 · [hypothèse] req-047 est remplacé par req-111, `proposed` : son critère ac1 nomme « les dix types » dans l'ordre « PRD, KPI, … », alors que sty-154 et sty-155 font tenir la ligne par le type `outcome`, avec les libellés de la méthode et sans nombre de lignes fixé. Les critères ac2 à ac9 passent tels quels dans req-111. req-047 reste `active` jusqu'à ce que req-111 le devienne, à la clôture de sty-154 et de sty-155. À confirmer par le product owner.
  - Raison : Un critère d'un requirement `active` qui change se fait par un nouveau requirement qui le remplace (agf-capability, étape 4) ; même forme que req-076 remplacé par req-109 à la vague précédente.
  - Décidé par : coordination
- **d6** · 2026-11-12 · Passage à retired, avec les deux lignes de revue de la porte citées : « Either replaced by an `active` requirement (that requirement names it in `replaces`), or every feature in `features` is `dropped`, or the behaviour was removed by a `done` feature. » (req-047 est remplacée par req-111, maintenant `active`, qui la nomme dans `replaces`) ; « The file is kept, never deleted. » (le fichier reste). Verdict du reviewer, consigné par l'exécution headless depuis les revues R09 et R11.
  - Raison : req-111, qui remplace req-047, est active ; les revues R09 et R11 n'ont relevé aucun constat critique ni élevé.
  - Décidé par : reviewer
- **d7** · 2026-11-12 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
