---
id: adr-022
type: adr
title: "Les liens sortants viennent des champs de lien du frontmatter et des citations id#dN du corps, les liens entrants de links.py incoming ; les graphes sont calculés par artefact et en un passage, mis en cache par HEAD"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-022 · Les liens sortants viennent des champs de lien du frontmatter et des citations id#dN du corps, les liens entrants de links.py incoming ; les graphes sont calculés par artefact et en un passage, mis en cache par HEAD

## Porte sur

cap-navigation

## Empêche

Deux sens de lien calculés par deux règles différentes, ou un graphe global qui coûte un appel de script par artefact.

## Règle

Les liens sortants d'un artefact se lisent dans ses champs de lien typés (frontmatter, lu pour le rendu) et dans les citations id#dN de son corps ; les liens entrants sont ceux de links.py incoming ; le graphe local se calcule par artefact ; le graphe global se calcule en un seul passage sur tous les artefacts et se met en cache par HEAD ; un lien vers un ID absent est un nœud introuvable, jamais ignoré.

## Pourquoi

Décision 6 du cadrage [déclaré], PRD d5 ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. links.py incoming répond pour un ID à la fois [observé] (rapport 03 partie B3), donc N appels pour tout le vault : le passage unique est provisoire, comme adr-018, jusqu'à une commande de graphe d'agf-method. La bibliothèque de graphe est une [hypothèse] écrite dans le document, pas une décision.

## Depuis

2026-10-20

## Décidé par

exécution headless
