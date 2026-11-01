---
id: req-084
type: requirement
title: Relire le commit d'un tour de l'agent depuis la conversation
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

# req-084 · Relire le commit d'un tour de l'agent depuis la conversation

## Requirement

Quand les changements de l’agent ont produit un commit après approbation explicite de leur relecture indexée, le système doit afficher dans la conversation un résumé donnant accès au diff Git des fichiers sources de ce commit dans le panneau central, en identifiant le commit consulté.

## Critères d'acceptation

### ac1 · Relire un tour modificateur

```gherkin
Étant donné un tour terminé dont le commit approuvé ajoute une ligne dans un artefact
Quand l'utilisateur ouvre le diff depuis le résumé de ce tour
Alors le panneau central identifie ce commit
Et montre la ligne ajoutée dans le fichier source
```

### ac2 · Choisir un commit antérieur

```gherkin
Étant donné deux tours dont les changements ont été relus et approuvés en deux commits distincts
Quand l'utilisateur ouvre le résumé du premier tour
Alors le panneau central montre le diff du premier commit
Et ne le présente pas comme le cumul des deux tours
```

## Sources

- Amendement utilisateur de mission 47 : index relu puis commit approuvé ; fin de workflow distincte pour synchroniser, fusionner et publier [déclaré].
- Choix du 2026-10-29 : `experience#d22`, `design#d15` [document].

## Hors périmètre

- La production des commits suit adr-024 : jamais automatique à la fin du tour ; la consultation historique de commits approuvés reste disponible. Référence du commit indisponible et lecture du diff en échec : sc-014#q1.

## Décisions

- **d1** · 2026-10-29 · Revue indépendante de mission 30, lentille analyste : verdict global bon. Structure correcte, comportement testable, critères décidables, périmètre borné et provenance honnête. La checklist du requirement est satisfaite ; statut proposed conservé.
  - Raison : [document] Deux critères distinguent parent–commit d'un tour et choix d'un commit antérieur ; aucune extension au diff historique sc-006. Cette revue de spécification ne vérifie pas l'exécution des critères.
  - Décidé par : reviewer
- **d2** · 2026-10-29 · Mission47 : le commit consulté est désormais issu d’une approbation explicite de l’index, jamais automatique à la fin du tour. Les deux critères conservent leur objet de lecture d’un commit identifié ; leurs préconditions précisent l’accord préalable. Citations ftr-011/sty-082 consultées et réconciliées ; ancien verdict indépendant conservé, nouveau delta à relire.
  - Raison : Le but utilisateur courant change la production du commit, pas l’accès à ses fichiers sources.
  - Décidé par : analyste, auteur mission 47
- **d3** · 2026-10-29 · Mission53, lentille analyste indépendante : verdict global bon. Structure correcte, comportement testable, critères décidables et périmètre borné ; checklist satisfaite, statut proposed conservé.
  - Raison : Deux critères de consultation de commits approuvés conservent identité et sélection historique. Revue de spécification uniquement ; aucun critère exécuté ni requirement active inventé.
  - Décidé par : reviewer
- **d4** · 2026-11-01 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par coordinateur (sous mandat du product owner ; req-084 ne remplace rien et n'a pas de provenance)
  - Décidé par : coordinateur (sous mandat du product owner ; req-084 ne remplace rien et n'a pas de provenance)
- **d5** · 2026-11-01 · Correction de référence : adr-024 est maintenue, règle regroupée, qui reprend sans changement la production des commits à l'approbation et non à la fin du tour. Aucun comportement, critère ni statut ne change.
  - Raison : Consolidation des ADR autorisée par architecture#d65 ; correction de référence vivante uniquement (mission 73-B).
  - Décidé par : Architect (mandat du product owner)
- **d6** · 2026-11-01 · Correction en place de la liste `adrs` : adr-024 conservée, les ADR cités étant remplacés par les ADR consolidés (architecture#d65). Aucun critère d'acceptation ne change.
  - Raison : Les ADR cités sont passés superseded ; la liste pointe vers ceux qui portent la règle.
  - Décidé par : Architect (mandat du product owner d'agf-studio)
