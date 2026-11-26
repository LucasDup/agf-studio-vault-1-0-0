---
id: sty-064
type: story
title: "L'écran du journal des décisions liste les entrées du vault"
status: done
template_version: 1
requirements: [req-026]
depends_on: [sty-059]
role: builder
repositories: [agf-studio-front]
---

# sty-064 · L'écran du journal des décisions liste les entrées du vault

## Description

Un écran, ouvert depuis la navigation, affiche le journal des décisions de l'espace avec l'accès à l'artefact d'origine de chaque entrée (`req-026`).

## Critères d'acceptation

- `req-026#ac1` « Une décision remplacée »
  Partie livrée : l'affichage de la ligne ; la réponse est dans `sty-062`.
- `req-026#ac4` « Un journal vide »
  Partie livrée : le message « le journal est vide ».
- `req-026#ac7` « Aller à l'artefact d'origine »
- `req-026#ac8` « Un journal indisponible »
  Partie livrée : le message « le journal est indisponible », jamais « vide ».
- `req-026#ac9` « Une question déplacée montre sa destination »
  Partie livrée : l'affichage de l'état et de la destination.
- `req-026#ac10` « Une entrée sans date ou sans rôle »
  Partie livrée : l'affichage des valeurs « inconnue » et « inconnu ».
- `req-026#ac11` « Une entrée dont l'artefact d'origine n'existe plus »
  Partie livrée : la clé marquée introuvable, sans lien.

1. **Une date s'affiche en JJ/MM/AAAA** (`sty-064#c1`)
   **Étant donné** une entrée datée du 2026-10-12
   **Quand** le journal s'affiche
   **Alors** sa ligne montre la date 12/10/2026
2. **La navigation ouvre le journal des décisions** (`sty-064#c2`)
   **Étant donné** la navigation du vault
   **Quand** l'utilisateur choisit l'entrée `decision-log-nav-link`
   **Alors** l'écran du journal des décisions s'affiche
   **Et** le reste de la navigation est inchangé

## À préserver

- À ne pas modifier : la navigation existante, hors l'entrée qui ouvre le journal.
- Hors périmètre : le filtre, la recherche, la pagination et l'écriture d'une entrée.

## Références

- `sc-007` — l'écran du journal des décisions
- `experience#d7` — format des dates
- contrat `decision-log` (`decision-log.yaml`) — route de lecture du journal des décisions d'un vault
- `agf-studio-front:src/app/artifacts/` — la page et l'historique d'un artefact

## Décisions

- **d1** · 2026-10-22 · Verdict global : bon. L'écran couvre req-026#ac1, ac4, ac7 à ac11 et la date en JJ/MM/AAAA (c1). Moyenne : aucun critère ne vérifie l'entrée de navigation qui ouvre le journal, ni ne lui donne de data-testid (sc-007, « Accès depuis » [hypothèse]). Faible : sc-007#st5 dit « inconnu » pour la date là où req-026#ac10 dit « inconnue ». Correction : ajouter un critère propre à la story pour l'entrée de navigation, et aligner sc-007#st5.
  - Raison : Revue de conception de ftr-006 (ftr-006#d7).
  - Décidé par : reviewer
- **d2** · 2026-10-22 · Passage au statut ready confirmé pour les stories de ftr-006 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d3** · 2026-10-23 · Revue du code : passed au tour 2 (run code-reviewer-d6c57a6c) : Réussite, tour 2. F1 est corrigé : sur les captures, les liens du journal et de la navigation du vault sont maintenant en navy. F2 n'est pas corrigé et reste minor (repli inutile dans state()). Le delta n'apporte aucun nouveau retour.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d4** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-22 · sandbox-product-20261022t230028z-ftr-006-build-sty-064/build-11 · agf-studio-acceptance@f70b5d7c3d113d0f1e172cf51c7110cdd4c8dd38, agf-studio-front@bd7c08b01b414277a862308ff3a35ebf59ac6d3c · build passed, unit passed, contract skipped, accessibility passed, acceptance passed
