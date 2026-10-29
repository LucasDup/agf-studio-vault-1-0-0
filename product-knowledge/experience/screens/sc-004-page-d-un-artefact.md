---
id: sc-004
type: screen
title: "Page d'un artefact"
status: draft
template_version: 2
journeys: [jrn-007, jrn-008, jrn-009]
prototype: null
---

# sc-004 · Page d'un artefact

## Rôle

Lire le frontmatter en tags et en pastille de statut, le corps rendu et le chemin du fichier source
L'artefact s'ouvre dans un onglet du panneau central de sc-017 ; sa lecture peut accompagner le travail avec le super agent (`experience#d21`).

## Accès depuis

L'arbre ou la recherche de sc-017, un lien d'artefact du panneau de conversation sc-010, une invitation de sc-002, une ligne de sc-003, un point de sc-005 ou de sc-008, ou son adresse.

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Chargement | Message d'état « Chargement… » à la place du corps `[hypothèse]` |
| st2 | Artefact introuvable | Message d'état « Aucun artefact ne correspond à » suivi du titre choisi, avec un retour à la liste ; aucune page vide (`req-016#ac2`) |
| st3 | Propriétés de l'artefact illisibles | Message d'état « Les propriétés de cet artefact sont illisibles. » au-dessus du corps, qui s'affiche quand même (`req-017#ac6`) `[hypothèse]` pour la phrase |
| st4 | Statut sans couleur définie | Pastille de couleur neutre qui écrit le mot du statut (`req-017#ac5`) |
| st5 | Section absente | Haut du document et « Section introuvable ; début du document affiché. » (req-086#ac4). |
| st6 | Erreur de lecture | Message d'erreur avec Réessayer ; aucun ancien corps présenté comme courant (req-086#ac4). |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Titre de l'artefact | `artifact-page-title` |
| Pastille de statut de l'artefact | `artifact-page-status-badge` |
| Ligne de repères sous le titre | `artifact-page-meta` |
| Tag de frontmatter | `artifact-page-tag` |
| Corps rendu | `artifact-page-body` |
| Chemin du fichier source | `artifact-page-source-path` |
| Lien vers l'historique | `artifact-page-history-link` |
| Message d'artefact introuvable | `artifact-page-not-found-message` |
| Message de propriétés illisibles | `artifact-page-frontmatter-unreadable-message` |
| Section absente (proposé) | `artifact-page-anchor-missing` |
| Erreur de lecture (proposé) | `artifact-page-error` |
| Réessayer la lecture (proposé) | `artifact-page-retry` |

## Interactions

Le corps utilise toute la largeur disponible dans son panneau après les espacements de design#cp9 ; liens et graphe sont dans la navigation gauche de sc-017.

Historique et Journal des décisions se trouvent tous deux après le corps Markdown complet dans la lecture de l’artefact ; le journal est fermé par défaut, avec les états vide, indisponible et Réessayer distincts. Son ouverture et la position du lecteur se conservent lors du masquage/restauration ; une ancre explicite du corps garde sa priorité. Les entrées courantes, historiques et les questions ouvertes restent accessibles, filtrées par l’origine exacte de l’artefact. Le texte long et les métadonnées du journal se replient sans troncature ni débordement du lecteur. Aucun regroupement Git/méthode n’est implicitement adopté par ce placement.

L'arbre, la recherche et le panneau de conversation sélectionnent l'onglet déjà ouvert ou en ouvrent un sans doublon ; si le panneau est masqué, ils le rouvrent sur l'artefact demandé (`experience#d19`).
Un lien qui désigne une section prime sur la position mémorisée et ouvre le passage après rendu ; une section absente ouvre st5. Une lecture restaurée relit le détail ; absence et échec ne montrent jamais un ancien corps comme courant.
Consulter cet artefact ne change pas implicitement le contexte de travail du panneau de conversation (`experience#d21`).
Les gestes pour répondre à une question depuis l'artefact et pour relire une proposition dans ce panneau restent à préciser ; sc-014 conserve la relecture avant « OK ».

## Décisions

- **d1** · 2026-10-23 · La ligne de repères que la page d'un artefact montre sous son titre a un identifiant de test, `artifact-page-meta` ; elle contient la pastille, les tags et le chemin du fichier source, qui gardent chacun le leur (`artifact-page-status-badge`, `artifact-page-tag`, `artifact-page-source-path`).
  - Raison : Le juge de test de ftr-010 a marqué à clarifier req-074#ac1 et req-074#ac2, dont les scénarios trouvent la ligne de repères (req-074#ac1) par un identifiant que le catalogue ne déclarait pas. Les trois identifiants existants désignent ses éléments, pas la ligne elle-même.
  - Décidé par : UX designer
- **d2** · 2026-10-29 · [déclaré] Le corps Markdown rendu occupe la largeur réellement disponible dans le panneau de lecture, après ses espacements et la place des liens et du graphe associés. La limite de 72 caractères ne s’applique plus à ce lecteur ; élargir seulement sa coque en gardant le corps étroit ne satisfait pas cette direction. Les liens associés et le graphe restent accessibles et conservent leur rôle.
  - Raison : Direction explicite du product owner, complément de mission 24 ; frontend28 réalise cet ajustement après frontend25. Supplante seulement le regroupement générique des types living et la restriction 72 caractères du lecteur courant, sans nouvelle fonctionnalité ni modification des décisions de collaboration.
  - Décidé par : UX designer et produit, instruction du product owner
- **d3** · 2026-10-29 · [déclaré] Historique et Journal des décisions se trouvent tous deux après le corps Markdown complet dans la lecture de l’artefact ; le journal est fermé par défaut, avec les états vide, indisponible et Réessayer distincts. Son ouverture et la position du lecteur se conservent lors du masquage/restauration ; une ancre explicite du corps garde sa priorité. Les entrées courantes, historiques et les questions ouvertes restent accessibles, filtrées par l’origine exacte de l’artefact. Le texte long et les métadonnées du journal se replient sans troncature ni débordement du lecteur. Aucun regroupement Git/méthode n’est implicitement adopté par ce placement. Le corps reprend la largeur libérée et les espacements de design#cp9, sans liens ni graphe à droite.
  - Raison : Direction utilisateur et preuve bornée report34 pour le footer seulement ; conserver identités canoniques, scroll et priorité des ancres. Ne pas présenter le futur déplacement à gauche comme déjà livré.
  - Décidé par : UX designer, correction auteur de mission 36
