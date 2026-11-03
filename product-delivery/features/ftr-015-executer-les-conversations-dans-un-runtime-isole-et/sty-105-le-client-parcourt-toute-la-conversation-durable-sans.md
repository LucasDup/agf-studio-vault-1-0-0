---
id: sty-105
type: story
title: "Le client parcourt toute la conversation durable sans utiliser les actions éphémères"
status: ready
template_version: 4
requirements: [req-089]
depends_on: [sty-099, sty-100, sty-101, sty-102, sty-103, sty-104]
role: builder
repositories: [agf-studio-front]
---

# sty-105 · Le client parcourt toute la conversation durable sans utiliser les actions éphémères

## Description

Le navigateur choisit explicitement la famille durable et conserve tous ses parcours, brouillons et états de publication sans repli vers la marche éphémère.

## Critères d'acceptation

- `req-089#ac2` « Une publication impossible est visible » — restitution cliente de tous les états durables.

1. **Tous les parcours migrés** (`sty-105#c1`)
   **Étant donné** le profil complet annoncé prêt
   **Quand** l'utilisateur liste, reprend, change de contexte, écrit, interrompt, relit, approuve, confirme et ferme
   **Alors** tous les appels de cette conversation utilisent v2, les états durables et leurs liens autorisés

2. **Brouillons et reconnexion** (`sty-105#c2`)
   **Étant donné** des brouillons distincts par espace, artefact et type
   **Quand** le contexte change puis revient et le flux se reconnecte
   **Alors** le texte exact est restauré sans envoi automatique, le snapshot/cursor évite perte et doublons, et un refus conserve le brouillon courant

3. **Absence de repli** (`sty-105#c3`)
   **Étant donné** une panne ou un refus v2
   **Quand** le navigateur récupère l'état
   **Alors** il ne crée ni conversation ni commit via v1 ; pending-push, unknown, perte et nettoyage en attente restent distincts

4. **Profils et petits écrans** (`sty-105#c4`)
   **Étant donné** les modes lecture, éphémère et complet
   **Quand** les parcours sont vérifiés en vues étroite et large
   **Alors** la découverte ne les mélange pas, les contrôles d'accès restent efficaces et le mode éphémère conserve ses comportements livrés

## Limites

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- interface conversations (`conversations-v2.json`) — famille complète et découverte
- ftr-015#d1
- req-080 — conservation des brouillons par contexte
- sc-010, sc-016
- agf-studio-front:src/app/conversation/side-chat.component.ts — parcours existants à préserver

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Migration de tous les parcours v2, absence de repli v1, restauration exacte des brouillons y compris type et reconnexion ; régression profils et petits écrans.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Questions ouvertes

- **q1** · 2026-11-03 · open · Quels critères sty-105 doit-elle ajouter pour la reprise après panne livrée par sty-103 (ftr-015#d27 à d29) ? Le client doit (1) retrouver ses conversations avec une session neuve après un redémarrage : la liste du back end ne rend que les conversations liées à la session courante, ce qui demande un changement du back end que sty-105, dont le champ repositories ne cite que agf-studio-front, ne porte pas, donc ajouter agf-studio-back à sty-105 ou couper une story back qui la précède ; (2) appeler POST resumptions avec la révision relue et un requestId neuf à chaque tentative, suivre l'Operation jusqu'à un état terminal et montrer la phase awaiting-lease-expiry comme une attente et non comme une erreur ; (3) distinguer 409 conversation-closed, revision-outdated (relire puis redemander) et runtime-running (relire), 410 work-lost, la perte partielle (Operation lost de cause work-lost, la conversation continue et l'approbation perdue est dite) et la perte de la conversation ; (4) dire à l'utilisateur, avant qu'il écrive, que le Super agent repart sans le contexte du fournisseur après toute reprise qui relance un CLI (ftr-015#d28), distinct d'une continuation de sty-107 ; (5) ne jamais retomber sur v1. Les sources sont conversations-v2-resolution-v1.json, x-contract-rules.recovery.
  - Posée par : exécution headless
  - Responsable : analyst
  - Bloquante : non
