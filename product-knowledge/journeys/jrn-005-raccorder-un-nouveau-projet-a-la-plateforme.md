---
id: jrn-005
type: journey
title: "Raccorder un nouveau projet à la plateforme"
status: retired
template_version: 3
capabilities: [cap-acces, cap-administration, cap-consultation]
---

# jrn-005 · Raccorder un nouveau projet à la plateforme

## Protagoniste et contexte

Un Admin qui vient de recevoir la demande de raccorder le dépôt Git d'une nouvelle équipe : le projet n'existe pas encore dans le produit `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/prd.md`, Journey 5, 2026-10-14).
Le secret d'accès au dépôt est déjà provisionné dans le coffre de secrets, et les groupes de l'annuaire existent `[document]` (même source).
Son rôle est séparé de ceux des Validateurs, des Auditeurs et des Lecteurs : il configure, il ne lit jamais le contenu des artefacts `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.html`).

## Objectif

Rendre le projet consultable par les bons rôles, sans voir de secret en clair ni modifier un artefact.
La journey se termine quand le projet est onboardé, ses artefacts sont indexés et les rôles sont rattachés aux groupes de l'annuaire.

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements |
|---|---|---|---|
| s1 | Ouvre l'écran « Provisioning » de l'administration. | Les projets déjà onboardés s'affichent avec leur état de synchronisation, et deux actions : « Onboarder un nouveau projet » et « Journal système ». `[observé]` (`bmad-ihm:frontend/src/app/features/admin/provisioning/provisioning.component.html`) | cap-acces, cap-administration |
| s2 | Clique sur « Onboarder un nouveau projet ». | Un assistant en quatre étapes s'ouvre : « Identité projet », « Source Git & credentials Vault », « Mapping rôles ↔ groupes Ping Identity », « Récapitulatif & validation ». `[observé]` (`bmad-ihm:frontend/src/app/features/admin/onboarding-wizard/onboarding-wizard.component.html`) | cap-administration |
| s3 | Renseigne le nom du projet, sa description d'au moins 20 caractères et le sponsor banque. | Le nom est vérifié et refusé s'il est déjà pris par un autre projet. `[observé]` (`bmad-ihm:frontend/src/app/features/admin/onboarding-wizard/steps/project-identity-step/project-identity-step.component.html`) | cap-administration |
| s4 | Saisit l'adresse du dépôt Git, choisit le secret du coffre dans la liste et clique sur « Tester la connexion ». | Le fournisseur Git est reconnu à l'adresse, le secret n'est jamais affiché en clair et le message « Connexion au dépôt vérifiée avec succès » apparaît. `[observé]` (`bmad-ihm:frontend/src/app/features/admin/onboarding-wizard/steps/git-vault-step/git-vault-step.component.html`) | cap-administration |
| s5 | Associe à chaque rôle (Lecteur, Validateur, Auditeur, Admin) les groupes de l'annuaire, puis clique sur « Vérifier les groupes ». | Le message « Tous les groupes ont été vérifiés » apparaît. `[observé]` (`bmad-ihm:frontend/src/app/features/admin/onboarding-wizard/steps/role-mapping-step/role-mapping-step.component.html`) | cap-administration, cap-acces |
| **s6** | Relit le récapitulatif et clique sur « Confirmer l'onboarding ». | Le projet est onboardé : le nombre d'artefacts indexés sur le total s'affiche, avec les éventuels avertissements. `[observé]` (`bmad-ihm:frontend/src/app/features/admin/onboarding-wizard/steps/review-step/review-step.component.html`) | cap-administration, cap-consultation |
| s7 | Prévient l'équipe que son projet est onboardé. | Hors produit. `[document]` (Journey 5) | hors produit |

## Moment clé

s6 : le projet est indexé et ses rôles sont rattachés à l'annuaire, sans que l'Admin ait vu un secret ni touché un artefact.

## Variantes et échecs

- **s3 · Nom déjà utilisé** : le message « Ce nom de projet est déjà utilisé par un autre projet » bloque l'étape jusqu'à un autre nom. Requirements : cap-administration.
- **s4 · Adresse du dépôt invalide** : le message « URL invalide » liste les deux formes acceptées (GitHub et GitLab de la banque). Requirements : cap-administration. `[observé]` (`bmad-ihm:frontend/src/app/features/admin/onboarding-wizard/steps/git-vault-step/git-vault-step.component.html`)
- **s4 · Connexion au dépôt refusée** : un bandeau d'erreur avec « Réessayer » s'affiche et l'étape reste incomplète. Requirements : cap-administration.
- **s5 · Groupe introuvable** : le bandeau « Groupe(s) Ping Identity introuvable(s) » s'affiche avec « Réessayer » et l'étape reste incomplète. Requirements : cap-administration, cap-acces. `[observé]` (`bmad-ihm:frontend/src/app/features/admin/onboarding-wizard/steps/role-mapping-step/role-mapping-step.component.ts`)
- **s2 à s6 · Abandon** : « Annuler » ouvre « Abandonner l'onboarding ? » avec « Aucune donnée ne sera persistée » ; « Abandonner » ramène à « Provisioning », « Continuer le wizard » reprend la saisie. Requirements : cap-administration. `[observé]` (`bmad-ihm:frontend/src/app/features/admin/onboarding-wizard/onboarding-wizard.component.ts`)
- **s6 · Échec de la confirmation** : un bandeau d'erreur avec « Réessayer » s'affiche et le bouton de confirmation reste disponible. Requirements : cap-administration.
- **s6 · Indexation avec avertissements** : le projet est onboardé et le nombre d'avertissements est affiché à côté du total indexé. Requirements : cap-consultation.

## Points de friction

- La planification dit que les Lecteurs sont par défaut tous les employés ; l'assistant demande des groupes pour chacun des quatre rôles, Lecteur compris `[observé]` (`bmad-ihm:frontend/src/app/features/admin/onboarding-wizard/steps/role-mapping-step/role-mapping-step.component.html`).

## Questions ouvertes

- **q1** · 2026-10-20 · open · Le rôle Lecteur est-il rattaché par défaut à tous les employés de la banque, comme le dit le PRD de planification, ou à des groupes saisis par l'Admin, comme le fait l'assistant d'onboarding ? Le code ne montre aucune valeur par défaut.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Aucun autre artefact ne s'appuie encore sur la journey comme référence d'un requirement, ou la raison est enregistrée dans la journey.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
