---
id: req-088
type: requirement
title: Relire les changements indexés et approuver exactement leur commit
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

# req-088 · Relire les changements indexés et approuver exactement leur commit

## Requirement

Quand l’utilisateur approuve une relecture des changements indexés de son évolution, le système doit créer uniquement le commit de cet instantané relu ; sans approbation ou si cet instantané a changé, aucun commit ne doit être créé.

## Critères d'acceptation

### ac1 · Relire avant tout commit

```gherkin
Étant donné un tour qui modifie des fichiers dans la branche de l’évolution
Quand l’utilisateur demande la relecture
Alors il voit le diff Git natif de l’index, fichiers ajoutés, supprimés ou renommés compris
Et aucun commit n’a été produit à la fin du tour
```

### ac2 · Approuver exactement l’instantané

```gherkin
Étant donné un diff indexé complet et inchangé depuis sa relecture
Quand l’utilisateur l’approuve explicitement
Alors un seul commit contient exactement l’arbre relu et son parent attendu sur la branche de l’évolution
Et cette approbation ne fusionne ni ne pousse la branche principale
Et une répétition de la même approbation retourne ce commit sans doublon
```

### ac3 · Refuser une relecture périmée

```gherkin
Étant donné un instantané relu
Quand l’index, le worktree ou le HEAD change avant son approbation
Alors l’accord est refusé sans commit
Et l’utilisateur doit relire le nouvel état avant de l’approuver
```

### ac4 · Ne pas transformer une absence ou erreur en accord

```gherkin
Étant donné un diff sans changement, incomplet ou indisponible
Quand l’utilisateur tente l’approbation
Alors aucun commit vide ni incomplet n’est créé
Et l’absence de changement reste distincte de la limitation ou de l’erreur
```

## Sources

- But utilisateur explicite et amendement de mission 47 du 2026-10-29 [déclaré].

## Hors périmètre

La fin de workflow et sa publication sont distinctes de cette approbation ; la conversation reste utilisable pour de nouveaux tours sur la même branche. Aucun accord ne survit au redémarrage du backend.

## Décisions

- **d1** · 2026-10-29 · Nouveau comportement utilisateur explicite : avant le commit, diff natif de l’index ; accord exact et refus de toute mutation HEAD/index/worktree. Quatre critères à prouver, aucun résultat d’implémentation revendiqué.
  - Raison : Amendement prioritaire de mission47 ; approbation distincte de la fin du workflow.
  - Décidé par : analyste, auteur mission 47
- **d2** · 2026-10-29 · Mission53, lentille analyste indépendante : verdict global bon. Structure correcte, comportement testable, critères décidables et périmètre borné ; checklist satisfaite, statut proposed conservé.
  - Raison : Quatre critères finis : aucun commit avant accord, arbre/parent exacts et répétition, refus HEAD/index/worktree périmé, vide/incomplet/erreur sans faux commit. Revue de spécification uniquement ; aucun critère exécuté ni requirement active inventé.
  - Décidé par : reviewer
- **d3** · 2026-11-01 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par coordinateur (mandat du product owner, 2026-10-31)
  - Décidé par : coordinateur (mandat du product owner, 2026-10-31)
- **d4** · 2026-11-01 · Correction en place de la liste `adrs` : adr-024 devient adr-024, les ADR cités étant remplacés par les ADR consolidés (architecture#d65). Aucun critère d'acceptation ne change.
  - Raison : Les ADR cités sont passés superseded ; la liste pointe vers ceux qui portent la règle.
  - Décidé par : Architect (mandat du product owner d'agf-studio)
