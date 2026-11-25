---
id: req-105
type: requirement
title: Expliquer à la demande un type, un statut ou une transition
status: active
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

# req-105 · Expliquer à la demande un type, un statut ou une transition

## Requirement

Quand le système affiche un type, un statut ou une transition d'artefact, il doit l'écrire comme la méthode installée dans le vault l'écrit (pour un statut, son libellé français) et offrir, à la demande, l'explication que cette méthode en donne, lue par ses commandes.
Si la méthode installée ne donne pas l'explication, alors le système doit dire qu'elle est indisponible, sans texte de remplacement.

## Critères d'acceptation

### ac1 · L'explication d'un type vient de la définition installée

```gherkin
Étant donné un vault dont la méthode installée définit le type `capability` avec une description « D1 »
Quand la personne ouvre l'explication du type `capability` par `method-explanation-trigger`
Alors `method-explanation-text` écrit « D1 »
Et le panneau `method-explanation` écrit l'identifiant du type, `capability`
Et `method-explanation-source` nomme la définition du type dans la méthode installée
Et quand la définition installée devient « D2 » et que la page est rechargée, le même contrôle écrit « D2 »
```

### ac2 · L'explication d'un statut dit son sens et d'où l'on y arrive

```gherkin
Étant donné un artefact de type `feature` au statut `ready`
Quand la personne ouvre l'explication de son statut
Alors le statut est affiché par son libellé (`label`) que la méthode installée donne à `ready` pour ce type, lu par `agf-method resolve --artefact feature`
Et le panneau `method-explanation` écrit l'identifiant du statut, `ready`
Et `method-explanation-text` écrit le sens que la méthode installée donne à `ready` pour ce type
Et il liste les statuts que la méthode permet d'atteindre depuis `ready`, chacun écrit par son libellé (`label`)
Et aucun libellé ne vient d'une table de traduction d'agf-studio (`ftr-028#d13`)
```

### ac3 · L'explication d'une transition dit ce qu'elle demande

```gherkin
Étant donné une transition `validated` vers `ready` affichée dans l'historique d'un artefact de type `feature`
Quand la personne ouvre l'explication de cette transition
Alors `method-explanation-text` écrit les conditions que la méthode installée pose pour entrer dans `ready` (`gates_fr` de `agf-method resolve --artefact feature`)
```

### ac4 · Une explication absente est dite indisponible

```gherkin
Étant donné une méthode installée dont la lecture de l'explication d'un statut échoue, dépasse le délai ou ne donne rien
Quand la personne ouvre l'explication de ce statut
Alors `method-explanation-unavailable` dit que l'explication est indisponible
Et aucun texte générique n'est présenté comme celui de la méthode installée
```

### ac5 · Ouvrir l'explication ne change rien d'autre

```gherkin
Étant donné l'aperçu d'un espace, dont la pastille `active` du type `requirement` sert à choisir un statut (`req-072`)
Quand la personne ouvre l'explication de ce statut au clavier, puis la ferme par Échap, et de même au pointeur, puis la ferme en cliquant hors de l'explication
Alors le choix de statut n'a pas changé, dans les deux cas
Et le focus revient sur le contrôle d'explication
Et aucune écriture n'a été faite dans le vault
```

## Sources

- Revue du premier usage par un product owner novice, 2026-10-31 (`src-014`, § 2 et § 6) [observé] : statuts et types en anglais et en capitales, sans explication.
- `prd#d54` [déclaré] : tout libellé ou toute explication d'un type, d'un statut ou d'une transition vient des définitions, du glossaire et de l'aide de la méthode installée ; `ftr-028#d2`.
- Sources de la méthode : définitions des types (`agf-method resolve --artefact <type>`), aide « Cycles de vie des artefacts » (`agf-method/help/cycles-de-vie.md`), glossaire de la méthode (`agf-method/glossary.md`) [document].

## Hors périmètre

- Une traduction des valeurs par agf-studio : les libellés français sont ceux de la méthode installée (`label`), pas un dictionnaire dans agf-studio (`prd#d54`, `ftr-028#d13`).
- Les rubriques Méthode, qui expliquent la méthode entière : `req-083`.
- La pastille elle-même et ses couleurs : `req-070`.
- Les phrases exactes de l'explication : ce sont celles de la méthode.
- Le contrôle d'explication dans la liste et la page : `req-107`.

## Décisions

- **d1** · 2026-11-05 · req-105#ac5 : l'ouverture de l'explication est vérifiée au pointeur (fermeture par un clic hors de l'explication) comme au clavier ; le choix de statut ne change dans aucun des deux cas.
  - Raison : Texte du product owner d'agf-studio du 2026-11-05 (ftr-028#d15), constat faible R12 de la revue ftr-028#d7.
  - Décidé par : Analyst
- **d2** · 2026-11-05 · req-105#ac2 : le statut s'affiche par son libellé (`label`) de la méthode installée, et le panneau d'explication écrit l'identifiant du statut ; req-105#ac1 : le panneau écrit l'identifiant du type ; req-105#ac3 : les conditions viennent de `gates_fr`. Les statuts atteignables sont écrits par leur libellé. La phrase sur un feedback à la méthode est retirée du hors périmètre.
  - Raison : Décision ftr-028#d13 du product owner d'agf-studio, 2026-11-05 : libellés lus par la méthode, identifiant technique dans le panneau d'explication, aucune table propre au produit.
  - Décidé par : Analyst
- **d3** · 2026-11-06 · [hypothèse] req-105#ac5 : après un clic hors du panneau, le focus reste où la personne a cliqué (R3 P2, sty-127) ; la source est à mettre à jour par l'Analyst. Échap rend toujours le focus au contrôle d'explication. Le critère dit encore que le focus revient sur le contrôle dans les deux cas ; le code et ses tests, fusionnés en front 98dc2e7, ne le font plus pour le clic extérieur.
  - Raison : Écart entre le texte du critère et le comportement construit par sty-127 (correction de focus du R3 P2) ; le texte du critère n'est pas réécrit ici. Délégation du product owner, 2026-11-06.
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d4** · 2026-11-06 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par analyst
  - Décidé par : analyst
