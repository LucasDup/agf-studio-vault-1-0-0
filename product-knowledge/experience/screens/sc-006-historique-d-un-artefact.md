---
id: sc-006
type: screen
title: "Historique d'un artefact"
status: draft
template_version: 1
journeys: [jrn-008]
prototype: null
---

# sc-006 · Historique d'un artefact

## Rôle

Lire les modifications avec leur date, leur auteur et leur résumé, et le diff en ligne entre deux versions ; la construction affiche le sujet du commit `[observé]` (agf-studio-front:src/app/artifacts/artifact-history.component.html), qui reste `[hypothèse]` (`experience#q33`)

## Accès depuis

La page d'un artefact (sc-004)

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Aucune modification enregistrée | Message d'état « Aucune modification n'est enregistrée pour cet artefact. », avec un retour à l'artefact (`req-024#ac3`) |
| st2 | Deux versions identiques | La phrase « Aucune différence entre ces deux versions. » (`req-025#ac3`) |
| st3 | Historique illisible | Message d'état sans modification ni diff ; la méthode n'a pas de script pour l'historique d'un fichier (`cap-historique#q1`, `experience#q15`) |
| st4 | Vault qui n'est pas un repository git | Message d'état « Aucun historique n'est disponible pour ce vault. » ; la page de l'artefact reste accessible (`req-024#ac4`) `[hypothèse]` pour la phrase |
| st5 | Une seule version | La phrase « Première version de l'artefact. » (`req-025#ac5`) `[hypothèse]` |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Liste des modifications | `artifact-history-list` |
| Une modification | `artifact-history-entry` |
| Date d'une modification | `artifact-history-entry-date` |
| Auteur d'une modification | `artifact-history-entry-author` |
| Message d'absence de modification | `artifact-history-empty-message` |
| Choix de deux versions | `artifact-history-version-chooser` |
| Message de vault sans repository git | `artifact-history-no-git-message` |
| Message de première version | `artifact-history-first-version-message` |
| Diff en ligne | `artifact-history-diff` |
| Phrase qui date les changements, au-dessus du diff | `artifact-history-diff-heading` |
| Commande Passage suivant | `artifact-history-diff-next` |
| Passage ajouté | `artifact-history-diff-added` |
| Passage retiré | `artifact-history-diff-removed` |
| Changement de statut (groupe des deux pastilles) | `artifact-history-diff-status` |
| Pastille d'un changement de statut | `artifact-history-diff-status-badge` |
| Message d'absence de différence | `artifact-history-no-difference-message` |

## Décisions

- **d2** · 2026-10-23 · La phrase qui date les changements au-dessus du diff a un identifiant de test, `artifact-history-diff-heading`, et la commande « Passage suivant » un autre, `artifact-history-diff-next`.
  - Raison : Le juge de test de ftr-010 a marqué à clarifier req-075#ac1 et req-075#ac4, dont les scénarios trouvent la phrase (req-075#ac1) et la commande (req-075#ac4) par des identifiants que le catalogue ne déclarait pas. Les deux éléments sont ajoutés par le nouveau design du diff (design#cp6). Remplace sc-006#d1, dont la raison citait par erreur design#cp16.
  - Remplace : sc-006#d1
  - Décidé par : UX designer
_1 décision remplacée, voir l'historique._
