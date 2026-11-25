---
id: req-071
type: requirement
title: Dire en place tout état sans contenu d'un écran
status: active
template_version: 1
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-010]
replaces: null
adrs: []
---

# req-071 · Dire en place tout état sans contenu d'un écran

## Requirement

Quand un écran n'a pas de contenu à montrer (chargement, artefact introuvable, adresse inconnue, lecture en échec), le système doit le dire à l'emplacement du contenu, par un message d'état qui donne une phrase et une sortie, et ne doit jamais laisser une page blanche.

## Critères d'acceptation

### ac1 · Le chargement montre une forme

```gherkin
Étant donné l'aperçu d'un espace dont la lecture dure quelques secondes
Quand l'écran s'ouvre et que le contenu n'est pas encore arrivé
Alors des blocs sur fond `surface`, aux dimensions des tuiles et des lignes qui vont arriver, occupent leur emplacement
Et la phrase « Chargement… » est présente pour le lecteur d'écran
Et aucun indicateur qui tourne n'est affiché
```

### ac2 · L'arrivée du contenu ne décale rien

```gherkin
Étant donné l'aperçu d'un espace dont le squelette de chargement est affiché
Quand le contenu arrive
Alors le titre et le bandeau n'ont pas bougé
Et le décalage cumulé de la mise en page mesuré à l'arrivée du contenu est de 0,1 au plus (seuil de `req-037`)
```

### ac3 · Un artefact introuvable

```gherkin
Étant donné l'adresse de la page d'un artefact dont l'ID n'existe pas dans l'espace
Quand l'utilisateur ouvre cette adresse
Alors un message d'état s'affiche à la place de la page, avec un titre en `h2`, une phrase qui nomme l'ID de l'adresse (formule de `req-016#ac2`) et un lien de sortie vers la liste des artefacts
Et le message tient dans le contenu borné de l'écran, et n'est pas un panneau sur toute la largeur de la fenêtre
```

### ac4 · Une adresse inconnue

```gherkin
Étant donné une adresse de l'application qu'aucun écran ne traite
Quand l'utilisateur l'ouvre
Alors un message d'état dit que cette page n'existe pas et propose de revenir à l'aperçu de l'espace
Et la page n'est pas vide
```

### ac5 · Un seul message d'état

```gherkin
Étant donné un artefact introuvable, une adresse inconnue et une lecture en échec
Quand leurs messages s'affichent
Alors les trois ont la même structure : un titre en `h2`, une phrase en `body`, un lien de sortie en `navy` et une icône de 20 px en `ink-muted`, sur un panneau `surface`
Et seuls le texte de la phrase et la destination de la sortie changent d'un message à l'autre
```

### ac6 · La lecture échoue

```gherkin
Étant donné l'aperçu d'un espace dont la lecture échoue ou dépasse 10 secondes
Quand le squelette de chargement est affiché
Alors il est remplacé par le message d'état de `req-028#ac5`, avec sa sortie
Et aucun squelette ne reste à l'écran
```

## Sources

- Retour du product owner sur l'interface et audit de l'interface construite, 2026-10-23 (`src-009`) [observé] : une route inconnue donne une page blanche, le chargement est un texte seul
- Design : cp8, cp29, `design#d12` [hypothèse] ; experience : règles « Une attente montre ce qui charge, à sa place » et « Un état vide dit ce que l'écran montrera » [hypothèse]

## Hors périmètre

- Les phrases que d'autres requirements fixent : `req-016#ac2`, `req-015#ac3`, `req-028#ac3` à `req-028#ac5`.
- Le temps de réponse de l'API et les seuils de chargement : `req-037`.

## Décisions

- **d1** · 2026-10-23 · Verdict global : bon (revue du code, tour 1, run code-reviewer-deb0d8c3) : Passé : aucun blocker ni major, 2 minors (le titre du message d'état change d'un cas à l'autre alors que req-071#ac5 ne laisse varier que la phrase et la sortie ; la constante de délai de 10 s est dupliquée dans deux services). Les sept captures sont conformes à cp8 et cp29, et le diff n'introduit aucun problème de sécurité.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d2** · 2026-10-23 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
