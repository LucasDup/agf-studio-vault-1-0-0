---
id: sc-005
type: screen
title: "Panneau latéral d'un artefact"
status: draft
template_version: 2
journeys: [jrn-007, jrn-008]
prototype: null
---

# sc-005 · Panneau latéral d'un artefact

## Rôle

Voir les liens sortants et entrants et le graphe local

## Accès depuis

Depuis le bloc repliable « Liens de cet artefact » dans la navigation gauche de sc-017, pour la lecture courante de sc-004 ; en compact, la commande existante de navigation y donne accès.

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Aucun lien sortant | La phrase « Cet artefact n'a aucun lien sortant. » (`req-020#ac2`) |
| st2 | Aucun lien entrant | La phrase « Aucun artefact ne pointe vers celui-ci. » (`req-021#ac3`) |
| st3 | Lien vers un ID absent du vault | L'ID s'affiche marqué « introuvable », à côté des liens qui se résolvent (`req-020#ac3`), et le graphe local montre un point « introuvable » relié à l'artefact (`req-022#ac4`) `[hypothèse]` |
| st4 | Artefact sans lien | Le graphe local montre un seul point, l'artefact lui-même (`req-022#ac3`) |
| st5 | Liens indisponibles | Quand la lecture des liens échoue ou dépasse le délai, le graphe local dit « Les liens de cet artefact sont indisponibles pour le moment. » `[hypothèse]` pour la phrase, sans montrer un graphe réduit au seul point de l'artefact ; le corps de la page de l'artefact reste affiché (`req-022#ac6`) |
| st6 | Point introuvable choisi | La page de l'artefact reste affichée, et un message dit « L'artefact <ID> est introuvable dans le vault. », avec l'ID du point choisi `[hypothèse]` pour la phrase (`req-022#ac10`) |
| st7 | Liens repliés | Le titre et la clé de l’artefact courant restent visibles dans la navigation ; ouvrir restitue le graphe et son complément de liens, sans annoncer une absence de liens. |
| st8 | Navigation compacte | La commande de navigation de sc-017 donne accès au bloc et aux artefacts ; choisir un artefact retourne à la lecture. |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Bloc des liens de l’artefact dans la navigation gauche | `artifact-links-panel` |
| Commande de repli des liens (proposé) | `artifact-links-toggle` |
| Titre et clé de l’artefact courant (proposé) | `artifact-links-context` |
| Liste des liens sortants | `artifact-links-outgoing` |
| Liste des liens entrants | `artifact-links-incoming` |
| Une ligne de lien | `artifact-links-item` |
| ID d'une ligne de lien | `artifact-links-item-id` |
| Titre d'une ligne de lien | `artifact-links-item-title` |
| Statut d'une ligne de lien | `artifact-links-item-status` |
| Lien marqué introuvable | `artifact-links-missing-link` |
| Message d'absence de lien sortant | `artifact-links-outgoing-empty-message` |
| Message d'absence de lien entrant | `artifact-links-incoming-empty-message` |
| Graphe local | `artifact-local-graph` |
| Nœud du graphe local | `artifact-local-graph-node` |
| Trait du graphe local, porteur de son sens : `data-source` donne l'ID de l'artefact qui cite, `data-target` l'ID de l'artefact cité | `artifact-local-graph-edge` |
| Message de liens indisponibles du graphe local | `artifact-local-graph-unavailable-message` |
| Message d'un point introuvable choisi | `artifact-local-graph-missing-message` |
| Agrandir le graphe (proposé) | `artifact-local-graph-zoom-in` |
| Réduire le graphe (proposé) | `artifact-local-graph-zoom-out` |
| Recentrer le graphe (proposé) | `artifact-local-graph-recenter` |
| Déplier les liens textuels (proposé) | `artifact-links-list-toggle` |

## Interactions

Les liens sortants et entrants et le graphe local de sc-005 rejoignent la navigation gauche existante, dans « Liens de cet artefact », repliable, identifié par le titre et la clé de l’artefact courant. Le petit graphe interactif est la vue principale de « Liens de cet artefact » à gauche : artefact courant au centre, voisins en cercles, traits actualisés quand un voisin est déplacé. Zoom, déplacement du fond et recentrage restent locaux à la vue ; survol ou focus souligne les connexions, clic ou Entrée ouvre la cible canonique sans changer le contexte de conversation. Les listes de liens natifs restent un complément dépliable accessible, après le graphe. Aucun nouveau graphe global, profondeur API ou choix de bibliothèque. Clavier : nœuds accessibles, zoom/recentrage par boutons nommés et déplacement par commandes clavier ; les listes offrent la même navigation sans glisser. Réduction des mouvements respectée, sans animation continue imposée. Un changement d’artefact invalide la réponse et les interactions de l’ancien contexte ; introuvable, absence de lien, chargement et erreur restent distincts. Arbre, recherche, Méthode, Product Knowledge et Product Delivery restent accessibles ; aucune quatrième colonne ni panneau de liens à droite. Changer d’onglet actualise ce contexte sans changer celui de la conversation ; masquer la lecture conserve sa dernière cible, et un espace sans artefact courant ne montre pas les liens d’un autre artefact. Sur grand écran, le corps bénéficie de toute la largeur ainsi libérée.

