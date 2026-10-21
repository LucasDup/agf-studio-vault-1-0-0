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
| Tag de frontmatter | `artifact-page-tag` |
| Corps rendu | `artifact-page-body` |
| Chemin du fichier source | `artifact-page-source-path` |
| Lien vers l'historique | `artifact-page-history-link` |
| Message d'artefact introuvable | `artifact-page-not-found-message` |
| Message de propriétés illisibles | `artifact-page-frontmatter-unreadable-message` |
