---
id: adr-018
type: adr
title: "Le vault se lit par les scripts d'agf-method, appelés comme processus ; le frontmatter ne s'analyse que pour le rendu"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-018 · Le vault se lit par les scripts d'agf-method, appelés comme processus ; le frontmatter ne s'analyse que pour le rendu

## Porte sur

cap-consultation, cap-navigation, cap-historique, cap-administration

## Empêche

Deux lectures du format du vault, l'une dans les scripts et l'autre dans le back end, qui divergent quand la méthode change.

## Règle

Le back end appelle uv run agf-method/scripts/<x>.py comme processus et lit son JSON (links.py incoming, resolve, overview et requirements ; resolve.py --config et --artefact ; check.py ; entries.py verdict) ; Python 3.11 et uv sont des dépendances d'exécution de l'hôte et de l'image du back end ; le frontmatter et le corps markdown ne s'analysent en Java que pour le rendu ; le texte d'un artefact n'entre jamais dans la ligne de commande, seuls des ID et des options fixes y passent ; là où aucun script n'existe (liste de tous les artefacts, entrées d'un artefact en JSON, historique git, graphe complet des liens), le back end lit les fichiers ou git lui-même À TITRE PROVISOIRE, chaque lecture est nommée ainsi dans le code, et la lacune est un feedback pour agf-method, jamais un correctif des scripts.

## Pourquoi

Décision 6 du cadrage [déclaré], PRD d5 ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Écarté : réimplémenter les règles du vault en Java. Coût : environ 0,1 s par appel, 1 s pour check.py sur 56 artefacts [mesure] (rapport 03 partie B3), d'où le cache par HEAD (adr-014). Les lacunes sont déposées dans les feedbacks du rapport d'analyse 03.

## Depuis

2026-10-20

## Décidé par

exécution headless
