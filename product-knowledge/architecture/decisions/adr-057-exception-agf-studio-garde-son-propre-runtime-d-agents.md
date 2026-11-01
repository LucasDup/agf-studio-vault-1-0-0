---
id: adr-057
type: adr
title: "Exception : agf-studio garde son propre runtime d'agents et sa propre couche git, en double de ceux d'agf-orchestrator, jusqu'à ce que l'orchestrateur sépare ce runtime"
status: superseded
template_version: 1
kind: exception
supersedes: null
---

# adr-057 · Exception : agf-studio garde son propre runtime d'agents et sa propre couche git, en double de ceux d'agf-orchestrator, jusqu'à ce que l'orchestrateur sépare ce runtime

## Porte sur

cap-super-agent

## Empêche

Une dépendance d'agf-studio à agf-orchestrator (Python, Temporal, workflows sans utilisateur) avant que celui-ci n'ait isolé un runtime réutilisable, ou un refus de livrer tant qu'il ne l'a pas fait.

## Règle

AgentRuntimePort et SpaceRepositoryGitPort (adr-037) sont implémentés dans agf-studio avec le Copilot SDK Java, les conteneurs de session et JGit (adr-046, adr-048), bien que l'umbrella de la factory fasse déjà tourner des agents en conteneur, clone, commette, pousse et fusionne dans agf-orchestrator (ADR D02 et D04 de l'umbrella). La duplication est acceptée et datée : quand agf-orchestrator aura séparé son runtime (images, isolation, enregistrement des runs) de ses workflows, agf-studio le réutilisera et ces deux adapters seront remplacés. Les sessions interactives (réponse au fil de l'eau, utilisateur dans la boucle) restent la raison pour laquelle le runtime d'agf-studio n'est pas un workflow Temporal.

## Pourquoi

Revue du MVP par le coordinateur : la plateforme reconstruisait l'orchestrateur sans le dire. Décision du product owner d'agf-studio [déclaré] (2026-10-20) : « on peut réutiliser le runtime de l'orchestrateur ; j'accepte la duplication de code jusqu'à ce qu'on soit plus mûrs sur le repository de l'orchestrateur, avec une vraie séparation ». Règle de l'umbrella : une exception se lève avec le product owner, pas seule (AGENTS.md, Working rules).

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio

## Portée de l'exception

AgentRuntimePort et SpaceRepositoryGitPort d'agf-studio, et leurs adapters.

## Risque et parades

Deux conceptions d'isolation et deux enregistrements d'usage dans la factory ; une correction de sécurité à porter deux fois.

## À revoir avant le

2027-03-31
