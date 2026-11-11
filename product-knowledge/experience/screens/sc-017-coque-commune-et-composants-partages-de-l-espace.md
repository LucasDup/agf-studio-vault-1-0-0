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
| st5 | Panneau de conversation masqué | Le contenu central récupère l'espace ; une bande à droite permet de restaurer la conversation et le brouillon sans nouvelle conversation (`experience#d21`) |
| st6 | Deux panneaux masqués | Arbre, recherche et restauration restent accessibles ; une bande à droite rouvre la conversation. Sans conversation active, elle mène au démarrage sans envoyer de message ; aucune surface vide n’est présentée comme une conversation déjà ouverte. |
| st7 | Résultats de recherche | Recherche sur le titre ou l'ID, même partiel ; titre, type et statut, regroupés sous leur dossier racine tel qu'il est écrit, groupes par ordre alphabétique (`req-110#ac7`) ; un résultat ouvre ou sélectionne l'onglet central (`experience#d19`) |
| st8 | Recherche sans résultat | Un message dit qu'aucun artefact ne correspond ; la saisie reste disponible pour être corrigée. Proposition de texte `[hypothèse]` : « Aucun artefact ne correspond à cette recherche. » |
| st9 | Panneau artefact restauré | Les onglets conservés retrouvent leur position de lecture ; si la restauration vient d'un lien, de l'arbre ou de la recherche, l'artefact demandé est sélectionné (`experience#d21`) |
| st10 | Recherche vide | « Rechercher par titre ou ID », sans résultats avant saisie utile (req-077#ac6). |
| st11 | Recherche en attente | « Chargement des artefacts… » ; saisie conservée (req-077#ac8). |
| st12 | Recherche en erreur | « Impossible de charger les artefacts » et Réessayer ; aucun faux résultat vide (req-077#ac8). |
| st13 | Onglets nombreux | Menu « Tous les onglets » listant les onglets et leur fermeture ; actif indiqué (req-086#ac6). |
| st14 | Méthode non disponible dans la tranche navigation | État historique conservé ; la surface actuelle lit la méthode installée et affiche une erreur réessayable si elle est indisponible, sans faux document. |
| st15 | Arbre vide ou indisponible | Section vide après succès ; attente ou erreur réessayable avant succès, distinctes de l'absence (req-076#ac4). |
| st16 | Méthode installée disponible | Rôles, schémas, transitions et personnalisation réels avec version ; choix d’un type ou statut sans mutation du vault. |
| st17 | Conversation seule | Aucun lecteur actif : le fil occupe la zone disponible ; ouvrir un artefact ou une relecture rétablit le partage. |
| st18 | Explication d'un type, d'un statut ou d'une transition ouverte | Le panneau d'explication s'ouvre à côté du mot, au clic, à Entrée ou à Espace sur son contrôle ; il écrit l'explication lue dans la méthode installée et nomme sa source ; Échap le ferme et rend le focus au contrôle ; rien n'est écrit dans le vault et le choix de statut de l'aperçu ne change pas (`req-105#ac1`, `req-105#ac2`, `req-105#ac3`, `req-105#ac5`) |
| st19 | Explication indisponible | Le panneau dit « Cette explication est indisponible. » `[hypothèse]` pour la phrase, sans texte de remplacement ni explication générique ; le mot lui-même reste écrit comme la méthode l'écrit (`req-105#ac4`) |
| st20 | Livraison : titre d'une feature illisible | Retiré avec `req-108#d3` : l'arbre n'écrit plus le titre d'une feature sur son dossier, il écrit le nom de dossier tel que la liste le renvoie ; une ligne d'artefact sans titre écrit sa clé (`sty-148#c5`) |
| st21 | Bienvenue retrouvée | Le lien « Bienvenue » de la navigation rouvre le bloc de bienvenue de sc-002 après qu'il a été masqué, sans effacer la reprise du travail (`req-103#ac6`) |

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
| Titre de la rubrique Méthode (présent dans le code) | `method-help-title` |
| Version de méthode (présent dans le code) | `method-help-version` |
| Rôle installé (présent dans le code) | `method-help-agent` |
| Préparer une demande au rôle (présent dans le code) | `method-agent-ask` |
| Type de la carte (présent dans le code) | `method-relationship-node` |
| Relation de schéma (présent dans le code) | `method-relationship-edge` |
| Statut du cycle (présent dans le code) | `method-lifecycle-state` |
| Conditions du statut (présent dans le code) | `method-state-detail` |
| Contrôle d'explication d'un type, d'un statut ou d'une transition (proposé) | `method-explanation-trigger` |
| Panneau d'explication (proposé) | `method-explanation` |
| Texte de l'explication, tel que la méthode l'écrit (proposé) | `method-explanation-text` |
| Source de l'explication : définition, aide ou glossaire de la méthode installée (proposé) | `method-explanation-source` |
| Explication indisponible (proposé) | `method-explanation-unavailable` |
| Titre d'une feature dans l'arbre de la livraison (proposé, retiré avec `req-108#d3`) | `shell-tree-artifact-title` |
| Nom de dossier d'une feature dans l'arbre de la livraison (proposé, retiré avec `req-108#d3`) | `shell-tree-artifact-name` |
| Lien « Bienvenue » de la navigation (proposé) | `shell-welcome-link` |

## Interactions

La barre d’onglets est compacte : la fermeture reste attachée à son onglet, la liste des onglets et le masquage du panneau à la même barre, sans commandes flottantes détachées. Les noms accessibles, le clavier et le focus restent ceux de sc-017 ; aucun déplacement de commande ne ferme un autre onglet, ne réinitialise la lecture ni ne perd le brouillon ou la conversation.

Les relations d’un artefact sont désormais dans sa vue Liens (sc-005), sans bloc contextuel dans le rail. Le rail chaud conserve l’identité, les actions, la navigation des conversations et l’arbre ; le menu du compte est en pied. La conversation et le lecteur se redimensionnent par leur séparateur. Sans document actif, le fil utilise l’espace disponible ; ouvrir un document ou une relecture rétablit le partage sans perdre le brouillon.

Tous les artefacts suivent les dossiers réels de leur chemin, documents vivants compris, écrits tels que la liste de la méthode les renvoie, sans nom d'affichage ; la ligne d'un artefact et son onglet portent son titre ; les clés redondantes ne se répètent pas (`req-109`, `sc-017#d11`). Repositories liés garde son accès propre ; Journal reste dans l’artefact.

La recherche est un dialogue : saisie titre/ID, résultats, chargement et erreur distincts. Échap ferme en un geste même si la saisie est remplie, puis rend le focus au déclencheur. Ouvrir un résultat sélectionne le lecteur sans changer le contexte de travail.

Agents montre les rôles réellement installés, leurs portraits disponibles, mission, principes et skills. « Lui demander » prépare un brouillon, pas une réponse simulée. Méthode montre les documents vivants, la carte des liens entre types, le propriétaire, les statuts, transitions et conditions de la méthode installée. Le type sélectionné met en évidence ses relations ; les boucles vers soi-même sont omises de la carte, sans supprimer leur déclaration du détail. Le cycle de vie et sa table restent consultables au clavier ; la personnalisation montre le texte installé. Version, chargement, absence et erreur réessayable restent explicites.

**Explication à la demande** (`req-105`, `prd#d54`). Un type, un statut ou une transition est écrit comme la méthode installée l'écrit, sans traduction ni majuscule ajoutée à la valeur, et porte un contrôle d'explication discret, distinct de l'action de la pastille (le choix d'un statut de l'aperçu reste son propre bouton, `req-072`). L'explication est lue à l'ouverture dans la méthode installée par ses commandes : la définition du type, l'aide des cycles de vie (sens du statut, statuts atteignables, conditions d'une transition) et le glossaire de la méthode ; agf-studio n'écrit, ne résume ni ne traduit aucun de ces textes, et la source est nommée sous l'explication. Le même composant sert l'accueil, la liste, la page et l'historique, et dit la même chose partout (`req-107#ac3`). Une explication que la méthode ne donne pas est dite indisponible, jamais remplacée (st19). L'aspect du panneau suit `design#q15` (infobulles non définies) : en attendant, il reprend les jetons du message d'état `design#cp8` à plus petite échelle `[hypothèse]`.

**Titres dans la livraison** (`req-108`). Chaque feature de l'arbre écrit son titre, puis son nom de dossier en `ink-muted` ; le titre est celui de l'artefact, lu dans le catalogue.

**Bienvenue** (`req-103`). Un lien « Bienvenue » en tête de l'arbre rouvre le bloc de sc-002 ; il ne reste pas affiché une fois le bloc masqué.

[observé] Front `4140e0b`, composants `workspace`, `analyst-sidebar`, `method-help`. Les nouveaux repères constatés dans le code sont déclarés ci-dessus ; les anciens identifiants proposés restent tels quels tant que leur correspondance n’est pas établie. La conservation des onglets est en mémoire dans l’espace courant ; un rechargement rétablit la cible adressée, pas une collection d’onglets présumée persistante.

Le support reste le navigateur sur poste de travail (prd#d52). Les vérifications à 800, 1100 et 1440 px sont des redimensionnements de fenêtre ; elles ne créent aucune promesse de support mobile.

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
_6 décisions remplacées, voir l'historique._

- **d9** · 2026-11-03 · [déclaré] Les liens de l’artefact sont dans sa vue Liens, pas dans le rail. [observé] La coque livrée garde un rail chaud, actions et conversations, compte en pied, recherche en dialogue et arbre sourcePath pour tous les artefacts. Le lecteur et la conversation se partagent une largeur réglable ; sans lecteur, la conversation prend la place disponible. Agents et Méthode montrent les rôles et schémas installés ; aucune boucle vers soi-même n’est dessinée dans la carte des types. Le support reste desktop, avec clavier, focus et contexte conservés.
  - Raison : Réconciliation des demandes de parité avec la maquette et des raffinements suivants au front 4140e0b. Remplace le placement gauche des relations, conserve prd#d52 et l’absence de quatrième colonne. La documentation distingue désormais observations et anciens repères proposés.
  - Remplace : sc-017#d8
  - Décidé par : UX designer, réconciliation des demandes du product owner
- **d11** · 2026-11-11 · [déclaré] Les artefacts living ne sont plus un cas particulier de l'arbre (product owner d'agf-studio, 2026-11-11) : ils sont rangés dans le dossier de leur chemin comme tout autre artefact, et leur ligne porte leur titre, non le nom de leur fichier source en casse d'origine. Les dossiers racine sont écrits tels que la liste de la méthode les renvoie, par ordre alphabétique, sans nom d'affichage ; req-109#ac3, ac6 et ac7 le portent. Le product owner : « the file tree on the left > I don't want intelligence from studio as it should read a clean file tree from method. » Les règles reviennent quand la méthode fournit les noms d'affichage de l'arbre (demande déposée dans l'inbox de l'umbrella agf-factory, delivery/inbox/feedback.md, puce du 2026-11-11, commit db28527). Mis à jour avec cette décision : sc-017#st7, st20 et les deux identifiants `shell-tree-artifact-title` et `shell-tree-artifact-name`.
  - Raison : Décision du product owner en session le 2026-11-11 ; remplace sc-017#d4, qui fixait la feuille living sous sa racine et son libellé par le nom de fichier, remplacé côté requirement par req-109 (req-076 replaced).
  - Remplace : sc-017#d4
  - Décidé par : product owner d'agf-studio
- **d12** · 2026-11-11 · [déclaré] Les règles d'affichage propres à agf-studio retirées de l'arbre ne s'appliquent plus (product owner d'agf-studio, 2026-11-11, voir sc-017#d11 et sty-148#d4) : l'arbre suit les dossiers réels des chemins, tous les artefacts, documents vivants compris, comme les autres, avec leur titre sur la ligne et sur l'onglet, sans nom d'affichage de dossier. Restent inchangés : la fermeture, la liste et le masquage attachés à la barre compacte, sans perte d'état ni changement des identifiants de test ; liens et graphe à gauche, footer, padding 24/16 et la proposition sc-006#q1. La clé secondaire reste omise quand elle est identique au libellé.
  - Raison : Remplace sc-017#d6, dont « cinq living racine/casse source inchangés » est retiré ; le reste de d6 est repris ici sans changement.
  - Remplace : sc-017#d6
  - Décidé par : product owner d'agf-studio
- **d13** · 2026-11-11 · Le contexte gauche présente d'abord le petit graphe interactif, avec liens textuels dépliables en complément selon sc-005. L'arbre suit les dossiers des chemins (sc-017#d11) ; onglets compacts, padding/footer et contexte de conversation inchangés ; aucune quatrième colonne ni nouvelle API de profondeur.
  - Raison : Remplace sc-017#d7, dont « cinq living/casse » est retiré avec les règles d'affichage de l'arbre (sc-017#d11) ; le reste de d7 est repris ici sans changement.
  - Remplace : sc-017#d7
  - Décidé par : product owner d'agf-studio
- **d14** · 2026-11-11 · [déclaré] Un type, un statut ou une transition s'affiche partout comme la méthode installée l'écrit, avec un contrôle d'explication à la demande distinct de la pastille : sc-017#st18 à st19 et six identifiants de test (method-explanation-*, shell-welcome-link). L'explication est lue à l'ouverture dans la définition du type, l'aide des cycles de vie et le glossaire de la méthode installée, et sa source est nommée ; une explication absente est dite indisponible, jamais remplacée. Le lien « Bienvenue » rouvre l'accueil guidé (st21). L'aspect du panneau reste sous design#q15. Les titres des features dans l'arbre de la livraison (st20) et leurs deux identifiants ne s'appliquent plus (req-108#d3).
  - Raison : prd#d54 (agf-studio est un viewer d'agf-method : aucun dictionnaire ni traduction propres), qui précise design#cp1 ; remplace sc-017#d10, dont l'entrée des titres de features dans l'arbre et les deux identifiants `shell-tree-artifact-title` et `shell-tree-artifact-name` sont retirés avec req-108 ; le reste de d10 est repris ici sans changement.
  - Remplace : sc-017#d10
  - Décidé par : product owner d'agf-studio

## Questions ouvertes
