---
id: sc-002
type: screen
title: "Accueil du vault"
status: draft
template_version: 2
journeys: [jrn-007, jrn-009, jrn-010]
prototype: null
---

# sc-002 · Accueil du vault

## Rôle

Lire l'aperçu : le nombre d'artefacts par type et par statut, regroupés en cours, prévu et en vigueur, et lister les artefacts d'un statut (`req-030`)
La cible est un récapitulatif de l'état du produit qui incite à reprendre un travail concret, par exemple répondre aux questions ouvertes d'une capability ; une invitation ouvre d'abord l'artefact concerné (`experience#d20`).
Dans ftr-012, l'arbre de sc-017 remplace la liste exhaustive systématique ; les comptes et le filtre de req-030 restent sur l'aperçu et ouvrent la liste filtrée de sc-003 au centre. Les invitations ci-dessous appartiennent à ftr-011, sans faux état « aucune question » dans la tranche navigation.

## Accès depuis

L'espace ouvert par sc-001 ; la navigation commune de sc-017 (`experience#d20`).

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
| Ligne d'un type dans le décompte par type | `vault-home-type-row` |
| Nom d'un type dans sa ligne du décompte | `vault-home-type-name` |
| Compte d'un type pour un statut | `vault-home-type-status-count` |
| Choix d'un statut | `vault-home-status-filter` |
| Liste des artefacts du statut choisi | `vault-home-status-list` |
| Message de vault vide | `vault-home-empty-message` |
| Invitation à reprendre un travail sur un artefact (proposé) | `vault-home-resume-artifact` |

## Interactions

L'invitation à reprendre ouvre l'artefact dans le panneau central selon les règles communes de sc-017, avant l'interaction avec l'agent.
Le nombre de questions résolues ne constitue pas une validation automatique de la capability ; la méthode garde ses conditions de passage au statut active (`experience#d20`).
Pour ftr-011 : au plus trois invitations, une par artefact ; questions bloquantes d'abord, puis les plus anciennes, puis clé d'artefact et identifiant de question. Une invitation affiche titre, clé, question et indication bloquante. Des données indisponibles donnent un état réessayable distinct de « Aucune question ouverte ». Ouvrir une invitation n'envoie rien. Le contrat de ces données reste à établir dans ftr-011.

## Décisions

- **d1** · 2026-10-21 · L'état sc-002#st2 (vault sans artefact) reste sur sc-002 et vaut aussi pour la liste de sc-003 ; le tag [hypothèse] de la migration est retiré.
  - Raison : Il vient d'un état qui nommait sc-002 et sc-003 `[observé]` (experience d'avant la migration, commit 66f9d50). Son texte parle de l'aperçu (« aucun compte ») avant de parler de la liste, et sc-002 porte le message de vault vide de l'aperçu (`vault-home-empty-message`) : l'état se lit juste sur sc-002. Le message de la liste de sc-003 (`artifact-list-empty-message`) est celui de cet état, ce que la ligne écrit maintenant.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d2** · 2026-10-23 · Le décompte par type de ftr-010 ajoute deux éléments testables : la ligne d'un type (`vault-home-type-row`) et son nom (`vault-home-type-name`) ; `vault-home-type-status-count` reste l'identifiant du compte d'un statut dans cette ligne.
  - Raison : Le juge de test de ftr-010 a marqué à clarifier req-068#ac5, req-070#ac1, req-070#ac4, req-072#ac2, req-072#ac3, req-072#ac4 et req-073#ac5, dont les scénarios lisent la ligne et le nom d'un type que le catalogue ne déclarait pas (req-072#ac2 « Le décompte par type, en pastilles »). La ligne est un élément que le nouveau design ajoute (design#cp15), le compte déclaré ne suffit pas à la désigner.
  - Décidé par : UX designer
- **d3** · 2026-10-29 · [déclaré] Les comptes et le filtre restent dans l'aperçu ; la liste filtrée est au centre. Dans ftr-011 seulement, au plus trois invitations, une par artefact, triées bloquantes puis anciennes puis clé/question ; données indisponibles distinctes de zéro question. Ouvrir n'envoie rien.
  - Raison : Mission 01 ; req-082 précise les critères sans modifier req-030.
  - Décidé par : UX et produit, délégation du product owner

## Questions ouvertes
