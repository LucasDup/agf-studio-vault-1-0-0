---
id: req-110
type: requirement
title: Rechercher un artefact par son titre ou son ID, regroupé par dossier racine
status: active
template_version: 1
kind: functional
provenance: null
slice: navigation
opportunities: []
features: []
replaces: req-077
adrs: []
---

# req-110 · Rechercher un artefact par son titre ou son ID, regroupé par dossier racine

## Requirement

Tant qu'un espace est ouvert, le système doit permettre de rechercher ses artefacts par correspondance partielle sur le titre ou l'ID uniquement, avec des résultats affichant titre, type et statut, regroupés sous leur dossier racine tel qu'il est écrit.
Si aucun artefact ne correspond, alors le système doit le dire en conservant la saisie.

## Critères d'acceptation

### ac1 · Trouver par fragment de titre

```gherkin
Étant donné un artefact intitulé « Export des données » dans product-knowledge
Quand l'utilisateur recherche « Export »
Alors le résultat « Export des données » apparaît avec son type et son statut
Et il est regroupé sous product-knowledge
```

### ac2 · Trouver par fragment d'ID

```gherkin
Étant donné une feature d'ID ftr-900 dans product-delivery
Quand l'utilisateur recherche « ftr-9 »
Alors la feature ftr-900 apparaît sous product-delivery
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
Alors les groupes sont rangés par ordre alphabétique du nom de dossier racine tel qu'il est écrit, product-delivery avant product-knowledge
Et le titre d'un groupe est le nom de dossier tel qu'il est écrit, jamais un nom d'affichage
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

- Décision du product owner d'agf-studio, 2026-11-11 [déclaré], réponse à `sty-148#q2` (option « Root folder as written ») : mêmes groupes que `req-077`, sous les noms de dossier tels qu'écrits, groupes en ordre alphabétique, classement à l'intérieur d'un groupe inchangé.
- Remplace `req-077`, dont les critères ac3, ac4, ac5, ac6 et ac8 sont repris à l'identique ; ac1, ac2 et ac7 changent.
- Choix du 2026-10-29 : `experience#d19` [document].

## Hors périmètre

- Recherche dans le corps et recherche distante ; rechargement et reconnexion ne conservent pas la saisie.

## Décisions

- **d1** · 2026-11-11 · Passage à active : ligne « If `replaces` is set, the replaced requirement becomes `retired` in the same change. » tient, req-110 remplace req-077, qui devient retiré dans le même changement. Ligne « If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed. » sans objet : aucune provenance n'est portée par req-110. Relecture indépendante R03 du 2026-11-11 : ac1 à ac8 de req-110 tiennent, chacun avec une spec nommée, et sty-148 est done. Verdict du reviewer, consigné par l'exécution headless depuis la revue R03.
  - Raison : Revue R03 : tous les critères de req-110 tiennent ; sty-148, qui les cite tous, est done.
  - Décidé par : reviewer
- **d2** · 2026-11-11 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
