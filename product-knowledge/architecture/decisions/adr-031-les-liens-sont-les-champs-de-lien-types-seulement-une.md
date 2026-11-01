---
id: adr-031
type: adr
title: "Les liens sont les champs de lien typés seulement ; une mention d'ID dans un corps n'est pas un lien"
status: superseded
template_version: 1
kind: decision
supersedes: adr-022
---

# adr-031 · Les liens sont les champs de lien typés seulement ; une mention d'ID dans un corps n'est pas un lien

## Porte sur

cap-navigation

## Empêche

Un lien sortant qui n'a pas de lien entrant en face, et deux graphes qui se contredisent selon le côté qui construit l'arête.

## Règle

Un lien est un champ de lien typé du frontmatter ; les citations id#dN du corps ne sont pas des liens et ne s'affichent pas comme tels ; les liens sortants se lisent dans les champs que resolve.py --artefact <type> nomme, les liens entrants viennent de links.py incoming ; le graphe local se calcule par artefact ; le graphe global se calcule par N appels de links.py incoming en parallèle borné, une seule fois par clé de cache (adr-027) ; un lien vers un ID absent est un nœud introuvable.

## Pourquoi

La règle de la méthode : les liens sont des champs de lien, écrits du côté qui dépend (agf-method/help/artefacts.md [document]) ; revue 08r, constats 4 et 8 ; décision de la demande de coordination, à confirmer par le product owner, qui répond à cap-navigation#q1. Écarté : un second lecteur des liens en Java, que adr-018 interdit. Remplace adr-022.

## Depuis

2026-10-20

## Décidé par

exécution headless
