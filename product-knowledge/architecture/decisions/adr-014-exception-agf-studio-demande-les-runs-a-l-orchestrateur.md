---
id: adr-014
type: adr
title: "Exception : agf-studio demande les runs à l'orchestrateur et ne fait tourner aucun rôle de la factory, mais garde jusqu'au 2027-03-31 son runtime de conversation, en double du sien"
status: accepted
template_version: 1
kind: exception
supersedes: null
accepted_on: 2026-11-01
decided_by: "Architect, avec le product owner d'agf-studio"
review_before: 2027-03-31
---

# adr-014 · Exception : agf-studio demande les runs à l'orchestrateur et ne fait tourner aucun rôle de la factory, mais garde jusqu'au 2027-03-31 son runtime de conversation, en double du sien

## Porte sur

cap-super-agent, cap-administration

## Empêche

Un second orchestrateur ; un écran qui écrit les statuts d'une feature que la factory possède ; une dépendance à agf-orchestrator avant qu'il n'ait isolé un runtime réutilisable, ou un refus de livrer tant qu'il ne l'a pas fait.

## Règle

**Runtime de conversation, en double.** Les conversations tournent dans agf-studio. Le port sortant du runtime d'agents (AgentRuntimePort) et celui de la couche git de l'espace (SpaceRepositoryGitPort) sont implémentés dans agf-studio : le runtime avec le Copilot SDK Java et le pod de session, la couche git avec l'auxiliaire git du pod et le clone de lecture du back end (`adr-024`, `adr-025`), bien que l'orchestrateur fasse déjà tourner des agents en conteneur et git (ADR D02 et D04 de l'umbrella). La duplication est acceptée, datée et limitée à ces deux adapters ; quand l'orchestrateur aura séparé son runtime de ses workflows, agf-studio le réutilisera et les remplacera. Les sessions interactives (utilisateur dans la boucle) sont la raison pour laquelle ce runtime n'est pas un workflow Temporal. Le partage de l'image et du profil de harnais avec le lanceur de la factory est une question ouverte (`architecture#q36`).

**Runs.** [hypothèse] Les rôles de la factory (concepteur, builder, tester, reviewer) ne tournent jamais dans agf-studio. Pour confier une feature `validated` et découpée à des agents, le back end demande à l'orchestrateur de lancer un run, par un port sortant propre (FactoryRunPort), et en relit l'état. Trois choses seulement franchissent la frontière : (1) la demande de lancement (espace, feature, profil d'identifiants, budget) ; (2) les événements ou l'état du run, relayés à l'écran ; (3) ce que la factory écrit dans le vault (décisions, statuts, tags), lu par la commande de la méthode. Pendant un run, le back end n'écrit ni statut ni décision de la feature (les statuts ne changent que par les skills de la méthode, `adr-007`) et ne passe jamais une étape manuelle de la méthode à la place d'une personne : l'orchestrateur attend un signal humain. Le run est crédité à l'utilisateur demandeur, comme les commits d'une conversation (`prd#d30`, `adr-024`) : le back end transmet son identité, l'orchestrateur la porte dans l'enregistrement du run. Le profil d'identifiants (licence de l'utilisateur ou de la factory) n'est pas décidé. La route `runs` reste Reporté (`architecture#q39`).

## Pourquoi

La plateforme reconstruisait l'orchestrateur sans le dire. Le product owner accepte la duplication [déclaré] (2026-10-20) : « jusqu'à ce qu'on soit plus mûrs sur le repository de l'orchestrateur, avec une vraie séparation ». Une exception se lève avec le product owner, pas seule.

La frontière des runs vient de `opp-028` et de `prd#d43` [déclaré] (2026-10-21) ; son choix est une [hypothèse] de l'Architect. [document] (ADR D02 et D04 de l'umbrella) : l'orchestrateur possède workflows, activités git et conteneurs, lanceur et enregistrements de run, et ne passe jamais une étape manuelle. [document] (README d'agf-orchestrator) : aucune API n'existe. L'identité de l'utilisateur dans un run est une [hypothèse] : l'orchestrateur ne connaît que le bot comme committer et l'agent comme auteur, écart à lever avec lui.

Écartés : les rôles de la factory dans les sessions (un second orchestrateur) ; l'écran qui écrit les statuts (deux chemins d'écriture).

## Portée de l'exception

Les deux ports et leurs adapters ; elle ne couvre jamais les rôles de la factory.

## Risque et parades

Deux conceptions d'isolation ; une correction de sécurité à porter deux fois. Parade : deux adapters seulement, datés.

## À revoir avant le

2027-03-31
