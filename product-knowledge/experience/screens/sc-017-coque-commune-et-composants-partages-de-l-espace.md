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
| st6 | Deux panneaux masqués | Arbre, recherche et « Afficher la lecture » restent accessibles ; la zone centrale montre « Choisissez un artefact ou affichez la lecture ». Dans ftr-011, « Ouvrir la conversation » reste en bas à droite. Dans ftr-012, la conversation n'est pas disponible et aucun faux contrôle de conversation n'est affiché. |
| st7 | Résultats de recherche | Recherche sur le titre ou l'ID, même partiel ; titre, type et statut, regroupés entre Product Knowledge et Product Delivery ; un résultat ouvre ou sélectionne l'onglet central (`experience#d19`) |
| st8 | Recherche sans résultat | Un message dit qu'aucun artefact ne correspond ; la saisie reste disponible pour être corrigée. Proposition de texte `[hypothèse]` : « Aucun artefact ne correspond à cette recherche. » |
| st9 | Panneau artefact restauré | Les onglets conservés retrouvent leur position de lecture ; si la restauration vient d'un lien, de l'arbre ou de la recherche, l'artefact demandé est sélectionné (`experience#d21`) |
| st10 | Recherche vide | « Rechercher par titre ou ID », sans résultats avant saisie utile (req-077#ac6). |
| st11 | Recherche en attente | « Chargement des artefacts… » ; saisie conservée (req-077#ac8). |
| st12 | Recherche en erreur | « Impossible de charger les artefacts » et Réessayer ; aucun faux résultat vide (req-077#ac8). |
| st13 | Onglets nombreux | Menu « Tous les onglets » listant les onglets et leur fermeture ; actif indiqué (req-086#ac6). |
| st14 | Méthode non disponible dans la tranche navigation | Trois entrées visibles, chacune avec « Explications à venir » ; pas de lien mort ni de faux document (req-076#ac3). |
| st15 | Arbre vide ou indisponible | Section vide après succès ; attente ou erreur réessayable avant succès, distinctes de l'absence (req-076#ac4). |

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
| Accès de réouverture du panneau de conversation (proposé) | `shell-conversation-reopen` |
| Aide de recherche vide (proposé) | `shell-artifact-search-help` |
| Recherche en chargement (proposé) | `shell-artifact-search-loading` |
| Erreur de recherche (proposé) | `shell-artifact-search-error` |
| Réessayer la liste (proposé) | `shell-artifact-list-retry` |
| Menu de tous les onglets (proposé) | `shell-artifact-tabs-overflow` |
| Indisponibilité des explications Méthode (proposé) | `shell-method-unavailable` |
| Attente ou erreur de l'arbre (proposé) | `shell-tree-state` |

## Interactions

La barre d’onglets est compacte : la fermeture reste attachée à son onglet, la liste des onglets et le masquage du panneau à la même barre, sans commandes flottantes détachées. Les noms accessibles, le clavier et le focus restent ceux de sc-017 ; aucun déplacement de commande ne ferme un autre onglet, ne réinitialise la lecture ni ne perd le brouillon ou la conversation.

Les liens sortants et entrants et le graphe local de sc-005 rejoignent la navigation gauche existante, dans « Liens de cet artefact », repliable, identifié par le titre et la clé de l’artefact courant. Le petit graphe interactif est la vue principale de « Liens de cet artefact » à gauche : artefact courant au centre, voisins en cercles, traits actualisés quand un voisin est déplacé. Zoom, déplacement du fond et recentrage restent locaux à la vue ; survol ou focus souligne les connexions, clic ou Entrée ouvre la cible canonique sans changer le contexte de conversation. Les listes de liens natifs restent un complément dépliable accessible, après le graphe. Aucun nouveau graphe global, profondeur API ou choix de bibliothèque. Clavier : nœuds accessibles, zoom/recentrage par boutons nommés et déplacement par commandes clavier ; les listes offrent la même navigation sans glisser. Réduction des mouvements respectée, sans animation continue imposée. Un changement d’artefact invalide la réponse et les interactions de l’ancien contexte ; introuvable, absence de lien, chargement et erreur restent distincts. Arbre, recherche, Méthode, Product Knowledge et Product Delivery restent accessibles ; aucune quatrième colonne ni panneau de liens à droite. Changer d’onglet actualise ce contexte sans changer celui de la conversation ; masquer la lecture conserve sa dernière cible, et un espace sans artefact courant ne montre pas les liens d’un autre artefact. Sur grand écran, le corps bénéficie de toute la largeur ainsi libérée.

À 700 px et moins, la commande de navigation existante montre la navigation gauche et son contexte ; sélectionner un artefact revient au lecteur. Navigation et lecture restent toutes deux accessibles par cette commande, avec focus utilisable. Entre 701 et 800 px, la navigation reste présente et le lecteur garde ses espacements compacts. Cette adaptation ne vaut que pour la composition lecture/navigation demandée : elle remplace ici l’ancienne exclusion sous 1280 px, sans promettre une refonte mobile générale.

Les artefacts dont le type installé porte id_rule=living (architecture, design, experience, prd, product-glossary) sont des feuilles directement sous leur racine Product Knowledge ou Product Delivery déterminée par sourcePath, sans groupe de type ni dossier intermédiaire propre à ces feuilles. Leur libellé conserve la casse du nom de fichier source : ARCHITECTURE, DESIGN, EXPERIENCE, PRD, PRODUCT-GLOSSARY dans ce vault. Il ne se déduit pas en mettant la clé canonique en minuscules. Les artefacts non living suivent uniquement les dossiers réels de sourcePath sous Product Knowledge ou Product Delivery, sans groupes synthétiques par type : les requirements restent avec leur capability et les stories avec leur feature. Les cinq living restent directement sous leur racine, avec la casse source ARCHITECTURE, DESIGN, EXPERIENCE, PRD, PRODUCT-GLOSSARY. Une feuille ne répète pas la clé sur une seconde ligne si son libellé est égal à cette clé sans tenir compte de la casse ; la clé canonique et la cible ne changent pas. Aucun fichier déplacé, aucun ID renommé. Aucun fichier n’est déplacé ou renommé et aucune clé canonique ne change.

Repositories liés se trouve sous Méthode. Aucun accès global « Tous les artefacts » ni Journal des décisions n'est affiché. Le journal est ouvert depuis la lecture de l'artefact qui porte des entrées, courantes ou historiques ; le client filtre le journal existant par Entry.origin égal à sa clé canonique, en conservant les sources et raisons historiques. Une erreur du journal reste une erreur, jamais la preuve qu'il n'existe aucune entrée. Comptes et filtre de statut de l'aperçu ouvrent toujours la liste filtrée au centre ; arbre, recherche et trois panneaux restent inchangés.

Les trois rubriques pédagogiques de Méthode ouvrent au centre une liste de rôles, une liste de types dépliables avec statuts et transitions expliquées, ou le texte de personnalisation. Chaque rubrique montre la version installée et distingue chargement, contenu, indisponibilité avec Réessayer. Repositories liés reste une entrée distincte, sans prétendre être une explication pédagogique.

Les règles d'ouverture commune, d'onglets et de restauration sont celles de l'experience ; les identifiants ci-dessus sont proposés pour la cible, pas constatés dans le code.
Le bandeau conserve l'identité de l'espace ; l'arbre porte la navigation de la cible.
La tranche ftr-012 applique req-076, req-077, req-086 et req-087 ; ftr-011 ajoute la conversation. La recherche utilise toute la liste même si un filtre de statut est actif. La conservation est en mémoire dans le seul espace courant ; changer d'espace réinitialise cet état, recharger ne restaure que la cible de l'adresse.
Les sections et dossiers sont des boutons repliables avec état annoncé ; les feuilles sont des liens. Tab parcourt les contrôles, Entrée active, Espace replie/déplie. La barre utilise les rôles onglets, flèches gauche/droite et Début/Fin déplacent le focus, Entrée sélectionne ; Suppr ferme l'onglet focalisé. Le menu de débordement est utilisable par Tab/Entrée et Échap le referme en rendant le focus à son déclencheur. La fermeture et la restauration suivent req-086 et req-087.

## Décisions

- **d1** · 2026-10-23 · Les éléments communs que ftr-010 introduit (le bandeau de design#cp12, la pastille de design#cp1, le message d'état de design#cp8 et le squelette de design#cp29) sont déclarés une seule fois, sur cet écran : le catalogue refuse le même identifiant sur deux écrans, et ces éléments sont un composant unique (req-070#ac4). L'écran qui emploie un composant garde son identifiant sur l'élément qui l'entoure, le composant porte le sien à l'intérieur.
  - Raison : Le juge de test de ftr-010 a marqué à clarifier 18 critères (req-068#ac2, req-069#ac1, ac2, ac4, req-070#ac1 à ac4, req-071#ac1 à ac6) dont les scénarios lisent shell-banner, status-badge, state-message et loading-skeleton sans que rien ne les déclare. Un identifiant par écran obligerait chaque écran à renommer un même composant et le tester à écrire un repère par écran. Alternative écartée : un identifiant préfixé par écran, soit une dizaine par écran.
  - Décidé par : UX designer
- **d2** · 2026-10-29 · [déclaré] Les règles de recherche, onglets, focus, restauration et changement d'espace sont celles de req-077, req-086, req-087 et des interactions de cet écran. Les deux panneaux masqués gardent les commandes de restauration. Le bouton de conversation est fixe en bas à droite, sans notification ni ouverture automatique ; sans conversation il ouvre le démarrage sans envoyer. La conversation reste hors ftr-012.
  - Raison : Mission 01 : décisions UX déléguées, conservation en mémoire seulement et absence de fausse conversation.
  - Décidé par : UX et produit, délégation du product owner
- **d3** · 2026-10-29 · Repositories liés se trouve sous Méthode. Aucun accès global « Tous les artefacts » ni Journal des décisions n'est affiché. Le journal est ouvert depuis la lecture de l'artefact qui porte des entrées, courantes ou historiques ; le client filtre le journal existant par Entry.origin égal à sa clé canonique, en conservant les sources et raisons historiques. Une erreur du journal reste une erreur, jamais la preuve qu'il n'existe aucune entrée. Comptes et filtre de statut de l'aperçu ouvrent toujours la liste filtrée au centre ; arbre, recherche et trois panneaux restent inchangés.
  - Raison : Direction explicite mission 24, implémentation frontend 25 ; aucune nouvelle API.
  - Décidé par : UX designer
- **d4** · 2026-10-29 · [déclaré] Les artefacts dont le type installé porte id_rule=living (architecture, design, experience, prd, product-glossary) sont des feuilles directement sous leur racine Product Knowledge ou Product Delivery déterminée par sourcePath, sans groupe de type ni dossier intermédiaire propre à ces feuilles. Leur libellé conserve la casse du nom de fichier source : ARCHITECTURE, DESIGN, EXPERIENCE, PRD, PRODUCT-GLOSSARY dans ce vault. Il ne se déduit pas en mettant la clé canonique en minuscules. Un type non living garde son regroupement par type et dossiers, même s’il ne contient qu’un artefact. Aucun fichier n’est déplacé ou renommé et aucune clé canonique ne change.
  - Raison : Direction explicite du product owner, complément de mission 24 ; frontend28 réalise cet ajustement après frontend25. Supplante seulement le regroupement générique des types living et la restriction 72 caractères du lecteur courant, sans nouvelle fonctionnalité ni modification des décisions de collaboration.
  - Décidé par : UX designer et produit, instruction du product owner
- **d5** · 2026-10-29 · [déclaré] Les liens sortants et entrants et le graphe local de sc-005 rejoignent la navigation gauche existante, dans « Liens de cet artefact », repliable, identifié par le titre et la clé de l’artefact courant. Les listes précèdent le graphe. Arbre, recherche, Méthode, Product Knowledge et Product Delivery restent accessibles ; aucune quatrième colonne ni panneau de liens à droite. Changer d’onglet actualise ce contexte sans changer celui de la conversation ; masquer la lecture conserve sa dernière cible, et un espace sans artefact courant ne montre pas les liens d’un autre artefact. Sur grand écran, le corps bénéficie de toute la largeur ainsi libérée. À 700 px et moins, la commande de navigation existante montre la navigation gauche et son contexte ; sélectionner un artefact revient au lecteur. Navigation et lecture restent toutes deux accessibles par cette commande, avec focus utilisable. Entre 701 et 800 px, la navigation reste présente et le lecteur garde ses espacements compacts. Cette adaptation ne vaut que pour la composition lecture/navigation demandée : elle remplace ici l’ancienne exclusion sous 1280 px, sans promettre une refonte mobile générale.
  - Raison : Cible de frontend38 ; réutilise la navigation existante, sans quatrième colonne. Les types living à la racine et leur casse source, le regroupement des autres types et les onglets restent inchangés.
  - Décidé par : UX designer, correction auteur de mission 36
- **d6** · 2026-10-29 · Direction utilisateur mission 44 réconciliée : dossiers sourcePath réels uniquement pour les non living ; cinq living racine/casse source inchangés. Clé secondaire omise si libellé identique sans casse. Fermeture, liste et masquage restent attachés à la barre compacte, sans perte d’état ni changement des identifiants de test. Liens/graphe à gauche, footer, padding 24/16 et proposition sc-006#q1 préservés.
  - Raison : Aucune mise en œuvre revendiquée ; frontend42/42a owns l’implémentation.
  - Décidé par : UX designer, auteur mission 44
- **d7** · 2026-10-29 · Le contexte gauche présente désormais d’abord le petit graphe interactif, avec liens textuels dépliables en complément selon sc-005. Arbre sourcePath, cinq living/casse, onglets compacts, padding/footer et contexte de conversation inchangés ; aucune quatrième colonne ni nouvelle API de profondeur.
  - Raison : Dernière direction utilisateur ; réconciliation de l’ancienne règle listes-first, historique conservé.
  - Décidé par : UX designer, auteur mission47

## Questions ouvertes
