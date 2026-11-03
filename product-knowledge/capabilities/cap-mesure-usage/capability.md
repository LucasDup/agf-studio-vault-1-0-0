---
id: cap-mesure-usage
type: capability
title: Mesure d'usage
status: active
template_version: 4
without_journey: null
---

# cap-mesure-usage · Mesure d'usage

## Finalité

**Intention :** Le product owner d'agf-studio sait comment la plateforme est utilisée (adoption, usage des fonctions, irritants, conversations avec les agents) pour décider de ses évolutions.

**Réussite :** Pour une semaine donnée, le product owner d'agf-studio lit le nombre de product owners et de business analysts actifs avec un agent (`kpi-001`) et peut relire les conversations de la semaine sans voir qui les a tenues.

## Utilisateurs servis

- **Product owner d'agf-studio** : suit l'adoption et l'usage de la plateforme et analyse les conversations avec les agents `[déclaré]` (product owner d'agf-studio, 2026-10-20).

## Frontière

**Inclut :**

- `kpi-001`, calculé sur les conversations, dès la tranche locale (`prd#d32`, `cap-mesure-usage#d2`).
- Les journaux d'usage et de feedback qu'agf-method écrit dans la session d'agent, conservés par la plateforme pour les responsables de la méthode (`cap-mesure-usage#d2`).
- Dans la tranche partagée, les mesures d'adoption : espaces créés et actifs, connexions, utilisateurs actifs par semaine, rétention.
- Dans la tranche partagée, l'usage des fonctions (liens, graphes, historique, journal des décisions, discussion avec le super agent) et les irritants (pages en erreur, scripts en échec).
- Les conversations avec les agents, gardées en entier, avec des utilisateurs pseudonymisés (`prd#d31`).

**N'inclut pas :**

- Lire ou exploiter la télémétrie propre à agf-method : la plateforme la conserve seulement, et elle ne garde jamais le texte de l'utilisateur.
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
- **d2** · 2026-10-20 · Dans la tranche locale, la mesure se limite à kpi-001, calculé sur les conversations, et à la conservation des journaux qu'agf-method écrit dans chaque session d'agent, rangés dans MongoDB (adr-018) ; les événements d'usage, les irritants et l'analyse des conversations viennent avec la tranche partagée ; « recherches sans résultat » est retiré des irritants, le produit n'ayant pas de recherche.
  - Raison : Revue du MVP par le coordinateur, acceptée par le product owner d'agf-studio [déclaré] (2026-10-20) : kpi-001 est une requête sur les conversations et n'a pas besoin d'une chaîne d'événements ; les journaux d'agf-method (usage, feedback) disparaissent avec le conteneur de session, et le product owner choisit de les ranger dans MongoDB, « pas idéal mais le plus rapide ».
  - Alternatives écartées : Un puits de logs distant fourni par agf-method : plus tard, s'il existe. Garder tous les événements dès la tranche locale : écarté.
  - Décidé par : product owner d'agf-studio
