---
type: experience
title: Experience d'agf-studio
status: draft
template_version: 6
---

# Experience d'agf-studio

## Fondations

- **Support :** application web sur poste de travail uniquement `[déclaré]` (`prd#d52`, `src-010`), avec les versions courantes de Chrome, d'Edge et de Firefox déjà visées. Le mobile est hors périmètre ; aucune nouvelle largeur minimale ni extension de la matrice des navigateurs n'est fixée. Le redimensionnement normal d'une fenêtre de bureau et les comportements de lecture/navigation de sc-017 restent vérifiés sur poste de travail. Interface en français, langue de page `fr` `[document]` (`src-005`, section Locale ; `cap-nfr`).
- **Socle :** voir `design` (Marque et style).

| Standard | Version | S'applique à |
|---|---|---|
| `ck:6-developpement-frontend-angular` | `7599d1c` | Framework Angular du front ; son design system obligatoire est écarté par exception (`design#d1`) |
| `ck:7-securite#7-5-securite-frontend-typescript` | `43cd2ce` | Rendu du corps d'un artefact : jamais de HTML injecté tel quel, contenu assaini avant affichage (« Prévention XSS ») |

Accessibilité, RGAA et ton des messages : non documenté dans les contraintes d'entreprise.

## Architecture de l'information

| ID | Écran |
|---|---|
| sc-001 | Ouverture de l'espace |
| sc-002 | Accueil du vault |
| sc-003 | Liste des artefacts |
| sc-004 | Page d'un artefact |
| sc-005 | Liens d’un artefact |
| sc-006 | Historique d'un artefact |
| sc-007 | Journal des décisions |
| sc-008 | Graphe global |
| sc-009 | Repositories liés |
| sc-010 | Conversation avec le super agent |
| sc-011 | Connexion |
| sc-012 | Setup guidé |
| sc-013 | Administration de l'espace |
| sc-014 | Relecture des changements |
| sc-015 | Progression de l'espace |
| sc-016 | Mes conversations |
| sc-017 | Coque commune et composants partagés de l'espace |

- Dans la tranche locale (`prd#d41`), l’espace déclaré ouvre sc-002 ; l’accès reste soumis à la connexion et à l’autorisation de lancement configurées. Les comportements de la conversation locale éphémère et de la conversation durable restent distincts. Les raffinements visuels ci-dessous n’activent aucun profil ni ne modifient l’authentification.
- Repositories liés se trouve sous Méthode. Aucun accès global « Tous les artefacts » ni Journal des décisions n'est affiché. Le journal est ouvert depuis la lecture de l'artefact qui porte des entrées, courantes ou historiques ; le client filtre le journal existant par Entry.origin égal à sa clé canonique, en conservant les sources et raisons historiques. Une erreur du journal reste une erreur, jamais la preuve qu'il n'existe aucune entrée. Comptes et filtre de statut de l'aperçu ouvrent toujours la liste filtrée au centre ; arbre, recherche et trois panneaux restent inchangés.
- L’arbre suit les dossiers sourcePath réels pour tous les artefacts, documents vivants compris ; aucun dossier synthétique de type n’est ajouté. La casse du nom source est conservée ; une clé identique au libellé sans tenir compte de la casse n’est pas répétée. Les artefacts ne sont ni déplacés ni renommés.
- Les liens sortants/entrants et le graphe local sont dans la vue Liens de sc-004, portée par sc-005, et non dans la navigation. Cette vue conserve le contexte de l’artefact actif et ne charge ses relations que lorsqu’elle est visible. Le graphe montre les voisins directs et le sens réel des relations, sans boucle vers soi-même ; les listes et les commandes nommées restent accessibles au clavier. Vide, introuvable et indisponible restent distincts. Les liens de la branche principale ne sont pas présentés comme les liens d’une version de conversation.
- La composition lecture/navigation est vérifiée sur poste de travail, y compris lors du redimensionnement normal de la fenêtre. Les prescriptions propres aux largeurs de téléphone ne sont plus des obligations (`experience#d31`). L'accès à la navigation, à la lecture et aux commandes, le focus utilisable et la conservation du contexte restent requis.
- Les prochains essais d'interface et d'accessibilité ciblent les parcours sur poste de travail. Les campagnes spécifiques 320/390 px et les parcours de téléphone ne sont pas des conditions de livraison. Un profil de fenêtre de bureau compact ou large ne constitue pas, à lui seul, un engagement mobile ; les tests fonctionnels, de sécurité, de clavier et de conservation du contexte restent requis (`prd#d52`).
- Contenu, Propriétés, Liens, Historique et Journal sont des vues du même lecteur, avec titre et onglet conservés. Journal affiche directement la frise, sans accordéon. Historique conserve sa route existante et propose la comparaison de versions ; Précédent/Suivant et rechargement retrouvent la vue. Une ancre explicite ouvre Contenu et garde priorité sur la position mémorisée. Git et journal de méthode restent distincts, sans correspondance commit–décision inventée.
- La cible retenue le 2026-10-29 est la coque sc-017 : arbre à gauche, artefacts à onglets au centre et panneau de conversation à droite ; l'artefact et le panneau de conversation se masquent indépendamment, puis se restaurent sans perdre leur contenu (`experience#d21`).
- Agents et Méthode présentent les rôles, les types, les liens de schéma, les cycles de vie et la personnalisation de la méthode installée, avec sa version. La carte et les listes montrent seulement les données reçues. Les flèches vers le même type sont omises de la carte ; ses relations déclarées restent consultables dans le détail. « Lui demander » prépare une demande explicite dans la conversation, sans simuler l’intervention d’un agent.
- L’arbre et la recherche ouvrent sc-004 sans doublon. Une référence connue dans un message ouvre la version de travail de la conversation lorsque ce contexte est disponible ; l’adresse conserve la conversation et l’artefact ciblé. Liens Markdown et références exactes du catalogue restent des liens natifs avec leur fragment ; les liens modifiés suivent le navigateur. Inconnu, ambigu ou contenu dans un bloc de code ne devient pas un lien supposé.
- L’accueil sc-002 commence par la demande libre et les questions à poursuivre sous forme de liens compacts, puis l’activité réelle sur 60 jours UTC et les volumes d’artefacts. Les conversations sont celles de la session courante, les commits ceux du vault et les artefacts produits ceux encore catalogués ; aucune activité indisponible ne devient zéro.
- Le contexte de travail de sc-010 reste explicite pendant la lecture d’un autre artefact. Un changement demandé avec brouillon exige confirmation liée à la conversation courante ; un changement de conversation invalide cette confirmation. Masquer conserve le panneau et ses brouillons ; une bande de réouverture à droite le restaure sans envoi.
- sc-014 s’ouvre au centre, conversation visible à droite, pour relire le diff source et son manifeste réel. La barre « fichier(s) à relire » apparaît seulement pour un compte positif établi sur la version courante ; un zéro, une lecture inconnue ou une preuve périmée n’affiche pas d’anciens changements.
- Aucun écran n'édite un artefact à la main : toute écriture passe par un agent dans sc-010, puis par sc-014 et « OK » (`prd#d12`, `adr-007`).
- Connexion allumée ou dans la tranche partagée, la connexion (sc-011) précède tout écran (`prd#d41`) ; sc-012, le guide de premier usage propre à chaque membre, s'ouvre tant qu'une de ses étapes est à faire et que le membre ne l'a pas sauté ; la navigation le reprend, et la progression (sc-015) prend sa place quand toutes ses étapes sont faites (`req-046#ac3`, `req-046#ac4`, `req-046#ac7`, `ftr-004#d15`).

