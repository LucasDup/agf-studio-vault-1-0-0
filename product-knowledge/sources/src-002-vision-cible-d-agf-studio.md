---
id: src-002
type: source
title: "Vision cible d'agf-studio"
status: active
template_version: 1
origin: document
dated: 2026-10-21
from: "inbox/vision-cible-agf-studio-2026-10-21.md"
sha256: "22e609e5706154376d02f246765964a0ce213fbce39b10865e68bfa9fbc82940"
author: "responsable produit, Agentic Factory"
replaces: null
---

# src-002 · Vision cible d'agf-studio

## Résumé

### Ce que dit le document

- à préciser

### Pistes

- à préciser

### Questions ouvertes

- à préciser

## Texte promu

```text
# Vision cible d'agf-studio · déclaration du product owner · 2026-10-21

Document source déposé dans l'inbox par le coordinateur, le 2026-10-21.
Il contient la déclaration du product owner d'agf-studio (responsable de l'Agentic Factory), transmise par écrit au coordinateur pendant la coordination du 2026-10-21, puis ce que le coordinateur en a compris.
C'est une preuve `[déclaré]` : les agents la citent, ils ne la modifient pas.
Elle décrit **l'état final visé**, pas le premier pas : le MVP reste la tranche locale (`prd#d32`), et les utilisateurs du départ restent les product owners et les business analysts (`prd#d14`).
Ce qui va au-delà des mots du product owner est à écrire `[hypothèse]` ou en question ouverte.

## 1. Déclaration du product owner (2026-10-21, texte original en anglais)

> So the end goal is way more ambitious than that: I want this to be THE tool everyone is using.
> Whether they are product people that always have the tab open, to capture insights, send meeting notes, ask a question, check their roadmap, use it to draft an email, etc. They have teams and that open at all time. Their experience is additive, everything is fluid and understandable.
> The business analysts have it open to check what they wrote, ensure business rules are properly implemented, every time they have a question, boom, they go on it to answer.
> And even the techies, because they can see the code graph, linked to the knowledge graph, they can easily check the architecture, what's in place, what's the runbook? Is everything up to date?
> And the best: it's made of an MCP + a front so everything they see is always available anywhere they go.
> Cherry on the cake: everyone in the team loves it and they can also check the other team members… their Agents! They started as generic, carefully crafted ones, but they can be customized to their liking: new knowledge, custom instructions, team way of working, etc.
> This means that agents are part of the team, so we can assign them a task, a workflow. PM just finished talking to super-agent about a new feature, they broke it down; well, he can just ask an agent to pick it up for execution, like a dev would pick a ticket.
> That's the experience I want.

Traduction de travail du coordinateur :

> L'objectif final est bien plus ambitieux : je veux que ce soit L'outil que tout le monde utilise.
> Les gens du produit l'ont toujours ouvert dans un onglet : pour capter des insights, envoyer des notes de réunion, poser une question, regarder leur roadmap, s'en servir pour rédiger un e-mail… Ils ont des équipes, et c'est ouvert en permanence. Leur expérience est additive, tout est fluide et compréhensible.
> Les business analysts l'ont ouvert pour vérifier ce qu'ils ont écrit, s'assurer que les règles métier sont bien implémentées ; dès qu'ils ont une question, ils y vont et trouvent la réponse.
> Et même les techniques : parce qu'ils voient le graphe du code, relié au graphe de la connaissance, ils vérifient facilement l'architecture, ce qui est en place, le runbook, si tout est à jour.
> Et le meilleur : c'est fait d'un MCP et d'un front, donc tout ce qu'ils voient est disponible partout où ils vont.
> La cerise : toute l'équipe l'adore, et on peut aussi aller voir les autres membres de l'équipe… les agents ! Ils démarrent génériques, soigneusement conçus, puis se personnalisent : nouvelle connaissance, instructions propres, façon de travailler de l'équipe…
> Donc les agents font partie de l'équipe : on leur confie une tâche, un workflow. Le PM vient de finir de parler au super agent d'une nouvelle feature, elle est découpée ; il demande à un agent de la prendre pour l'exécuter, comme un développeur prend un ticket.

