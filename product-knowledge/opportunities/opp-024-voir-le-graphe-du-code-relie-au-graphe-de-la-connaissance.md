---
id: opp-024
type: opportunity
title: "Voir le graphe du code relié au graphe de la connaissance pour vérifier l'architecture et ce qui est à jour"
status: new
template_version: 2
capabilities:
  - cap-navigation
kpis: []
---

# opp-024 · Voir le graphe du code relié au graphe de la connaissance pour vérifier l'architecture et ce qui est à jour

## Besoin

Le product owner d'agf-studio voudrait que même les techniques ouvrent agf-studio, parce qu'ils y voient le graphe du code relié au graphe de la connaissance : ils vérifient l'architecture, ce qui est en place, le runbook, et si tout est à jour `[déclaré]`.
Les premiers pas existent : le graphe global des artefacts (`req-023`) et les repositories liés avec leur rôle (`ftr-005`) `[document]` (`inbox/vision-cible-agf-studio-2026-10-21.md`, section 3) ; rien ne lit encore le code.
La capability qui porte ce besoin est cap-navigation `[hypothèse]`.
Les développeurs, l'Architect et l'UX Designer ne sont pas des utilisateurs au départ et gardent leurs outils (`prd#d14`) : ce besoin décrit la cible.
Quatre points ne sont pas connus, à demander au product owner d'agf-studio (un type d'artefact `opportunity` ne porte pas de section de questions) :

- ce qu'est un point du graphe du code (un repository, un module, une classe, un endpoint) ;
- comment un point du code se relie à un artefact (par un ID cité dans le code, ou par une règle à définir) ;
- ce que « le runbook » désigne, car le vault n'a pas de runbook en tant que type d'artefact ;
- comment agf-studio dit qu'une documentation n'est plus à jour (opp-021 en pose une partie : la synchronisation avec l'outil de documentation rétro).

Voir aussi : opp-015, opp-018, opp-021, opp-023.

## Demandes

- **2026-10-21** · Product owner d'agf-studio, équipe Agentic Factory · déclaration écrite au coordinateur (`inbox/vision-cible-agf-studio-2026-10-21.md`, section 1) : même les techniques l'ont ouvert, parce qu'ils voient le graphe du code relié au graphe de la connaissance et vérifient l'architecture, ce qui est en place, le runbook, si tout est à jour. `[déclaré]`
