---
id: adr-046
type: adr
title: "Chaque session d'agent tourne dans son propre conteneur, avec le seul jeton GitHub de son utilisateur et le seul worktree de sa conversation"
status: superseded
template_version: 1
kind: decision
supersedes: adr-039
---

# adr-046 · Chaque session d'agent tourne dans son propre conteneur, avec le seul jeton GitHub de son utilisateur et le seul worktree de sa conversation

## Porte sur

cap-super-agent

## Empêche

Le shell d'un agent qui lit le jeton GitHub d'un autre utilisateur, la clé de chiffrement du back end ou les fichiers d'une autre conversation.

## Règle

Le back end pilote, par le Copilot SDK Java, un Copilot CLI lancé dans un conteneur dédié à chaque conversation ; ce conteneur ne monte que le worktree de la conversation et ne reçoit que le jeton GitHub de son utilisateur ; il ne reçoit ni la clé de chiffrement, ni un jeton GitLab, ni l'accès à MongoDB ; il est détruit à la fin de la conversation ou à l'expiration de sa rétention. Le confinement ne repose jamais sur les règles de permission du SDK seules, qui ne bornent pas un shell.

## Pourquoi

Revue de l'architecture du 2026-10-20 : tous les Copilot CLI d'un même pod partagent l'utilisateur système, et le SDK n'offre aucun bac à sable par dossier, seulement des points d'accroche par appel d'outil [document] (docs.github.com, Copilot SDK, hooks) ; principe du moindre privilège [document] (ck:7-securite#7-1-architecture-reseau/principe-du-moindre-privilege@49c6674). Choix du product owner d'agf-studio [déclaré] (2026-10-20) : un conteneur par session plutôt qu'un seul utilisateur sur le serveur. Remplace adr-039, qui lançait les processus dans le pod du back end.

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
