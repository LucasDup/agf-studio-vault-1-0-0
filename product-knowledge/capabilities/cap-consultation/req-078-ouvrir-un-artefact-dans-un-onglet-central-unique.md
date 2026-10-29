---
id: req-078
type: requirement
title: Ouvrir un artefact dans un onglet central unique
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-011]
replaces: null
adrs: []
---

# req-078 · Ouvrir un artefact dans un onglet central unique

## Requirement

Quand l'utilisateur ouvre un artefact depuis l'arbre, un résultat de recherche, un lien de conversation ou une invitation de l'aperçu, le système doit afficher cet artefact dans le panneau central rendu visible, en sélectionnant son onglet existant ou en créant un seul onglet pour cet artefact, à la section ciblée si le lien en désigne une.
Si l'artefact n'existe plus, alors le système doit indiquer qu'il est introuvable sans afficher une page vide.

## Critères d'acceptation

### ac1 · Même ouverture depuis quatre accès

```gherkin
Étant donné un artefact présent dans l'arbre, la recherche, un lien de conversation et une invitation de l'aperçu
Quand l'utilisateur l'ouvre successivement par ces quatre accès
Alors le même artefact est sélectionné dans le panneau central à chaque ouverture
Et un seul onglet de cet artefact existe
```

### ac2 · Rouvrir le panneau central

```gherkin
Étant donné un artefact ouvert dans un onglet et le panneau central masqué
Quand l'utilisateur ouvre cet artefact depuis l'arbre
Alors le panneau central redevient visible avec cet onglet sélectionné
Et aucun onglet supplémentaire n'est créé
```

### ac3 · Atteindre une question

```gherkin
Étant donné une capability possédant une question q1 et un lien ciblant cette question
Quand l'utilisateur suit ce lien dans la conversation
Alors l'onglet de la capability est sélectionné
Et la question q1 est visible
```

### ac4 · Artefact devenu introuvable

```gherkin
Étant donné un résultat de recherche dont l'artefact a été supprimé depuis la recherche
Quand l'utilisateur ouvre ce résultat
Alors un message identifie l'artefact introuvable
Et aucune page vide n'est affichée
```

### ac5 · Document vivant

```gherkin
Étant donné un PRD sans champ ID, accessible dans l'arbre et la recherche
Quand l'utilisateur ouvre ce PRD par ces deux accès
Alors un seul onglet du PRD est ouvert
```

## Sources

- Choix du 2026-10-29 : `experience#d19`, `experience#d20`, `experience#d21` [document].

## Hors périmètre

- La lecture du titre, du type et du corps reste couverte par req-016, req-017 et req-018. Fermeture, ancre absente, adresses et débordement suivent req-086 ; les quatre accès et les liens de conversation restent à vérifier dans ftr-011.

## Décisions

- **d1** · 2026-10-29 · Revue indépendante de mission 30, lentille analyste : verdict global bon. Structure correcte, comportement testable, critères décidables, périmètre borné et provenance honnête. La checklist du requirement est satisfaite ; statut proposed conservé.
  - Raison : [document] Ouverture depuis quatre accès, onglet canonique, cible qN, introuvable et document vivant : cinq critères observables ; source worktree et retour à main précisés par adr-077, sans changement implicite de contexte. Cette revue de spécification ne vérifie pas l'exécution des critères.
  - Décidé par : reviewer
