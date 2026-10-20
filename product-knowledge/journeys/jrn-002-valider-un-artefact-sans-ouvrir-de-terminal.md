---
id: jrn-002
type: journey
title: "Valider un artefact sans ouvrir de terminal"
status: retired
template_version: 3
capabilities: [cap-acces, cap-consultation, cap-validation, cap-journal-preuve]
---

# jrn-002 · Valider un artefact sans ouvrir de terminal

## Protagoniste et contexte

Un Validateur, rôle métier non technique, dont le groupe de l'annuaire est désigné pour relire un PRD que des agents IA viennent de produire.
L'artefact est en revue dans un projet auquel il a accès ; il n'en est pas l'auteur du commit `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/prd.md`, Journey 2, 2026-10-14).
Il veut lire, commenter et décider sans demander d'extraction à un développeur ni créer de ticket IT `[document]` (même source, Success Criteria).
Il n'est pas notifié : les notifications sont différées, il consulte directement le produit `[document]` (même source, Growth Features).

## Objectif

Enregistrer son approbation, d'un type donné, sur l'artefact.
La journey se termine quand l'approbation figure dans l'historique de l'artefact, et que le statut de validation passe à validé une fois le seuil de la validation à quatre yeux atteint.

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements |
|---|---|---|---|
| s1 | Se connecte par l'annuaire de la banque. | Il arrive sur « Mes artefacts à valider », avec ses projets et le tableau « À valider ». `[observé]` (`bmad-ihm:frontend/src/app/features/dashboard/validator-dashboard/validator-dashboard.component.html`) | cap-acces |
| s2 | Repère l'artefact dans le tableau « À valider » et clique sur « Ouvrir ». | La page de l'artefact s'ouvre. `[observé]` (même fichier) | cap-consultation |
| s3 | Lit le contenu rendu et les métadonnées de l'artefact. | Le contenu est rendu en lecture, avec ses métadonnées à côté et l'historique d'événements. `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-detail/artifact-detail.component.ts`) | cap-consultation |
| s4 | Clique sur « Commenter », écrit son commentaire et clique sur « Publier le commentaire ». | Le message « Commentaire enregistré » s'affiche et le commentaire apparaît en tête de l'historique. `[observé]` (`bmad-ihm:frontend/src/app/shared/components/approval-cta-cluster/approval-cta-cluster.component.ts`) | cap-validation |
| s5 | Clique sur « Approuver » et choisit le type d'approbation : Design, Compliance ou Architecture. | Le sélecteur de type s'ouvre, puis « Approuvé » suivi du type apparaît dès la confirmation. `[observé]` (même fichier) | cap-validation |
| **s6** | Confirme son approbation. | Le message « Approbation enregistrée — entrée tracée journal » s'affiche et l'approbation rejoint l'historique avec son empreinte. `[observé]` (même fichier) | cap-validation, cap-journal-preuve |
| s7 | Revient sur l'artefact après l'approbation d'un second Validateur. | « Approuver » est désactivé avec l'infobulle « Déjà approuvé — le seuil four-eyes requis est atteint pour cette version du document », et l'artefact porte le statut de validation validé. `[observé]` (même fichier ; `bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.html`) | cap-validation |

## Moment clé

s6 : le Validateur a fait son travail de validation dans le produit, et sa décision est tracée dans le journal d'approbations avec son type, sans ticket ni extraction.

## Variantes et échecs

- **s5 · Rejet à la place de l'approbation** : il clique sur « Rejeter », écrit le motif dans la fenêtre « Motif du rejet » et clique sur « Soumettre » ; le message « Rejet enregistré » s'affiche, le statut de l'artefact recule et le motif entre dans l'historique. Requirements : cap-validation, cap-journal-preuve. `[observé]` (`bmad-ihm:frontend/src/app/shared/components/rejection-dialog/rejection-dialog.component.html`)
- **s5 · Annulation** : « Annuler » dans le sélecteur de type, ou dans la fenêtre de rejet, referme la saisie sans rien enregistrer. Requirements : cap-validation.
- **s4, s6 · Échec de la synchronisation avec le dépôt Git** : un bandeau « Commentaire non synchronisé » ou « Approbation non synchronisée » s'affiche avec « Réessayer », et rien n'est tracé tant que l'échec dure ; la saisie du commentaire est conservée. Requirements : cap-validation. `[observé]` (`bmad-ihm:frontend/src/app/shared/components/approval-cta-cluster/approval-cta-cluster.component.html`)
- **s1 · Rien à valider** : le tableau est remplacé par « Vous êtes à jour — aucun artefact n'est actuellement en attente de validation ». Requirements : cap-consultation. `[observé]` (même fichier que s1)
- **s5 · Approbation refusée parce que le Validateur est l'auteur** : voir jrn-003.

## Points de friction

- Le PRD de planification présente le protagoniste à la fois comme PO et comme architecte ; le rôle réel dans le produit est Validateur `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/prd.md`, Journey 2).
- Le statut intermédiaire `partially-approved` annoncé par la planification existe dans le code (`bmad-ihm:frontend/src/app/core/artifact/artifact.model.ts`), mais aucune source ne dit ce que le Validateur voit à l'écran à cet instant `[observé]`.

## Questions ouvertes

- **q1** · 2026-10-20 · open · Qu'est-ce que le Validateur voit à l'écran quand la première approbation est enregistrée mais que le seuil de la validation à quatre yeux n'est pas atteint (statut agrégé partially-approved) ? Les sources n'en donnent que le nom.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Aucun autre artefact ne s'appuie encore sur la journey comme référence d'un requirement, ou la raison est enregistrée dans la journey.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
