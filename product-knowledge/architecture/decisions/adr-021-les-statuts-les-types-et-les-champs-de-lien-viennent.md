---
id: adr-021
type: adr
title: "Les statuts, les types et les champs de lien viennent des définitions de type ; le back end envoie au front un type, un statut, une famille et des liens typés"
status: superseded
template_version: 1
kind: decision
supersedes: adr-012
---

# adr-021 · Les statuts, les types et les champs de lien viennent des définitions de type ; le back end envoie au front un type, un statut, une famille et des liens typés

## Porte sur

cap-consultation, cap-navigation

## Empêche

Une liste de statuts ou de types écrite en dur dans le front et dans le back end, qui diverge de la méthode, ou deux couleurs pour le même statut.

## Règle

Les statuts, les transitions et les champs de lien d'un type se lisent par resolve.py --artefact <type>, jamais en dur ; le contrat entre le back end et le front porte pour un artefact : son type, son statut, sa famille de pastille, ses champs de lien typés ; la famille est une des six du design (à venir : draft, new, proposed, parked, not-measurable ; prêt : validated, ready ; actif : exploring, in-progress, active ; bloqué : blocked ; terminé : done ; retiré : retired, dropped), calculée par le back end à partir du mot du statut et la même pour tous les types ; un statut hors de cette table est envoyé sans famille et le front le montre en famille neutre, sans le cacher ; les cinq documents vivants ont pour clé leur nom de type (prd, architecture, design, experience, product-glossary), comme links.py resolve.

## Pourquoi

Brief de la coordination, décisions 6 et 12 [déclaré] : le design (DESIGN.md, composant cp1) a six familles là où le brief en proposait trois, et c'est le design qui fait foi ; la table du design est une [hypothèse] qui s'écarte d'une règle du design system (design#q10). Aucun script ne donne la famille : gap pour agf-method (un champ par statut dans artefact.toml). promoted, statut calculé d'une opportunity que resolve.py ne liste pas, n'a pas de famille (design#q10). Proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Remplace adr-012 : plus aucun statut de validation ni de rejet propre au produit.

## Depuis

2026-10-20

## Décidé par

exécution headless
