---
id: jrn-004
type: journey
title: "Retrouver la preuve d'un projet dont le dépôt Git n'est plus accessible"
status: retired
template_version: 3
capabilities: [cap-acces, cap-consultation, cap-journal-preuve, cap-audit]
---

# jrn-004 · Retrouver la preuve d'un projet dont le dépôt Git n'est plus accessible

## Protagoniste et contexte

Un Auditeur, des mois après un premier contrôle, face à un nouveau contrôle sur un projet plus ancien dont l'équipe a réorganisé les dépôts : le dépôt Git source a été supprimé `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/prd.md`, Journey 4, 2026-10-14).
Sans le produit, la preuve de qui a validé quoi n'existerait plus ; il compte sur les instantanés conservés à chaque approbation `[document]` (même source).
Le produit ne connaît que deux états de dépôt, actif ou injoignable : il ne distingue pas un dépôt supprimé d'un dépôt qui ne répond plus `[observé]` (`bmad-ihm:frontend/src/app/shared/components/repo-status-badge/repo-status-badge.component.ts`).

## Objectif

Prouver au contrôleur les validations d'un projet dont la source a disparu, sans que l'absence du dépôt n'affaiblisse la preuve.
La journey se termine quand l'Auditeur a téléchargé l'archive forensique du projet et que celle-ci porte l'avertissement de l'absence du dépôt.

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements |
|---|---|---|---|
| s1 | Se connecte par l'annuaire de la banque. | Le « Cockpit forensique » compte les « Dépôts injoignables » et leur synchronisation en échec. `[observé]` (`bmad-ihm:frontend/src/app/features/dashboard/auditor-dashboard/auditor-dashboard.component.html`) | cap-acces |
| s2 | Repère la tuile du projet et clique dessus. | La tuile du projet porte l'avertissement « Dépôt Git inaccessible » et la liste des artefacts du projet s'ouvre. `[observé]` (`bmad-ihm:frontend/src/app/shared/components/project-tile/project-tile.component.html`) | cap-consultation |
| s3 | Clique sur « En savoir plus » à côté de l'avertissement. | Un texte donne la date de la dernière synchronisation réussie et précise que les artefacts restent consultables via les instantanés. `[observé]` (`bmad-ihm:frontend/src/app/shared/components/repo-status-badge/repo-status-badge.component.ts`) | cap-consultation |
| s4 | Ouvre un artefact du projet. | Le contenu est rendu comme avant, avec son historique d'événements intact, parce qu'il est lu dans le produit et jamais directement dans le dépôt. `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ArtifactContentService.java`) | cap-consultation, cap-journal-preuve |
| s5 | Regarde l'état de chaîne affiché sous l'historique. | L'indicateur dit si la chaîne du journal d'approbations est restée intègre depuis la perte du dépôt. `[observé]` (`bmad-ihm:frontend/src/app/shared/components/audit-trail-panel/audit-trail-panel.component.html`) | cap-journal-preuve |
| **s6** | Clique sur « Exporter pour audit » depuis la liste du projet. | L'archive forensique est téléchargée ; elle contient un avertissement « Dépôt Git source supprimé ou inaccessible » qui précise que les preuves restent vérifiables par les instantanés. `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/audit/BundleAssembler.java`) | cap-audit, cap-journal-preuve |
| s7 | Vérifie l'archive avec des outils standards et la transmet au contrôleur. | Hors produit. `[document]` (Journey 4) | hors produit |

## Moment clé

s6 : l'archive prouve les validations d'un projet alors que sa source n'existe plus, avec un avertissement explicite sur l'absence du dépôt.

## Variantes et échecs

- **s2 · Dépôt actif** : aucun avertissement n'est affiché et l'archive ne porte pas l'avertissement ; la journey se réduit à jrn-001. Requirements : cap-consultation.
- **s5 · Chaîne rompue ou anormale** : l'indicateur signale « Rupture détectée » ou « Anomalie » ; les sources ne disent pas ce que l'Auditeur fait alors. Requirements : cap-journal-preuve.
- **s6 · Limite d'export atteinte ou échec** : un message s'affiche sans archive et l'Auditeur relance l'export plus tard. Requirements : cap-audit.
- **s6 · Annulation** : aucun contrôle ne permet d'annuler un export lancé, comme dans jrn-001. Requirements : cap-audit.

## Points de friction

- La planification parle d'un projet marqué « repo deleted » ; le produit n'affiche que « Dépôt Git inaccessible » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/repo-status-badge/repo-status-badge.component.html`).
- Depuis le cockpit, l'export n'est proposé que si un seul projet est accessible ; avec plusieurs projets, l'Auditeur doit passer par la liste du projet `[observé]` (`bmad-ihm:frontend/src/app/features/dashboard/auditor-dashboard/auditor-dashboard.component.ts`).

## Questions ouvertes

- **q1** · 2026-10-20 · open · Le produit doit-il distinguer un dépôt Git supprimé d'un dépôt injoignable ? La planification parle d'un projet marqué « repo deleted » et d'une date de suppression dans l'avertissement de l'archive ; le code n'a que l'état injoignable et un avertissement sans date.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Aucun autre artefact ne s'appuie encore sur la journey comme référence d'un requirement, ou la raison est enregistrée dans la journey.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
