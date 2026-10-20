---
id: jrn-001
type: journey
title: "Préparer la preuve d'un contrôle en exportant l'archive forensique"
status: retired
template_version: 3
capabilities: [cap-acces, cap-consultation, cap-journal-preuve, cap-audit]
---

# jrn-001 · Préparer la preuve d'un contrôle en exportant l'archive forensique

## Protagoniste et contexte

Un Auditeur, le jour où un contrôle externe est notifié sur un projet : le contrôleur veut savoir qui a validé le PRD du projet, quand et avec quel commentaire `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/prd.md`, Journey 1, 2026-10-14).
Il a son compte annuaire et le rôle Auditeur ; il ne peut pas être aussi Validateur `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/domain/EffectiveRole.java`).
Il veut produire la preuve lui-même, sans demander d'extraction à l'IT `[document]` (même source).

## Objectif

Remettre au contrôleur une archive forensique signée, que celui-ci peut vérifier sans accès au produit.
La journey part de la connexion de l'Auditeur et se termine quand l'archive est téléchargée et transmise.

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements |
|---|---|---|---|
| s1 | Se connecte par l'annuaire de la banque. | Il arrive sur le « Cockpit forensique » : nombre de projets sous supervision, dépôts injoignables, intégrité de la chaîne. `[observé]` (`bmad-ihm:frontend/src/app/features/dashboard/auditor-dashboard/auditor-dashboard.component.html`) | cap-acces |
| s2 | Clique sur la tuile du projet contrôlé. | La liste des artefacts du projet s'ouvre, avec filtres de statut, de phase et de type. `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.html`) | cap-consultation |
| s3 | Filtre la liste sur les statuts utiles au contrôle et ouvre le PRD. | Le PRD est rendu avec ses métadonnées dans un panneau latéral. `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-detail/artifact-detail.component.ts`) | cap-consultation |
| s4 | Lit le panneau « Historique d'événements » du PRD. | Chaque approbation montre qui, quand, le type d'approbation, le commentaire et l'empreinte de l'entrée. `[observé]` (`bmad-ihm:frontend/src/app/shared/components/audit-trail-panel/audit-trail-panel.component.html`) | cap-consultation, cap-journal-preuve |
| s5 | Regarde l'état de chaîne affiché sous l'historique. | Un indicateur dit si la chaîne est intègre, rompue ou anormale. `[observé]` (même fichier) | cap-journal-preuve |
| **s6** | Clique sur « Exporter pour audit ». | Le bouton passe à « Export en cours… », puis l'archive forensique est téléchargée et un message de confirmation s'affiche. `[observé]` (`bmad-ihm:frontend/src/app/features/dashboard/auditor-dashboard/auditor-dashboard.component.ts`) | cap-audit |
| s7 | Vérifie l'archive signée avec des outils standards, hors du produit. | Hors produit : la vérification se fait dans le terminal de l'Auditeur. `[document]` (Journey 1) | hors produit |
| s8 | Transmet l'archive au contrôleur. | Hors produit. `[document]` (Journey 1) | hors produit |

## Moment clé

s6 : l'Auditeur obtient en quelques secondes une preuve signée qu'un tiers peut vérifier sans accès au produit, au lieu de reconstituer les validations à la main.

## Variantes et échecs

- **s1 · Aucun projet accessible** : le cockpit affiche « Aucun projet accessible — contactez votre Admin BMAD-IHM » et l'Auditeur ne peut rien exporter. Requirements : cap-acces.
- **s2 · Plusieurs projets accessibles** : depuis le cockpit le bouton « Exporter pour audit » est désactivé et son infobulle demande d'ouvrir un projet ; l'export se lance depuis la liste du projet. Requirements : cap-audit. `[observé]` (`bmad-ihm:frontend/src/app/features/dashboard/auditor-dashboard/auditor-dashboard.component.ts`)
- **s6 · Limite d'export atteinte** : le message « Limite d'export atteinte (5/min) — réessayez dans un instant » s'affiche ; l'Auditeur relance l'export un peu plus tard. Requirements : cap-audit.
- **s6 · Échec de l'export ou du téléchargement** : un message d'échec s'affiche, sans archive ; l'Auditeur relance l'export. Requirements : cap-audit.
- **s6 · Annulation** : aucun contrôle ne permet d'annuler un export lancé ; le bouton reste désactivé jusqu'à la fin. `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.html`)
- **s5 · Chaîne rompue ou anormale** : l'indicateur affiche « Rupture détectée » ou « Anomalie » ; ce que l'Auditeur fait ensuite n'est pas décrit par les sources (question q2). Requirements : cap-journal-preuve.

## Questions ouvertes

- **q1** · 2026-10-20 · open · Quelle commande l'Auditeur utilise-t-il pour vérifier l'archive signée hors du produit, et selon quel format est-elle signée ? Le PRD de planification cite un fichier PKIX détaché vérifié avec openssl ; ce format n'a pas été relu dans le code.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q2** · 2026-10-20 · open · Que fait l'Auditeur quand l'indicateur d'état de chaîne affiche « Rupture détectée » ou « Anomalie » avant l'export ? Les sources décrivent seulement le cas où la chaîne est intègre.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Aucun autre artefact ne s'appuie encore sur la journey comme référence d'un requirement, ou la raison est enregistrée dans la journey.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
