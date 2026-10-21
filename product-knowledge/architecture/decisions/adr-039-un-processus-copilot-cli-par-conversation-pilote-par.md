---
id: adr-039
type: adr
title: "Un processus Copilot CLI par conversation, piloté par le Copilot SDK Java dans le pod du back end"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-039 · Un processus Copilot CLI par conversation, piloté par le Copilot SDK Java dans le pod du back end

## Porte sur

cap-super-agent

## Empêche

Des conversations qui partagent un processus d'agent, et donc un jeton GitHub ou un worktree, entre deux utilisateurs.

## Règle

Chaque conversation ouvre sa propre session du Copilot SDK Java, avec le jeton GitHub de son utilisateur et le worktree de sa conversation comme dossier de travail ; la session ne reçoit aucun jeton d'un autre utilisateur ni d'un autre espace ; au MVP, les processus tournent dans le pod du back end. Alternative notée pour plus tard : des pods dédiés aux agents, plus isolés mais plus lourds.

## Pourquoi

Le Copilot SDK est en disponibilité générale depuis le 2026-06-02 et existe en Java (Maven, Gradle) [document] (github.blog, changelog du 2026-06-02) ; un client par utilisateur est le modèle recommandé par GitHub [document] (docs.github.com, Copilot SDK, GitHub OAuth) ; harnais réutilisé (prd#d13). Le chargement des agents et des skills d'agf-method reste à prouver (architecture#q24). Décidé avec le product owner d'agf-studio le 2026-10-20.

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
