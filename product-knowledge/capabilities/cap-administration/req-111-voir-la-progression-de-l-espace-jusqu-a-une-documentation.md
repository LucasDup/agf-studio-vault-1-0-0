---
id: req-111
type: requirement
title: Voir la progression de l'espace jusqu'à une documentation complète, lignes et libellés de la méthode
status: active
template_version: 1
kind: functional
provenance: null
slice: progression-documentation
opportunities: []
features: []
replaces: req-047
adrs:
  - adr-015
  - adr-023
  - adr-025
  - adr-031
---

# req-111 · Voir la progression de l'espace jusqu'à une documentation complète, lignes et libellés de la méthode

## Requirement

Le système doit afficher la progression de l'espace comme la liste de lignes qu'il fournit pour les types de la connaissance produit, dans l'ordre de cette liste et sans nombre de lignes fixé, chaque ligne portant le libellé que la méthode donne à son type, sinon le nom du type, et lue sur les statuts à chaque lecture : la ligne d'un document vivant (un type que la méthode désigne comme document vivant, par exemple PRD, glossaire du produit, design, experience, architecture) dit « complet » ou « à faire », la ligne d'un type compté (les autres types de la liste, par exemple outcome, capability, requirement, journey, opportunity) dit « faits/total », le nombre de ses artefacts faits sur le total de ceux qui ne sont ni retired ni dropped, ou « à faire » quand ce total est nul ; quand chaque ligne est au vert, c'est-à-dire chaque document vivant complet et chaque type compté avec autant de faits que de total, le système doit afficher « Documentation complète » ; la progression ne doit empêcher ni une conversation ni la création d'une feature.
Là où le remote du vault se lit avec le jeton du vault, le système doit compter dans la progression un artefact fusionné sur un autre poste dans les 60 s qui suivent sa fusion.
Si le vault ne se lit pas en 10 s, alors le système doit dire que la progression est indisponible, sans marquer aucun type à faire.

## Critères d'acceptation

### ac1 · Un compte par ligne

```gherkin
Étant donné l'espace « ABC » dont le vault a un PRD active, 6 capabilities dont aucune active, et 50 requirements dont 30 faits, et dont la méthode donne le libellé « Requirement » au type requirement
Quand un membre de l'espace affiche la progression
Alors les lignes sont celles de la liste fournie, dans son ordre, sans nombre de lignes fixé, l'outcome tenant la place du KPI
Et chaque ligne porte le libellé que la méthode donne à son type, sinon le nom du type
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

- Ce qui rend un artefact fait suit son statut de fin de documentation : active pour PRD, outcome, glossaire, capability, journey, design, experience et architecture ; pour un requirement, active ou rangé dans une feature validated, ready ou in-progress ; pour une opportunity, listée dans `promoted_opportunities` de `uv run agf-method/scripts/links.py overview`, c'est-à-dire citée par un requirement qui n'est pas retired (`promoted` est calculé, jamais un statut écrit ; `ftr-004#d25`) ; une opportunity dropped n'est comptée ni dans les faits ni dans le total (ac5).
- Le délai de lecture de 10 s est celui des appels aux scripts d'agf-method (`adr-015`) ; le délai de 60 s suit `adr-023` (remote relu au moins toutes les 30 s, progression relue par le front toutes les 30 s).
- Le guide de premier usage (voir req-046).

## Décisions

- **d1** · 2026-11-12 · [hypothèse] req-111 remplace req-047 : seul ac1 est reformulé (les lignes sont celles de la liste fournie, dans son ordre, sans nombre fixé, avec `outcome` à la place du KPI et le libellé de la méthode pour chaque type, sinon le nom du type) ; la phrase du requirement suit ; ac2 à ac9 sont repris sans changement. La reformulation est celle de la coordination, à confirmer par le product owner.
  - Raison : Demande de revue de sty-154 et sty-155 : ac1 de req-047 nomme « dix types » et « KPI », que ces stories changent ; les neuf critères de req-111 sont cités par sty-154 et sty-155 pour qu'il devienne `active` à leur clôture.
  - Décidé par : coordination
- **d2** · 2026-11-12 · Passage à active, avec les deux lignes de revue de la porte citées : « If `replaces` is set, the replaced requirement becomes `retired` in the same change. » (req-111 remplace req-047, retirée par la décision qui suit sur req-047) ; « If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed. » (req-111 n'a pas de provenance : elle est née `proposed`, sans contenu à vérifier). Tous les critères de req-111 sont cités par des stories `done` (sty-154 et sty-155, preuves dans leurs décisions, revues R09 et R11 de verdict « merge », consignées au niveau « bon »). Verdict du reviewer, consigné par l'exécution headless depuis ces revues.
  - Raison : Revues R09 et R11 : aucun constat critique ni élevé ; les deux stories qui livrent req-111 sont done.
  - Décidé par : reviewer
- **d3** · 2026-11-12 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d4** · 2026-11-12 · [hypothèse] Ce requirement a été activé à la clôture de la vague, sur la livraison de sty-154 et de sty-155 ; la confirmation par le product owner de req-111#d1 (la reformulation de ac1) reste en attente.
  - Raison : Rappel de la décision req-111#d1, qui demande cette confirmation, et de l'activation qui ne la mentionnait pas.
  - Décidé par : exécution headless
