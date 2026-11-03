---
id: sc-007
type: screen
title: "Journal des décisions"
status: draft
template_version: 2
journeys: [jrn-008]
prototype: null
---

# sc-007 · Journal des décisions

## Rôle

Lire les décisions et les questions du vault, du plus récent au plus ancien, chacune avec l'artefact dont elle vient (`req-026`)

## Accès depuis

La vue Journal de la barre de sc-004, dans le même onglet que Contenu et Historique. La frise est visible directement, sans accordéon préalable. Les entrées de l’API restent filtrées par origin égal à la clé canonique, y compris celles dont la source est history. Aucun accès générique dans la navigation ; indisponibilité et vide restent distincts.

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Journal vide | Message d'état « Le journal des décisions est vide. » (`req-026#ac4`) |
| st2 | Vault sans artefact | Remplacé par st1 : un vault sans artefact n'a aucune entrée, et le journal dit qu'il est vide comme en st1 (`req-026#ac4`) ; aucun test ne le distingue de st1 |
| st3 | Journal indisponible | Quand la lecture du journal échoue ou dépasse le délai, message d'état « Le journal des décisions est indisponible pour le moment. Réessayez dans quelques instants. » `[hypothèse]` pour la phrase ; il ne dit jamais que le journal est vide (`req-026#ac8`) |
| st4 | Question déplacée | La ligne de la question montre l'état moved et l'artefact de destination ; la question écrite dans la destination a sa propre ligne (`req-026#ac9`) |
| st5 | Entrée sans date ou sans rôle | L'entrée s'affiche avec « inconnue » à la place de la date et « inconnu » à la place du rôle, après toutes les entrées datées ; les autres entrées s'affichent normalement (`req-026#ac10`) |
| st6 | Artefact d'origine introuvable | La ligne montre la clé de l'artefact d'origine suivie de « introuvable », comme une ligne de lien (`req-020#ac3`), et ne mène à aucune page (`req-026#ac11`) |
| st7 | Deux entrées de même ID dans un artefact | Chaque ligne de l'entrée, corrigée puis remplacée, montre sa raison d'historique (`req-026#ac12`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Ancien accès au journal, conservé comme repère historique | `decision-log-nav-link` |
| Vue Journal du lecteur (présent dans le code) | `artifact-journal-view` |
| Journal direct (présent dans le code) | `artifact-journal` |
| Actualiser ou réessayer le journal (présent dans le code) | `artifact-journal-refresh` |
| Liste du journal des décisions | `decision-log-list` |
| Une entrée du journal | `decision-log-entry` |
| Date d'une entrée | `decision-log-entry-date` |
| Texte d'une entrée | `decision-log-entry-text` |
| Rôle d'une entrée | `decision-log-entry-role` |
| État ou raison d'une entrée | `decision-log-entry-state` |
| Artefact d'origine d'une entrée | `decision-log-entry-origin-artifact` |
| Mention de la décision remplacée | `decision-log-entry-replaces` |
| Message de journal vide | `decision-log-empty-message` |
| Message de journal indisponible | `decision-log-unavailable-message` |
| Artefact de destination d'une question déplacée | `decision-log-entry-destination` |
| Artefact d'origine marqué introuvable | `decision-log-entry-origin-missing` |

## Interactions

La frise affiche directement les décisions et questions, de la plus récente à la plus ancienne, avec un marqueur creux, le type, la référence, la date, l’état ou la raison historique et le texte. Le rôle, la source, les remplacements et les déplacements restent accessibles ; le texte est échappé et se replie sans troncature.

Une petite commande à icône porte le nom accessible et l’infobulle « Actualiser le journal », ou « Réessayer le journal » après erreur. Elle est désactivée pendant la lecture. Aucun grand bouton textuel ni retour à l’aperçu n’est ajouté sous la frise. La barre de vues permet de revenir à Contenu ou Historique.

Quitter la vue, masquer l’onglet ou changer d’espace/session annule la lecture active et empêche une ancienne réponse d’être affichée dans le nouveau contexte. Une ancre du document conserve sa priorité et ouvre Contenu. Les mêmes entrées courantes/historiques et questions ouvertes restent visibles : la présentation ne fusionne pas le journal avec l’historique Git.

[observé] Front `4140e0b`, composants `artifact-page`, `artifact-history` et `decision-log` ; vérification sur données de test isolées à 800 et 1440 px : vues, navigation précédente/suivante, rechargement, comparaison et absence de débordement. Ces observations ne valent ni acceptation globale des stories ni preuve d’un fournisseur réel.

## Décisions

- **d1** · 2026-10-22 · L'entrée de la navigation qui ouvre le journal porte l'identifiant de test decision-log-nav-link, et st5 dit « inconnue » pour la date, comme req-026#ac10.
  - Raison : Constats de la revue de conception de ftr-006 (ftr-006#d7, sty-064#d1) : aucun identifiant ne désignait l'entrée de navigation, et st5 disait « inconnu » pour la date.
  - Décidé par : UX designer
- **d2** · 2026-10-29 · Repositories liés se trouve sous Méthode. Aucun accès global « Tous les artefacts » ni Journal des décisions n'est affiché. Le journal est ouvert depuis la lecture de l'artefact qui porte des entrées, courantes ou historiques ; le client filtre le journal existant par Entry.origin égal à sa clé canonique, en conservant les sources et raisons historiques. Une erreur du journal reste une erreur, jamais la preuve qu'il n'existe aucune entrée. Comptes et filtre de statut de l'aperçu ouvrent toujours la liste filtrée au centre ; arbre, recherche et trois panneaux restent inchangés.
  - Raison : Le contexte est porté par origin dans le contrat existant, historique compris.
  - Décidé par : UX designer
- **d4** · 2026-11-03 · [déclaré] La vue Journal de l’artefact montre directement sa frise, sans accordéon ni retour à l’aperçu en pied. Une petite icône Actualiser/Réessayer avec nom accessible remplace le grand bouton. Filtrage d’origine, ordre, dates, rôles, états, raisons historiques, remplacements et destinations restent visibles. Une vue inactive annule sa lecture ; indisponibilité n’est jamais assimilée au vide.
  - Raison : Demande explicite du product owner à partir de l’écran Journal. Front 4140e0b ; observations isolées à 800/1440 px, sans débordement ni violation axe détectée dans ces fixtures. Ce constat ne modifie ni les données ni les statuts des artefacts.
  - Remplace : sc-007#d3
  - Décidé par : UX designer, réconciliation des demandes du product owner
_1 décision remplacée, voir l'historique._
