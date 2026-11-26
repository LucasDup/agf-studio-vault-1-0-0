---
id: sty-133
type: story
title: "Le raccourci de recherche et les raccourcis clavier sont indiqués à l'écran"
status: done
template_version: 1
requirements: [req-069]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-133 · Le raccourci de recherche et les raccourcis clavier sont indiqués à l'écran

## Description

Dans la coque, le membre voit le raccourci clavier de chaque action qui en a un et ouvre la liste des raccourcis avec `?`, comme le fait la maquette (req-069).

## Critères d'acceptation

1. **Le raccourci de recherche est indiqué et actif** (`sty-133#c1`)
   **Étant donné** l'espace ouvert sur n'importe quel écran
   **Quand** le membre appuie sur ⌘K (Ctrl+K hors macOS) hors d'un champ de saisie
   **Alors** la palette de recherche s'ouvre avec le focus dans son champ
   **Et** l'action « Rechercher » du rail affiche « ⌘K » (« Ctrl+K » hors macOS) comme indication de raccourci
2. **Les panneaux se replient au clavier** (`sty-133#c2`)
   **Étant donné** l'espace ouvert
   **Quand** le membre appuie sur ⌘B, ⌘J ou ⌘\
   **Alors** la navigation, le panneau de conversation ou le panneau de lecture se replie ou se rouvre, comme son bouton le fait
   **Et** le bouton correspondant porte le raccourci dans son infobulle et son nom accessible
3. **Les onglets se parcourent et se ferment au clavier** (`sty-133#c3`)
   **Étant donné** plusieurs onglets d'artefacts ouverts
   **Quand** le membre appuie sur ⌘⇧→ ou ⌘⇧←
   **Alors** l'onglet suivant ou précédent devient courant
   **Et** ⌘⌫ ferme l'onglet courant
4. **La feuille des raccourcis** (`sty-133#c4`)
   **Étant donné** l'espace ouvert
   **Quand** le membre appuie sur `?` hors d'un champ de saisie
   **Alors** une fenêtre « Raccourcis clavier » liste exactement les raccourcis actifs de l'application, chacun avec sa touche et son effet
   **Et** Échap la ferme et rend le focus à l'élément qui l'avait
5. **La palette dit ses touches** (`sty-133#c5`)
   **Étant donné** la palette de recherche ouverte
   **Alors** son pied indique « ↑ ↓ choisir · ⏎ ouvrir · Échap fermer »

## À préserver

- À ne pas modifier : le comportement du compositeur de conversation (Entrée envoie), la recherche elle-même (artefacts seulement).
- Aucune nouvelle conversation par raccourci tant que ⌘N est réservé par le navigateur (src-013 §8.9).

## Références

- sc-017, src-013 — §1 et §8.9 (⌘N réservé par Chrome et Edge), design#q15
- `agf-studio-front:src/app/workspace/workspace.component.html` — le rail et la palette

## Décisions

- **d1** · 2026-11-06 · [hypothèse] Les raccourcis suivent les liaisons de design#d31 : ⌘K, ⌘B, ⌘J, ⌘\, ⌘⇧←/→, ⌘⌫, `?` et Échap ; pas de ⌘N ni de ⌘⇧O ; indication en `kbd` dans le rail, en infobulle ailleurs.
  - Raison : Le coordinateur fixe les touches pour le builder, ⌘N étant réservé par les navigateurs.
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06
- **d2** · 2026-11-06 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst, sous délégation du product owner, 2026-11-06
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06
- **d3** · 2026-11-06 · Preuve de clôture de sty-133 : merge front `4418f8c` (une table `workspace/shortcuts.ts` lue par l'écouteur et par la feuille ; ⌘K ou Ctrl+K, ⌘B, ⌘J, ⌘\, ⌘⇧←/→, ⌘⌫, `?` ; indications en `kbd` sur l'action de recherche du rail, en `title` et `aria-keyshortcuts` ailleurs ; pied de la palette « ↑ ↓ choisir · ⏎ ouvrir · Échap fermer »). Revue R3 : merge. [hypothèse] Suites : le bouton de fermeture propre au panneau de conversation ne porte pas d'indication ⌘J (son fichier appartient au panneau runtime) ; ⌘\ demande Option ou AltGr sur les claviers français et l'écouteur rejette `altKey` (question de design sur design#d31) ; palette ouverte, `?` empile la feuille et les raccourcis des panneaux agissent derrière elle (question de design).
  - Raison : Les critères de la story sont tenus par les tests de la branche et par la revue R3 ; les trois suites relèvent du UX designer ou du product owner, pas de cette tranche.
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d4** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
