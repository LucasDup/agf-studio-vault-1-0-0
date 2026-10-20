---
id: cap-mesure-usage
type: capability
title: Mesure d'usage
status: active
template_version: 3
---

# cap-mesure-usage · Mesure d'usage

## Finalité

**Intention :** Le product owner d'agf-studio sait comment la plateforme est utilisée (adoption, usage des fonctions, irritants, conversations avec les agents) pour décider de ses évolutions.

**Réussite :** Pour une semaine donnée, le product owner d'agf-studio lit le nombre de product owners et de business analysts actifs avec un agent (`kpi-001`) et peut relire les conversations de la semaine sans voir qui les a tenues.

## Utilisateurs servis

- **Product owner d'agf-studio** : suit l'adoption et l'usage de la plateforme et analyse les conversations avec les agents `[déclaré]` (product owner d'agf-studio, 2026-10-20).

## Frontière

**Inclut :**

- Les mesures d'adoption : espaces créés et actifs, connexions, utilisateurs actifs par semaine, rétention, et `kpi-001`.
- L'usage des fonctions (liens, graphes, historique, journal des décisions, discussion avec les agents) et les irritants (recherches sans résultat, pages en erreur).
- Les conversations avec les agents, gardées en entier, avec des utilisateurs pseudonymisés (`prd#d31`).

**N'inclut pas :**

- La télémétrie propre à agf-method (journaux d'usage de la méthode), qui ne garde jamais le texte de l'utilisateur.
- Le suivi nominatif d'un utilisateur : les utilisateurs sont pseudonymisés (`prd#d31`).
- Mesurer le gain de temps : reporté (`prd#q14`).

## Contraintes

- Le texte des conversations peut contenir des données personnelles ou sensibles : leur conservation et leur accès suivent les contraintes de l'entreprise (source : `prd#d31`, `prd#q22`).

## Provenance

- PRD d'agf-studio, décisions `prd#d15` et `prd#d31`, KPI `kpi-001` (product owner d'agf-studio, 2026-10-20) `[déclaré]`

## Décisions

- **d1** · 2026-10-20 · La capability est créée active, sur la carte des capabilities approuvée par le product owner d'agf-studio.
  - Raison : Le PRD réorienté met la mesure d'usage dans le périmètre (prd#d12, prd#d15, prd#d31) [déclaré] ; carte approuvée le 2026-10-20 dans la boucle d'onboarding.
  - Décidé par : product owner d'agf-studio
