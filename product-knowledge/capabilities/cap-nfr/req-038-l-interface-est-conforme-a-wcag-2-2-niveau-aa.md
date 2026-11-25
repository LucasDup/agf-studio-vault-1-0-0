---
id: req-038
type: requirement
title: L'interface est conforme à WCAG 2.2 niveau AA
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

# req-038 · L'interface est conforme à WCAG 2.2 niveau AA

## Requirement

Le système doit rendre son interface conforme aux critères de niveau A et AA de WCAG 2.2.

## Catégorie

accessibilité

## Seuil

0 critère de succès de niveau A ou AA de WCAG 2.2 non respecté sur les écrans des journeys `jrn-011` à `jrn-014` ; 0 violation remontée par le test automatisé `[document]` (EN 301 549 v4.1.1, publiée le 2026-09-02, aligne la norme européenne d'accessibilité sur WCAG 2.2 A et AA ; deque.com, dwt.com). Standard du marché retenu par le product owner d'agf-studio [déclaré] (2026-10-20), l'accessibilité n'étant pas couverte par les contraintes d'entreprise.

## Vérification

Test automatisé (par exemple axe) dans la chaîne d'intégration sur chaque écran, et audit manuel au clavier et au lecteur d'écran des journeys `jrn-011` à `jrn-014` avant chaque mise à disposition d'un nouveau parcours ; le développeur produit le test, l'UX Designer l'audit.
