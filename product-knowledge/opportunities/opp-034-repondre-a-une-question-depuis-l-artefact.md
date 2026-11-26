---
id: opp-034
type: opportunity
title: "Répondre à une question depuis l'artefact"
status: new
horizon: null
template_version: 1
capabilities:
  - cap-super-agent
outcomes: []
---

# opp-034 · Répondre à une question depuis l'artefact

## Besoin

Un product owner novice qui ouvre une question depuis l'accueil voit qui l'a posée, qui en est responsable et si elle bloque, mais aucun bouton « Répondre », et rien ne lui dit que la réponse passe par la conversation `[observé]`.
Il voudrait pouvoir répondre depuis la question même, la conversation s'ouvrant avec la question déjà citée `[hypothèse]`.
Les décisions en vigueur font de l'accueil une invitation à reprendre le travail et d'« ouvrir la question » le premier pas, la réponse venant ensuite de l'interaction avec le super agent (`experience#d20`, `req-082`) `[document]` ; le geste qui relie les deux n'est écrit nulle part `[hypothèse]`.
La capability qui porte ce besoin est cap-super-agent `[hypothèse]`.
Ce besoin se distingue d'opp-019 : opp-019 demande de discuter à côté d'un artefact en général, celui-ci une action sur une question précise, avec son contexte cité `[hypothèse]`.
Trois points ne sont pas connus, à demander au product owner d'agf-studio (un type d'artefact `opportunity` ne porte pas de section de questions) :

- si le product owner répond lui-même dans la conversation ou si le geste prépare seulement un brouillon cité ;
- ce que le bouton devient quand la conversation est indisponible (opp-031) ;
- si le geste vaut pour toute question ouverte ou seulement pour celles dont le product owner est responsable.

Voir aussi : opp-019, opp-031.

## Demandes identifiées

- **2026-10-31** · Product owner novice, agf-studio · revue du premier usage de l'application réelle (`src-014`, § 4 et § 6.4) : « la carte de la question montre qui l'a posée, le responsable et si elle bloque, mais aucun bouton "Répondre" » ; proposition : un « Répondre » qui ouvre la conversation avec la question déjà citée. `[document]`
