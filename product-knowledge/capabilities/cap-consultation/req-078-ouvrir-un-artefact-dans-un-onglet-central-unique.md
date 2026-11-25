---
id: req-078
type: requirement
title: Ouvrir un artefact dans un onglet central unique
status: active
template_version: 1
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

Quand l'utilisateur ouvre un artefact depuis l'arbre, un résultat de recherche, un lien de conversation ou une invitation de l'aperçu, le système doit afficher cet artefact dans le panneau central rendu visible, en sélectionnant son onglet existant ou en créant un seul onglet pour cet artefact, à la section ciblée si le lien en désigne une ; un lien de conversation ouvre son propre onglet « · conversation », celui de la version du worktree de la conversation.
Si l'artefact n'existe plus, alors le système doit indiquer qu'il est introuvable sans afficher une page vide.

## Critères d'acceptation

### ac1 · Même ouverture depuis l'arbre, la recherche et l'aperçu ; onglet propre au lien de conversation

```gherkin
Étant donné un artefact présent dans l'arbre, la recherche, une invitation de l'aperçu et un lien de conversation
Quand l'utilisateur l'ouvre successivement par l'arbre, la recherche et l'invitation de l'aperçu
Alors le même artefact est sélectionné dans le panneau central à chaque ouverture
Et un seul onglet de cet artefact existe
Et le lien de la conversation ouvre, lui, un onglet distinct libellé « · conversation », qui montre l'artefact tel qu'il est dans le worktree de cette conversation
Et ouvrir de nouveau ce lien depuis la même conversation sélectionne cet onglet sans en créer un autre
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
  - Raison : [document] Ouverture depuis quatre accès, onglet canonique, cible qN, introuvable et document vivant : cinq critères observables ; source worktree et retour à main précisés par adr-021, sans changement implicite de contexte. Cette revue de spécification ne vérifie pas l'exécution des critères.
  - Décidé par : reviewer
- **d2** · 2026-11-01 · ac1 amendé (option A) : un seul onglet par artefact pour l'arbre, la recherche et l'invitation de l'aperçu ; le lien de conversation ouvre un onglet distinct « · conversation » (clé conversationId::key) qui montre l'artefact tel qu'il est dans le worktree de la conversation, et le rouvrir depuis la même conversation le sélectionne. La phrase de l'exigence suit. Le livré fait déjà cela (workspace.component.ts, conversation-path.spec.ts, sty-080#d8). Approuvé par le product owner le 2026-11-01 [déclaré].
  - Raison : ac1 imposait un seul onglet par artefact, ce qui contredisait l'onglet de conversation livré et testé.
  - Décidé par : analyst
- **d3** · 2026-11-01 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par analyst (mandat du product owner)
  - Décidé par : analyst (mandat du product owner)
