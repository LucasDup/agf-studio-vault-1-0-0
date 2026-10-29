---
id: req-084
type: requirement
title: Relire le commit d'un tour de l'agent depuis la conversation
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-011]
replaces: null
adrs: ["adr-048"]
---

# req-084 · Relire le commit d'un tour de l'agent depuis la conversation

## Requirement

Quand un tour de l'agent a produit un commit de changements, le système doit afficher dans la conversation un résumé donnant accès au diff Git des fichiers sources de ce commit dans le panneau central, en identifiant le commit consulté.

## Critères d'acceptation

### ac1 · Relire un tour modificateur

```gherkin
Étant donné un tour terminé dont le commit ajoute une ligne dans un artefact
Quand l'utilisateur ouvre le diff depuis le résumé de ce tour
Alors le panneau central identifie ce commit
Et montre la ligne ajoutée dans le fichier source
```

### ac2 · Choisir un commit antérieur

```gherkin
Étant donné deux tours ayant produit deux commits distincts
Quand l'utilisateur ouvre le résumé du premier tour
Alors le panneau central montre le diff du premier commit
Et ne le présente pas comme le cumul des deux tours
```

## Sources

- Choix du 2026-10-29 : `experience#d22`, `design#d15` [document].

## Hors périmètre

- La production des commits reste celle d'adr-048 ; aucun nouveau moteur de commit. Référence du commit indisponible et lecture du diff en échec : sc-014#q1.

