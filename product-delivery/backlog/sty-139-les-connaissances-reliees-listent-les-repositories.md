---
id: sty-139
type: story
title: "Les connaissances reliées listent les repositories et annoncent Neurones"
status: done
template_version: 1
requirements: [req-027]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-139 · Les connaissances reliées listent les repositories et annoncent Neurones

## Description

Le membre ouvre la page « Connaissances reliées » avec deux onglets, la liste des repositories déclarés et l'annonce qu'aucun espace Neurones n'est relié (req-027) ; rien de la liaison à Neurones n'est construit.

## Critères d'acceptation

- `req-027#ac1` « Chaque repository lié est listé » — la liste existante, inchangée, devient l'onglet Repositories

La navigation existe déjà : le front a le lien « Connaissances reliées » du rail (`method-repositories-link`) vers la page « Repositories liés » (route `vaults/:vault/repositories`) ; cette tranche lui ajoute la barre d'onglets de la maquette et l'onglet Neurones.

1. **Deux onglets** (`sty-139#c1`)
   **Étant donné** l'espace ouvert
   **Quand** le membre choisit « Connaissances reliées » dans la navigation
   **Alors** la page « Connaissances reliées » s'affiche avec deux onglets, Repositories et Neurones, Repositories ouvert sur la liste existante des repositories, et l'en-tête de l'interface dit « Connaissances reliées »
2. **Neurones annoncé** (`sty-139#c2`)
   **Étant donné** l'onglet Neurones
   **Alors** il montre « Aucun espace Neurones relié » et « Aucun espace Neurones n’est relié à agf-studio. Relier un espace Neurones apportera ses connaissances aux agents, à côté du vault et des repositories. Ce qui sera relié, et comment, reste à définir. », et son adresse se garde (route propre)
3. **Clavier** (`sty-139#c3`)
   **Étant donné** la page affichée
   **Alors** les onglets se parcourent au clavier, annoncent l'onglet actif, et l'adresse suit l'onglet
4. **Repositories inchangés** (`sty-139#c4`)
   **Étant donné** l'onglet Repositories
   **Alors** la liste, ses messages de vide et d'indisponibilité et ses identifiants de test sont ceux d'aujourd'hui

## À préserver

- À ne pas modifier : la liste des repositories elle-même et ses états ; lier, délier ou cloner un repository (req-066) ; tout ce qui touche Neurones au-delà de l'annonce (ftr-009, req-060 à req-063).

## Références

- sc-004 (la navigation), ftr-009#d3

## Décisions

- **d1** · 2026-11-06 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst, sous délégation du product owner, 2026-11-06
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06
- **d2** · 2026-11-06 · Preuve de sty-139 : fusion front `571c619` (--no-ff), portes vertes : 1585/0, wide 13, lint propre, build 1.04 MB ; un conflit dans `workspace.component.ts` (`routeHeading`) résolu par l'union. Barre d'onglets Repositories · Neurones sur « Connaissances reliées », route `vaults/:vault/neurones`, texte de la maquette repris tel quel, en-tête de l'interface sur les deux routes, flèches du clavier avec le focus conservé à travers la navigation, prouvées sur le vrai routeur. Revue R4 : correction d'abord (focus perdu avec NG0911 après une navigation aux flèches), puis fusion. [hypothèse] Suites : le drapeau de focus n'est pas remis à zéro quand une navigation est rejetée ; les onglets n'ont pas de lien vers un tabpanel ; req-027#ac1 est cité pour la liste existante.
  - Raison : Les critères sont vérifiés par les portes de la fusion et la revue R4.
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d3** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
