---
id: sc-017
type: screen
title: "Coque commune et composants partagés de l'espace"
status: draft
template_version: 2
journeys: [jrn-009, jrn-013, jrn-014]
prototype: null
---

# sc-017 · Coque commune et composants partagés de l'espace

## Rôle

Reconnaître l'application et l'espace sous le bandeau commun, et lire un statut, une attente ou un état sans contenu de la même façon sur chaque écran (`req-069`, `req-070`, `req-071`).
Naviguer dans l'arbre, ouvrir des artefacts à onglets au centre et garder le panneau de conversation à droite ; masquer et restaurer ces deux panneaux et retrouver un artefact par son titre ou son ID (`experience#d19`, `experience#d21`).

## Accès depuis

Tout écran de l'espace : le bandeau `design#cp12` s'ouvre en tête de chacun, et la pastille `design#cp1`, le squelette `design#cp29` et le message d'état `design#cp8` sont les composants que ces écrans reprennent.

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Contenu attendu | Le squelette `design#cp29` prend la place du contenu, sous le bandeau déjà affiché (`req-071#ac1`, `req-071#ac2`) |
| st2 | Écran sans contenu | Le message d'état `design#cp8` dit une phrase et donne une sortie, sous le bandeau (`req-071#ac3`, `req-071#ac4`, `req-071#ac5`, `req-071#ac6`) |
| st3 | Artefact et panneau de conversation visibles | Arbre à gauche, onglets d'artefacts au centre et panneau de conversation à droite (`experience#d21`) |
| st4 | Panneau artefact masqué | Le panneau de conversation récupère l'espace ; l'arbre, un lien du panneau de conversation ou un résultat de recherche rouvre le panneau sur l'artefact choisi, sans doublonner son onglet (`experience#d19`) |
| st5 | Panneau de conversation masqué | Le contenu central récupère l'espace ; un accès en bas à droite permet de restaurer la conversation et le brouillon sans nouvelle conversation (`experience#d21`) |
| st6 | Deux panneaux masqués | L'arbre et la recherche restent accessibles pour ouvrir un artefact ; l'accès en bas à droite permet de rouvrir le panneau de conversation. Le contenu de la zone libérée reste à préciser. |
| st7 | Résultats de recherche | Recherche sur le titre ou l'ID, même partiel ; titre, type et statut, regroupés entre Product Knowledge et Product Delivery ; un résultat ouvre ou sélectionne l'onglet central (`experience#d19`) |
| st8 | Recherche sans résultat | Un message dit qu'aucun artefact ne correspond ; la saisie reste disponible pour être corrigée. Proposition de texte `[hypothèse]` : « Aucun artefact ne correspond à cette recherche. » |
| st9 | Panneau artefact restauré | Les onglets conservés retrouvent leur position de lecture ; si la restauration vient d'un lien, de l'arbre ou de la recherche, l'artefact demandé est sélectionné (`experience#d21`) |

## Éléments et identifiants de test

Chaque identifiant de ce tableau est porté par le composant lui-même, une seule fois : l'écran qui l'emploie garde son propre identifiant sur l'élément qui l'entoure (par exemple `artifact-page-status-badge` autour de `status-badge`).

| Élément | data-testid |
|---|---|
| Bandeau commun de l'espace | `shell-banner` |
| Nom de l'application dans le bandeau | `shell-banner-logo` |
| Nom de l'espace dans le bandeau | `shell-banner-space` |
| Pastille de statut | `status-badge` |
| Message d'état | `state-message` |
| Titre d'un message d'état | `state-message-title` |
| Phrase d'un message d'état | `state-message-text` |
| Sortie d'un message d'état | `state-message-exit` |
| Squelette de chargement | `loading-skeleton` |
| Un bloc du squelette de chargement | `loading-skeleton-block` |
| Arbre de navigation (proposé) | `shell-artifact-tree` |
| Section de l'arbre (proposé) | `shell-tree-section` |
| Artefact de l'arbre (proposé) | `shell-tree-artifact` |
| Panneau central (proposé) | `shell-artifact-pane` |
| Barre d'onglets (proposé) | `shell-artifact-tabs` |
| Onglet d'artefact (proposé) | `shell-artifact-tab` |
| Fermer un onglet (proposé) | `shell-artifact-tab-close` |
| Masquer le panneau artefact (proposé) | `shell-artifact-pane-hide` |
| Rouvrir le panneau artefact (proposé) | `shell-artifact-pane-show` |
| Recherche par titre ou ID (proposé) | `shell-artifact-search-input` |
| Résultats de recherche (proposé) | `shell-artifact-search-results` |
| Résultat de recherche (proposé) | `shell-artifact-search-result` |
| Message de recherche sans résultat (proposé) | `shell-artifact-search-empty` |
| Accès de réouverture du panneau de conversation (proposé) | `shell-chat-reopen` |

## Interactions

Les règles d'ouverture commune, d'onglets et de restauration sont celles de l'experience ; les identifiants ci-dessus sont proposés pour la cible, pas constatés dans le code.
Le bandeau conserve l'identité de l'espace ; l'arbre porte la navigation de la cible.
Les largeurs, les raccourcis, le traitement des onglets nombreux et la conservation après rechargement ou reconnexion restent à préciser.

## Décisions

- **d1** · 2026-10-23 · Les éléments communs que ftr-010 introduit (le bandeau de design#cp12, la pastille de design#cp1, le message d'état de design#cp8 et le squelette de design#cp29) sont déclarés une seule fois, sur cet écran : le catalogue refuse le même identifiant sur deux écrans, et ces éléments sont un composant unique (req-070#ac4). L'écran qui emploie un composant garde son identifiant sur l'élément qui l'entoure, le composant porte le sien à l'intérieur.
  - Raison : Le juge de test de ftr-010 a marqué à clarifier 18 critères (req-068#ac2, req-069#ac1, ac2, ac4, req-070#ac1 à ac4, req-071#ac1 à ac6) dont les scénarios lisent shell-banner, status-badge, state-message et loading-skeleton sans que rien ne les déclare. Un identifiant par écran obligerait chaque écran à renommer un même composant et le tester à écrire un repère par écran. Alternative écartée : un identifiant préfixé par écran, soit une dizaine par écran.
  - Décidé par : UX designer

## Questions ouvertes

- **q1** · 2026-10-29 · open · Comment se comportent les onglets nombreux, la fermeture du dernier onglet, la recherche en cours ou en échec, la saisie vide et le classement des résultats ? Préciser aussi le retour du focus, l’accès générique de réouverture du panneau artefact, le contenu quand les deux panneaux sont masqués et la conservation après rechargement ou reconnexion. Seule la conservation lors du masquage dans la session est retenue.
  - Posée par : UX Designer
  - Responsable : UX Designer
  - Bloquante : non
- **q2** · 2026-10-29 · open · L’accès en bas à droite qui rouvre le panneau de conversation masqué prend-il la forme du bouton flottant restaurant le panneau proposé par l’UX Designer ? Son libellé, ses notifications (agent en cours, réponse disponible ou réponse attendue), son comportement sans conversation existante et l’absence de réouverture automatique restent à confirmer.
  - Posée par : UX Designer
  - Responsable : product owner d’agf-studio
  - Bloquante : non
