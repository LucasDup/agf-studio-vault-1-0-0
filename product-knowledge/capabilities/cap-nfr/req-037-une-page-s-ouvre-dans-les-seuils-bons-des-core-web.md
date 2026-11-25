---
id: req-037
type: requirement
title: Une page s'ouvre dans les seuils « bons » des Core Web Vitals
status: active
template_version: 1
kind: non-functional
provenance: null
slice: null
opportunities: []
features: [ftr-018]
replaces: null
adrs: []
---

# req-037 · Une page s'ouvre dans les seuils « bons » des Core Web Vitals

## Requirement

Le système doit afficher chacune de ses pages dans les seuils « bons » des Core Web Vitals.

## Catégorie

performance

## Seuil

Au 75e centile des chargements de pages, sur poste de travail : Largest Contentful Paint de 2,5 s au plus, Interaction to Next Paint de 200 ms au plus, Cumulative Layout Shift de 0,1 au plus, mesurés sur l'espace d'agf-studio `[document]` (seuils « bons » des Core Web Vitals de Google, inchangés en 2026, corewebvitals.io et web.dev). Standard du marché retenu par le product owner d'agf-studio [déclaré] (2026-10-20), la performance du front n'étant pas chiffrée dans les contraintes d'entreprise.

## Vérification

Mesure en laboratoire par Lighthouse dans la chaîne d'intégration sur les pages des journeys `jrn-011` à `jrn-014`, et mesure sur le terrain des trois indicateurs envoyée avec les événements d'usage (`cap-mesure-usage`) ; le développeur produit la mesure de laboratoire, le product owner d'agf-studio suit celle du terrain.
