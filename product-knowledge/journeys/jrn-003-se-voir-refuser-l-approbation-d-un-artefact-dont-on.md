---
id: jrn-003
type: journey
title: "Se voir refuser l'approbation d'un artefact dont on est l'auteur"
status: retired
template_version: 3
capabilities: [cap-consultation, cap-validation, cap-journal-preuve]
---

# jrn-003 · Se voir refuser l'approbation d'un artefact dont on est l'auteur

## Protagoniste et contexte

Un Validateur qui a aussi rédigé l'artefact (il est l'auteur du commit), pressé de débloquer la suite parce qu'un sprint démarre le lendemain `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/prd.md`, Journey 3, 2026-10-14).
L'artefact est en revue et il pense gagner du temps en l'approuvant lui-même `[document]` (même source).
La séparation des tâches lui interdit d'approuver son propre travail, et le produit la fait respecter avant tout appel vers le dépôt Git `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ApprovalSoDGuardService.java`).

## Objectif

Comprendre pourquoi il ne peut pas approuver, et obtenir que l'approbation vienne d'un autre Validateur.
La journey se termine quand le Validateur sait qui doit approuver à sa place et que l'autre Validateur a été sollicité.

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements |
|---|---|---|---|
| s1 | Rouvre l'artefact en revue dont il est l'auteur du commit. | La page de l'artefact affiche « Commenter », « Rejeter » et « Approuver ». `[observé]` (`bmad-ihm:frontend/src/app/shared/components/approval-cta-cluster/approval-cta-cluster.component.html`) | cap-consultation |
| **s2** | Essaie d'utiliser « Approuver ». | « Approuver » est grisé, et son infobulle explique que l'auteur ne peut pas approuver son propre artefact. `[observé]` (même fichier) | cap-validation |
| s3 | Copie l'adresse de l'artefact et la transmet à un autre Validateur. | Hors produit : l'échange se fait dans la messagerie de l'équipe. `[document]` (Journey 3) | hors produit |
| s4 | Revient plus tard sur l'artefact. | L'historique d'événements montre l'approbation donnée par l'autre Validateur. `[document]` (Journey 3) | cap-validation, cap-journal-preuve |

## Moment clé

s2 : le Validateur comprend, par l'explication affichée, que ce refus est un contrôle voulu et non une panne.

## Variantes et échecs

- **s2 · Le serveur refuse l'approbation malgré un bouton actif** : la fenêtre « Approbation refusée — Ségrégation des Devoirs » s'ouvre avec la raison et un « Pourquoi ? ». Le Validateur clique sur « Envoyer à un autre Validateur », choisit un Validateur dans la liste « Envoyer à », puis confirme avec « OK » ; un message confirme que l'artefact est enregistré au nom du Validateur choisi pour approbation. Requirements : cap-validation. `[observé]` (`bmad-ihm:frontend/src/app/shared/components/sod-rejection-banner/sod-rejection-banner.component.html`)
- **s2 · Fermeture de la fenêtre de refus** : « Fermer » ou la touche Échap ferme la fenêtre sans envoyer à personne ; la tentative refusée est tracée. Requirements : cap-validation, cap-journal-preuve. `[observé]` (`bmad-ihm:frontend/src/app/shared/components/sod-rejection-banner/sod-rejection-banner.component.ts`)
- **s2 · Aucun autre Validateur disponible** : la liste est remplacée par « Aucun autre validateur disponible » et rien ne peut être envoyé. Requirements : cap-validation.
- **s2 · Échec de l'envoi à l'autre Validateur** : le bandeau « Re-routage non enregistré » s'affiche avec « Réessayer » ; la sélection est conservée. Requirements : cap-validation.
- **s2 · Annulation de l'envoi** : « Annuler » referme la zone de choix sans rien envoyer. Requirements : cap-validation.

## Points de friction

- La planification décrit un clic sur « Approuver » suivi d'un refus avec bannière rouge ; le code grise le bouton avant tout clic quand l'auteur est connu, et n'affiche la fenêtre de refus que sur un refus du serveur `[observé]` (`bmad-ihm:frontend/src/app/shared/components/approval-cta-cluster/approval-cta-cluster.component.ts`). Dans le cas courant, l'auteur n'a donc aucun bouton « Envoyer à un autre Validateur ».

## Questions ouvertes

- **q1** · 2026-10-20 · open · Comment l'auteur d'un artefact arrive-t-il à la fenêtre de refus et à l'envoi à un autre Validateur, puisque le code grise « Approuver » avant tout clic quand l'auteur est connu ? Le refus du serveur ne semble atteint que si l'interface ne connaît pas l'auteur.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Aucun autre artefact ne s'appuie encore sur la journey comme référence d'un requirement, ou la raison est enregistrée dans la journey.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
