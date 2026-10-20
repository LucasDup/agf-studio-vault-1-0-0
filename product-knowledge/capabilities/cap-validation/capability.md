---
id: cap-validation
type: capability
title: Validation à quatre yeux des artefacts
status: retired
template_version: 3
---

# cap-validation · Validation à quatre yeux des artefacts

## Finalité

**Intention :** Un Validateur peut décider de l'état d'un artefact de conception, avec la garantie qu'aucun auteur n'approuve son propre travail, pour que le développement ne démarre que sur un contenu validé.

**Réussite :** L'artefact atteint son statut de validation validé après au moins deux Validateurs distincts de son auteur, et le Système refuse l'auto-approbation avant tout appel Git.

## Utilisateurs servis

- **Validateur** : commente, approuve ou rejette un artefact qu'il n'a pas rédigé, dans le respect de la séparation des tâches.

## Frontière

**Inclut :**

- Commentaires et approbation avec type (Design, Compliance, Architecture).
- Rejet motivé d'un artefact.
- Refus de l'auto-approbation avant tout appel Git, avec réacheminement vers un autre Validateur.
- Avancement de la validation à quatre yeux : statut de validation non validé / validé.
- Badge de statut de validation et filtre sur artefacts validés.
- Retour à non validé si le contenu de l'artefact se modifie dans le dépôt.
- Commentaire miroir posté sur le commit de l'artefact (seule écriture autorisée vers Git).
- Traçabilité des tentatives refusées de l'auto-approbation.

**N'inclut pas :**

- La conservation de la décision et sa preuve : voir `cap-journal-preuve`.
- Les demandes de modification d'un artefact `done` : voir `cap-demandes-modification`.
- Blocage technique du build par le statut de validation : non prévu en v1.

## Provenance

- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ApprovalSoDGuardService.java` `[observé]`
- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/artifact/ArtifactApprovalController.java` `[observé]`
- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ValidationStatusService.java` `[observé]`
- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/git/GitReviewCommentAdapter.java` `[observé]`
- Planification : BMAD PRD, FR20, FR21, FR22, FR24, FR25, FR26, FR54, FR55 (2026-10-14) `[document]`

## Questions ouvertes

- **q2** · 2026-10-20 · open · cap-validation et cap-journal-preuve restent-elles deux capabilities distinctes, ou une seule « gouvernance » ? Séparées parce que la preuve évolue à un autre rythme (chaîne de hash, WORM, rétention) et porte ses propres scénarios d'acceptation.
  - Posée par : exécution headless
  - Responsable : analyste
  - Bloquante : non

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Aucun requirement du dossier n'est `proposed` ou `active`. ; Aucune feature `draft`, `validated`, `ready` ou `in-progress` n'a de requirements dans cette capability. ; Aucun KPI ou aucune opportunity `active` ne nomme encore cette capability comme périmètre ou comme capability touchée ; sinon ils sont d'abord repointés. ; `cap-nfr` ne peut jamais être retirée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
