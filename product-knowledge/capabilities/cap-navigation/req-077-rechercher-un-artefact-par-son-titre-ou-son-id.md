---
id: req-077
type: requirement
title: Rechercher un artefact par son titre ou son ID
status: retired
template_version: 4
kind: functional
provenance: null
slice: navigation
opportunities: []
features: [ftr-012]
replaces: null
adrs: []
---

# req-077 · Rechercher un artefact par son titre ou son ID

## Requirement

Tant qu'un espace est ouvert, le système doit permettre de rechercher ses artefacts par correspondance partielle sur le titre ou l'ID uniquement, avec des résultats affichant titre, type et statut, regroupés par Product Knowledge et Product Delivery.
Si aucun artefact ne correspond, alors le système doit le dire en conservant la saisie.

## Critères d'acceptation

### ac1 · Trouver par fragment de titre

```gherkin
Étant donné un artefact intitulé « Export des données » dans Product Knowledge
Quand l'utilisateur recherche « Export »
Alors le résultat « Export des données » apparaît avec son type et son statut
Et il est regroupé sous Product Knowledge
```

### ac2 · Trouver par fragment d'ID

```gherkin
Étant donné une feature d'ID ftr-900 dans Product Delivery
Quand l'utilisateur recherche « ftr-9 »
Alors la feature ftr-900 apparaît sous Product Delivery
```

### ac3 · Ne pas rechercher dans le corps

```gherkin
Étant donné un artefact dont seul le corps contient « motuniquecorps »
Quand l'utilisateur recherche « motuniquecorps »
Alors cet artefact n'apparaît pas dans les résultats
```

### ac4 · Aucun résultat

```gherkin
Étant donné aucun titre ni ID contenant « zzzintrouvable »
Quand l'utilisateur recherche « zzzintrouvable »
Alors un message indique qu'aucun artefact ne correspond
Et la saisie « zzzintrouvable » est conservée
```

### ac5 · Recherche avec le panneau central masqué

```gherkin
Étant donné le panneau central masqué
Quand l'utilisateur accède à la recherche
Alors il peut saisir un titre ou un ID sans afficher préalablement le panneau central
```

### ac6 · Normaliser et guider la saisie

```gherkin
Étant donné un artefact intitulé « Évolution du produit »
Quand l'utilisateur recherche «  EVOLUTION  »
Alors cet artefact correspond après retrait des espaces aux extrémités et neutralisation de la casse et des accents
Et une saisie vide ou faite seulement d'espaces affiche « Rechercher par titre ou ID » sans liste exhaustive de résultats
```

### ac7 · Classer les résultats

```gherkin
Étant donné plusieurs titres ou clés contenant le texte recherché
Quand les résultats s'affichent
Alors Product Knowledge précède Product Delivery
Et chaque groupe classe ID exact, préfixe d'ID, titre exact, préfixe de titre puis autres correspondances
Et les égalités sont départagées par titre normalisé puis clé, dans un ordre stable indépendant de l'ordre reçu
Et un document vivant est recherchable par sa clé même sans champ ID
```

### ac8 · Attendre et réessayer

```gherkin
Étant donné une liste d'artefacts non encore disponible ou en échec
Quand l'utilisateur saisit une recherche
Alors un état de chargement ou d'erreur avec Réessayer apparaît, jamais « Aucun artefact »
Et la saisie reste conservée et est appliquée lorsque la liste devient disponible
Et la recherche utilise la liste complète de l'espace courant sans appel de recherche serveur ni lecture des corps
Et un filtre de statut de l'aperçu ne limite pas cette recherche
```

## Sources

- Choix du 2026-10-29 : `experience#d19` [document].

## Hors périmètre

- Recherche dans le corps et recherche distante ; rechargement et reconnexion ne conservent pas la saisie.

## Décisions

- **d1** · 2026-10-29 · [déclaré] ac5 conserve la recherche quand la lecture est masquée, sans exiger la présence d'une conversation dans son état initial. La preuve spécifique conversation visible est conservée dans req-079#ac9 pour ftr-011 ; aucun comportement de cette intégration n'est déclaré livré par ftr-012.
  - Raison : Le contrôle du découpage a trouvé une dépendance cachée à la conversation absente du code. Généraliser la recherche à tout masquage évite cette dépendance sans supprimer le scénario original, désormais explicite dans la tranche collaboration.
  - Décidé par : analyste, délégation du product owner
- **d2** · 2026-11-01 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par coordinateur (sous mandat du product owner ; req-077 ne remplace rien et n'a pas de provenance)
  - Décidé par : coordinateur (sous mandat du product owner ; req-077 ne remplace rien et n'a pas de provenance)
- **d3** · 2026-11-11 · Passage à retired : ligne « Either replaced by an `active` requirement (that requirement names it in `replaces`), or every feature in `features` is `dropped`, or the behaviour was removed by a `done` feature. » tient : req-110 est `active` et nomme req-077 dans `replaces`. Ligne « The file is kept, never deleted. » tient : le fichier reste. Verdict du reviewer, consigné par l'exécution headless depuis la revue R03.
  - Raison : req-110, qui remplace req-077, est active depuis la clôture de sty-148 (revue R03).
  - Décidé par : reviewer
- **d4** · 2026-11-11 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
