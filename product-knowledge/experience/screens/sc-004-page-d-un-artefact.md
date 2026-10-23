---
id: sc-004
type: screen
title: "Page d'un artefact"
status: draft
template_version: 1
journeys: [jrn-007, jrn-008, jrn-009]
prototype: null
---

# sc-004 · Page d'un artefact

## Rôle

Lire le frontmatter en tags et en pastille de statut, le corps rendu et le chemin du fichier source

## Accès depuis

Une ligne de sc-003, un point de sc-005 ou de sc-008, ou son adresse

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Chargement | Message d'état « Chargement… » à la place du corps `[hypothèse]` |
| st2 | Artefact introuvable | Message d'état « Aucun artefact ne correspond à » suivi du titre choisi, avec un retour à la liste ; aucune page vide (`req-016#ac2`) |
| st3 | Propriétés de l'artefact illisibles | Message d'état « Les propriétés de cet artefact sont illisibles. » au-dessus du corps, qui s'affiche quand même (`req-017#ac6`) `[hypothèse]` pour la phrase |
| st4 | Statut sans couleur définie | Pastille de couleur neutre qui écrit le mot du statut (`req-017#ac5`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Titre de l'artefact | `artifact-page-title` |
| Pastille de statut de l'artefact | `artifact-page-status-badge` |
| Ligne de repères sous le titre | `artifact-page-meta` |
| Tag de frontmatter | `artifact-page-tag` |
| Corps rendu | `artifact-page-body` |
| Chemin du fichier source | `artifact-page-source-path` |
| Lien vers l'historique | `artifact-page-history-link` |
| Message d'artefact introuvable | `artifact-page-not-found-message` |
| Message de propriétés illisibles | `artifact-page-frontmatter-unreadable-message` |

## Décisions

- **d1** · 2026-10-23 · La ligne de repères que la page d'un artefact montre sous son titre a un identifiant de test, `artifact-page-meta` ; elle contient la pastille, les tags et le chemin du fichier source, qui gardent chacun le leur (`artifact-page-status-badge`, `artifact-page-tag`, `artifact-page-source-path`).
  - Raison : Le juge de test de ftr-010 a marqué à clarifier req-074#ac1 et req-074#ac2, dont les scénarios trouvent la ligne de repères (req-074#ac1) par un identifiant que le catalogue ne déclarait pas. Les trois identifiants existants désignent ses éléments, pas la ligne elle-même.
  - Décidé par : UX designer