Ajout du product owner, quelques minutes plus tard (texte original en anglais) :

> And that should be our ambition, nothing less.
> We are writing how software engineering is made tomorrow.

Traduction de travail du coordinateur :

> Et ce doit être notre ambition, rien de moins.
> Nous écrivons la façon dont le logiciel se fabrique demain.

Précisions du product owner, plus tard dans la soirée (texte original en anglais, résumé fidèle du coordinateur) :

> Spike spk-001: yes, that is the goal. The user connects with their GitHub profile, so we have their token and their credits. Then a dedicated worker, with a full environment of its own, is what actually interacts with the vault. No more "I use VS Code locally", which is not user friendly and prone to configuration errors.
> The graph (artefacts and code in one Neo4j graph, with a RAG and Cypher queries) and its MCP will come later, as a dedicated service that complements the artefacts for faster and more accurate queries without replacing them. That is why "everything is an MCP" comes a bit after.

Ce que le coordinateur en retient : le thème 3 (graphe du code) et le thème 4 (MCP) sont portés par un service dédié, construit par le product owner hors d'agf-studio, qu'agf-studio consomme plus tard ; `opp-024` et `opp-025` sont à recadrer dans ce sens au prochain passage du PM.

## 2. Ce que le coordinateur en retient

Sept thèmes, dans l'ordre de la déclaration ; chacun peut devenir une opportunity :

1. **L'onglet toujours ouvert des gens du produit** : capter un insight, déposer des notes de réunion, poser une question, regarder la roadmap, rédiger un e-mail à partir de la connaissance du produit ; une expérience additive (chaque usage s'ajoute aux autres sans rien casser).
2. **Le poste de travail du business analyst** : relire ce qu'il a écrit, vérifier que les règles métier sont bien implémentées dans le code, répondre à toute question depuis le vault.
3. **La vue des techniques** : le graphe du code relié au graphe de la connaissance ; vérifier l'architecture, ce qui est en place, le runbook, et si tout est à jour.
4. **Un MCP et un front** : ce que l'on voit dans agf-studio est disponible partout (dans un autre outil, un autre agent, un autre poste) par un serveur MCP.
5. **Les agents, membres visibles de l'équipe** : chaque membre peut aller voir les agents de l'équipe.
6. **Des agents personnalisables** : génériques et soignés au départ, puis adaptés par l'équipe (connaissance, instructions, façon de travailler).
7. **Des agents à qui l'on confie du travail** : une tâche, un workflow ; une feature découpée est prise par un agent pour exécution, comme un développeur prend un ticket.

## 3. Ce qui existe déjà dans le vault et dans la factory à ce sujet

- Les utilisateurs du départ : product owners et business analysts seulement (`prd#d14`) ; les développeurs, l'Architect et l'UX Designer gardent leurs outils au départ. La déclaration décrit la cible : elle ne remplace pas `prd#d14`, elle dit où l'on va.
- L'espace porte déjà la configuration d'agf-method de l'équipe, modifiable par les agents et leurs skills (`cap-administration#d3`) : le thème 6 prolonge cela.
- Le super agent prend la voix des autres agents et écrit les artefacts (`prd#d34`) ; le harnais est réutilisé, pas construit (`prd#d13`).
- L'exécution d'une feature découpée par des agents est ce que fait l'Agentic Factory (agf-orchestrator : conception puis construction d'une feature `validated`, voir `README.md` de l'umbrella) : le thème 7 fait d'agf-studio le point d'entrée de la factory pour l'équipe ; il croise le contrat entre repositories (ADR 04 de l'umbrella sur la frontière de l'orchestrateur) et appelle une décision d'architecture avant toute feature.
- Les repositories liés et leur rôle (`req-027`, `ftr-005`) et le graphe global des artefacts (`req-023`) sont les premiers pas du thème 3 ; rien ne lit encore le code.
- Les opportunities de la lecture (`opp-013` à `opp-020`) et de l'intention d'expérience (`inbox/intention-ux-agf-studio-2026-10-21.md`) décrivent le premier pas ; la mesure d'usage (`out-001`) compte aujourd'hui les product owners et les business analysts actifs avec un agent.
```
