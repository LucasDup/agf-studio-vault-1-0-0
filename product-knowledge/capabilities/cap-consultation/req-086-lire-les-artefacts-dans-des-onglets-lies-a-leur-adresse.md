---
id: req-086
type: requirement
title: Lire les artefacts dans des onglets liés à leur adresse
status: active
template_version: 4
kind: functional
provenance: null
slice: navigation
opportunities: []
features: [ftr-012]
replaces: null
adrs: []
---

# req-086 · Lire les artefacts dans des onglets liés à leur adresse

## Requirement

Quand l'utilisateur ouvre un artefact depuis l'arbre, la recherche, la liste, un lien d'artefact ou son adresse, le système doit sélectionner un onglet unique par couple espace et clé, afficher sa lecture rendue et permettre de revenir aux lectures précédentes par les commandes du navigateur.
Si la cible est absente ou indisponible, alors le système doit expliquer cet état sans présenter un ancien contenu comme courant.

## Critères d'acceptation

### ac1 · Ouvrir et réutiliser un onglet

```gherkin
Étant donné un artefact et un document vivant sans champ ID dans un espace
Quand l'utilisateur ouvre chacun par l'arbre, la recherche puis la liste
Alors chaque clé possède exactement un onglet dans cet espace
Et l'ouverture sélectionne l'onglet existant sans le déplacer ni le dupliquer
Et le panneau central devient visible
```

### ac2 · Lire le document rendu

```gherkin
Étant donné un artefact contenant titres, listes, liens et balisage potentiellement actif
Quand son onglet est ouvert
Alors le titre, le type, le statut, le chemin source et le corps rendu sont lisibles
Et aucun script du document n'est exécuté
Et les liens vers les artefacts et leur historique restent accessibles
Et des propriétés illisibles sont signalées sans empêcher la lecture du corps disponible
```

### ac3 · Suivre une adresse et revenir

```gherkin
Étant donné deux artefacts A et B accessibles par leurs adresses existantes dans le vault
Quand l'utilisateur ouvre A puis B, utilise Précédent puis Suivant
Alors l'adresse et l'onglet sélectionné désignent successivement A puis B sans doublon
Et une adresse directe rechargée ouvre l'artefact demandé sans exiger une visite de l'aperçu
Et une ancre explicite existante est atteinte après le rendu, même si une autre position était mémorisée
```

### ac4 · Traiter la cible absente

```gherkin
Étant donné un lien vers un artefact ou une section devenue absente
Quand l'utilisateur ouvre ce lien
Alors une section absente ouvre le haut de l'artefact avec « Section introuvable ; début du document affiché. »
Et un artefact absent affiche son identité et un message d'indisponibilité sans ancien corps ni page vide
Et un chargement ou une erreur de lecture reste distinct de cette absence avec une possibilité de réessayer en cas d'erreur
```

### ac5 · Fermer un onglet

```gherkin
Étant donné plusieurs onglets ordonnés
Quand l'utilisateur ferme l'onglet actif
Alors celui à droite devient actif, ou celui à gauche en absence de voisin à droite
Et fermer le dernier revient à l'aperçu de l'espace avec son adresse
Et fermer un onglet inactif ne change ni la sélection ni l'adresse
Et revenir par le navigateur à un artefact fermé le rouvre sans doublon
```

### ac6 · Accéder aux onglets qui débordent

```gherkin
Étant donné plus d'onglets que la barre ne peut en montrer
Quand l'utilisateur ouvre le menu « Onglets ouverts » au clavier
Alors tous les onglets sont nommés et sélectionnables avec indication de l'actif
Et leur fermeture reste accessible sans pointer précisément une icône
Et après fermeture le focus rejoint l'onglet sélectionné ou le titre de l'aperçu si aucun ne reste
```

## Sources

- Mission 01 du 2026-10-29, choix de navigation délégués [déclaré] ; sc-004 et sc-017 [document].
- agf-studio-front:src/app/app.routes.ts — adresses existantes [observé].
- agf-studio-front:src/app/artifacts/artifact-list.model.ts — clé du document vivant et détail [observé].

## Hors périmètre

- Les quatre accès incluant conversation et invitation restent requis par req-078 dans ftr-011 ; ce requirement fournit leur socle sans les prétendre livrés.

## Décisions

- **d1** · 2026-11-01 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par coordinateur (sous mandat du product owner ; req-086 ne remplace rien et n'a pas de provenance)
  - Décidé par : coordinateur (sous mandat du product owner ; req-086 ne remplace rien et n'a pas de provenance)
- **d2** · 2026-11-01 · ac6 : le menu des onglets qui débordent s'appelle « Onglets ouverts » (et non « Tous les onglets »), comme dans l'écran livré (workspace.component.html, specs). Correction de libellé faite en place : aucun verdict de critère ne change. Approuvé par le product owner le 2026-11-01 [déclaré]. sc-017 (ligne st13) et DESIGN.md cp32 sont à suivre par agf-ux.
  - Raison : Le libellé du critère n'était pas celui de l'écran ; la précision « ouverts » est plus juste que « tous ».
  - Décidé par : analyst
