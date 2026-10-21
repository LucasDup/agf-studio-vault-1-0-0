---
id: sc-001
type: screen
title: "Ouverture de l'espace"
status: draft
template_version: 1
journeys: [jrn-011, jrn-012]
prototype: null
---

# sc-001 · Ouverture de l'espace

## Rôle

Tranche locale : ouvrir l'espace déclaré dans la configuration du poste et montrer son aperçu (sc-002), ou dire quel espace ne s'ouvre pas, sans afficher un artefact d'un autre espace (`req-028#ac2` à `req-028#ac5`) `[document]`. Tranche partagée : choisir l'espace à ouvrir parmi ceux des trigrammes pour lesquels l'utilisateur a l'habilitation agf-studio (`prd#d28`) ; ce choix entre plusieurs espaces n'existe pas dans la tranche locale (`prd#d32`)

## Accès depuis

L'ouverture de l'application (tranche locale) ; la connexion (sc-011) (tranche partagée)

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Chargement de l'espace déclaré | Message d'état « Chargement… » à la place de l'aperçu `[hypothèse]` |
| st2 | Aucun espace déclaré | Message d'état « Aucun espace n'est déclaré. » `[hypothèse]` ; aucun requirement ne le décrit (`experience#q15`) |
| st3 | L'espace déclaré ne s'ouvre pas | Message d'état qui nomme l'espace et dit pourquoi : dossier introuvable, dossier qui n'est pas un vault, ou liste des artefacts illisible ou plus longue que 10 s (délai que le requirement marque `[hypothèse]`) ; aucun artefact d'un autre espace, et la page n'est pas vide (`req-028#ac3`, `req-028#ac4`, `req-028#ac5`) `[document]`. Dans la tranche partagée, les autres espaces restent proposés |
| st4 | Lecture en échec, hors cas ci-dessus | Non décrit par les sources (`experience#q15`) (écrans d'origine : sc-001, sc-002, sc-003, sc-004, sc-005, sc-006, sc-007, sc-008, sc-009) [hypothèse] |
| st5 | Aucune habilitation | Message d'état qui dit que l'utilisateur n'a accès à aucun espace et qu'il faut demander l'habilitation agf-studio de son trigramme (`prd#d28`) `[hypothèse]` pour la phrase |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Liste des vaults configurés (tranche partagée) | `vault-picker-list` |
| Un vault de la liste (tranche partagée) | `vault-picker-item` |
| Message d'un vault qui ne s'ouvre pas (tranche partagée) | `vault-picker-error-message` |
| Liste des espaces (tranche partagée) | `space-picker-list` |
| Un espace de la liste (tranche partagée) | `space-picker-item` |
| Message sans habilitation (tranche partagée) | `space-picker-no-access-message` |