À 700 px et moins, la commande de navigation existante montre la navigation gauche et son contexte ; sélectionner un artefact revient au lecteur. Navigation et lecture restent toutes deux accessibles par cette commande, avec focus utilisable. Entre 701 et 800 px, la navigation reste présente et le lecteur garde ses espacements compacts. Cette adaptation ne vaut que pour la composition lecture/navigation demandée : elle remplace ici l’ancienne exclusion sous 1280 px, sans promettre une refonte mobile générale.

Le repli masque le contenu sans le confondre avec une absence de liens. La commande annonce son état déplié/replié et fonctionne au clavier. Les identifiants existants de liens et de graphe sont conservés.

## Décisions

- **d1** · 2026-10-23 · Le trait du graphe local a un identifiant de test, `artifact-local-graph-edge`, un par trait. Le sens du lien se lit sur le trait par deux attributs : `data-source` porte l'ID de l'artefact qui cite et `data-target` l'ID de l'artefact cité. Pour req-022#ac1, un trait relie A à B quand `data-source` vaut l'ID de A et `data-target` celui de B, et un trait relie C à A quand `data-source` vaut l'ID de C et `data-target` celui de A.
  - Raison : L'étape tester de sty-061 n'avait aucun repère pour asserter les traits de req-022#ac1 (« dans le sens du lien ») : le catalogue ne donnait que les nœuds (sty-061#q2). Un seul identifiant avec deux attributs évite un identifiant par sens. Unicité vérifiée sur tous les écrans par `links.py testids`.
  - Décidé par : UX designer
- **d2** · 2026-10-23 · Le panneau des liens, que la page d'un artefact place à côté de sa colonne de lecture, a un identifiant de test, `artifact-links-panel` ; il contient les listes de liens sortants et entrants et le graphe local, qui gardent les leurs.
  - Raison : Le juge de test de ftr-010 a marqué à clarifier req-074#ac3 et req-074#ac4, dont les scénarios mesurent le panneau entier (req-074#ac3). Les deux listes déclarées en sont des parties, pas le panneau.
  - Décidé par : UX designer
- **d3** · 2026-10-29 · [déclaré] Les liens sortants et entrants et le graphe local de sc-005 rejoignent la navigation gauche existante, dans « Liens de cet artefact », repliable, identifié par le titre et la clé de l’artefact courant. Les listes précèdent le graphe. Arbre, recherche, Méthode, Product Knowledge et Product Delivery restent accessibles ; aucune quatrième colonne ni panneau de liens à droite. Changer d’onglet actualise ce contexte sans changer celui de la conversation ; masquer la lecture conserve sa dernière cible, et un espace sans artefact courant ne montre pas les liens d’un autre artefact. Sur grand écran, le corps bénéficie de toute la largeur ainsi libérée. À 700 px et moins, la commande de navigation existante montre la navigation gauche et son contexte ; sélectionner un artefact revient au lecteur. Navigation et lecture restent toutes deux accessibles par cette commande, avec focus utilisable. Entre 701 et 800 px, la navigation reste présente et le lecteur garde ses espacements compacts. Cette adaptation ne vaut que pour la composition lecture/navigation demandée : elle remplace ici l’ancienne exclusion sous 1280 px, sans promettre une refonte mobile générale.
  - Raison : La direction utilisateur remplace le placement physique historique de sc-005#d2 ; ses identifiants de test et tous les comportements de liens/graphe sont conservés.
  - Décidé par : UX designer, correction auteur de mission 36
- **d4** · 2026-10-29 · Direction explicite mission47 : petit graphe interactif principal dans le contexte gauche, artefact courant centré, voisins circulaires déplaçables, traits à jour, zoom/pan/recentrage, connexions au survol/focus et ouverture canonique. Liens natifs en complément dépliable. Manquant/vide/indisponible, clavier/mouvement réduit, contexte périmé et identifiants existants conservés. Commandes zoom-in/zoom-out/recenter et list-toggle ajoutées comme IDs proposés.
  - Raison : [déclaré] Petit graph dynamique comme Obsidian ; pas de quatrième colonne, graphe global, nouvelle profondeur d’API ou bibliothèque imposée. Front32a implémente, aucune clôture revendiquée.
  - Décidé par : UX designer, auteur mission47
