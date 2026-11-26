---
id: sty-138
type: story
title: "Le guide de premier usage s'affiche, se saute et se reprend"
status: done
template_version: 1
requirements: [req-046]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-138 · Le guide de premier usage s'affiche, se saute et se reprend

## Description

Le membre voit son guide de premier usage à l'ouverture de l'espace, avec ses quatre étapes, et le saute ou le reprend depuis la navigation (req-046) ; le calcul des étapes est celui du back (sty-137).

## Critères d'acceptation

- `req-046#ac1` « L'utilisateur de l'espace voit et fait chaque étape »
- `req-046#ac3` « Chaque membre peut sauter son guide »
- `req-046#ac4` « Un guide sauté se reprend »
- `req-046#ac6` « Les étapes se font dans n'importe quel ordre »
- `req-046#ac7` « Toutes les étapes faites »

1. **Quatre étapes à l'ouverture** (`sty-138#c1`)
   **Étant donné** un espace ouvert dont le guide du membre est en-cours
   **Quand** la page de l'espace s'affiche
   **Alors** le guide montre ses quatre étapes (`setup-steps`, `setup-step`), chacune avec sa marque faite (`setup-step-done`) ou à faire (`setup-step-todo`), la première non faite ouverte (`setup-step-current`), à la place de la progression
2. **Étape faite hors de l'ordre** (`sty-138#c2`)
   **Étant donné** une étape faite après une étape à faire placée avant elle
   **Alors** la marque faite est sur la bonne étape et la première non faite de la liste est l'étape ouverte
3. **Passer le guide** (`sty-138#c3`)
   **Étant donné** le guide affiché
   **Quand** le membre choisit « Passer le guide » (`setup-skip-button`)
   **Alors** le guide disparaît pour lui, la progression prend sa place, et la commande de reprise apparaît dans la navigation
4. **Reprendre depuis la navigation** (`sty-138#c4`)
   **Étant donné** un guide sauté
   **Quand** le membre choisit la reprise dans la navigation (`setup-resume-button`)
   **Alors** son guide s'ouvre sur la première étape non faite
5. **Toutes les étapes faites** (`sty-138#c5`)
   **Étant donné** un guide termine
   **Alors** ni le guide ni la commande de reprise ne s'affichent, et la progression s'affiche à leur place
6. **Guide indisponible** (`sty-138#c6`)
   **Étant donné** un back end qui répond 503 ou ne répond pas
   **Alors** le message « Le guide est indisponible pour le moment. Réessayez dans quelques instants. » s'affiche (`setup-unavailable-message`) et aucune étape n'est montrée à faire
7. **Chaque étape mène à son écran** (`sty-138#c7`)
   **Étant donné** une étape à faire ouverte
   **Alors** elle dit en une phrase ce qui la fait passer faite et propose un accès vers l'écran où cela se fait (connexions : la saisie des jetons ; repositories liés : la page « Connaissances reliées » ; inbox et démarrage : une nouvelle conversation) `[hypothèse]` pour les phrases

## À préserver

- À ne pas modifier : les écrans propres à chaque étape (jetons, repositories, inbox, PRD) ; la liste des repositories déclarés et ses boutons « Lier » (sc-012 st15 à st34), qui attendent req-066 ; le calcul des étapes, qui est celui du back (sty-137).

## Références

- sc-012 (st8, st9, st11, st12, st13, st14), ftr-004#d36

## Décisions

- **d1** · 2026-11-06 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst, sous délégation du product owner, 2026-11-06
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06
- **d2** · 2026-11-06 · Preuve de sty-138 : fusion front `00d47ae` (--no-ff), portes vertes = porte de la vague front : 1594/0, wide 13, lint propre, build 1.05 MB. Composant dans `src/app/shared/guide/`, le service de progression expose le trigramme résolu (pas de seconde lecture des bindings) ; huit testids de sc-012 ; saut et reprise par membre ; message d'indisponibilité verbatim ; un PATCH refusé garde le guide connu et dit « Le changement n'a pas pu être enregistré. Réessayez dans quelques instants. » ; l'étape connexions renvoie vers `vaults/:vault/administration/gitlab`, repositories vers `vaults/:vault/repositories`, inbox et démarrage ouvrent une nouvelle conversation. Revue R3 : correction d'abord (la base de lint avait grossi : composant déplacé sous `shared/`, base inchangée), puis fusion. [hypothèse] Suites : la progression s'affiche jusqu'à la première réponse du guide ; un 503 du guide pendant un sondage cache la progression et la commande de reprise pour un membre qui a sauté (product owner : garder le dernier état connu ?) ; pas de spec pour 304, `Retry-After` et deux sauts rapides ; un clic de saut est ignoré pendant une lecture en cours ; le `currentStep` du serveur est lu mais l'étape ouverte est dérivée des étapes.
  - Raison : Les critères sont vérifiés par les portes de la fusion et la revue R3.
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d3** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
