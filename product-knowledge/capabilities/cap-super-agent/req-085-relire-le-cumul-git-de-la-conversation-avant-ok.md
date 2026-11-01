---
id: req-085
type: requirement
title: Relire le cumul Git de la conversation avant « Terminer et publier »
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-011]
replaces: null
adrs: [adr-024]
---

# req-085 · Relire le cumul Git de la conversation avant « Terminer et publier »

## Requirement

Quand l’utilisateur prépare la fin explicite de son workflow par « Terminer et publier », le système doit présenter dans le panneau central le diff Git cumulé des fichiers sources à intégrer, distinct du diff d'un seul commit, en conservant la portée de cette fin de workflow sur l'ensemble des changements de la conversation.

## Critères d'acceptation

### ac1 · Relire tous les changements

```gherkin
Étant donné une conversation ayant modifié deux fichiers dans deux commits
Quand l'utilisateur ouvre la relecture avant « Terminer et publier »
Alors le panneau central indique une portée cumulée
Et présente les changements des deux fichiers
```

### ac2 · Ne pas valider seulement le commit consulté

```gherkin
Étant donné une conversation avec deux commits et le diff du premier affiché
Quand l'utilisateur prépare « Terminer et publier »
Alors il peut consulter le cumul des deux commits
Et la portée annoncée de cette action reste l'ensemble des changements de la conversation
```

### ac3 · Relire une correction

```gherkin
Étant donné une conversation ayant un premier commit puis un commit de correction
Quand l'utilisateur revient à la relecture cumulée
Alors le diff présente le résultat incluant la correction
Et le premier diff ne remplace pas ce cumul
```

## Sources

- Amendement utilisateur de mission 47 : index relu puis commit approuvé ; fin de workflow distincte pour synchroniser, fusionner et publier [déclaré].
- Choix du 2026-10-29 : `experience#d22`, `design#d15` [document].

## Hors périmètre

- La portée globale de l’intégration est conservée ; adr-024 remplace le déclenchement historique et interdit la résolution automatique des conflits. « Valider et enregistrer le commit » reste une action distincte (req-088). Révisions comparées, changements survenus après la relecture, fichiers supprimés, renommés ou binaires et échecs de lecture : sc-014#q1.

## Décisions

- **d1** · 2026-10-29 · Revue indépendante de mission 30, lentille analyste : verdict global bon. Structure correcte, comportement testable, critères décidables, périmètre borné et provenance honnête. La checklist du requirement est satisfaite ; statut proposed conservé.
  - Raison : [document] Trois critères conservent le cumul entier et ses corrections ; adr-024 fixe fraîcheur et nouveau OK, adr-017 distingue source et rendu. Cette revue de spécification ne vérifie pas l'exécution des critères.
  - Décidé par : reviewer
- **d2** · 2026-10-29 · Mission47 : l’action d’intégration globale s’appelle désormais Terminer et publier, distincte de l’approbation du commit indexé. Les trois critères de cumul et correction restent entiers ; la portée de fusion globale demeure. La synchronisation sûre et l’arrêt sans résolution automatique suivent ADR082. Ancien verdict conservé, delta non accepté par l’auteur.
  - Raison : Citations ftr-011/sty-081/sty-082 consultées ; conformité au nouveau but explicite, sans ambiguïté du bouton OK.
  - Décidé par : analyste, auteur mission 47
- **d3** · 2026-10-29 · Mission53, lentille analyste indépendante : verdict global bon. Structure correcte, comportement testable, critères décidables et périmètre borné ; checklist satisfaite, statut proposed conservé.
  - Raison : Trois critères de cumul/correction restent distincts de l’approbation indexée ; portée globale de Terminer et publier explicite. Revue de spécification uniquement ; aucun critère exécuté ni requirement active inventé.
  - Décidé par : reviewer
- **d4** · 2026-11-01 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par coordinateur (sous mandat du product owner ; req-085 ne remplace rien et n'a pas de provenance)
  - Décidé par : coordinateur (sous mandat du product owner ; req-085 ne remplace rien et n'a pas de provenance)
- **d5** · 2026-11-01 · Correction de référence : adr-024 est maintenue, règle regroupée pour le déclenchement de l'intégration et l'interdiction de résoudre un conflit automatiquement. Aucun comportement, critère ni statut ne change.
  - Raison : Consolidation des ADR autorisée par architecture#d65 ; correction de référence vivante uniquement (mission 73-B).
  - Décidé par : Architect (mandat du product owner)
- **d6** · 2026-11-01 · Correction en place de la liste `adrs` : adr-024 conservée, les ADR cités étant remplacés par les ADR consolidés (architecture#d65). Aucun critère d'acceptation ne change.
  - Raison : Les ADR cités sont passés superseded ; la liste pointe vers ceux qui portent la règle.
  - Décidé par : Architect (mandat du product owner d'agf-studio)
