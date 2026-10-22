---
id: sty-053
type: story
title: "La session se ferme à la déconnexion, à l'arrêt du back end, après 8 heures ou à un jeton révoqué"
status: draft
template_version: 4
requirements: [req-058]
depends_on: [sty-047, sty-051]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-053 · La session se ferme à la déconnexion, à l'arrêt du back end, après 8 heures ou à un jeton révoqué

## Description

Un membre connecté voit sa session se fermer et revient à l'écran de connexion dès que le jeton ne vaut plus, ou qu'il choisit de partir (`req-058`).

## Critères d'acceptation

- `req-058#ac5` « La déconnexion oublie le jeton »
- `req-058#ac6` « L'arrêt du back end oublie le jeton »
- `req-058#ac7` « Une session a une durée maximale »
- `req-058#ac8` « Un jeton révoqué pendant la session »
- `req-058#ac10` « Une nouvelle connexion remplace la précédente »
- `req-058#ac11` « Une session perdue ramène à la connexion »
- `req-058#ac13` « GitHub injoignable à une revérification »

## Limites

- À ne pas modifier : la connexion par un jeton valide (sty-051) et les refus à la connexion (sty-052).
- À ne pas modifier : les routes de lecture ouvertes connexion éteinte, qui ne vérifient aucune session.

## Références

- adr-064 — la durée de session et la revérification du jeton
- contrat session (`session.yaml`) — suppression de la session, codes `session-required` et `session-expired`
- `sc-011`, `sc-011#st7`, `sc-011#st8`, `sc-011#st11`
- ftr-007#d6 — le délai de revérification de 15 minutes et la durée de 8 heures sont des hypothèses

## Décisions

- **d1** · 2026-10-22 · Verdict global : passable — sept critères de req-058 cités, sc-011#st7, st8 et st11 alignés ; réserve moyenne : la revérification ferme la session sur « toute autre réponse que 200 » (session.yaml), ce qui inclut une limite de GitHub (403 ou 429) que req-058#ac4 classe comme injoignable, à trancher avant le code de req-058#ac13 ; réserve faible : la référence ftr-007#d6 ne porte pas les hypothèses de 15 minutes et de 8 heures, qui sont dans « Hypothèses » de ftr-007.
  - Raison : Revue de conception du reviewer de ftr-007.
  - Décidé par : reviewer
