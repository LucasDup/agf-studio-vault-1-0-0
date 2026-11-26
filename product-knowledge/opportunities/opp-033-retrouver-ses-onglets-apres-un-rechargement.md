---
id: opp-033
type: opportunity
title: "Retrouver ses onglets après un rechargement"
status: new
horizon: null
template_version: 1
capabilities:
  - cap-navigation
outcomes: []
---

# opp-033 · Retrouver ses onglets après un rechargement

## Besoin

Un product owner novice qui a ouvert plusieurs artefacts dans des onglets les perd en rechargeant la page `[observé]`.
Il voudrait retrouver son travail de lecture tel qu'il l'a laissé `[hypothèse]`.
Ce n'est pas un défaut : la conservation des onglets est en mémoire dans l'espace courant et un rechargement ne rétablit que l'artefact de l'adresse, par décision (`req-086`, `req-087`, `sc-017`, exclusion de `ftr-012`) `[document]`.
Cette demande ne contredit donc pas le code, elle demande de revenir sur cette limite `[hypothèse]`.
La capability qui porte ce besoin est cap-navigation `[hypothèse]`.
Deux points ne sont pas connus, à demander au product owner d'agf-studio (un type d'artefact `opportunity` ne porte pas de section de questions) :

- si les onglets se retrouvent après un rechargement seulement, ou aussi après une reconnexion ou sur un autre poste ;
- si la limite de `req-087` (aucune restauration au-delà de l'adresse) est levée ou reste, et comment le dire à l'utilisateur.

Voir aussi : opp-022.

## Demandes identifiées

- **2026-10-31** · Product owner novice, agf-studio · revue du premier usage de l'application réelle (`src-014`, § 5) : « Les onglets ouverts disparaissent au rechargement de la page. » `[document]`
