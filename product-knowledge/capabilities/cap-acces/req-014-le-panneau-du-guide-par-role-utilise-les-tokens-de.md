---
id: req-014
type: requirement
title: Le panneau du guide par rôle utilise les tokens de design
status: retired
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-003
features: []
replaces: null
adrs: []
---

# req-014 · Le panneau du guide par rôle utilise les tokens de design

## Requirement

Le système doit afficher le panneau du guide par rôle avec la taille de police, la hauteur de ligne, les espacements et les décalages de positionnement définis par les tokens de design du projet.

## Critères d'acceptation

### ac1 · Titre du panneau

```gherkin
Étant donné le token md-sys-typescale-title-large-size redéfini à 20px dans la page de test
Quand le panneau du guide par rôle est ouvert
Alors la taille de police calculée du titre du panneau est 20px
```

### ac2 · Texte des sections

```gherkin
Étant donné le token md-sys-typescale-body-medium-size redéfini à 15px dans la page de test
Quand le panneau du guide par rôle est ouvert
Alors la taille de police calculée des titres de section et des éléments de liste est 15px
```

### ac3 · Espacements internes

```gherkin
Étant donné le token space-6 redéfini à 30px dans la page de test
Quand le panneau du guide par rôle est ouvert
Alors le remplissage calculé du contenu du panneau est 30px
```

### ac4 · Décalages de positionnement

```gherkin
Étant donné les tokens space-4 et space-16 redéfinis à 20px et 70px dans la page de test
Quand le panneau du guide par rôle est ouvert
Alors l'écart horizontal entre le panneau et le bouton d'aide est de 20px
Et l'écart vertical entre le panneau et le bouton d'aide est de 70px
```

## Hors périmètre

- La largeur du panneau, sa hauteur maximale et son ombre ne sont pas couvertes tant qu'aucun token ne correspond à leurs valeurs.

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
