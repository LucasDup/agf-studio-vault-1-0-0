---
id: sty-052
type: story
title: "Un jeton refusé, classique ou vide, et GitHub injoignable, refusent la connexion chacun avec son message"
status: draft
template_version: 4
requirements: [req-058]
depends_on: [sty-047, sty-051]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-052 · Un jeton refusé, classique ou vide, et GitHub injoignable, refusent la connexion chacun avec son message

## Description

Un membre de l'équipe qui colle un mauvais jeton lit pourquoi la connexion est refusée, sans qu'aucun espace s'affiche (`req-058`).

## Critères d'acceptation

- `req-058#ac2` « Un jeton refusé par GitHub »
- `req-058#ac3` « Un jeton classique est refusé »
- `req-058#ac4` « GitHub injoignable, en erreur ou à sa limite de requêtes »
- `req-058#ac9` « Un jeton vide ou entouré d'espaces »

## Limites

- À ne pas modifier : la connexion par un jeton valide (sty-051).
- À ne pas modifier : le jeton collé n'est jamais renvoyé ni journalisé, même quand il est refusé.

## Références

- adr-064 — le classement des réponses de GitHub
- contrat session (`session.yaml`) — création de la session : codes 400, 401 et 503
- `sc-011`, `sc-011#st2`, `sc-011#st3`, `sc-011#st4`, `sc-011#st9`

## Décisions

- **d1** · 2026-10-22 · Verdict global : bon — refus de connexion req-058#ac2, ac3, ac4 et ac9, codes 400, 401 et 503 du contrat et états sc-011#st2, st3, st4 et st9 alignés.
  - Raison : Revue de conception du reviewer de ftr-007.
  - Décidé par : reviewer
