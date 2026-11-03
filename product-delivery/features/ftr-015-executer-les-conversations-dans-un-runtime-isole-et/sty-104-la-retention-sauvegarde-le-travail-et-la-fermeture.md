---
id: sty-104
type: story
title: "La rétention sauvegarde le travail et la fermeture nettoie seulement les branches autorisées"
status: ready
template_version: 4
requirements: [req-089, req-032]
depends_on: [sty-103, sty-102]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-104 · La rétention sauvegarde le travail et la fermeture nettoie seulement les branches autorisées

## Description

Le runtime suspend puis reprend le travail conservé et clôt explicitement la conversation sans confondre rétention, abandon et nettoyage prouvé.

## Critères d'acceptation

- `req-089#ac2` « Une publication impossible est visible » — sauvegarde et nettoyage incertains.
- `req-032` — rotation et remise des jetons au runtime.

1. **Rétention du pod seulement** (`sty-104#c1`)
   **Étant donné** une conversation non close devenue inactive ou dont la rétention d'exécution est atteinte
   **Quand** son runtime est arrêté
   **Alors** pending-push précède wip au parent prouvé, la suspension reste reprenable et aucune perte n'est masquée par un nettoyage réussi

2. **Rotation sûre** (`sty-104#c2`)
   **Étant donné** un jeton GitLab changé
   **Quand** le runtime le détecte par son empreinte
   **Alors** le CLI est arrêté avant relance de l'auxiliaire, nouvelle génération et sauvegarde précèdent destruction et resume

3. **Fermeture gardée** (`sty-104#c3`)
   **Étant donné** une publication prouvée et lue ou un abandon utilisateur confirmé
   **Quand** close est exécuté
   **Alors** seules les deux refs propres à la conversation sont supprimées avec gardes SHA, jamais main, et l'abandon n'est plus proposé à la reprise

4. **Nettoyage partiel** (`sty-104#c4`)
   **Étant donné** une suppression perd sa réponse ou une ref a changé
   **Quand** le nettoyage est repris
   **Alors** chaque absence est prouvée, une ref recréée est préservée et l'état pending ou unknown reste visible sans retirer une publication déjà prouvée

5. **Première suspension sans approbation** (`sty-104#c5`)
   **Étant donné** une conversation sans commit approuvé ni branche distante, avec du travail non approuvé
   **Quand** sa première suspension sauvegarde le travail
   **Alors** la branche calculée est créée par push gardé du seul HEAD initial existant et prouvée avant le commit wip de ce parent
   **Et** aucun changement non approuvé ne devient un commit de cette branche, la reprise retrouve le travail via wip, et une ref inattendue ou un push inconnu interdit une destruction annoncée sans perte

## Limites

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — save-wip, close, resume et status
- interface conversations (`conversations-v2.json`) — fermeture et reprise
- adr-024, adr-025
- req-053#d3
- sc-010, sc-016

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Suspension, rotation, fermeture gardée et nettoyage partiel ; clarification autorisée c5 exige preuve du HEAD initial seul avant wip, sans commit de travail non approuvé sur la branche de conversation.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-03 · L'affinage de ftr-008 sur cette story, commit 2247294, est annulé : ses critères et ses prérequis redeviennent ceux de ftr-015, y compris l'absence de dépendance à une story de ftr-008. La rotation sur jeton remplacé avec la sonde, le passage de recovering à suspended ou unavailable, la reprise refusée en 409 tant qu'un travail gardé n'est pas poussé et le rattachement de session vont dans sty-118, sty-112 et sty-114 (ftr-008), qui dépendent de cette story ; la route de reprise est celle de sty-103.
  - Raison : Une dépendance de sty-104 à sty-117 (ftr-008) créait un cycle entre features, ftr-008 dépendant de ftr-015 : ftr-015 n'aurait jamais pu être terminée. Une story de ftr-008 peut dépendre d'une story de ftr-015, jamais l'inverse. Correction demandée par l'orchestrateur.
  - Décidé par : exécution headless

## Questions ouvertes

- **q1** · 2026-11-03 · open · Quel critère sty-104 doit-elle ajouter pour le nettoyage d'une conversation fusionnée dont le back end est mort avant la destruction de son pod (ftr-015#d29, limite 7) ? La reprise répond 409 conversation-closed et ne détruit rien : les conteneurs, volumes et réseau du pod, reconnus par les labels de l'instance (adr-025), doivent être retrouvés et supprimés par preuve de ces labels, sans toucher le pod d'une conversation vivante, et l'état pending ou unknown du nettoyage reste visible tant qu'il n'est pas prouvé (sty-104#c4).
  - Posée par : exécution headless
  - Responsable : analyst
  - Bloquante : non
