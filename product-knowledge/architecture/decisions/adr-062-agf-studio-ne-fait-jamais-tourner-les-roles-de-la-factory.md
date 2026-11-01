---
id: adr-062
type: adr
title: "agf-studio ne fait jamais tourner les rôles de la factory : il demande à l'orchestrateur de lancer un run pour une feature de l'espace et en relit l'état"
status: superseded
template_version: 1
kind: decision
supersedes: adr-061
---

# adr-062 · agf-studio ne fait jamais tourner les rôles de la factory : il demande à l'orchestrateur de lancer un run pour une feature de l'espace et en relit l'état

## Porte sur

cap-super-agent, cap-administration

## Empêche

Un second orchestrateur dans agf-studio (sessions de conception ou de construction enchaînées par son propre code), ou un écran d'agf-studio qui écrit les statuts d'une feature que la factory possède, ce qui ferait diverger le vault des règles de la méthode (adr-042).

## Règle

[hypothèse] Pour confier une feature `validated` et découpée à des agents, agf-studio demande à l'orchestrateur de lancer un run et ne fait tourner aucun rôle de la factory (concepteur, builder, tester, reviewer) lui-même ; trois choses seulement franchissent la frontière : (1) une demande de lancement d'un run, avec l'espace, la feature, le profil d'identifiants et le budget ; (2) les événements ou l'état du run, que le back end relaie à l'écran ; (3) ce que la factory écrit déjà dans le vault (décisions, statuts, tags de la feature), que le back end lit par le vault comme tout le reste (adr-018, adr-042) ; le back end n'écrit ni statut ni décision de la feature pendant un run, et ne passe jamais une étape manuelle de la méthode à la place d'une personne (l'orchestrateur attend un signal humain) ; un run lancé depuis agf-studio est crédité à l'utilisateur qui l'a demandé, comme les commits d'une conversation (prd#d30, adr-048) : le back end transmet son identité à la demande de lancement, et l'orchestrateur la porte dans l'enregistrement du run ; l'accès à l'orchestrateur est derrière un port sortant propre (un sixième port, nom proposé : FactoryRunPort), conformément à adr-037 ; adr-057 reste en vigueur : le runtime des conversations et le lanceur de la factory sont deux usages du même harnais, et leur partage d'image et de profil de harnais est une question ouverte (architecture#q36).

## Pourquoi

[document] (~/dev/agentic-factory/architecture/adr/adr-04-orchestrator-scope-and-boundary.md) : l'orchestrateur possède les workflows, les activités git et conteneurs, le lanceur, le contrat de run et les enregistrements de run ; il ne connaît pas le format du vault, il le lit par les scripts d'agf-method, et ne passe jamais une étape manuelle ; [document] (~/dev/agentic-factory/repositories/agf-orchestrator/README.md) : un run se lance aujourd'hui par la commande `agf-run` (file d'un produit ou d'un seul rôle) sur Temporal, écrit un dossier de run (task.json, result.json, record.json, events.jsonl) et laisse la feature `ready` avec son tag ou `validated` avec une question bloquante. Le besoin vient de opp-028 et de prd#d38 [déclaré] (product owner d'agf-studio, 2026-10-21) ; le choix de la frontière est une [hypothèse] de l'Architect (exécution headless), à confirmer par le product owner. Écartés : faire tourner les rôles de la factory dans les sessions d'agf-studio (un second orchestrateur, adr-057 le nomme déjà comme duplication à résorber, pas à étendre) ; laisser l'écran écrire les statuts de la feature (deux chemins d'écriture, contre adr-042). L'identité de l'utilisateur dans un run est une [hypothèse] : l'orchestrateur ne connaît aujourd'hui que le bot du groupe comme committer et l'agent comme auteur ([document] README de l'orchestrateur, variables AGF_GIT_COMMITTER_*), et aucun champ n'accueille l'utilisateur demandeur ; c'est un écart à lever avec l'orchestrateur. Le profil d'identifiants d'un run (copilot-subscription par défaut) porte la licence de l'utilisateur ou celle de la factory : non décidé, à régler avec la question sur l'accès à l'orchestrateur (architecture#q35). Remplace adr-061, dont deux renvois de questions étaient faux (numéros des questions ouvertes écrites juste après).

## Depuis

2026-10-21

## Décidé par

exécution headless
