---
id: req-075
type: requirement
title: Lire les différences entre deux versions comme du texte rendu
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

# req-075 · Lire les différences entre deux versions comme du texte rendu

## Requirement

Quand l'utilisateur choisit deux versions d'un artefact, le système doit montrer leurs différences comme le texte rendu de l'artefact, sous une phrase qui date les changements, avec les passages changés marqués en place.

## Critères d'acceptation

### ac1 · La phrase qui date les changements

```gherkin
Étant donné un artefact `req-017` dont l'utilisateur choisit la version du 15/10/2026, puis celle du 08/10/2026
Quand les différences s'affichent
Alors, la date la plus ancienne venant toujours en premier, un titre `h2` au-dessus du texte écrit « Changements entre le 08/10/2026 et le 15/10/2026 »
```

### ac2 · Du texte rendu, sans syntaxe

```gherkin
Étant donné deux versions d'un artefact dont le corps contient un titre, une liste, du code en ligne, du gras et un bloc gherkin
Quand les différences s'affichent
Alors le titre est rendu en titre, la liste en liste, le code en ligne en code, le gras en gras et le bloc en bloc de code
Et aucun « # », aucun accent grave, aucun « ** » ni aucune clôture de bloc de code n'est visible
Et un script placé dans le texte d'une version ne s'exécute pas (assainissement de `req-018#ac4`)
```

### ac3 · Les passages changés sont marqués en place

```gherkin
Étant donné deux versions dont une phrase a perdu « se4 » et gagné « sc-004 »
Quand les différences s'affichent
Alors « sc-004 » est sur fond `navy-tint`, « se4 » est barré en `ink-muted` sur fond `surface`, et les deux restent dans la phrase
Et aucun passage ne commence par « + » ou par « - »
```

### ac4 · Aller au passage changé suivant

```gherkin
Étant donné des différences qui comptent trois passages changés, dont un seul est à l'écran
Quand l'utilisateur active « Passage suivant »
Alors le passage changé suivant entre dans la fenêtre et reçoit le focus
Et sur le dernier passage, le contrôle est désactivé
Et quand les différences ne comptent aucun passage changé, le contrôle est désactivé
```

### ac5 · La frise garde le design

```gherkin
Étant donné l'historique de l'artefact `req-017`
Quand la frise des modifications s'affiche
Alors le titre de l'écran nomme l'artefact
Et la case « Comparer cette version » est la case du design, et non la case bleue du navigateur
Et l'entrée choisie est cernée d'un contour `ink` d'un pixel
```

## Sources

- Retour du product owner sur l'interface et audit de l'interface construite, 2026-10-23 (`src-009`) [observé] : les différences montrent le markdown brut, le changement tient en un mot
- Design : cp6, cp7, cp14, cp22 ; `design#d8` [hypothèse] ; experience : « Changements entre le 08/10/2026 et le 15/10/2026 »

## Hors périmètre

- Le diff en ligne lui-même, ses deux pastilles de changement de statut et le cas sans différence : `req-025`.
- Les dates de la frise en JJ/MM/AAAA : `req-064`.
- Le sujet de chaque modification, en attente de `experience#q33`.

## Décisions

- **d1** · 2026-10-23 · Verdict global : bon (revue du code, tour 2, run code-reviewer-43487412) : Réussi : aucun blocker ni major. Retours du tour 1 : F1 corrigé (la bordure de .next est en line-strong et le focus est navy, avec des jetons qui existent), F2 non traité, F3 non traité, F4 non traité, F5 non traité, F6 hors périmètre (ce sont des minors déjà enregistrés). Le delta n'apporte aucun nouveau retour.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d2** · 2026-10-23 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
