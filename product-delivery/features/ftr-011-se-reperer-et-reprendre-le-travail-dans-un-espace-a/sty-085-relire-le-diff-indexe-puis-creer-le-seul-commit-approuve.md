---
id: sty-085
type: story
title: "Relire le diff indexé puis créer le seul commit approuvé"
status: draft
template_version: 4
requirements: [req-088]
depends_on: [sty-078]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-085 · Relire le diff indexé puis créer le seul commit approuvé

## Description

Permettre de relire l’index natif d’une évolution puis d’approuver son commit exact depuis le panneau de conversation, sans publier.

## Critères d'acceptation

- `req-088#ac1` — Relire avant tout commit.
- `req-088#ac2` — Approuver exactement l’instantané.
- `req-088#ac3` — Refuser une relecture périmée.
- `req-088#ac4` — Ne pas transformer une absence ou erreur en accord.

### c1 · Branche dédiée et continuation

```gherkin
Étant donné une évolution locale ouverte sur feat/test
Quand un commit approuvé est suivi d’un nouveau tour
Alors le nouveau travail reste sur cette branche et demande une nouvelle relecture
Et un autre lancement sur une branche occupée est refusé sans adopter son worktree
```

### c2 · Contrôles effectifs

```gherkin
Étant donné un agent encore écrivain ou un secret dans les changements
Quand une relecture ou approbation est demandée
Alors elle est refusée sans commit ni fuite du secret
Et aucun outil de l’agent ne peut contourner le propriétaire backend des opérations Git
```

## Limites

Six contrôles ; une tranche de comportement complète avant la publication de sty-081. Aucun moteur de propositions en base, aucun SDK fictif, aucun commit par tour. Les preuves incluent une mutation de chaque source de la révision et l’égalité de l’arbre du commit avec l’index relu ; elles restent à produire.

## Références

- adr-082
- sc-010
- sc-014
- ftr-011 — interface evolution-workflow (`evolution-workflow.yaml`), opérations prepareStagedReview, getStagedReview, approveStagedCommit.

## Décisions

- **d1** · 2026-10-29 · Nouvelle tranche bornée de mission47 : relecture Git indexée puis commit exact, six contrôles, sans fusion ni push. L’API ne reçoit aucun chemin/commande/remote libre ; révision périmée refusée. Le worktree/branche initial feat/test est exclusif, puis continuation sur la même branche après approbation.
  - Raison : Le but utilisateur sépare approbation et fin de workflow ; story draft, pas de preuve d’implémentation ni d’acceptation.
  - Décidé par : analyste, auteur mission 47
