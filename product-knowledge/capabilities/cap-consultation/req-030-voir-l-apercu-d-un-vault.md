---
id: req-030
type: requirement
title: Voir l'aperçu d'un vault
status: active
template_version: 1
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

# req-030 · Voir l'aperçu d'un vault

## Requirement

Quand l'utilisateur ouvre un vault, le système doit afficher le nombre d'artefacts par type et par statut, regroupés en « en cours », « prévu » et « en vigueur », et lister les artefacts du statut qu'il choisit.
Si le vault ne contient aucun artefact, alors le système doit dire que le vault est vide, sans afficher de compte.

## Critères d'acceptation

### ac1 · Les comptes par type et par statut

```gherkin
Étant donné un vault qui contient deux requirements au statut proposed, un requirement au statut active et une feature au statut in-progress
Quand l'utilisateur ouvre ce vault
Alors l'aperçu montre, pour le type requirement, 2 artefacts au statut proposed et 1 au statut active
Et l'aperçu montre, pour le type feature, 1 artefact au statut in-progress
```

### ac2 · La liste d'un statut

```gherkin
Étant donné le même vault et son aperçu affiché
Quand l'utilisateur choisit le statut proposed
Alors la liste montre les deux requirements au statut proposed, avec le type, le titre et le statut de chacun
Et elle ne montre ni le requirement au statut active ni la feature
```

### ac3 · Un vault sans artefact

```gherkin
Étant donné un vault qui ne contient aucun artefact
Quand l'utilisateur ouvre ce vault
Alors le système dit que le vault est vide
Et aucun compte n'est affiché
```

### ac4 · Le regroupement en « en cours », « prévu » et « en vigueur » `[hypothèse]`

```gherkin
Étant donné un vault qui contient une feature au statut in-progress, un requirement au statut proposed et un requirement au statut active
Quand l'utilisateur ouvre ce vault
Alors l'artefact au statut in-progress est compté dans « en cours »
Et l'artefact au statut proposed est compté dans « prévu »
Et l'artefact au statut active est compté dans « en vigueur »
```

## Hors périmètre

- Le regroupement des statuts est une `[hypothèse]` à confirmer par le product owner (`experience#q17`) : en cours = `in-progress`, `exploring`, `ready`, `validated` ; prévu = `draft`, `proposed`, `new` ; en vigueur = `active`, `done`. Les autres statuts (`blocked`, `parked`, `not-measurable`, `dropped`, `retired`) sont comptés par statut et n'entrent dans aucun regroupement.
- Le tri choisi par l'utilisateur, la recherche et le filtre par type : aucune opportunity ne les demande.
- Source du besoin : « voir la connaissance du produit, ce qui est en cours, ce qui est prévu » `[déclaré]` (opp-020, cadrage d'agf-studio) ; `links.py overview` donne déjà des comptes par type et par statut `[observé]` (`links.py --help`).

## Décisions

- **d1** · 2026-10-21 · Revue du code : passed au tour 2 (run code-reviewer-c4e408e0) : Validé : aucun blocker ni major. Un seul minor : le statut choisi n'est pas remis à zéro quand on passe d'un vault à un autre. Le back et le front couvrent req-030#ac1 à ac4, avec des tests, et les captures sont conformes à sc-002, st5 et cp15.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
