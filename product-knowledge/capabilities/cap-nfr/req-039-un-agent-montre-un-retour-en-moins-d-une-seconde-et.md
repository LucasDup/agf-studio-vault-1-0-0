---
id: req-039
type: requirement
title: Un agent montre un retour en moins d'une seconde et commence à répondre en moins de dix
status: active
template_version: 1
kind: non-functional
provenance: null
slice: null
opportunities: []
features: [ftr-018]
replaces: null
adrs: [adr-024]
---

# req-039 · Un agent montre un retour en moins d'une seconde et commence à répondre en moins de dix

## Requirement

Quand l'utilisateur envoie un message à un agent, le système doit montrer qu'il est pris en compte, puis afficher le début de la réponse de l'agent, dans les limites de temps de réponse du marché.

## Catégorie

performance

## Seuil

Au 75e centile des messages envoyés : un retour visible (le message est pris en compte) en 1 s au plus, et le premier contenu de la réponse de l'agent affiché en 10 s au plus ; au-delà de 10 s, une indication de progression et un moyen d'interrompre restent visibles `[document]` (limites de temps de réponse de Nielsen : 1 s garde le fil de la pensée, 10 s garde l'attention ; nngroup.com). Standard du marché retenu par le product owner d'agf-studio [déclaré] (2026-10-20). Le délai du modèle dépend de GitHub Copilot ; la mesure distingue ce délai de celui d'agf-studio.

## Vérification

Mesure sur le terrain de ces deux délais pour chaque message, envoyée avec les événements d'usage (`cap-mesure-usage`), et test de charge en recette avec dix conversations simultanées `[hypothèse]` ; le product owner d'agf-studio suit la mesure du terrain, le développeur produit le test.

## Décisions

- **d1** · 2026-11-01 · Correction en place de la liste `adrs` : adr-024 conservée, les ADR cités étant remplacés par les ADR consolidés (architecture#d65). Aucun critère d'acceptation ne change.
  - Raison : Les ADR cités sont passés superseded ; la liste pointe vers ceux qui portent la règle.
  - Décidé par : Architect (mandat du product owner d'agf-studio)
