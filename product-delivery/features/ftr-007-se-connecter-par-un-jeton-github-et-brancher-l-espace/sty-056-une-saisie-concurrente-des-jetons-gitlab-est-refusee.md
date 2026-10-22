---
id: sty-056
type: story
title: "Une saisie concurrente des jetons GitLab est refusée et les jetons du premier restent enregistrés"
status: draft
template_version: 4
requirements: [req-043]
depends_on: [sty-049, sty-055]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-056 · Une saisie concurrente des jetons GitLab est refusée et les jetons du premier restent enregistrés

## Description

Un membre dont les jetons GitLab ont changé depuis l'ouverture de l'écran lit un message au lieu d'écraser la saisie d'un autre membre (`req-043`).

## Critères d'acceptation

- `req-043#ac7` « Deux saisies en même temps »

## Limites

- À ne pas modifier : la saisie d'un seul membre, qui s'enregistre comme avant (sty-055).

## Références

- contrat space-gitlab-tokens (`space-gitlab-tokens.yaml`) — `ETag` et `If-Match`, code 412 `tokens-changed`
- `sc-013`, `sc-013#st7`