## Ton et formulations

Voix du design system : simple, factuelle, sûre d'elle ; phrase en minuscules sauf le premier mot ; pas d'émoji ni de formule d'enthousiasme `[document]` (`src-005`, section Content fundamentals).
La lecture normale des artefacts reste rendue ; un résumé précède le détail et chaque élément montre sa source `[document]` (`src-004`, section 7, brouillon d'un autre kit). La relecture sc-014 fait exception : elle montre un diff Git des fichiers sources et peut nommer les commits (`experience#d22`, `design#d15`).
Les dates que l'interface affiche s'écrivent JJ/MM/AAAA, le format du design system pour les tables et les champs ; les artefacts gardent AAAA-MM-JJ dans leurs fichiers `[déclaré]` (product owner d'agf-studio, 2026-10-21 ; `experience#d7`).
Cette règle vaut pour le texte que l'interface affiche, non pour les descriptions de ce document, écrites avec les mots de la méthode.
Deux textes de l'interface restent hors de la règle tant que leurs questions sont ouvertes : le remote et la branch d'un repository (`experience#q29`) et l'auteur d'une modification, que l'interface montre tel que git l'enregistre (`experience#d12`) jusqu'à la réponse à `cap-historique#q2`.
Les valeurs de statut en anglais comme `in-progress` sont écrites telles que la méthode les écrit (`experience#d12`, `design#d5`).

| À écrire | À ne pas écrire |
|---|---|
| « L'espace « ABC » ne s'ouvre pas. » (`req-028#ac3`), suivi si on le sait de « parce que son dossier n'est pas un vault » (`req-028#ac4`) ou de « faute de pouvoir lire sa liste d'artefacts » (`req-028#ac5`) `[document]` | « Erreur », un code, ou les artefacts d'un autre espace à la place |
| « Ce vault ne contient aucun artefact. » (`req-015#ac3`) | Une liste vide sans phrase |
| « Aucun artefact ne correspond à » suivi du titre choisi (`req-016#ac2`) | « 404 » ou une page vide |
| « Aucun espace n'est déclaré. » `[hypothèse]` (aucun requirement ne décrit ce cas, `experience#q15`) | Un écran vide sans phrase |
| « Les propriétés de cet artefact sont illisibles. » `[hypothèse]` (`req-017#ac6`, qui dit « frontmatter », mot de la méthode) | Le mot « frontmatter » ou « YAML » |
| L'ID du lien suivi du mot « introuvable » (`req-020#ac3`) | Masquer le lien, l'afficher comme s'il se résolvait, ou le marquer en rouge |
| « Cet artefact n'a aucun lien sortant. » (`req-020#ac2`) ; « Aucun artefact ne pointe vers celui-ci. » (`req-021#ac3`) | « Aucun résultat » |
| « Aucune modification n'est enregistrée pour cet artefact. » (`req-024#ac3`) | « Aucun commit », « historique git vide » |
| « Aucun historique n'est disponible pour ce vault. » `[hypothèse]` (`req-024#ac4`) | « Ce vault n'est pas un repository git » |
| « Première version de l'artefact. » `[hypothèse]` (`req-025#ac5`) | Un diff vide ou une page sans phrase |
| « Aucune différence entre ces deux versions. » (`req-025#ac3`) | Un écran sans changement et sans phrase |
| « Le journal des décisions est vide. » (`req-026#ac4`) | Le terme de la chaîne de preuve que le product glossary donne à éviter pour le journal des décisions |
| « Aucun repository n'est lié à ce vault. » (`req-027#ac2`) | Une liste vide sans phrase |
| « Fichier source : » suivi du chemin en `code` (`req-019`) | Un chemin sans libellé, ou aucun chemin |
| « Changements entre le 08/10/2026 et le 15/10/2026 » (date en JJ/MM/AAAA, `experience#d7`) | Un mot ou un signe de git, dont `@@`, `+++` et `---` (`req-025#ac2`), ou une date en AAAA-MM-JJ |
| « Super agent » | Un des synonymes que le product glossary donne à éviter pour le super agent |
| « Espace », « trigramme » | Le mot anglais que le product glossary donne à éviter pour l'espace, ou « projet » |
| « Ce jeton donne un droit d'écriture sur le code. Utilisez un jeton en lecture seule. » `[hypothèse]` (`jrn-011#s4`) | « Erreur 403 », « scope invalide » |
| « Ce jeton expire le 30/11/2026. Remplacez-le avant cette date. » `[hypothèse]` (`adr-019`) | Un compte à rebours sans action |
| « Ces changements entrent en conflit avec le travail d'un collègue. Rien n'a été enregistré. » `[hypothèse]` (`prd#d30`) | « Merge conflict », « rebase » |
| « Deux artefacts portent le même identifiant. L'agent va le corriger avant un nouvel OK. » `[hypothèse]` (`adr-024`) | « check.py a échoué » |
| « L'agent travaille encore… » avec un bouton « Interrompre » `[hypothèse]` (`req-039`) | Un indicateur qui tourne sans fin et sans sortie |
| « Documentation complète » (`req-047#ac2`, `jrn-012#d2`) | « 100 % », « terminé » |
| « 30/50 » à côté du type, et « PRD complet » pour le PRD (`req-047#ac1`) | Un pourcentage seul, ou « à faire » quand la progression est indisponible (`req-047#ac6`) |

## Comportement des composants

| Composant | Où | Règles de comportement |
|---|---|---|
| Pastille de statut | sc-002, sc-003, sc-004, sc-005 | Lecture seule ; le mot du statut est toujours écrit ; son nom accessible dit « Statut : » suivi du mot ; le même statut a la même pastille quel que soit le type (`req-017#ac3`) |
| Explication d'un type, d'un statut ou d'une transition | sc-002, sc-003, sc-004, sc-006, sc-017 | À la demande, par un contrôle distinct de la pastille (clic, Entrée ou Espace ; Échap ferme et rend le focus) ; le mot s'écrit comme la méthode installée l'écrit ; le texte et sa source viennent de la méthode installée par ses commandes, jamais d'un dictionnaire d'agf-studio ; une explication absente est dite indisponible, sans texte de remplacement (`req-105`, `prd#d54`) |
| Panneau d'une conversation indisponible | sc-010 | Remplace le champ de saisie ; cause d'après `reason` en mots simples, ce qu'il y a à faire, détail technique replié ; « Actualiser » seulement si une nouvelle lecture peut changer la cause (`req-102`) |
| Bloc de bienvenue | sc-002 | Premier usage seulement, masquable, retrouvé par le lien « Bienvenue » ; trois gestes dont le premier est le prochain pas du vault ; n'envoie rien (`req-103`) |
| Tag de frontmatter | sc-004 | Un tag pour le type (`req-017#ac1`) ; les champs de lien ne sont pas des tags, ils sont dans la liste des liens de sc-005 (`req-017#ac2`) ; un tag ne s'ouvre pas `[observé]` (`experience#d10`) ; aucune ligne `clé: valeur` ni `---` n'est visible |
| Ligne d'artefact | sc-003 | Un clic ou Entrée ouvre l'artefact dans un onglet central (`req-016#ac1`, `experience#d19`) ; sc-003 conserve la consultation par type, titre et statut et le chemin source (`req-015`, `req-019#ac1`). La cible de navigation est l'arbre, et non une liste exhaustive sous l'accueil ; la place des filtres existants reste à préciser. |
| Tuile d'indicateur | sc-002 | Lecture seule ; une tuile par groupe, en cours, prévu et en vigueur, avec son compte (`req-030#ac4`, groupes à confirmer, `experience#d2`) |
| Aperçu du vault | sc-002 | Demande libre, reprise par liens, activité datée et volumes restent des lectures indépendantes. Préparer un brouillon n’envoie rien. Les filtres de statut conservent l’accès à sc-003. |
| Chemin du fichier source | sc-003, sc-004 | Lecture seule ; introduit par « Fichier source : » (`req-019#ac1`, `req-019#ac2`) |
| Sélecteur d'espace | sc-001 | Tranche partagée seulement : propose les espaces des trigrammes de l'utilisateur par leur trigramme et leur nom (`prd#d28`) ; un clic ou Entrée ouvre l'espace ; un espace qui ne s'ouvre pas est nommé dans un message d'état au-dessus de la liste. Tranche locale : aucun sélecteur, l'espace déclaré s'ouvre seul, et s'il ne s'ouvre pas le message d'état le nomme à la place de l'aperçu (`req-028#ac2` à `req-028#ac5`) |
| Navigation de l'espace | sc-002 à sc-017 | Rail commun avec actions, conversations, arbre Connaissance/Livraison et compte en pied ; les rubriques Agents/Méthode sont réelles, les relations de l’artefact sont dans sa vue Liens. Aucun accès global au Journal n’est réintroduit. |
| Bouton de connexion | sc-011 | Tranche partagée : un seul bouton, « Se connecter avec GitHub », qui mène au SSO de l'entreprise ; un compte hors de l'organisation de l'entreprise est refusé par un message d'état (`adr-003`). Tranche locale, connexion allumée : le champ du jeton GitHub, masqué, et le bouton « Se connecter » remplacent ce bouton ; le champ se vide après la connexion et le jeton n'est plus affiché nulle part ; un jeton refusé, classique ou vide, et GitHub injoignable sont dits chacun par un message d'état (`sc-011#st6`, `req-058`, `adr-005`) |
| Étape du setup | sc-012 | Une étape par point (connexions, repositories liés, inbox, configuration, démarrage), dans le guide de premier usage propre à chaque membre ; chacune explique ce qu'elle fait avant de le faire et fait découvrir une fonctionnalité ; l'utilisateur de l'espace fait n'importe quelle étape, dans l'ordre qu'il veut, et le guide ouvre la première étape non faite ; l'état d'une étape se calcule à la lecture sur l'état de l'espace (connexions : les deux jetons GitLab valides ; repositories : au moins un lié ; inbox : au moins un document déposé ; configuration : le setup d'agf-method enregistré ; démarrage : un premier PRD fusionné), est le même pour tous les membres et redevient à faire quand sa cause disparaît ; chaque membre saute son guide pour lui seul et le reprend depuis la navigation ; l'étape « lier un espace Neurones » s'ajoute une fois `ftr-009` livrée (`req-046`, `ftr-004#d15`, `ftr-004#d16`, `ftr-004#d17`) |
| Champ de jeton | sc-013 | Saisie masquée ; le jeton n'est jamais réaffiché après l'enregistrement, seule sa date d'expiration l'est ; le jeton des repositories de code est refusé s'il donne un droit d'écriture ; un jeton refusé par GitLab est nommé dans un message d'état (`jrn-011#s4`, `adr-019`) ; le token Neurones est propre à chaque membre, saisi, remplacé ou retiré par lui seul, et montré seulement comme enregistré ou à saisir de nouveau (`req-061`) |
| Choix des repositories | sc-013 | Liste les repositories que le vault déclare, avec le rôle de chacun lu dans l'architecture ; un membre de l'espace coche ceux à lier, pas forcément tous (`req-044`, `adr-018`) |
| Panneau de conversation | sc-010 | À droite de l'artefact ; récupère l'espace quand le panneau central est masqué. Masquer puis rouvrir restaure la même conversation, sa position et le brouillon ; le contexte de travail explicite ne suit pas automatiquement l'onglet consulté (`experience#d21`). |
| Message d'agent | sc-010 | Un retour visible en 1 s au plus après l'envoi, puis le début de la réponse ; au-delà de 10 s, une phrase de progression et un bouton « Interrompre » (`req-039`) ; chaque message montre qui l'a écrit, membre ou agent |
| Inviter un membre | sc-010 | Propose les membres de l'espace ; un membre invité voit toute la conversation et peut écrire (`jrn-014`) ; tranche partagée seulement (`prd#d41`) |
| Relecture des changements | sc-014 | Diff Git natif de l’index avant « Valider et enregistrer le commit » ; après accord, consultation des commits approuvés et de leur cumul. « Terminer et publier » est une action distincte : synchroniser main, fusionner sans résolution automatique, publier. Conflit/échec visible avec vrai point produit ; une correction reste non committée jusqu’à une nouvelle approbation (adr-024, req-088). |
| Progression | sc-002, sc-015, navigation | Liste les dix types de la connaissance produit dans l'ordre de la méthode, chacun avec son compte « faits / total » lu sur les statuts par les scripts d'agf-method (« PRD complet », « 0/6 », « 30/50 ») ; un artefact retired ou dropped ne compte pas, un document vivant créé vide est à faire ; un type à faire ouvre une conversation avec le super agent ; tous les types au vert affichent « Documentation complète » ; elle se met à jour après chaque fusion dans l'espace et à la réouverture de la page ; quand le vault ne se lit pas, elle dit qu'elle est indisponible, jamais « à faire » ; elle ne bloque ni une conversation ni une feature (`req-047`, `ftr-004#d14`, `ftr-004#d18`, `ftr-004#d19`, `jrn-012#d2`) |
| Ligne de conversation | sc-016 | Montre le sujet, l'artefact de départ, les participants et l'état (en cours, en attente de « OK », abandonnée) ; un clic ou Entrée reprend la conversation, sauf si sa branche est supprimée après 7 jours (`jrn-013#d2`) |
| Ligne de lien | sc-005 | Montre l'ID, le titre et la pastille de statut de l'artefact lié (`req-020#ac1`, `req-021#ac1`) ; un ID absent du vault est suivi de « introuvable » (`req-020#ac3`) ; la ligne ne s'ouvre pas `[observé]` (`experience#d10`) |
| Choix de deux versions | sc-006 | Deux cases de la frise désignent les versions à comparer ; la sélection est revalidée après relecture des métadonnées. Le choix ne remplace ni le corps courant ni la version de conversation. |
| Liens de cet artefact | sc-004, sc-005 | Vue Liens de l’artefact actif : graphe puis listes. Vue inactive, lecteur masqué, session ou espace changé annulent les lectures et écartent les réponses périmées. |
| Nœud et lien du graphe | sc-005, sc-008 | Un clic ou Entrée sur un nœud ouvre la page de l'artefact (`req-022#ac2`, `req-023#ac3`) ; un nœud se focalise au clavier ; le graphe local montre l'artefact et ses voisins directs, dans le sens des liens (`req-022#ac1`) ; un lien vers un ID absent est un point marqué « introuvable » (`req-022#ac4`, `req-023#ac4`) `[hypothèse]` ; deux champs qui lient la même paire ne donnent qu'un trait (`req-022#ac5`, `req-023#ac5`) |
| Diff en ligne | sc-006 | Lecture seule ; se déduit de deux versions choisies dans l'historique (`req-025`, `experience#q18`) ; chaque passage ajouté ou retiré est annoncé comme tel au lecteur d'écran ; un changement du champ `status` entre les deux versions s'affiche en deux pastilles de statut, l'ancienne puis la nouvelle, au-dessus des passages du corps (`req-025#ac4`) ; tout autre changement du frontmatter n'est pas montré dans le diff, car il sort de `ftr-003` |
| Frise des modifications et des décisions | sc-006, sc-007 | La plus récente d'abord (`req-024#ac1`, `req-026#ac2`) ; une modification de sc-006 montre sa date, son résumé et son auteur (`experience#q33`) ; une entrée remplacée montre celle qui la remplace (`req-026#ac1`) ; chaque entrée du journal montre l'artefact dont elle vient dans un tag (`req-026`), et une question montre son état, `answered`, `dropped` ou `moved` (`req-026#ac3`, `req-026#ac6`) |
| Message d'état | sc-001 à sc-009 | Dit ce qui se passe en une phrase, avec une sortie : retour à la liste ou, dans la tranche partagée, choix d'un autre espace ; il sert aussi au chargement, par la phrase « Chargement… » ; annoncé poliment au lecteur d'écran `[hypothèse]` |
| Rendu du markdown | sc-004, sc-010 | HTML brut échappé, rendu assaini ; coloration différée des blocs de code reconnus et repli texte sûr sinon. Références résolues par le catalogue, ancres réelles, code/table défilables au clavier ; remplacement du rendu sans perdre position ni repères. Le chemin source reste dans Propriétés. |
| Ligne de repository lié | sc-009 | Lecture seule : nom, remote et branch, dont le nom dans l'interface reste ouvert (`req-027#ac1`, `experience#q29`) ; relue à chaque ouverture (`req-027#ac3`) |
| Arbre de navigation | sc-017 | Les dossiers sourcePath réels structurent tous les artefacts. Ouvrir une feuille sélectionne ou crée son onglet central et restaure la lecture, sans changer le sujet de conversation. |
| Onglets d'artefacts | sc-017 | Un onglet par artefact ouvert ; sélectionner un artefact déjà ouvert réutilise son onglet. Chaque onglet conserve sa position de lecture ; masquer le panneau conserve ses onglets (`experience#d21`). |
| Recherche d'artefacts | sc-017 | Dialogue depuis la navigation ; titre/ID, jamais le corps. Les résultats ouvrent le lecteur sans doublon ; Échap ferme en un geste et restitue le focus, même si la saisie n’est pas vide. |
| Accès de réouverture du panneau de conversation | sc-017 | Bande de réouverture sur le bord droit ; conserve conversation et brouillon. Aucun envoi, abandon ou nouvelle conversation implicite. |
| Diff Git de relecture | sc-014 | Cartes de fichiers avec signes +/− et source complète accessible ; liste fidèle au manifeste, y compris lorsqu’une portion ne peut pas être structurée. L’affichage ne modifie pas les gardes de relecture, d’accord exact ou de preuve distante. |

## Interactions

La barre d’onglets est compacte : la fermeture reste attachée à son onglet, la liste des onglets et le masquage du panneau à la même barre, sans commandes flottantes détachées. Les noms accessibles, le clavier et le focus restent ceux de sc-017 ; aucun déplacement de commande ne ferme un autre onglet, ne réinitialise la lecture ni ne perd le brouillon ou la conversation.

[observé] Le front `4140e0b` réunit désormais la coque, le lecteur, la conversation durable et la relecture ; les pages Agents/Méthode lisent la méthode installée. Les descriptions de cible historiques et les IDs proposés restent identifiables dans les écrans, sans revendiquer qu’un contrôle absent est livré.

Les règles de recherche, onglets et isolation restent req-077, req-086 et req-087. Les onglets et positions conservés en mémoire ne constituent pas une promesse de restauration complète après rechargement : l’adresse retrouve la cible active. Les brouillons de conversation suivent leur propre identité et leurs gardes.

La conversation sans artefact ouvert occupe la zone disponible ; ouvrir un artefact ou une relecture rétablit la composition partagée. Masquer les panneaux conserve les accès de navigation et de restauration. Aucun geste de présentation ne lance un tour.

- Un clic ou Entrée sur une ligne d'artefact ou sur un nœud ouvre la page visée (`req-016#ac1`, `req-022#ac2`, `req-023#ac3`) ; il n'y a pas de double clic.
- Chaque ouverture d'un écran relit le vault : un lien retiré ou un repository ajouté apparaît à l'ouverture suivante (`req-021#ac2`, `req-027#ac3`).
- Les changements de l’agent restent non committés à la fin du tour. sc-014 montre l’index natif avant approbation du commit exact ; « Terminer et publier » synchronise ensuite main, fusionne et pousse sur demande distincte (adr-024). Un commit approuvé n’est pas encore une publication.
- Un jeton enregistré n'est jamais réaffiché ; le remplacer demande d'en saisir un nouveau (`adr-019`).
- Après une fin de workflow publiée, la lecture principale montre la version intégrée à son ouverture suivante ; en cas d’échec, elle ne prétend pas que le remote est publié (adr-024).

**Interdit partout :** l'édition à la main d'un artefact `[document]` (`product-knowledge/PRD.md`, Hors périmètre), un jeton ou un secret affiché (`req-032`), une information portée par la seule couleur, un émoji `[document]` (`src-005`, sections Color et Iconography), un écran vide sans message (`req-016#ac2`).

[mesure] Au front `4140e0b`, les raffinements Journal/Historique ont été observés en navigateur isolé à 800 et 1440 px : frises directes, même onglet, comparaison, retour et rechargement, sans débordement ni violation axe détectée dans ces fixtures. Les vérifications antérieures de coque, lecture, conversation et activité couvrent aussi 1100 px. Ces preuves d’interface sur données de test ne valent pas conformité complète, acceptation des stories, ni preuve d’une conversation réelle avec le fournisseur.

## Règles transverses

Elles traduisent l'intention du product owner `[déclaré]` (2026-10-21, `src-003`, `experience#d13`) en contrôles qu'un relecteur applique à un écran.
Chaque règle est une `[hypothèse]` en attente de confirmation (`experience#q30`) ; la colonne de droite dit la source qu'elle prolonge.

| Règle | Un écran échoue si | Prolonge |
|---|---|---|
| **Pas de rechargement dans un espace :** passer d'un écran à un autre garde la navigation et le contexte de l'artefact lu | la page se recharge, la navigation disparaît ou se redessine, ou l'artefact lu est perdu en changeant d'écran | `req-037` (Interaction to Next Paint, Cumulative Layout Shift) ; le front est une application à routes, sans rechargement `[observé]` (agf-studio-front:src/app/app.routes.ts), mais sans navigation d'espace à ce jour (`experience#q14`) |
| **Un changement demandé reste accessible dans le contexte de travail :** le résumé de l'agent ouvre son diff Git dans le panneau central ; la lecture normale reste distincte de la relecture | le lien ne mène pas au changement annoncé, le diff ne dit pas quel commit ou quel cumul est affiché, ou le contexte de la conversation change à la consultation | `experience#d22`, `req-037` |
| **Une attente montre ce qui charge, à sa place :** le contenu attendu est annoncé aux dimensions qu'il aura (un squelette, à dessiner : `design#q15`), pas une roue au centre de la page ; pour l'agent, un retour en 1 s au plus, le début de la réponse en 10 s au plus, puis une phrase de progression et « Interrompre » | une roue ou une page vide seule, un contenu qui se décale à son arrivée, ou un agent muet au-delà de 1 s | `req-039`, `req-037` ; aujourd'hui la phrase « Chargement… » à la place du contenu (`sc-001#st1`, `sc-002#st1`, `sc-003#st1`, `sc-004#st1`) reste en vigueur tant que le squelette n'est pas défini |
| **Un état vide dit ce que l'écran montrera et comment y arriver :** une phrase de ce qui manque, puis ce que l'utilisateur peut faire (demander à l'agent, ouvrir un autre écran) quand il peut agir | un écran vide, un « Aucun résultat », ou une phrase sans sortie là où une sortie existe ; une phrase qu'un requirement fixe n'est pas modifiée, la sortie s'ajoute après elle | message d'état (cp8) : une phrase avec une sortie ; `req-016#ac2`, `req-015#ac3` |
| **Une action principale au plus par écran, nommée par un verbe :** « OK » sur sc-014, « Se connecter avec GitHub » sur sc-011, un verbe de la méthode ailleurs | deux boutons `sun` sur un écran, ou un bouton principal dont le libellé n'est pas un verbe (« OK » est l'exception fixée par `experience#d3`) | `design` (cp17), design system, section Buttons `[document]` |
| **Le clavier mène partout :** chaque liste (artefacts, liens, frise, conversations) et le graphe se parcourent au clavier, dans l'ordre de lecture, avec un focus toujours visible | une action qu'on ne peut faire qu'à la souris, un focus invisible ou un ordre de tabulation qui saute | `req-038`, « Accessibilité » ci-dessous ; la navigation du graphe est ouverte (`experience#q23`) |
| **Des formulations compréhensibles :** la lecture ordinaire reste rendue ; la relecture Git peut montrer le fichier source, le diff et son commit | la lecture ordinaire expose le fichier source à la place de l'artefact rendu, ou une erreur n'est donnée que par son code | « Ton et formulations », `experience#d22` ; restent ouverts le remote et la branch (`experience#q29`), le sujet des modifications (`experience#q33`) et l'auteur (`experience#d12`) |

### La conversation (sc-010, sc-014) : l'impression recherchée

Ces lignes décrivent la sensation que l'intention du product owner implique, avec les composants que le design a déjà (cp17 à cp20, cp26) ; tout élément qu'ils ne couvrent pas va dans `design#q15` et `design#q20`, et rien ne s'invente ici `[hypothèse]` (`experience#q30`).

- La réponse de l'agent s'écrit au fil de l'eau (`adr-021`), mot après mot, dans le panneau, sous son auteur ; le texte s'allonge sans autre mouvement.
- Les changements se relisent comme un diff Git des fichiers sources dans sc-014 (`design#cp35`, `experience#d22`). La prose rendue de sc-004 reste la lecture habituelle ; req-025 concerne l'historique sc-006.
- La validation du commit suit une relecture explicite de tous les fichiers ; la publication est une seconde décision. Ni la simplicité visuelle ni une réponse du fournisseur ne suppriment le consentement, les gardes de révision ou la distinction entre résultat inconnu et réussite prouvée.
- Un commit approuvé n’est pas encore une publication dans le produit. La publication est annoncée après preuve distante ; un nettoyage incomplet reste visible sans annuler cette preuve.
- Un conflit ou un contrôle en échec se dit en une phrase au-dessus du bouton, avec l'agent « oops » (cp26, `sc-014#st1`, `sc-014#st2`) : la conversation reste ouverte et rien n'est perdu.

## Accessibilité

- **Niveau visé :** WCAG 2.2 niveau AA (`req-038`), standard du marché, les contraintes d'entreprise n'en disant rien.
- Les messages d'un agent qui arrivent au fil de l'eau sont annoncés poliment au lecteur d'écran, sans voler le focus du champ de message `[hypothèse]`.
- Tout se manie au clavier et se lit au lecteur d'écran, ce que `cap-nfr` pose comme intention `[document]`.
- Le focus est toujours visible : anneau `focus` en `navy`, décalé de 2 px (`design`, Élévation et profondeur).
- Un statut n'est jamais porté par la seule couleur : la pastille de statut écrit le mot (`design#cp1`).
- Les liens sortants et entrants de sc-005 sont la version en texte du graphe local, qui les précède dans l'ordre de lecture `[hypothèse]` (`experience#q23`).
- Les passages ajoutés et retirés du diff en ligne sont annoncés comme tels, car la couleur ne suffit pas (`design#cp6`) `[hypothèse]`.
- La langue de la page est le français.
- Le soin inclut l'accessibilité : un écran qui respecte les règles d'expérience ci-dessus mais échoue au clavier ou au lecteur d'écran n'est pas fini (`req-038`, `experience#d13`).

## Décisions

- **d2** · 2026-10-20 · Les statuts de l'aperçu du vault sont regroupés comme dans req-030 : en cours = in-progress, exploring, ready, validated ; prévu = draft, proposed, new ; en vigueur = active, done. C'est une [hypothèse] que le product owner confirme ; les autres statuts sont comptés par statut sans groupe.
  - Raison : Correction 2 de la coordination à la suite de la revue 07r, constat 2 : req-030 existe et pose ces trois groupes, ce qui répond à experience#q17. La confirmation du product owner reste à faire.
  - Alternatives écartées : Laisser q17 ouverte sans groupes : écarté, req-030 les pose.
  - Décidé par : exécution headless
- **d3** · 2026-10-20 · L'experience passe à la plateforme : sc-001 devient le choix de l'espace, sc-009 montre les seuls repositories liés avec leur rôle, sc-010 devient la conversation avec les agents (panneau à côté de l'artefact qui s'agrandit en page entière, plusieurs membres, n'importe quel participant peut cliquer « OK »), et six écrans s'ajoutent : connexion (sc-011), setup guidé (sc-012), administration de l'espace (sc-013), relecture des changements (sc-014), progression (sc-015, sur l'accueil et dans la navigation), mes conversations (sc-016) ; l'interdiction de modifier un artefact devient l'interdiction de l'éditer à la main.
  - Raison : Réorientation en plateforme (prd#d12) et réponses du product owner d'agf-studio [déclaré] (2026-10-20) : modèle hybride recommandé d'après les pratiques courantes [document] (composite.com, design.visa.com), progression aux deux endroits, conversations reprises depuis une liste, interaction avec les membres de l'espace, « OK » ouvert à tout participant ; journeys jrn-011 à jrn-014, NFR req-037 à req-039.
  - Alternatives écartées : Conversation en panneau seulement, ou en page seulement : écartées ; « OK » réservé à celui qui a ouvert la conversation : écarté par le product owner.
  - Décidé par : product owner d'agf-studio
- **d5** · 2026-10-21 · Le diff en ligne (sc-006) montre un changement de statut en deux pastilles, l'ancienne puis la nouvelle, avec les identifiants de test `artifact-history-diff-status` pour le groupe et `artifact-history-diff-status-badge` pour chaque pastille, afin que req-025#ac4 soit testable `[déclaré]` (product owner d'agf-studio, 2026-10-21)
  - Raison : Question bloquante sty-016#q1 et ftr-003#q7 : l'expérience ne donnait aucun identifiant de test aux pastilles de changement de statut, et le testeur n'en crée pas
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d6** · 2026-10-21 · agf-studio prend en charge les versions courantes de Chrome, d'Edge et de Firefox sur un poste de travail, avec une largeur d'écran minimale de 1280 px ; en dessous, la mise en page n'est pas garantie et rien ne s'adapte `[déclaré]` (product owner d'agf-studio, 2026-10-21)
  - Raison : Réponse à experience#q25 : aucune source ne fixait les navigateurs ni la largeur minimale, et les contraintes d'entreprise ne les couvrent pas (non documenté)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d7** · 2026-10-21 · L'interface affiche les dates en JJ/MM/AAAA, le format que le design system donne pour les tables et les champs ; les artefacts gardent AAAA-MM-JJ dans leurs fichiers `[déclaré]` (product owner d'agf-studio, 2026-10-21)
  - Raison : Réponse à experience#q20 : l'experience écrivait JJ/MM/AAAA dans ses exemples par hypothèse, alors que les artefacts et le glossaire de la méthode écrivent AAAA-MM-JJ
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d10** · 2026-10-21 · Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : un ID d'une ligne de lien (sc-005) et le tag de type de la page d'un artefact (sc-004) ne s'ouvrent pas, ce sont du texte sans lien ni action ; seul le titre d'une ligne de la liste (sc-003) ouvre la page de l'artefact `[observé]` (agf-studio-front:src/app/artifacts/artifact-links.component.html ; agf-studio-front:src/app/artifacts/artifact-page.component.html ; agf-studio-front:src/app/artifacts/artifact-list.component.html)
  - Raison : Réponse à experience#q26 (qui reprend jrn-007#q1) : req-020 et req-021 listent les liens sans dire que la ligne s'ouvre, et l'experience posait par hypothèse qu'elle ne s'ouvre pas ; le build a livré cette hypothèse
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d12** · 2026-10-21 · Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : pour l'auteur d'une modification, l'interface montre le nom de l'auteur tel que git l'enregistre, à côté de la date, sans le traduire en rôle ; pour les valeurs de statut, elle montre la valeur en anglais telle que la méthode l'écrit (`in-progress`), dans la pastille de statut (`design#d5`) `[observé]` (agf-studio-front:src/app/artifacts/artifact-history.component.html, `commit.author` ; agf-studio-front:src/app/artifacts/status-badge.component.ts) ; la part de la question sur le remote et la branch d'un repository lié reste ouverte tant que sc-009 n'est pas construit (`experience#q29`)
  - Raison : Réponse à experience#q22 pour l'auteur et les statuts : le brouillon du kit antérieur demande aucun mot de git dans l'interface, le glossaire de la méthode garde les statuts en anglais ; le build a livré l'auteur de git et le statut en anglais
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d13** · 2026-10-21 · L'experience d'agf-studio porte l'intention du product owner : « tout doit être fluide, clair et soigné », un produit qui paraît « moderne, vraiment moderne » parce qu'il offre une nouvelle façon de travailler, et qui ne tombe pas dans « l'apparence basique, vue partout » `[déclaré]` (product owner d'agf-studio, 2026-10-21, src-003) ; les règles d'expérience et la sensation de la conversation écrites le 2026-10-21 sont des propositions `[hypothèse]` en attente de la confirmation du product owner (experience#q30), avec l'accueil de l'espace (experience#q31), la place de la conversation (experience#q32) et le sujet des modifications dans l'historique (experience#q33)
  - Raison : Le product owner a nommé quatre qualités et un refus, pas les moyens : les règles prolongent req-037, req-038, req-039 et le design system pour les rendre vérifiables, et restent des hypothèses ; rien n'est tranché au-delà de l'intention elle-même
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d14** · 2026-10-21 · L'experience est réécrite pour agf-studio le 2026-10-20 : elle décrit une application de lecture d'un vault agf-method (dix écrans dont la discussion, plus tard), à la place des écrans, des états et de l'accessibilité de BMAD-IHM. Décision de la demande de réécriture, [déclaré].
  - Raison : Cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, src-001), réorientation prd#d2, et exception au design system de l'entreprise design#d1. Ce qu'on abandonne : les écrans par rôle, la validation, l'export forensique, les demandes de modification et l'onboarding. Les écrans, les états et les identifiants de test de l'ancienne direction (BMAD-IHM, 17 écrans et 42 états dans son ancienne numérotation) ne sont pas repris ; la numérotation sc-001…, st1… recommence pour les écrans d'agf-studio, qu'aucun ticket ne cite encore. Reprise de experience#d1 sans la plage d'identifiants de l'ancienne direction, qui se lisait comme une plage de l'experience actuelle et pointait sur un écran absent : le vault a 16 écrans, de sc-001 à sc-016.
  - Remplace : experience#d1
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
_10 décisions remplacées, voir l'historique._

- **d15** · 2026-10-21 · Les dix mentions d'un état en identifiant nu dans le texte de l'experience reprennent la numérotation de l'ancienne experience en un seul fichier ; elles citent maintenant l'état dans son écran : le chargement « Chargement… » est sc-001#st1, sc-002#st1, sc-003#st1 et sc-004#st1 (règle « Une attente montre ce qui charge ») ; le conflit et le contrôle en échec de l'agent « oops » sont sc-014#st1 et sc-014#st2 ; la « Documentation complète » de d4 est sc-015#st1 ; les trois états que q15 dit non décrits sont sc-001#st2 (aucun espace déclaré), sc-006#st3 (historique illisible) et sc-001#st4 (lecture en échec) `[observé]`.
  - Raison : Chaque correspondance est lue dans la table « États » de l'écran, dont la ligne reprend le titre et le texte de l'ancien état, et dans l'experience d'avant la migration (product-knowledge/EXPERIENCE.md au commit 66f9d50), où les anciens états 1, 4, 6 et 20 sont les quatre chargements, 35 et 36 le conflit et le contrôle en échec, 40 la documentation complète, 2, 14 et 19 les trois états de q15 : `[observé]`, aucune n'est une conjecture. Quatre mentions viennent de la règle sur l'attente, deux de la ligne sur « oops », une de d4 et trois de q15, soit dix mentions, là où la consigne de la reprise en annonçait sept. La plage « st1 à st42 » de l'ancienne décision d1 n'est pas une mention d'état de l'experience actuelle : elle est reprise par experience#d14.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d16** · 2026-10-22 · sc-010 est la conversation avec le super agent seul, dont la réponse s'affiche au fil de l'eau ; les tranches suivent prd#d41 : la tranche locale a, connexion allumée, la connexion par un jeton GitHub collé (sc-011#st6) dans l'espace du trigramme démo et les jetons GitLab de sc-013, avec le graphe local (sc-005) et le journal des décisions (sc-007) ; le guide de premier usage (sc-012), la progression (sc-015), « Inviter un membre », sc-016 pour plusieurs membres, le graphe global (sc-008) et le SSO de l'entreprise sont de la tranche partagée.
  - Raison : prd#d41 (product owner d'agf-studio, 2026-10-22) remplace prd#d40, lui-même venu après prd#d32 ; adr-005 et adr-025 acceptés ; ftr-004#d1 garde le guide et la progression dans la tranche partagée. Le reste de experience#d4 (un seul agent, prd#d34 ; affichage au fil de l'eau, adr-021) ne change pas.
  - Remplace : experience#d4
  - Décidé par : UX designer (agf-ux, séance du product owner d'agf-studio)
- **d17** · 2026-10-22 · Un jeton GitLab prévient les membres de l'espace dès que son échéance est à 14 jours ou moins, à l'ouverture de l'espace et dans l'administration de l'espace (sc-013#st3, sc-013#st16), avec un accès direct à son remplacement.
  - Raison : req-045 et req-045#ac2, ac6, ac7 : délai de 14 jours choisi par le product owner d'agf-studio le 2026-10-22 [déclaré], qui confirme l'hypothèse de ftr-007 ; l'avertissement à l'ouverture de l'espace vient de req-045#ac2.
  - Décidé par : UX designer (agf-ux, séance du product owner d'agf-studio)
- **d19** · 2026-10-29 · [déclaré] La navigation de l’espace est un arbre à gauche avec trois sections : Méthode (équipe des agents, artefacts et cycles de vie expliqués de manière interactive, personnalisation), Product Knowledge et Product Delivery. Les artefacts du produit se retrouvent dans cet arbre et par une recherche sur leur titre ou leur ID, même partiel ; le contenu des documents n’est pas recherché. Un lien d’artefact du panneau de conversation, l’arbre et un résultat de recherche ouvrent le même panneau central : sélectionner l’onglet existant ou en ouvrir un sans doublon, et rouvrir le panneau s’il est masqué. La liste sous l’aperçu n’est plus l’entrée de navigation de la cible.
  - Raison : Choix du product owner dans la séance du 2026-10-29 : les artefacts dispersés en bas de l’accueil rendent la méthode difficile à comprendre ; la recherche est limitée au titre et à l’ID. Le détail de la hiérarchie de l’arbre et des pages Méthode reste à préciser.
  - Remplace : experience#d18
  - Décidé par : product owner d’agf-studio
- **d20** · 2026-10-29 · [déclaré] L’espace s’ouvre sur un aperçu du produit qui résume où en est le travail et incite à le reprendre. Une invitation à reprendre mène d’abord à l’artefact concerné, où l’utilisateur peut ensuite interagir avec le super agent. L’exemple retenu est de continuer à répondre aux questions ouvertes d’une capability, sérieusement et point par point. La résolution des questions et les conditions de passage au statut active restent deux informations distinctes ; la composition détaillée du récapitulatif et le devenir de son filtre par statut restent à préciser.
  - Raison : Le product owner choisit l’aperçu du produit à l’arrivée, puis précise son but : rendre le travail sur les artefacts intuitif et donner envie de le continuer. La présentation historique de la liste sous les comptes ne répond pas à cette intention.
  - Remplace : experience#d11
  - Décidé par : product owner d’agf-studio
- **d21** · 2026-10-29 · [déclaré] L’espace de travail comporte l’arbre à gauche, les artefacts dans des onglets au centre et le panneau de conversation à droite. Le panneau artefact et le panneau de conversation se masquent puis se rouvrent à la demande ; le panneau restant récupère l’espace. Masquer conserve les onglets, leurs positions de lecture, la conversation, sa position et le brouillon du message ; cela n’abandonne pas la conversation et n’interrompt pas l’agent. Le contexte de travail du panneau de conversation reste explicite et stable pendant la consultation d’autres artefacts ; le changer demande une action explicite. Les références cliquables du panneau de conversation ouvrent l’artefact au centre. Le product owner demande un accès de réouverture du panneau de conversation en bas à droite ; le bouton flottant restaurant le même panneau est la proposition UX, dont les états de notification restent à préciser.
  - Raison : Le product owner décrit la confusion dans VS Code entre arbre, mauvais fichier ouvert et chat. Il retient une disposition flexible à trois zones, approuve les onglets sans doublon et la séparation entre artefact consulté et sujet du chat, puis demande de rouvrir les panneaux par les liens, l’arbre, la recherche et un accès de chat en bas à droite.
  - Remplace : experience#d8
  - Décidé par : product owner d’agf-studio
- **d22** · 2026-10-29 · [déclaré] La relecture sc-014 utilise un diff Git des fichiers sources dans le panneau central, avec les lignes ajoutées et supprimées, plutôt qu’un système de propositions dans la prose rendue. Les commits sont les points de sauvegarde ; un résumé du changement dans la conversation ouvre son diff. Le modèle existant est conservé [document] (adr-024) : le back end committe les fichiers modifiés à la fin d’un tour de l’agent sur la branche de conversation, puis OK intègre le travail dans la branche principale. La relecture distingue le diff d’un commit et l’ensemble des changements à intégrer ; consulter un commit ne limite pas la portée de OK à ce commit. La lecture courante de sc-004 reste rendue.
  - Raison : Le product owner demande une relecture de type git diff et un commit après chaque change pour ne pas réinventer un fonctionnement existant, puis demande de poursuivre. La granularité retenue reprend le tour de l’agent prévu par adr-024 ; aucun nouveau mécanisme de commit ou de fusion n’est introduit.
  - Décidé par : UX Designer, d’après la demande du product owner et adr-024
- **d23** · 2026-10-29 · La traduction des choix de navigation, de reprise et de conversation est portée par ftr-011 et req-076 à req-085, tous nouveaux et proposés. Les requirements existants req-015, req-016, req-029 et req-030 restent applicables ; les nouveaux critères les complètent. La relecture Git de d22 est également comprise. Les choix UX détaillés et les contrats restent à résoudre dans les questions de ftr-011 avant validation.
  - Raison : Répond à experience#q35 après formalisation par agf-feature et agf-capability. Les frontières de cap-navigation et cap-consultation sont alignées ; aucune fonctionnalité n'est déclarée livrée.
  - Décidé par : UX Designer
- **d25** · 2026-10-29 · [déclaré] ftr-013 livre indépendamment la reprise de req-082 sur ftr-012. sc-002 fixe la composition, les états et la distinction entre questions documentaires, volumes et future conversation. L’ouverture ne répond jamais à la place de l’utilisateur et ne déplace pas le contexte conversationnel.
  - Raison : Mission 11 : donner un point concret à poursuivre sans attendre toutes les interactions de ftr-011.
  - Décidé par : UX et produit, délégation du product owner
- **d26** · 2026-10-29 · Repositories liés se trouve sous Méthode. Aucun accès global « Tous les artefacts » ni Journal des décisions n'est affiché. Le journal est ouvert depuis la lecture de l'artefact qui porte des entrées, courantes ou historiques ; le client filtre le journal existant par Entry.origin égal à sa clé canonique, en conservant les sources et raisons historiques. Une erreur du journal reste une erreur, jamais la preuve qu'il n'existe aucune entrée. Comptes et filtre de statut de l'aperçu ouvrent toujours la liste filtrée au centre ; arbre, recherche et trois panneaux restent inchangés.
  - Raison : Direction explicite du product owner, mission 24. Remplace seulement le placement de d24 ; ses règles de mémoire restent dans req-087 et sc-017.
  - Remplace : experience#d24
  - Décidé par : UX designer, délégation du product owner
- **d27** · 2026-10-29 · [déclaré] Les artefacts dont le type installé porte id_rule=living (architecture, design, experience, prd, product-glossary) sont des feuilles directement sous leur racine Product Knowledge ou Product Delivery déterminée par sourcePath, sans groupe de type ni dossier intermédiaire propre à ces feuilles. Leur libellé conserve la casse du nom de fichier source : ARCHITECTURE, DESIGN, EXPERIENCE, PRD, PRODUCT-GLOSSARY dans ce vault. Il ne se déduit pas en mettant la clé canonique en minuscules. Un type non living garde son regroupement par type et dossiers, même s’il ne contient qu’un artefact. Aucun fichier n’est déplacé ou renommé et aucune clé canonique ne change. Le corps Markdown rendu occupe la largeur réellement disponible dans le panneau de lecture, après ses espacements et la place des liens et du graphe associés. La limite de 72 caractères ne s’applique plus à ce lecteur ; élargir seulement sa coque en gardant le corps étroit ne satisfait pas cette direction. Les liens associés et le graphe restent accessibles et conservent leur rôle.
  - Raison : Direction explicite du product owner, complément de mission 24 ; frontend28 réalise cet ajustement après frontend25. Supplante seulement le regroupement générique des types living et la restriction 72 caractères du lecteur courant, sans nouvelle fonctionnalité ni modification des décisions de collaboration.
  - Décidé par : UX designer et produit, instruction du product owner
- **d30** · 2026-10-29 · Mission47 : relecture indexée puis commit approuvé, continuation et fin explicitement publiée remplacent les règles de commit par tour. Le graphe local interactif précède les liens textuels dépliables ; accessibilité clavier, mouvement réduit, cibles canoniques et invalidation de contexte conservés. Aucun historique unifié adopté : sc-006#q1 reste ouvert.
  - Raison : Réconciliation des règles vivantes avec les deux directions explicites ; aucune preuve UI, runtime ou transport supplémentaire.
  - Décidé par : UX designer, auteur mission47
- **d32** · 2026-11-03 · [déclaré] Liens, Historique et Journal sont des vues de l’artefact courant, avec son titre et son onglet conservés. Journal est directement une frise ; Historique reste distinct et compare ses versions. Les relations ne sont plus dans le rail ; la navigation du navigateur et le rechargement retrouvent la vue adressée. Une ancre explicite ouvre Contenu et prime sur la position mémorisée. [observé] Le front 4140e0b conserve filtrage d’origine, entrées historiques, erreurs distinctes du vide, lectures limitées à la vue active et absence de quatrième colonne. Le support demeure le poste de travail, avec clavier, focus et redimensionnement ; aucune prise en charge mobile n’est ajoutée.
  - Raison : Dernières demandes explicites du product owner sur Liens et sur Journal/Historique. Remplace uniquement leur placement/repli antérieur ; la portée desktop de prd#d52, les identités et la séparation Git/méthode sont conservées. Vérifications isolées, pas acceptation générale.
  - Remplace : experience#d31
  - Décidé par : UX designer, réconciliation des demandes du product owner
- **d33** · 2026-11-03 · [observé] L’arbre suit tous les dossiers sourcePath réels, documents vivants compris, sans groupe de type synthétique ; casse, clés canoniques et commandes d’onglet restent stables. Le rail, le dialogue de recherche et les pages Agents/Méthode remplacent les mentions d’explications à venir. Le mode local éphémère garde son avis de durée et ne devient pas durable par ce changement de coque ; les profils de conversation conservent leurs contrats propres.
  - Raison : Réconciliation de la coque livrée au front 4140e0b avec la maquette et les demandes suivantes. Aucun fichier source du vault n’est déplacé, aucune identité renommée, aucune chronologie Git/méthode unifiée adoptée.
  - Remplace : experience#d29
  - Décidé par : UX designer, réconciliation des demandes du product owner
- **d34** · 2026-11-05 · [déclaré] Trois règles de comportement s'ajoutent aux composants pour le premier usage : l'explication à la demande d'un type, d'un statut ou d'une transition, lue dans la méthode installée ; le panneau d'une conversation indisponible, qui dit sa cause d'après reason et n'offre « Actualiser » que si une nouvelle lecture peut la changer ; le bloc de bienvenue du premier usage, masquable et retrouvé par la navigation. Les écrans sc-002, sc-003, sc-004, sc-010 et sc-017 les portent. L'aspect du panneau d'explication reste sous design#q15.
  - Raison : prd#d54 (viewer d'agf-method : aucun dictionnaire ni traduction propres), prd#d55, ftr-028#d2 à d5, req-102, req-103, req-105 ; revue du premier usage (src-014).
  - Décidé par : UX Designer, sur prd#d54

## Questions ouvertes

- **q14** · 2026-10-20 · open · Comment l'utilisateur passe-t-il d'un écran d'un vault à un autre (aperçu, journal des décisions, graphe global, repositories liés) : une navigation du vault présente partout, et que montre sc-001 quand un seul vault est configuré ? Aucune source ne décrit la navigation ; l'experience la pose comme une navigation du vault sur tous ses écrans [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse partielle : experience#d19, experience#d24
- **q15** · 2026-10-20 · open · Quels requirements décrivent les comportements que l'experience pose sans en avoir : l'écran sans vault configuré, la lecture de l'historique d'un fichier qui échoue, et le chargement ou l'échec de lecture d'un écran ? Ce sont des constats pour agf-capability ; l'experience ne les invente pas, ses états `sc-001#st2`, `sc-006#st3` et `sc-001#st4` les marquent non décrits. L'aperçu du vault est décrit par req-030, qui répond à cette partie de la question.
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
- **q18** · 2026-10-20 · open · Par quel geste l'utilisateur choisit-il deux versions dans l'historique d'un artefact, et quelles versions sont comparées par défaut ? req-025 dit « choisit deux versions » sans geste ni valeur par défaut (par exemple la version courante et la précédente).
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q19** · 2026-10-20 · open · Comment la frise de l'historique et du journal des décisions se groupe-t-elle (par jour ou par modification), comment montre-t-elle la décision qui en remplace une autre, quels types d'entrée distingue-t-elle, et avec quelle précision de date ? Les entrées du journal portent une date sans heure, une modification git en porte une [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q23** · 2026-10-20 · open · Quelle alternative en texte pour les graphes local et global (liste des voisins, résumé lu par le lecteur d'écran, navigation au clavier de nœud en nœud) ? L'experience pose les listes de liens de sc-005 comme version en texte du graphe local [hypothèse] ; le graphe global, de plus de cent nœuds, n'a pas de version en texte, hors la liste des artefacts de sc-003.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q29** · 2026-10-21 · open · Comment nomme-t-on dans l'interface le remote et la branch d'un repository lié (req-027#ac1, sc-009) ? Le brouillon du kit antérieur demande aucun mot de git dans l'interface [document], req-027 demande le remote et la branche, et le glossaire de la méthode garde ces mots en anglais. Cette part de experience#q22 reste ouverte tant que sc-009 n'est pas construit.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q30** · 2026-10-21 · open · Le product owner confirme-t-il les règles d'expérience écrites le 2026-10-21 d'après son intention « fluide, clair, soigné » (experience#d13) : pas de rechargement entre les écrans d'un espace, un changement demandé qui apparaît là où l'utilisateur regarde, une attente qui montre ce qui charge à sa place, un état vide qui dit ce que l'écran montrera, une action principale par écran nommée par un verbe de la méthode, le clavier partout, aucun mot technique ? Elles prolongent des sources (req-037, req-038, req-039, design system) mais le product owner a nommé les qualités, pas les moyens. Proposition : les confirmer telles quelles, en commençant par la règle de l'attente (un squelette du contenu, jamais une roue au centre de la page) [hypothèse].
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q33** · 2026-10-21 · open · Une ligne de l'historique d'un artefact (sc-006) garde-t-elle le sujet du commit à côté de la date et de l'auteur ? La construction de ftr-003 l'affiche [observé] (agf-studio-front:src/app/artifacts/artifact-history.component.html, `commit.subject`), sc-006 ne le décrit pas, et le sujet d'un commit est une notion de git, alors que l'interface n'emploie aucun mot de git. Les messages de commit de la méthode sont des phrases d'une ligne en français qui se lisent comme un résumé du changement. Proposition : il reste, présenté comme le résumé de la modification, sans le mot « commit » ni identifiant technique ; un sujet vide ou illisible n'est pas affiché [hypothèse].
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q34** · 2026-10-22 · open · Quelle journey suit un membre qui lie une page Neurones à l'espace, saisit son token Neurones, fait lire la page par le super agent puis l'importe dans l'inbox (ftr-009, req-060 à req-063) ? Les requirements disent chaque comportement, aucune source ne raconte une session vécue (qui, dans quelle situation, dans quel ordre) ; sc-010 et sc-013 portent les états, et aucune journey n'est écrite tant que la session n'est pas racontée.
  - Posée par : UX designer (agf-ux, séance du product owner d'agf-studio)
  - Responsable : product owner d'agf-studio
  - Bloquante : non
