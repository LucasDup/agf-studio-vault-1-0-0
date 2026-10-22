---
id: sty-063
type: story
title: "Le journal gère les entrées incomplètes, déplacées ou en erreur"
status: in-progress
template_version: 4
requirements: [req-026]
depends_on: [sty-062]
role: builder
repositories: [agf-studio-back]
---

# sty-063 · Le journal gère les entrées incomplètes, déplacées ou en erreur

## Description

La route du journal couvre les cas limites : vault sans entrée, entrée sans date ou sans rôle, question déplacée, origine disparue et lecture qui échoue (`req-026`).

## Critères d'acceptation

- `req-026#ac4 « Un journal vide »`
  Partie livrée : la réponse d'un journal sans entrée ; le message est dans `sty-064`.
- `req-026#ac8 « Un journal indisponible »`
  Partie livrée : l'erreur de lecture ou de délai est renvoyée comme indisponibilité, jamais comme un journal vide.
- `req-026#ac9 « Une question déplacée montre sa destination »`
  Partie livrée : l'état et la destination dans la réponse.
- `req-026#ac10 « Une entrée sans date ou sans rôle »`
  Partie livrée : la réponse porte l'absence de date ou de rôle, rangée après les entrées datées.
- `req-026#ac11 « Une entrée dont l'artefact d'origine n'existe plus »`
  Partie livrée : l'indication d'origine introuvable dans la réponse.

## Limites

- À ne pas modifier : l'ordre du plus récent au plus ancien de `sty-062`.

## Références

- contrat `decision-log` (`decision-log.yaml`) — route de lecture du journal des décisions d'un vault
- `adr-034` — lecture du journal
- `adr-058` — schéma Problem
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/` — les routes de lecture existantes

## Décisions

- **d1** · 2026-10-22 · Verdict global : excellent. Les cas limites de req-026 (ac4, ac8, ac9, ac10, ac11) sont couverts côté réponse, chaque part livrée est dite, et la story suit sty-062 sans toucher à son ordre.
  - Raison : Revue de conception de ftr-006 (ftr-006#d7).
  - Décidé par : reviewer
- **d2** · 2026-10-22 · Passage au statut ready confirmé pour les stories de ftr-006 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
