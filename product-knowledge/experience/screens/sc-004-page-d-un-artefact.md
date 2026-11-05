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

Lire le corps rendu, ses repères et ses propriétés, puis consulter les liens, les versions et les décisions du même artefact.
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
| Vue Contenu (présent dans le code) | `artifact-view-content` |
| Vue Propriétés (présent dans le code) | `artifact-view-properties` |
| Vue Liens (présent dans le code) | `artifact-view-links` |
| Vue Journal (présent dans le code) | `artifact-view-journal` |
| Contrôle d'explication du statut ou de la transition d'une entrée de l'historique (proposé) | `artifact-history-explanation-trigger` |

## Interactions

La lecture conserve un titre, une ligne de repères et une barre de vues : Contenu, Propriétés, Liens, Historique et Journal. Le chemin source reste consultable dans Propriétés, sans dominer le texte. Le document est centré, plafonné à 104 caractères environ ; seuls les paragraphes d’une colonne suffisamment large sont justifiés. Titres, listes, tables, blocs de code et conversation restent lisibles sans justification forcée (design#cp9).

Liens ouvre sc-005 dans le même onglet, sans panneau dans la navigation. Historique ouvre sc-006 dans le même lecteur, avec son titre conservé ; Journal montre directement la frise sc-007, sans accordéon ni bouton de retour en pied de document. Chaque vue charge ses données lorsqu’elle est active. Une erreur n’est jamais présentée comme une liste vide.

Pour ftr-028 : le tag du type et la pastille de statut de la page, ainsi que le statut et la transition de chaque entrée de l'historique, s'écrivent comme la méthode installée les écrit et portent le contrôle d'explication de sc-017#st18, avec le même texte que l'accueil et la liste (`req-107#ac2`, `req-107#ac3`, `prd#d54`) ; dans l'historique, ce contrôle porte `artifact-history-explanation-trigger` et ouvre le même `method-explanation-text`.

L’adresse de l’historique reste `/artifacts/:key/history` ; les vues Propriétés, Liens et Journal utilisent `?view=properties|links|journal`. Précédent, Suivant et un rechargement retrouvent la vue demandée. Une ancre explicite ouvre Contenu et prime sur la vue ou la position mémorisée. Dans une version issue d’une conversation, les vues disponibles se limitent aux données de cette version : aucune relation ni histoire de la branche principale n’est présentée comme celle du travail en cours.

Les références connues du catalogue, y compris dans le code en ligne, et les liens Markdown vers un chemin source reconnu deviennent des liens natifs. Une référence inconnue ou ambiguë reste du texte ; les blocs de code ne deviennent pas des liens. Un clic principal ouvre l’artefact dans le lecteur ; les clics modifiés gardent le comportement du navigateur. Les ancres correspondent à un vrai titre ou à une entrée dN/qN du document ; pour une question de la branche principale, le résolveur courant/historique reste l’autorité.

Le HTML brut reste échappé et le rendu assaini. Les blocs de code reconnus reçoivent une coloration syntaxique ; sinon leur texte reste affiché sans coloration. Le chargement différé de la coloration conserve le texte, les liens de titres, les repères de lecture et la position. Le code et les tables qui débordent ont un défilement local accessible au clavier.

L’arbre, la recherche et les liens réutilisent l’onglet existant ou en ouvrent un sans doublon ; ils restaurent le lecteur si nécessaire. Consulter un autre artefact ne change pas le sujet de travail ni le brouillon de la conversation.

[observé] Front `4140e0b`, composants `artifact-page`, `artifact-history` et `decision-log` ; vérification sur données de test isolées à 800 et 1440 px : vues, navigation précédente/suivante, rechargement, comparaison et absence de débordement. Ces observations ne valent ni acceptation globale des stories ni preuve d’un fournisseur réel.

## Décisions

- **d1** · 2026-10-23 · La ligne de repères que la page d'un artefact montre sous son titre a un identifiant de test, `artifact-page-meta` ; elle contient la pastille, les tags et le chemin du fichier source, qui gardent chacun le leur (`artifact-page-status-badge`, `artifact-page-tag`, `artifact-page-source-path`).
  - Raison : Le juge de test de ftr-010 a marqué à clarifier req-074#ac1 et req-074#ac2, dont les scénarios trouvent la ligne de repères (req-074#ac1) par un identifiant que le catalogue ne déclarait pas. Les trois identifiants existants désignent ses éléments, pas la ligne elle-même.
  - Décidé par : UX designer
- **d2** · 2026-10-29 · [déclaré] Le corps Markdown rendu occupe la largeur réellement disponible dans le panneau de lecture, après ses espacements et la place des liens et du graphe associés. La limite de 72 caractères ne s’applique plus à ce lecteur ; élargir seulement sa coque en gardant le corps étroit ne satisfait pas cette direction. Les liens associés et le graphe restent accessibles et conservent leur rôle.
  - Raison : Direction explicite du product owner, complément de mission 24 ; frontend28 réalise cet ajustement après frontend25. Supplante seulement le regroupement générique des types living et la restriction 72 caractères du lecteur courant, sans nouvelle fonctionnalité ni modification des décisions de collaboration.
  - Décidé par : UX designer et produit, instruction du product owner
- **d4** · 2026-11-03 · [déclaré] La page d’artefact a une barre de vues Contenu, Propriétés, Liens, Historique et Journal. Journal montre directement la frise ; Historique conserve le même lecteur, sa route et son titre. L’ancre explicite reste prioritaire et ouvre Contenu. Les métadonnées et la source sont consultables dans Propriétés ; une version de conversation ne récupère pas implicitement l’histoire ou les relations de la branche principale.
  - Raison : Demandes explicites du product owner puis observation du front 4140e0b : mêmes onglet et titre, précédent/suivant, rechargement et comparaison vérifiés sur fixtures à 800 et 1440 px. Remplace le placement sous le corps et le repli du journal, sans perdre ses entrées historiques.
  - Remplace : sc-004#d3
  - Décidé par : UX designer, réconciliation des demandes du product owner
_1 décision remplacée, voir l'historique._

- **d5** · 2026-11-05 · Le tag de type, la pastille de statut et les statuts et transitions de l'historique de la page d'un artefact portent le contrôle d'explication de sc-017#st18 et disent la même chose que l'accueil et la liste ; aucun état ni identifiant propre à sc-004 ne s'ajoute.
  - Raison : prd#d54 et req-107#ac2, req-107#ac3 : les mots de la méthode et leur explication à la demande, au lieu d'une traduction (design#cp1 tel que précisé).
  - Décidé par : UX Designer, sur prd#d54
- **d6** · 2026-11-05 · Le contrôle d'explication du statut et de la transition d'une entrée de l'historique porte l'identifiant de test `artifact-history-explanation-trigger` (proposé) et ouvre le même `method-explanation-text` que l'accueil et la liste. Cela précise la décision d5, qui n'ajoutait aucun identifiant propre à sc-004.
  - Raison : Texte du product owner d'agf-studio du 2026-11-05 (ftr-028#d15), constat R11 de la revue ftr-028#d7 : req-107#ac3 n'avait aucun identifiant de test dans l'historique.
  - Décidé par : UX Designer
