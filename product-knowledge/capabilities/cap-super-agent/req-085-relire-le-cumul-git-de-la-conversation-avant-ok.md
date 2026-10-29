---
id: req-085
type: requirement
title: Relire le cumul Git de la conversation avant OK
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

# req-085 · Relire le cumul Git de la conversation avant OK

## Requirement

Quand l'utilisateur prépare la validation par OK d'une conversation, le système doit présenter dans le panneau central le diff Git cumulé des fichiers sources à intégrer, distinct du diff d'un seul commit, en conservant la portée de OK sur l'ensemble des changements de la conversation.

## Critères d'acceptation

### ac1 · Relire tous les changements

```gherkin
Étant donné une conversation ayant modifié deux fichiers dans deux commits
Quand l'utilisateur ouvre la relecture avant OK
Alors le panneau central indique une portée cumulée
Et présente les changements des deux fichiers
```

### ac2 · Ne pas valider seulement le commit consulté

```gherkin
Étant donné une conversation avec deux commits et le diff du premier affiché
Quand l'utilisateur prépare OK
Alors il peut consulter le cumul des deux commits
Et la portée annoncée de OK reste l'ensemble des changements de la conversation
```

### ac3 · Relire une correction

```gherkin
Étant donné une conversation ayant un premier commit puis un commit de correction
Quand l'utilisateur revient à la relecture cumulée
Alors le diff présente le résultat incluant la correction
Et le premier diff ne remplace pas ce cumul
```

## Sources

- Choix du 2026-10-29 : `experience#d22`, `design#d15` [document].

## Hors périmètre

- Complète req-049 et req-050 sans changer leur portée de fusion. Révisions comparées, changements survenus après la relecture, fichiers supprimés, renommés ou binaires et échecs de lecture : sc-014#q1.

## Décisions

- **d1** · 2026-10-29 · Revue indépendante de mission 30, lentille analyste : verdict global bon. Structure correcte, comportement testable, critères décidables, périmètre borné et provenance honnête. La checklist du requirement est satisfaite ; statut proposed conservé.
  - Raison : [document] Trois critères conservent le cumul entier et ses corrections ; adr-078 fixe fraîcheur et nouveau OK, adr-080 distingue source et rendu. Cette revue de spécification ne vérifie pas l'exécution des critères.
  - Décidé par : reviewer
