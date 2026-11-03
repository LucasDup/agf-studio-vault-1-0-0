---
id: sty-122
type: story
title: "Les deux refs d'une conversation dont le back end est mort avant CLOSE sont supprimées par un auxiliaire relancé"
status: draft
template_version: 4
requirements: [req-089]
depends_on: [sty-104]
role: builder
repositories: [agf-studio-back]
---

# sty-122 · Les deux refs d'une conversation dont le back end est mort avant CLOSE sont supprimées par un auxiliaire relancé

## Description

Quand le back end meurt avant d'avoir envoyé CLOSE pour une conversation fusionnée ou abandonnée, un auxiliaire fermé relancé supprime ses deux refs propres, sans quoi le nettoyage reste inconnu pour toujours.

## Critères d'acceptation

- `req-089#ac2` « Une publication impossible est visible » — le nettoyage incertain d'une conversation close reste visible jusqu'à la preuve, puis s'achève.

1. **Un auxiliaire fermé relancé exécute CLOSE** (`sty-122#c1`)
   **Étant donné** une conversation fusionnée ou abandonnée dont le back end est mort avant l'envoi de CLOSE, dont les restes du pod ont été supprimés au démarrage (sty-104#c6) et dont les deux refs propres existent encore
   **Quand** le back end démarre
   **Alors** un auxiliaire fermé est relancé pour cette conversation et exécute CLOSE sur ses deux refs, avec les gardes SHA, jamais sur main
   **Et** cet auxiliaire ne détient aucun autre ordre que CLOSE

2. **Une absence prouvée seulement** (`sty-122#c2`)
   **Étant donné** ce CLOSE relancé, dont la réponse est perdue ou dont une ref a été recréée avec un autre SHA
   **Quand** le nettoyage est repris
   **Alors** le nettoyage de la conversation reste unknown tant que l'absence des deux refs n'est pas prouvée, et devient completed seulement après cette preuve
   **Et** une ref recréée est préservée, sans retirer la publication déjà prouvée

3. **Seules les conversations closes** (`sty-122#c3`)
   **Étant donné** une conversation en cours, une conversation perdue et une conversation d'une autre instance
   **Quand** le back end démarre
   **Alors** aucun auxiliaire n'est relancé pour elles et aucune de leurs refs n'est supprimée

## Limites

- Cette story est obligatoire avant la production : sans elle, une conversation close dont le back end est mort avant CLOSE garde ses deux refs et un nettoyage unknown, sans rien qui puisse les supprimer (sty-104, limite acceptée).
- La conversation perdue n'entre pas ici : sa reprise relève de sty-103.
- Le pod d'une conversation abandonnée n'est pas détruit (sty-104) ; cette story ne le change pas.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — close
- interface conversations (`conversations-v2.json`) — fermeture et état du nettoyage
- sty-104#c3, sty-104#c4, sty-104#c6, sty-104#c7
- adr-024, adr-025

## Décisions

- **d1** · 2026-11-03 · [déclaré] sty-122 est la suite du back end de la limite acceptée de sty-104 (sty-104#d12) : relancer un auxiliaire fermé qui exécute CLOSE pour les conversations dont le back end est mort avant l'envoi de CLOSE, afin que les deux refs de ces conversations soient supprimées et que leur nettoyage puisse s'achever. Elle est obligatoire avant la production. Elle reste draft, en attente d'une revue indépendante. [hypothèse] Les trois critères c1 à c3 sont l'inférence de l'exécution : « auxiliaire fermé » est lu comme un auxiliaire qui ne porte que l'ordre CLOSE ; la conversation abandonnée est incluse, puisque c3 de sty-104 supprime ses refs ; la conversation perdue en est exclue, sa reprise étant celle de sty-103.
  - Raison : [déclaré] Instruction de l'orchestrateur, sur la délégation du product owner du 2026-11-03 : créer cette story en brouillon avec la note « requise avant la production » ; décision de l'exécution autonome, aucun humain ni rôle n'y a participé. [document] sty-104 décision sur la limite (f) et sty-104#c6 : le démarrage supprime les restes du pod mais aucune autre pièce ne peut supprimer les refs. Aucune preuve d'implémentation, aucun statut ni verdict.
  - Décidé par : exécution headless
