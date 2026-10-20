---
id: ftr-003
type: feature
title: Lire la connaissance de son produit
status: draft
template_version: 4
kpis: []
depends_on: []
---

# ftr-003 · Lire la connaissance de son produit

## Pourquoi

Les product owners et les business analysts relisent ce que les agents écrivent : sans une lecture confortable, ils retournent au markdown et au YAML `[déclaré]` (cadrage d'agf-studio, 2026-10-20 ; `prd#d12`).
Les requirements de la lecture sont déjà écrits (`cap-consultation`, `cap-navigation`, `cap-historique`) ; ils parlent encore d'un « vault ouvert », qui est désormais l'espace du trigramme. Cette feature est de la tranche locale (`prd#d32`) : l'espace est déclaré dans la configuration du poste, sans connexion (`req-028`).

## Résultat attendu

Un product owner retrouve un artefact de son espace et le lit avec son frontmatter en tags et en pastilles, son corps rendu, son fichier source et ses liens, sans markdown ni terminal.

## Périmètre

**Dans le périmètre**

- L'aperçu de l'espace par type et par statut, la liste des artefacts, la page d'un artefact (frontmatter, corps rendu assaini, fichier source) (`cap-consultation`).
- Les liens sortants et entrants d'un artefact (`cap-navigation`).
- L'historique d'un artefact avec la date et l'auteur de chaque modification, et le diff en ligne entre deux versions (`cap-historique`, `req-024`, `req-025`).

**Hors périmètre**

- Les graphes local et global et le journal des décisions : tranche partagée (`req-022`, `req-023`, `req-026`, `prd#d32`).
- La connexion : aucune dans la tranche locale (`prd#d32`).
- L'édition d'un artefact : elle passe par une conversation (feature de la discussion avec un agent).

**Contraintes**

- Le vault se lit par les scripts d'agf-method (`adr-018`) ; le corps est assaini avant affichage (`ck:7-securite#7-5-securite-frontend-typescript` · `43cd2ce`).
- Performance et accessibilité : `req-037`, `req-038`.

## Évolutions de contrat

| Contrat | Fichier | Nature |
|---|---|---|
| `vaults` | `vaults.yaml` | compatible |
| `artifact-list` | `artifact-list.yaml` | compatible |
| `artifact` | `artifact.yaml` | compatible |
| `artifact-links` | `artifact-links.yaml` | compatible |
| `artifact-history` | `artifact-history.yaml` | compatible |
| `artifact-diff` | `artifact-diff.yaml` | compatible |

Les fichiers de lecture reprennent ceux écrits pour l'ancienne feature de lecture, supprimée (`prd#d35`) ; `vault-overview` (`req-030`) reste à écrire par l'architecte avant la validation (`architecture#q33`).

## Terminé quand

1. L'aperçu de l'espace montre le nombre d'artefacts par type et par statut (`req-030#ac1`).
2. La liste montre les artefacts classés par type puis par titre, avec leur statut et leur fichier source (`req-015#ac1`, `req-015#ac4`, `req-019#ac1`).
3. La page d'un artefact montre son frontmatter en tags et en pastille de statut, sans YAML (`req-017#ac1`).
4. Un script dans le corps d'un artefact ne s'exécute pas (`req-018#ac4`).
5. La page montre les liens sortants et entrants, un ID absent marqué introuvable (`req-020#ac1`, `req-020#ac3`, `req-021#ac1`).
6. L'historique d'un artefact liste ses modifications avec leur date et leur auteur, et le diff en ligne entre deux versions ne montre aucun signe de git (`req-024#ac1`, `req-025#ac2`).

## Hypothèses

- Les requirements de lecture valent pour un espace comme pour un vault : un espace a un seul vault (`prd#d25`) [hypothèse].

## Décisions

- **d1** · 2026-10-20 · La feature est de la tranche locale, sans dépendance à ftr-001 ; elle ajoute l'historique d'un artefact et le diff en ligne (req-024, req-025) et laisse les graphes et le journal des décisions à la tranche partagée ; ses contrats de lecture reprennent les fichiers écrits pour l'ancienne feature de lecture, supprimée (prd#d35).
  - Raison : Revue du MVP du 2026-10-20 et décisions du product owner d'agf-studio [déclaré] : prd#d32, prd#d33 ; l'historique avec son auteur est la gouvernance simplifiée du cadrage (décision 3).
  - Décidé par : product owner d'agf-studio
