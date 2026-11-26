---
id: sty-140
type: story
title: "Finitions du front après la vague maquette"
status: done
template_version: 1
requirements: [req-053, req-023]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-140 · Finitions du front après la vague maquette

## Description

Le front reprend les écarts restés après la vague maquette (libellés d'état, couleurs du rail, raccourci du panneau, diagrammes, titre et gestes du graphe, base de lint) sans nouveau comportement (req-053, req-023).

## Critères d'acceptation

- `req-053#ac1` « La liste montre l'état de chaque conversation » — les cinq états d'une conversation s'écrivent partout de la même façon
- `req-023#ac1` « Un point par artefact, un trait par lien » — les gestes du graphe global partagés avec le graphe local

1. **Un seul libellé d'état** (`sty-140#c1`)
   **Étant donné** le menu des conversations du panneau de conversation
   **Alors** il écrit les cinq états avec les libellés de la page « Mes conversations » (en cours, en attente de « OK », fusionnée, abandonnée, perdue), depuis la même source
2. **Couleurs du rail** (`sty-140#c2`)
   **Étant donné** la liste des conversations du rail
   **Alors** chacun des cinq états a sa couleur, et aucun état absent du contrat n'en a
3. **Raccourci du panneau** (`sty-140#c3`)
   **Étant donné** le bouton de fermeture du panneau de conversation
   **Alors** il porte l'indice ⌘J comme les autres commandes
4. **Diagrammes de la méthode** (`sty-140#c4`)
   **Étant donné** une page d'aide de la méthode avec un bloc mermaid
   **Alors** le diagramme est dessiné comme dans un artefact
5. **Titre de la page du graphe** (`sty-140#c5`)
   **Étant donné** la route du graphe global
   **Alors** l'en-tête de l'interface montre son titre comme les autres pages
6. **Gestes partagés** (`sty-140#c6`)
   **Étant donné** les deux graphes
   **Alors** leurs gestes (molette, glisser, clavier) viennent d'un seul module, sans changement de comportement
7. **Base de lint réduite** (`sty-140#c7`)
   **Étant donné** `ci/lint`
   **Alors** sa base de violations ne compte que les violations présentes et le message « baselined violation fixed » n'apparaît plus

## À préserver

- À ne pas modifier : tout nouveau comportement ; les tokens de `tokens.css` ; les routes et le gabarit du rail (`app.routes.ts`, `workspace.component.html`).

## Références

- design#d31, design#d32, design#d33, sty-136#d4

## Décisions

- **d1** · 2026-11-06 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst, sous délégation du product owner, 2026-11-06
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06
- **d2** · 2026-11-06 · Preuve de sty-140 : fusion front `21c22d1` (--no-ff), portes vertes : compact 1579/0, wide 13, lint « no new violations » avec `check-tokens: clean`, build 1.04 MB. Les états du panneau viennent de `conversation-state.ts` ; couleurs du rail : en cours navy, en attente de « OK » sun, fusionnée photon, abandonnée muted, perdue red, `bloquee` retiré ; indice ⌘J sur le bouton de fermeture du panneau, `shortcuts.ts` déplacé dans `shared/` ; mermaid dessiné dans method-help ; en-têtes de l'interface pour le graphe et « Mes conversations », leur `h1` de page remplacé par un nom accessible ; `GraphGestures` partagé par les deux graphes, leurs deux specs inchangées ; base de lint réduite d'une violation. Revue R5 : fusion. [hypothèse] Suites : la prose de la méthode prend la classe `body` pour réutiliser les styles de diagramme ; un `querySelector` par rendu.
  - Raison : Les critères c1 à c7 sont vérifiés par les portes de la fusion et la revue R5.
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d3** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
