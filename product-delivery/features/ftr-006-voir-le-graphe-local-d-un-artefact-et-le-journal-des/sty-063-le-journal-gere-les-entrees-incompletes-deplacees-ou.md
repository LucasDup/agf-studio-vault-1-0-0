---
id: sty-063
type: story
title: "Le journal gère les entrées incomplètes, déplacées ou en erreur"
status: done
template_version: 1
requirements: [req-026]
depends_on: [sty-062]
role: builder
repositories: [agf-studio-back]
---

# sty-063 · Le journal gère les entrées incomplètes, déplacées ou en erreur

## Description

La route du journal couvre les cas limites : vault sans entrée, entrée sans date ou sans rôle, question déplacée, origine disparue et lecture qui échoue (`req-026`).

## Critères d'acceptation

- `req-026#ac4` « Un journal vide »
  Partie livrée : la réponse d'un journal sans entrée ; le message est dans `sty-064`.
- `req-026#ac8` « Un journal indisponible »
  Partie livrée : l'erreur de lecture ou de délai est renvoyée comme indisponibilité, jamais comme un journal vide.
- `req-026#ac9` « Une question déplacée montre sa destination »
  Partie livrée : l'état et la destination dans la réponse.
- `req-026#ac10` « Une entrée sans date ou sans rôle »
  Partie livrée : la réponse porte l'absence de date ou de rôle, rangée après les entrées datées.
- `req-026#ac11` « Une entrée dont l'artefact d'origine n'existe plus »
  Partie livrée : l'indication d'origine introuvable dans la réponse.

## À préserver

- À ne pas modifier : l'ordre du plus récent au plus ancien de `sty-062`.

## Références

- contrat `decision-log` (`decision-log.yaml`) — route de lecture du journal des décisions d'un vault
- `adr-016` — lecture du journal
- `adr-004` — schéma Problem
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/` — les routes de lecture existantes

## Décisions

- **d1** · 2026-10-22 · Verdict global : excellent. Les cas limites de req-026 (ac4, ac8, ac9, ac10, ac11) sont couverts côté réponse, chaque part livrée est dite, et la story suit sty-062 sans toucher à son ordre.
  - Raison : Revue de conception de ftr-006 (ftr-006#d7).
  - Décidé par : reviewer
- **d2** · 2026-10-22 · Passage au statut ready confirmé pour les stories de ftr-006 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d3** · 2026-10-23 · Revue du code : passed au tour 1 (run code-reviewer-e0bec1c4) : Réussi : aucun blocker ni major ; 1 minor (le contrôle du HEAD git n'a pas de lien avec ce que lit le journal). Les cas limites ac4, ac8, ac9, ac10 et ac11 de req-026 sont couverts par des tests.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d4** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-22 · sandbox-product-20261022t230028z-ftr-006-build-sty-063/build-6 · agf-studio-back@cdf699fe6a714ccf8f6103c37d0e19cda56f7369 · build passed, unit passed, contract passed, accessibility skipped, acceptance passed
