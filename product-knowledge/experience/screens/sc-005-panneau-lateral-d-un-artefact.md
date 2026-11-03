---
id: sc-005
type: screen
title: "Liens d’un artefact"
status: draft
template_version: 2
journeys: [jrn-007, jrn-008]
prototype: null
---

# sc-005 · Liens d’un artefact

## Rôle

Voir les liens sortants et entrants et le graphe local

## Accès depuis

Depuis la vue Liens de sc-004, dans l’onglet de l’artefact de la branche principale. Cette vue remplace le bloc de la navigation gauche ; elle ne crée aucune quatrième colonne.

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Aucun lien sortant | La phrase « Cet artefact n'a aucun lien sortant. » (`req-020#ac2`) |
| st2 | Aucun lien entrant | La phrase « Aucun artefact ne pointe vers celui-ci. » (`req-021#ac3`) |
| st3 | Lien vers un ID absent du vault | L'ID s'affiche marqué « introuvable », à côté des liens qui se résolvent (`req-020#ac3`), et le graphe local montre un point « introuvable » relié à l'artefact (`req-022#ac4`) `[hypothèse]` |
| st4 | Artefact sans lien | Le graphe dit « Aucun lien direct. » ; les listes donnent leurs états vides. Une citation de l’artefact vers lui-même ne crée pas de voisin. `[observé]` |
| st5 | Liens indisponibles | Quand la lecture des liens échoue ou dépasse le délai, le graphe local dit « Les liens de cet artefact sont indisponibles pour le moment. » `[hypothèse]` pour la phrase, sans montrer un graphe réduit au seul point de l'artefact ; le corps de la page de l'artefact reste affiché (`req-022#ac6`) |
| st6 | Point introuvable choisi | La page de l'artefact reste affichée, et un message dit « L'artefact <ID> est introuvable dans le vault. », avec l'ID du point choisi `[hypothèse]` pour la phrase (`req-022#ac10`) |
| st7 | Liens repliés | État historique du bloc latéral, conservé pour ses références ; la vue Liens n’utilise plus ce repli. Son absence à l’écran ne signifie pas absence de liens. |
| st8 | Navigation compacte | Les artefacts restent accessibles par sc-017 ; la vue Liens suit la largeur du lecteur, avec des libellés et commandes accessibles. |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Ancien bloc latéral, conservé comme repère historique | `artifact-links-panel` |
| Vue active des liens (présent dans le code) | `artifact-links-view` |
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

Le graphe local précède les listes sortantes et entrantes dans la vue Liens. Le centre est une capsule portant la clé de l’artefact ; les voisins sont des points libellés, les flèches conservent le sens réel des relations. Zoom, déplacement et recentrage sont locaux ; le survol ou le focus rend les connexions du nœud lisibles. Les noms complets restent accessibles même si un libellé est raccourci. Les listes textuelles restent consultables sans glisser le graphe.

Une relation vers soi-même est omise du graphe, sans réécrire le document source. Les relations de deux champs vers la même paire et dans le même sens restent regroupées ; les sens opposés sont distincts. L’absence de voisin, un ID introuvable et un échec de lecture sont trois états différents.

Seule la vue Liens de l’onglet actif charge les relations. Changer de vue, d’artefact, de session ou d’espace invalide les lectures précédentes ; aucun résultat périmé n’est attribué au nouveau contexte. Un clic sur un voisin ouvre la cible canonique sans changer le sujet de travail de la conversation.

[observé] Front `4140e0b`, `artifact-local-graph.component` et `artifact-page.component` ; suppression des liens vers soi-même vérifiée dans `agf-studio-back`, `GetArtifactGraphService` et son test dédié. Le support reste le poste de travail (prd#d52), avec clavier, focus et redimensionnement de fenêtre ; aucune prise en charge mobile n’est ajoutée.

## Décisions

- **d1** · 2026-10-23 · Le trait du graphe local a un identifiant de test, `artifact-local-graph-edge`, un par trait. Le sens du lien se lit sur le trait par deux attributs : `data-source` porte l'ID de l'artefact qui cite et `data-target` l'ID de l'artefact cité. Pour req-022#ac1, un trait relie A à B quand `data-source` vaut l'ID de A et `data-target` celui de B, et un trait relie C à A quand `data-source` vaut l'ID de C et `data-target` celui de A.
  - Raison : L'étape tester de sty-061 n'avait aucun repère pour asserter les traits de req-022#ac1 (« dans le sens du lien ») : le catalogue ne donnait que les nœuds (sty-061#q2). Un seul identifiant avec deux attributs évite un identifiant par sens. Unicité vérifiée sur tous les écrans par `links.py testids`.
  - Décidé par : UX designer
- **d2** · 2026-10-23 · Le panneau des liens, que la page d'un artefact place à côté de sa colonne de lecture, a un identifiant de test, `artifact-links-panel` ; il contient les listes de liens sortants et entrants et le graphe local, qui gardent les leurs.
  - Raison : Le juge de test de ftr-010 a marqué à clarifier req-074#ac3 et req-074#ac4, dont les scénarios mesurent le panneau entier (req-074#ac3). Les deux listes déclarées en sont des parties, pas le panneau.
  - Décidé par : UX designer
- **d4** · 2026-10-29 · Direction explicite mission47 : petit graphe interactif principal dans le contexte gauche, artefact courant centré, voisins circulaires déplaçables, traits à jour, zoom/pan/recentrage, connexions au survol/focus et ouverture canonique. Liens natifs en complément dépliable. Manquant/vide/indisponible, clavier/mouvement réduit, contexte périmé et identifiants existants conservés. Commandes zoom-in/zoom-out/recenter et list-toggle ajoutées comme IDs proposés.
  - Raison : [déclaré] Petit graph dynamique comme Obsidian ; pas de quatrième colonne, graphe global, nouvelle profondeur d’API ou bibliothèque imposée. Front32a implémente, aucune clôture revendiquée.
  - Décidé par : UX designer, auteur mission47
_2 décisions remplacées, voir l'historique._

- **d6** · 2026-11-03 · [déclaré] Les liens de l’artefact sont dans la vue Liens du lecteur, et non dans la navigation. Graphe local puis listes textuelles conservent directions, cibles canoniques, erreurs distinctes du vide et commandes accessibles. [observé] La vue active seule charge ses données ; quitter l’artefact, la session ou l’espace écarte les résultats précédents. Les liens vers soi-même sont omis du graphe, sans réécrire la source. Le support reste desktop, sans quatrième colonne ni support mobile.
  - Raison : Demande explicite de déplacer « Liens de l’artefact » dans son onglet, complétée par l’alignement du graphe sur la maquette. Front 4140e0b et GetArtifactGraphService côté serveur ; garanties de contexte et de clavier conservées. Les anciens identifiants de test restent documentés comme historiques ou proposés, les vrais nouveaux repères sont nommés.
  - Remplace : sc-005#d5
  - Décidé par : UX designer, réconciliation des demandes du product owner
