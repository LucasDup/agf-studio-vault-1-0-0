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

Tranche locale (`prd#d41`) : ouvrir l'espace déclaré dans la configuration du poste et montrer son aperçu (sc-002), ou dire quel espace ne s'ouvre pas, sans afficher un artefact d'un autre espace (`req-028#ac2` à `req-028#ac5`) `[document]` ; connexion éteinte, dès l'ouverture de l'application (`req-058#ac12`) ; connexion allumée, après la connexion par un jeton GitHub collé (sc-011#st6, `req-058`), l'espace du trigramme démo, ouvert seulement si le compte est dans la liste que la configuration du poste lui donne (`adr-064`, `adr-065`, `req-042`).
Tranche partagée : choisir l'espace à ouvrir parmi ceux des trigrammes pour lesquels l'utilisateur a l'habilitation agf-studio (`prd#d28`) ; ce choix entre plusieurs espaces n'existe pas dans la tranche locale (`prd#d41`)

## Accès depuis

L'ouverture de l'application (tranche locale, connexion éteinte) ; la connexion (sc-011) (tranche locale connexion allumée, tranche partagée)

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Chargement de l'espace déclaré | Message d'état « Chargement… » à la place de l'aperçu `[hypothèse]` |
| st2 | Aucun espace déclaré | Message d'état « Aucun espace n'est déclaré. » `[hypothèse]` ; aucun requirement ne le décrit (`experience#q15`) |
| st3 | L'espace déclaré ne s'ouvre pas | Message d'état qui nomme l'espace et dit pourquoi : dossier introuvable, dossier qui n'est pas un vault, ou liste des artefacts illisible ou plus longue que 10 s (délai que le requirement marque `[hypothèse]`) ; aucun artefact d'un autre espace, et la page n'est pas vide (`req-028#ac3`, `req-028#ac4`, `req-028#ac5`) `[document]`. Dans la tranche partagée, les autres espaces restent proposés |
| st4 | Lecture en échec, hors cas ci-dessus | Non décrit par les sources (`experience#q15`) (vaut pour les écrans sc-001 à sc-009) |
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

## Décisions

- **d1** · 2026-10-21 · L'état sc-001#st4 (lecture en échec hors des cas décrits) reste sur sc-001 et vaut pour les écrans sc-001 à sc-009 ; le tag [hypothèse] de la migration est retiré.
  - Raison : Il vient d'un état qui nommait les écrans 1 à 9 `[observé]` (experience d'avant la migration, commit 66f9d50). sc-001 est l'écran par lequel la lecture commence, et experience#q15 reste la question qui dit que ce comportement n'est décrit par aucune source : l'état se lit juste à cet endroit, et la ligne dit à quels écrans il s'applique. Le déplacer sur un autre écran n'aurait rien précisé.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)

## Questions ouvertes

- **q1** · 2026-10-22 · open · Que dit sc-001#st4, la lecture en échec hors des cas de sc-001#st3 ? sty-021 (une session d'agent qui ne s'ouvre pas, dite dans la conversation) et sty-038 (req-028#ac3 à ac5, réponses 404, 422 et 503 d'adr-043) le citent sans en fixer la phrase ni la sortie, et experience#q15 reste ouverte. Proposition : un message d'état qui nomme l'espace et dit que sa lecture a échoué, avec « Réessayer » [hypothèse].
  - Posée par : UX designer (agf-ux, séance du product owner d'agf-studio)
  - Responsable : product owner d'agf-studio
  - Bloquante : non
