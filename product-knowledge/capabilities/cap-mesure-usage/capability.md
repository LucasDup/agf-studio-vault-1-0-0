---
id: cap-mesure-usage
type: capability
title: Mesure d'usage
status: active
template_version: 1
without_journey: null
---

# cap-mesure-usage · Mesure d'usage

## Finalité

**Intention :** Le product owner d'agf-studio sait comment la plateforme est utilisée (adoption, usage des fonctions, irritants, conversations avec les agents) pour décider de ses évolutions.

**Réussite :** Pour une semaine donnée, le product owner d'agf-studio lit le nombre de product owners et de business analysts actifs avec un agent (`out-001`) et peut relire les conversations de la semaine sans voir qui les a tenues.

## Utilisateurs servis

- **Product owner d'agf-studio** : suit l'adoption et l'usage de la plateforme et analyse les conversations avec les agents `[déclaré]` (product owner d'agf-studio, 2026-10-20).

## Frontière

**Inclut :**

- `out-001`, calculé sur les événements d'usage des conversations écrits par le UsageEventPort (`adr-018`), dès la tranche locale (`prd#d32`, `cap-mesure-usage#d3`).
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

- PRD d'agf-studio, décisions `prd#d15` et `prd#d31`, KPI `out-001` (product owner d'agf-studio, 2026-10-20) `[déclaré]`

## Décisions

- **d1** · 2026-10-20 · La capability est créée active, sur la carte des capabilities approuvée par le product owner d'agf-studio.
  - Raison : Le PRD réorienté met la mesure d'usage dans le périmètre (prd#d12, prd#d15, prd#d31) [déclaré] ; carte approuvée le 2026-10-20 dans la boucle d'onboarding.
  - Décidé par : product owner d'agf-studio
- **d3** · 2026-11-03 · [déclaré] (product owner d'agf-studio, 2026-11-03) La limite « conversations seulement » de cap-mesure-usage#d2 est levée pour la source de out-001 : les événements d'usage sont écrits, avec le pseudonyme stable de l'utilisateur et sans rôle, par le UsageEventPort d'adr-018 ; out-001 se calcule sur ces événements. Le reste de cap-mesure-usage#d2 est inchangé : les journaux qu'agf-method écrit dans chaque session sont rangés dans MongoDB (adr-018) ; les autres événements d'usage (connexion, ouverture d'un espace), les irritants et l'analyse des conversations viennent avec la tranche partagée ; « recherches sans résultat » reste retiré des irritants.
  - Raison : Réponse du product owner à ftr-014#d3, point (a), option 1 : le conflit entre adr-018 (seul UsageEventPort écrit les événements d'usage) et la limite de cap-mesure-usage#d2 (sty-029#d9, point b) se résout en faveur des événements d'usage écrits. Le product owner a pris cette décision en personne le 2026-11-03.
  - Alternatives écartées : Garder la limite « conversations seulement » et calculer out-001 en parcourant les conversations : écarté par le product owner (le journal durable garde data comme une chaîne JSON opaque, sty-029#d9 point a).
  - Remplace : cap-mesure-usage#d2
  - Décidé par : product owner d'agf-studio
_1 décision remplacée, voir l'historique._
