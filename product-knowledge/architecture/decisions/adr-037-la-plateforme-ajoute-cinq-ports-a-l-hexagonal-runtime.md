---
id: adr-037
type: adr
title: "La plateforme ajoute cinq ports à l'hexagonal : runtime d'agents, espace git, secrets, identité, mesure d'usage"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-037 · La plateforme ajoute cinq ports à l'hexagonal : runtime d'agents, espace git, secrets, identité, mesure d'usage

## Porte sur

all

## Empêche

Un appel au Copilot SDK, à git, au chiffrement, à GitHub ou à la base écrit directement dans un service d'application ou un contrôleur, qui lierait le domaine à une technologie.

## Règle

Tout accès externe nouveau passe par un port sortant défini dans le domaine ou l'application : AgentRuntimePort (sessions d'agents, Copilot SDK), SpaceRepositoryGitPort (clone, worktree, commit, fusion), SecretCipherPort (chiffrement des jetons), IdentityPort (connexion GitHub, appartenance à l'organisation et à l'habilitation), UsageEventPort (événements d'usage et conversations) ; chaque port a un seul adapter en production ; adr-013 reste la base du paradigme.

## Pourquoi

Règles non négociables de l'hexagonal de l'entreprise [document] (ck:2-architecture#2-1-architecture-hexagonale-java/regles-non-negociables@336af2a, règle 11 : tout accès à une ressource externe passe par un port) et réorientation en plateforme (prd#d12). Décidé avec le product owner d'agf-studio le 2026-10-20.

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
