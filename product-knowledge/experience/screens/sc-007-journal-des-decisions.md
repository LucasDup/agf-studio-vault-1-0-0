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

Le bloc Journal des décisions, fermé par défaut, situé après le corps Markdown complet de la lecture de l’artefact qui possède des entrées courantes ou historiques. Le titre précise sa clé ; filtrer les entrées de l'API existante par origin, sans perdre celles dont source vaut history. Aucun accès générique dans la navigation. En cas d'erreur, présenter l'indisponibilité et Réessayer ; ne pas conclure à un journal vide.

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
| Accès au journal dans le contexte de l’artefact | `decision-log-nav-link` |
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

Historique et Journal des décisions se trouvent tous deux après le corps Markdown complet dans la lecture de l’artefact ; le journal est fermé par défaut, avec les états vide, indisponible et Réessayer distincts. Son ouverture et la position du lecteur se conservent lors du masquage/restauration ; une ancre explicite du corps garde sa priorité. Les entrées courantes, historiques et les questions ouvertes restent accessibles, filtrées par l’origine exacte de l’artefact. Le texte long et les métadonnées du journal se replient sans troncature ni débordement du lecteur. Aucun regroupement Git/méthode n’est implicitement adopté par ce placement.

## Décisions

- **d1** · 2026-10-22 · L'entrée de la navigation qui ouvre le journal porte l'identifiant de test decision-log-nav-link, et st5 dit « inconnue » pour la date, comme req-026#ac10.
  - Raison : Constats de la revue de conception de ftr-006 (ftr-006#d7, sty-064#d1) : aucun identifiant ne désignait l'entrée de navigation, et st5 disait « inconnu » pour la date.
  - Décidé par : UX designer
- **d2** · 2026-10-29 · Repositories liés se trouve sous Méthode. Aucun accès global « Tous les artefacts » ni Journal des décisions n'est affiché. Le journal est ouvert depuis la lecture de l'artefact qui porte des entrées, courantes ou historiques ; le client filtre le journal existant par Entry.origin égal à sa clé canonique, en conservant les sources et raisons historiques. Une erreur du journal reste une erreur, jamais la preuve qu'il n'existe aucune entrée. Comptes et filtre de statut de l'aperçu ouvrent toujours la liste filtrée au centre ; arbre, recherche et trois panneaux restent inchangés.
  - Raison : Le contexte est porté par origin dans le contrat existant, historique compris.
  - Décidé par : UX designer
- **d3** · 2026-10-29 · [déclaré] Historique et Journal des décisions se trouvent tous deux après le corps Markdown complet dans la lecture de l’artefact ; le journal est fermé par défaut, avec les états vide, indisponible et Réessayer distincts. Son ouverture et la position du lecteur se conservent lors du masquage/restauration ; une ancre explicite du corps garde sa priorité. Les entrées courantes, historiques et les questions ouvertes restent accessibles, filtrées par l’origine exacte de l’artefact. Le texte long et les métadonnées du journal se replient sans troncature ni débordement du lecteur. Aucun regroupement Git/méthode n’est implicitement adopté par ce placement.
  - Raison : Placement et repli éprouvés sur le frontend 5849729 par report34 ; ceci n’adopte pas une nouvelle chronologie ni une correspondance entre commit et décision.
  - Décidé par : UX designer, correction auteur de mission 36
