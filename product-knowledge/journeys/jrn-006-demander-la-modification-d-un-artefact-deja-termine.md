---
id: jrn-006
type: journey
title: "Demander la modification d'un artefact déjà terminé"
status: retired
template_version: 3
capabilities: [cap-consultation, cap-demandes-modification, cap-validation, cap-journal-preuve]
---

# jrn-006 · Demander la modification d'un artefact déjà terminé

## Protagoniste et contexte

Un Validateur, ou un Lecteur, des mois après la livraison d'une story : une exigence métier nouvelle remonte et la story, au statut `done`, doit évoluer `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/prd.md`, Journey 6, réécrite le 2026-10-14).
Avant le produit, il aurait ouvert un ticket dans un outil de suivi, et la trace de la décision aurait été dispersée entre le ticket, les commits et un e-mail `[document]` (même source).
Il veut une demande de modification qui reste liée à l'artefact d'origine et suive une validation à quatre yeux, sans rien écrire dans le dépôt Git `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/artifact/ChangeRequestController.java`).

## Objectif

Faire enregistrer et valider la demande de modification, avec un lien vers l'artefact d'origine.
La journey se termine quand la demande est validée et que l'artefact d'origine est redevenu `done`, le développement de la modification se faisant hors du produit.

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements |
|---|---|---|---|
| s1 | Ouvre l'artefact au statut `done` depuis la liste des artefacts du projet. | La page de l'artefact affiche son contenu, ses métadonnées et un bouton « Demander modification ». `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-detail/artifact-detail.component.html`) | cap-consultation, cap-demandes-modification |
| s2 | Clique sur « Demander modification ». | La fenêtre « Demander une modification » s'ouvre avec les champs Titre, Description, Impact et, non modifiable, l'artefact parent. `[observé]` (`bmad-ihm:frontend/src/app/shared/components/change-request-form/change-request-form.component.html`) | cap-demandes-modification |
| s3 | Renseigne le titre et la description, et choisit le niveau d'impact. | Les compteurs de caractères suivent la saisie et « Créer la demande » devient disponible. `[observé]` (même fichier) | cap-demandes-modification |
| **s4** | Clique sur « Créer la demande ». | Le message « Demande de modification créée avec succès » s'affiche avec une action « Voir » ; l'artefact d'origine reste `done`. `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-detail/artifact-detail.component.ts`) | cap-demandes-modification |
| s5 | Ouvre « Changements en cours » du projet par l'icône du rail des projets. | Le tableau liste la demande avec son artefact parent, son auteur, sa date, son impact et son statut. `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/changes-list/changes-list.component.html`) | cap-demandes-modification |
| s6 | Fait valider la demande par deux Validateurs distincts de son auteur, comme dans jrn-002. | La demande suit la validation à quatre yeux ; l'artefact d'origine repasse en revue à la première approbation, puis redevient `done` à la validation complète, et chaque transition entre dans le journal d'approbations. `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/change/ParentChildTransitionSynchronizer.java`) | cap-validation, cap-journal-preuve, cap-demandes-modification |
| s7 | Retourne sur l'artefact d'origine. | Un badge relie l'artefact à sa demande de modification. `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-detail/artifact-detail.component.html`) | cap-demandes-modification, cap-consultation |
| s8 | Une personne de l'équipe développe la modification dans le dépôt Git. | Hors produit : le développement suit le flux habituel du dépôt. `[document]` (Journey 6) | hors produit |

## Moment clé

s4 : la demande existe immédiatement dans le produit, liée à l'artefact d'origine, sans ticket externe ni écriture dans le dépôt Git.

## Variantes et échecs

- **s1 · Le bouton est absent** : l'artefact n'est pas `done`, ou l'utilisateur est Auditeur ou Admin ; aucune demande ne peut être ouverte. Requirements : cap-demandes-modification. `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-detail/artifact-detail.component.ts`)
- **s3 · Champs incomplets** : le titre et la description sont obligatoires, un message de champ s'affiche et « Créer la demande » reste indisponible. Requirements : cap-demandes-modification.
- **s2 à s4 · Annulation** : « Annuler » referme la fenêtre sans créer de demande. Requirements : cap-demandes-modification.
- **s4 · Échec de la création** : le bandeau « Erreur lors de la création » s'affiche avec « Réessayer » et la saisie est conservée. Requirements : cap-demandes-modification.
- **s5 · Aucune demande en cours** : l'écran affiche « Aucun changement en cours ». Requirements : cap-demandes-modification.
- **s6 · Demande rejetée** : la liste des changements connaît le statut `rejected` ; ce qui arrive alors à l'artefact d'origine n'est pas décrit par les sources (question q2). Requirements : cap-validation.

## Points de friction

- L'action « Voir » du message de création dirige vers une adresse `/artifacts/<identifiant>` qui n'existe pas dans les routes de l'application, où l'artefact est sous `/projects/<projet>/artifacts/<identifiant>` `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-detail/artifact-detail.component.ts`, `bmad-ihm:frontend/src/app/app.routes.ts`).

## Questions ouvertes

- **q1** · 2026-10-20 · open · Où l'action « Voir » du message de création doit-elle mener : la page de l'artefact de la demande de modification dans son projet, ou la liste « Changements en cours » ? L'adresse actuelle ne correspond à aucune route de l'application.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q2** · 2026-10-20 · open · Que devient l'artefact d'origine quand la demande de modification est rejetée ? La liste des changements connaît le statut rejected, et la synchronisation parent-enfant ne traite que le passage en revue et l'achèvement.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Aucun autre artefact ne s'appuie encore sur la journey comme référence d'un requirement, ou la raison est enregistrée dans la journey.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
