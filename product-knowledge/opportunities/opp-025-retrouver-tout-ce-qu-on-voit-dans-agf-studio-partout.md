---
id: opp-025
type: opportunity
title: "Retrouver tout ce qu'on voit dans agf-studio, partout où l'on travaille, par un serveur MCP"
status: exploring
horizon: later
template_version: 1
capabilities: []
outcomes: []
---

# opp-025 · Retrouver tout ce qu'on voit dans agf-studio, partout où l'on travaille, par un serveur MCP

## Besoin

Le product owner d'agf-studio voudrait qu'agf-studio soit fait d'un serveur MCP et d'un front, pour que tout ce que l'utilisateur voit dans le front soit aussi disponible partout où il va : dans un autre outil, avec un autre agent, depuis un autre poste `[déclaré]`.
Le MCP est le protocole par lequel un autre outil ou un autre agent lit ce qu'agf-studio montre.
Aujourd'hui, le back end sert le front seulement `[observé]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web`) ; aucun serveur MCP n'existe.
Aucune capability ne porte ce besoin aujourd'hui `[hypothèse]`.
Quatre points ne sont pas connus, à demander au product owner d'agf-studio (un type d'artefact `opportunity` ne porte pas de section de questions) :

- si le MCP donne seulement la lecture (artefacts, liens, historique) ou aussi l'écriture par les agents ;
- quels outils et quels agents s'y branchent en premier ;
- comment l'accès s'y règle dans la tranche partagée (connexion, habilitation) ;
- si c'est un besoin d'architecture avant d'être un besoin du produit : le MCP et le front partagent-ils le même back end ?

Voir aussi : opp-019.

## Demandes identifiées

- **2026-10-21** · Product owner d'agf-studio, équipe Agentic Factory · déclaration écrite au coordinateur (`src-002`, section 1) : c'est fait d'un MCP et d'un front, donc tout ce qu'ils voient est disponible partout où ils vont. `[déclaré]`

## Disposition

Mise en pause le 2026-11-03 : Le product owner demande de reporter le MCP pour le moment pendant le nettoyage puis la reprise de la réalisation du produit [déclaré] (2026-11-03). Le besoin est conservé, sans lancement de travaux MCP. À revoir : Décision explicite du product owner de reprendre le MCP.

## Décisions

- **d1** · 2026-11-03 · Mise en pause le 2026-11-03 : Le product owner demande de reporter le MCP pour le moment pendant le nettoyage puis la reprise de la réalisation du produit [déclaré] (2026-11-03). Le besoin est conservé, sans lancement de travaux MCP. À revoir : Décision explicite du product owner de reprendre le MCP.
  - Raison : Le product owner demande de reporter le MCP pour le moment pendant le nettoyage puis la reprise de la réalisation du produit [déclaré] (2026-11-03). Le besoin est conservé, sans lancement de travaux MCP.
  - Décidé par : PM
