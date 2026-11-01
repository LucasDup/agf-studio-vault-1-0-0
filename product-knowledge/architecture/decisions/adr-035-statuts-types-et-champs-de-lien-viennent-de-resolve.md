---
id: adr-035
type: adr
title: "Statuts, types et champs de lien viennent de resolve.py --artefact ; la famille de pastille est calculée par le back end d'après le design"
status: superseded
template_version: 1
kind: decision
supersedes: adr-021
---

# adr-035 · Statuts, types et champs de lien viennent de resolve.py --artefact ; la famille de pastille est calculée par le back end d'après le design

## Porte sur

cap-consultation, cap-navigation

## Empêche

Une liste de statuts ou de types écrite en dur, ou deux couleurs pour le même statut.

## Règle

Les statuts, les transitions et les champs de lien d'un type se lisent par resolve.py --artefact <type>, jamais en dur, le résultat étant mis en cache car il est fixe par type ; le back end envoie un type, un statut, une famille et des liens typés ; la famille est calculée par le back end d'après la table du design (design#cp1) et la même pour tous les types ; un statut hors de la table est envoyé sans famille et le front le montre en famille neutre ; les cinq documents vivants ont pour clé leur nom de type (prd, architecture, design, experience, product-glossary).

## Pourquoi

Revue 08r, constats 14 et 19 ; la table des familles est du design [document] (product-knowledge/DESIGN.md), elle-même une [hypothèse] contre une règle du design system (design#q10), et n'est pas répétée ici ; aucun script ne donne la famille (gap pour agf-method) ; décision de la demande de coordination, à confirmer par le product owner. Remplace adr-021.

## Depuis

2026-10-20

## Décidé par

exécution headless
