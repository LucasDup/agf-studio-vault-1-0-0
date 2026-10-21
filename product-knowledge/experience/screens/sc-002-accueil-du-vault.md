---
id: sc-002
type: screen
title: "Accueil du vault"
status: draft
template_version: 1
journeys: [jrn-007, jrn-009, jrn-010]
prototype: null
---

# sc-002 · Accueil du vault

## Rôle

Lire l'aperçu : le nombre d'artefacts par type et par statut, regroupés en cours, prévu et en vigueur, et lister les artefacts d'un statut (`req-030`)

## Accès depuis

L'espace ouvert par sc-001 ; la navigation du vault `[hypothèse]`

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Chargement | Message d'état « Chargement… » à la place de l'aperçu `[hypothèse]` |
| st2 | Vault sans artefact | Message d'état « Ce vault ne contient aucun artefact. » ; aucun compte, et la liste n'a rien à montrer (`req-015#ac3`, `req-030#ac3`) (vaut aussi pour la liste de sc-003) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Aperçu du vault | `vault-home-overview` |
| Tuile d'indicateur d'un groupe de statuts | `vault-home-count-tile` |
| Compte d'un type pour un statut | `vault-home-type-status-count` |
| Choix d'un statut | `vault-home-status-filter` |
| Liste des artefacts du statut choisi | `vault-home-status-list` |
| Message de vault vide | `vault-home-empty-message` |

## Décisions

- **d1** · 2026-10-21 · L'état sc-002#st2 (vault sans artefact) reste sur sc-002 et vaut aussi pour la liste de sc-003 ; le tag [hypothèse] de la migration est retiré.
  - Raison : Il vient d'un état qui nommait sc-002 et sc-003 `[observé]` (experience d'avant la migration, commit 66f9d50). Son texte parle de l'aperçu (« aucun compte ») avant de parler de la liste, et sc-002 porte le message de vault vide de l'aperçu (`vault-home-empty-message`) : l'état se lit juste sur sc-002. Le message de la liste de sc-003 (`artifact-list-empty-message`) est celui de cet état, ce que la ligne écrit maintenant.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
