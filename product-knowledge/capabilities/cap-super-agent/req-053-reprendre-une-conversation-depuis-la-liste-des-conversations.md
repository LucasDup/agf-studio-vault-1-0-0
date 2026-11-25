---
id: req-053
type: requirement
title: Reprendre une conversation depuis la liste des conversations
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-002, ftr-014]
replaces: null
adrs:
  - adr-024
---

# req-053 · Reprendre une conversation depuis la liste des conversations

## Requirement

Le système doit lister les conversations autorisées de l'utilisateur dans l'espace avec leur état et lui permettre de reprendre une conversation non close dont l'exécution est suspendue, avec ses messages et son travail conservé.
Quand l'utilisateur abandonne explicitement une conversation après confirmation, le système doit la clore sans rien fusionner et sans permettre sa reprise.
Si le travail nécessaire à une reprise est définitivement perdu, alors le système doit signaler la perte sans créer une conversation vide de remplacement.
Si l'inactivité ou la rétention d'exécution est atteinte, alors le système doit suspendre l'exécution et conserver la possibilité de reprise du travail sauvegardé, sans présenter cette suspension comme un abandon volontaire.

## Critères d'acceptation

### ac1 · La liste montre l'état de chaque conversation

```gherkin
Étant donné un utilisateur de l'espace « ABC » avec trois conversations : une en cours, une suspendue, une abandonnée explicitement
Quand il affiche la liste de ses conversations
Alors les trois conversations sont listées
Et chacune distingue son état de conversation et son exécution suspendue éventuelle
Et aucune conversation d'un espace non autorisé n'est exposée
```

### ac2 · Reprendre une conversation suspendue

```gherkin
Étant donné une conversation non close dont l'exécution est suspendue, avec des changements proposés sauvegardés
Quand l'utilisateur la reprend depuis la liste
Alors la conversation s'ouvre avec ses messages et ses changements proposés
Et l'utilisateur peut y écrire ou cliquer « OK »
```

### ac3 · Travail nécessaire à la reprise perdu

```gherkin
Étant donné une conversation non close dont le travail nécessaire à la reprise est définitivement perdu
Quand l'utilisateur tente de la reprendre
Alors le système indique la perte et l'impossibilité de reprise
Et il ne présente pas une conversation vide comme le travail retrouvé
Et aucun de ses changements n'est fusionné
```

### ac4 · Abandonner explicitement une conversation

```gherkin
Étant donné une conversation en attente de « OK », avec des changements proposés
Quand l'utilisateur confirme son abandon explicite après avoir été informé de l'absence de reprise
Alors la conversation est listée abandonnée
Et aucun de ses changements n'est fusionné dans la branche principale du vault
Et l'utilisateur ne peut pas la reprendre
```

### ac5 · Suspension après inactivité sans abandon

```gherkin
Étant donné une conversation non close avec du travail sauvegardé, sans activité au-delà du délai configuré
Quand l'exécution est arrêtée pour inactivité ou rétention
Alors la liste montre une exécution suspendue et propose sa reprise
Et aucun de ses changements n'est fusionné dans la branche principale du vault
```

## Sources

- adr-024 et adr-025 acceptées le 2026-11-01 [document] distinguent la durée du pod de celle de la conversation et suppriment les branches après clôture explicite ; elles remplacent pour la cible les décisions de rétention du 2026-10-21 citées dans les anciennes revues. La v1 éphémère livrée reste inchangée ; la cible est portée par ftr-014 sur le runtime ftr-015.

## Décisions

- **d1** · 2026-10-23 · Constat de la revue de spécification de ftr-002 (élevé) : « aucune story ne produit une conversation abandonnée, ni par abandon explicite (req-053#ac4, non cité) ni après la rétention d'inactivité (ftr-002#d14) ». Ajout de req-053#ac5, passage à abandonnée après la rétention d'inactivité, et de la phrase EARS qui le porte. req-053#ac4 existe déjà et reste inchangé ; sa citation par une story relève de sty-028, hors de cette correction.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d26), exécution headless par le rôle analyst, le 2026-10-23.
  - Décidé par : analyst
- **d2** · 2026-10-23 · Verdict global : excellent — seconde passe de la revue de spécification de ftr-002 : req-053#ac5 et sa phrase EARS portent le passage à abandonnée après la rétention d'inactivité (ftr-002#d14), et req-053#ac4 et req-053#ac5 sont cités par sty-028. Un constat moyen : le point de départ de la rétention de 7 jours n'est pas dit (dernière activité ou passage à abandonnée) ; compté depuis la dernière activité, une conversation passée abandonnée par req-053#ac5 serait déjà échue et ne pourrait jamais être reprise par req-053#ac2, alors que conversations.yaml fait partir keptUntil de l'abandon. Correction : dire dans req-053 que la rétention d'une conversation abandonnée court à partir de son passage à abandonnée.
  - Raison : Revue de spécification de l'usine, seconde passe après la correction, exécution headless par le rôle reviewer, le 2026-10-23 (lentilles critique et cas limites).
  - Décidé par : reviewer
- **d3** · 2026-11-01 · Les critères proposés req-053#ac1 à ac5 sont réconciliés avec les décisions acceptées plus récentes adr-024/025 : suspension reprenable distincte de l’abandon explicite définitif, perte explicite sans conversation vide et rétention de pod distincte de la conversation. Les identifiants des critères et les décisions historiques sont conservés.
  - Raison : Constat indépendant ftr-015 : les choix du 2026-11-01 contredisent la reprise après abandon décrite le 2026-10-21. Requirement encore proposed, correction autorisée par l’orchestrateur via agf-capability ; aucune modification de la v1 livrée ni affirmation de livraison cible.
  - Décidé par : reviewer
