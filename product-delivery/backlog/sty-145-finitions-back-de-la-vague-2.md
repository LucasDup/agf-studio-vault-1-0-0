---
id: sty-145
type: story
title: "Finitions back de la vague 2"
status: done
template_version: 1
requirements: [req-046, req-023]
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-145 · Finitions back de la vague 2

## Description

Le back end reprend les écarts restés après la vague 2 : le saut du guide n'est écrit qu'après la lecture, le guide connexion allumée est prouvé en HTTP, et les tests et le README sont corrigés (req-046, req-023).

## Critères d'acceptation

- `req-046#ac1` « L'utilisateur de l'espace voit et fait chaque étape »
- `req-046#ac3` « Chaque membre peut sauter son guide »
- `req-023#ac1` « Un point par artefact, un trait par lien »

1. **Le saut n'est écrit qu'après la lecture** (`sty-145#c1`)
   **Étant donné** un `PATCH /api/v1/spaces/{trigramme}/setup` dont la lecture du vault échoue
   **Alors** la réponse est 503 et le saut du membre n'a pas été écrit, comme le contrat le dit
2. **Le guide connexion allumée est prouvé par HTTP** (`sty-145#c2`)
   **Étant donné** la connexion allumée
   **Alors** des tests HTTP prouvent 401 sans session, 403 hors de la liste de l'espace, et un saut rangé par pseudonyme
3. **Le libellé du délai dépassé du graphe est testé** (`sty-145#c3`)
   **Étant donné** le refus du graphe global pour délai dépassé
   **Alors** un test prouve le libellé renvoyé
4. **Le test de budget de la résolution auxiliaire ne dépend plus de la charge** (`sty-145#c4`)
   **Étant donné** `AuxiliaryResolutionTest` et son test des cent fichiers en conflit
   **Alors** il reste vert sous charge sans affaiblir ce qu'il prouve, ou le rapport dit pourquoi c'est impossible
5. **README** (`sty-145#c5`)
   **Étant donné** la section « Lancement local sans Docker »
   **Alors** elle dit `./mvnw` là où le script le lance

## À préserver

- À ne pas modifier : tout nouveau comportement ; les contrats.

## Références

- sty-137#d2, sty-141#d2

## Décisions

- **d1** · 2026-11-06 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d2** · 2026-11-06 · Preuve de sty-145 : fusion back `d95529e` (--no-ff), porte : `Tests run: 2004, Failures: 1, Errors: 0, Skipped: 23`, l'échec unique étant le bug-007 connu `LocalEvolutionGitTest.theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse`, `ci/build` 0. Le saut écrit seulement après la réussite de la lecture du vault, répondu depuis les mêmes faits (c1 : ordre lecture puis écriture prouvé par `verify(skips, never()).set` sur une lecture en échec) ; trois tests HTTP de la route setup connexion allumée (c2 : le double ne pose que l'attribut de requête, le vrai `LoginAccess` décide 401/403 et le saut est clé « pseudo-alice ») ; le libellé « échéance dépassée » du refus du graphe testé (c3 : c'est celui du handler) ; le README « Lancement local sans Docker » dit `./mvnw`. Revue R5 : fusion, lentille d'acceptation. Le c4 n'est pas changé et le rapport dit pourquoi, ce qui est la clause « ou le rapport dit pourquoi c'est impossible » du critère : le plafond de 3 s est codé en dur dans le runtime auxiliaire à `AuxiliaryRuntime` et échoue en premier sous charge, donc une calibration ne ferait que déplacer l'assertion du test lui-même ; un compteur d'invocations git demande une jointure dans le code principal hors de la story ; une page plus petite change ce que le test prouve ; mesuré à 1,31 s par page de 25 fichiers sur une machine au repos. Portes intermédiaires de la vague : sty-142 `5609951` 1990 tests, sty-143 `d0067c5` 1999, chacune avec le seul bug-007. [hypothèse] Suites : le filtre de connexion et le cookie de session de production ne sont pas exercés par le test autonome ; le texte d'aide de `ci/local-dev` dit encore `mvn` à sa ligne 16 ; le test de durée sensible à la charge demande une décision (une jointure de comptage dans le runtime auxiliaire, ou l'accepter comme sensible à la charge).
  - Raison : Les critères c1 à c3 et c5 sont vérifiés par la porte de la fusion et la revue R5 ; c4 est couvert par la clause du critère qui admet un rapport disant pourquoi c'est impossible.
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d3** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
