---
id: opp-028
type: opportunity
title: "Confier une tâche ou un workflow à un agent, comme un développeur prend un ticket"
status: new
template_version: 2
capabilities: []
kpis: []
---

# opp-028 · Confier une tâche ou un workflow à un agent, comme un développeur prend un ticket

## Besoin

Le product owner d'agf-studio voudrait que les agents fassent partie de l'équipe au point qu'on leur confie une tâche ou un workflow : quand le product manager vient de parler d'une nouvelle feature au super agent et qu'elle est découpée, il demande à un agent de la prendre pour l'exécuter, comme un développeur prend un ticket `[déclaré]`.
L'exécution d'une feature découpée par des agents est ce que fait déjà l'Agentic Factory : l'orchestrateur prend une feature `validated`, la conçoit puis la construit, et il lit l'état du vault par les scripts d'agf-method `[document]` (`~/dev/agentic-factory/README.md`, `~/dev/agentic-factory/architecture/adr/adr-04-orchestrator-scope-and-boundary.md`).
Ce besoin ferait d'agf-studio le point d'entrée de la factory pour l'équipe `[hypothèse]`.
Il touche `prd#d13` (agf-studio ne construit pas de harnais d'agents et en réutilise un) et la frontière de l'orchestrateur ; il appelle donc une décision d'architecture avant toute feature `[hypothèse]`.
Aucune capability ne porte ce besoin aujourd'hui `[hypothèse]`.
Cinq points ne sont pas connus, à demander au product owner d'agf-studio (un type d'artefact `opportunity` ne porte pas de section de questions) :

- si « un agent » est un agent de la factory (conception, construction) ou un agent de l'équipe d'opp-027 ;
- ce que l'on peut confier : une feature découpée seulement, ou aussi une tâche isolée ou un workflow ;
- qui voit l'avancement de ce qu'un agent exécute, et où dans agf-studio ;
- qui accepte ou refuse le résultat, puisque la factory ne passe aucune étape `manual` d'agf-method ;
- si ce besoin vise aussi les product owners et les business analysts du départ, ou seulement la cible finale.

Voir aussi : opp-019, opp-026, opp-027.

## Demandes

- **2026-10-21** · Product owner d'agf-studio, équipe Agentic Factory · déclaration écrite au coordinateur (`inbox/vision-cible-agf-studio-2026-10-21.md`, section 1) : les agents font partie de l'équipe, on peut leur confier une tâche, un workflow ; le product manager, la feature découpée, demande à un agent de la prendre pour l'exécuter, comme un développeur prend un ticket. `[déclaré]`
