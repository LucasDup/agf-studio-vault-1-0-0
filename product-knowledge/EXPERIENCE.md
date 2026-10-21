---
type: experience
title: Experience d'agf-studio
status: draft
template_version: 4
---

# Experience d'agf-studio

## Fondations

- **Support :** application web `[document]` (`product-knowledge/PRD.md`, Finalité), lue sur un poste de travail, avec les versions courantes de Chrome, d'Edge et de Firefox, sur une largeur d'écran d'au moins 1280 px ; en dessous, la mise en page n'est pas garantie et rien ne s'adapte `[déclaré]` (product owner d'agf-studio, 2026-10-21 ; `experience#d6`) ; interface en français, langue de page `fr` `[document]` (`inbox/design-system-agentic-factory.md`, section Locale ; `cap-nfr`).
- **Socle :** voir `design` (Marque et style).

| Standard | Version | S'applique à |
|---|---|---|
| `ck:6-developpement-frontend-angular` | `7599d1c` | Framework Angular du front ; son design system obligatoire est écarté par exception (`design#d1`) |
| `ck:7-securite#7-5-securite-frontend-typescript` | `43cd2ce` | Rendu du corps d'un artefact : jamais de HTML injecté tel quel, contenu assaini avant affichage (« Prévention XSS ») |

Accessibilité, RGAA et ton des messages : non documenté dans les contraintes d'entreprise.

## Architecture de l'information

| ID | Écran | Accès depuis | Rôle | Journeys |
|---|---|---|---|---|
| sc1 | Ouverture de l'espace | L'ouverture de l'application (tranche locale) ; la connexion (sc11) (tranche partagée) | Tranche locale : ouvrir l'espace déclaré dans la configuration du poste et montrer son aperçu (sc2), ou dire quel espace ne s'ouvre pas, sans afficher un artefact d'un autre espace (`req-028#ac2` à `req-028#ac5`) `[document]`. Tranche partagée : choisir l'espace à ouvrir parmi ceux des trigrammes pour lesquels l'utilisateur a l'habilitation agf-studio (`prd#d28`) ; ce choix entre plusieurs espaces n'existe pas dans la tranche locale (`prd#d32`) | jrn-011, jrn-012 |
| sc2 | Accueil du vault | L'espace ouvert par sc1 ; la navigation du vault `[hypothèse]` | Lire l'aperçu : le nombre d'artefacts par type et par statut, regroupés en cours, prévu et en vigueur, et lister les artefacts d'un statut (`req-030`) | jrn-007, jrn-009, jrn-010 |
| sc3 | Liste des artefacts | Sous l'aperçu de sc2 `[hypothèse]` | Parcourir les artefacts par type, titre et statut, chacun avec le chemin de son fichier source, et en ouvrir un (`req-015`, `req-019#ac1`) | jrn-007, jrn-008, jrn-009 |
| sc4 | Page d'un artefact | Une ligne de sc3, un point de sc5 ou de sc8, ou son adresse | Lire le frontmatter en tags et en pastille de statut, le corps rendu et le chemin du fichier source | jrn-007, jrn-008, jrn-009 |
| sc5 | Panneau latéral d'un artefact | À côté de la page d'un artefact (sc4) | Voir les liens sortants et entrants et le graphe local | jrn-007, jrn-008 |
| sc6 | Historique d'un artefact | La page d'un artefact (sc4) | Lire les modifications avec leur date, leur auteur et leur résumé, et le diff en ligne entre deux versions ; la construction affiche le sujet du commit `[observé]` (agf-studio-front:src/app/artifacts/artifact-history.component.html), qui reste `[hypothèse]` (`experience#q33`) | jrn-008 |
| sc7 | Journal des décisions | La navigation du vault `[hypothèse]` | Lire les décisions et les questions du vault, du plus récent au plus ancien, chacune avec l'artefact dont elle vient (`req-026`) | jrn-008 |
| sc8 | Graphe global | La navigation du vault `[hypothèse]` | Parcourir tous les artefacts du vault et en ouvrir un | jrn-009 |
| sc9 | Repositories liés | La navigation du vault ; le setup guidé (sc12) | Lire les seuls repositories liés à l'espace, avec le rôle de chacun (`cap-administration`) | jrn-012 |
| sc10 | Conversation avec le super agent | Le bouton de conversation de la navigation ou de la page d'un artefact (sc4) ; une ligne de sc16 ; une étape de sc12 ou de sc15 | Discuter avec le super agent, qui prend la voix des autres agents (`prd#d34`), à plusieurs membres de l'espace dans la tranche partagée, en panneau à côté de l'artefact ou en page entière ; suivre la réponse au fil de l'eau ; ouvrir la relecture (sc14) | jrn-012, jrn-013, jrn-014 |
| sc11 | Connexion | L'adresse d'agf-studio, sans session | Se connecter avec son compte GitHub d'entreprise, par le SSO de l'entreprise (`prd#d30`) | jrn-011, jrn-012 |
| sc12 | Setup guidé | L'ouverture d'un espace dont le setup n'est pas fini ; la progression (sc15) | Suivre pas à pas le setup de l'espace : le temps du tech lead (jetons, repositories), puis le temps collectif (repositories liés, inbox, configuration, démarrage de la connaissance produit) | jrn-011, jrn-012 |
| sc13 | Administration de l'espace | La navigation de l'espace ; l'étape des connexions de sc12 | Saisir, remplacer et suivre l'expiration des deux jetons GitLab, choisir les repositories de code à lier (`cap-administration`) | jrn-011 |
| sc14 | Relecture des changements | La conversation (sc10), quand l'agent propose des changements | Relire très simplement les changements proposés, puis cliquer sur « OK » (`cap-super-agent#d4`) | jrn-013, jrn-014 |
| sc15 | Progression de l'espace | L'accueil de l'espace (sc2) et la navigation, sur tous les écrans | Voir les types d'artefacts de la connaissance produit faits et à faire, dans l'ordre de la méthode, jusqu'à « documentation complète » (`jrn-012#d1`), et ouvrir le type suivant | jrn-012, jrn-014 |
| sc16 | Mes conversations | La conversation en page entière (sc10) | Lister ses conversations en cours et abandonnées sans « OK », et en reprendre une tant que sa branche est gardée, 7 jours (`jrn-013#d2`) | jrn-013 |

- Dans la tranche locale, l'application ouvre l'espace déclaré directement sur sc2, sans écran de choix (`req-028#ac2`) ; la navigation du vault, présente sur tous ses écrans, mène à sc2, sc7, sc8 et sc9 (`experience#q14`).
- sc5 et sc10 en panneau se posent à côté de sc4 et ne la remplacent pas (`req-022`, `req-029#ac1`) ; sc6 la remplace, avec un retour à l'artefact.
- sc10 suit le modèle hybride courant : un panneau à côté de l'artefact pour l'aide en contexte, qui s'agrandit en page entière pour les sessions longues (setup, documentation) et donne alors accès à sc16 ; la conversation reste la même d'un mode à l'autre `[document]` (pratiques courantes : composite.com, design.visa.com) ; choix confirmé par le product owner d'agf-studio [déclaré] (2026-10-20).
- Pour le premier écran de conversation (`sty-020`), sc10 est une page entière provisoire, et le panneau à côté de l'artefact arrive avec `sty-027` `[déclaré]` (product owner d'agf-studio, 2026-10-21 ; `experience#d8`).
- Aucun écran n'édite un artefact à la main : toute écriture passe par un agent dans sc10, puis par sc14 et « OK » (`prd#d12`, `adr-042`).
- La connexion (sc11) précède tout écran ; sc12 s'ouvre tant que le setup de l'espace n'est pas fini, et peut être sauté.

## Ton et formulations

Voix du design system : simple, factuelle, sûre d'elle ; phrase en minuscules sauf le premier mot ; pas d'émoji ni de formule d'enthousiasme `[document]` (`inbox/design-system-agentic-factory.md`, section Content fundamentals).
Aucun mot de git ni de markdown dans l'interface ; un résumé avant le détail ; chaque élément montre sa source `[document]` (`inbox/prd-suggestion.md`, section 7, brouillon d'un autre kit).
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
| « Ce jeton expire le 30/11/2026. Remplacez-le avant cette date. » `[hypothèse]` (`adr-052`) | Un compte à rebours sans action |
| « Ces changements entrent en conflit avec le travail d'un collègue. Rien n'a été enregistré. » `[hypothèse]` (`prd#d30`) | « Merge conflict », « rebase » |
| « Deux artefacts portent le même identifiant. L'agent va le corriger avant un nouvel OK. » `[hypothèse]` (`adr-049`) | « check.py a échoué » |
| « L'agent travaille encore… » avec un bouton « Interrompre » `[hypothèse]` (`req-039`) | Un indicateur qui tourne sans fin et sans sortie |
| « Documentation complète » (`jrn-012#d1`) | « 100 % », « terminé » |

## Comportement des composants

| Composant | Où | Règles de comportement |
|---|---|---|
| Pastille de statut | sc2, sc3, sc4, sc5 | Lecture seule ; le mot du statut est toujours écrit ; son nom accessible dit « Statut : » suivi du mot ; le même statut a la même pastille quel que soit le type (`req-017#ac3`) |
| Tag de frontmatter | sc4 | Un tag pour le type (`req-017#ac1`) ; les champs de lien ne sont pas des tags, ils sont dans la liste des liens de sc5 (`req-017#ac2`) ; un tag ne s'ouvre pas `[observé]` (`experience#d10`) ; aucune ligne `clé: valeur` ni `---` n'est visible |
| Ligne d'artefact | sc3 | Un clic ou Entrée ouvre la page de l'artefact (`req-016#ac1`) ; la liste est plate, sans regroupement, tri ni recherche, classée par type puis par titre (`req-015`, `experience#d9`) ; elle montre le chemin du fichier source sous le titre (`req-019#ac1`) |
| Tuile d'indicateur | sc2 | Lecture seule ; une tuile par groupe, en cours, prévu et en vigueur, avec son compte (`req-030#ac4`, groupes à confirmer, `experience#d2`) |
| Aperçu du vault | sc2 | Montre le nombre d'artefacts par type et par statut sous les trois tuiles, puis laisse choisir un statut pour en lister les artefacts, avec le type, le titre et le statut de chacun (`req-030#ac1`, `req-030#ac2`) ; le choix se fait par une rangée de boutons, un par statut présent dans le vault ; le bouton choisi est marqué pressé, un nouveau clic lève le choix, et la liste du statut s'affiche sous l'aperçu à la place de la liste entière `[observé]` (`experience#d11`) |
| Chemin du fichier source | sc3, sc4 | Lecture seule ; introduit par « Fichier source : » (`req-019#ac1`, `req-019#ac2`) |
| Sélecteur d'espace | sc1 | Tranche partagée seulement : propose les espaces des trigrammes de l'utilisateur par leur trigramme et leur nom (`prd#d28`) ; un clic ou Entrée ouvre l'espace ; un espace qui ne s'ouvre pas est nommé dans un message d'état au-dessus de la liste. Tranche locale : aucun sélecteur, l'espace déclaré s'ouvre seul, et s'il ne s'ouvre pas le message d'état le nomme à la place de l'aperçu (`req-028#ac2` à `req-028#ac5`) |
| Navigation de l'espace | sc2 à sc10, sc12 à sc16 | Présente sur chaque écran d'un espace ouvert ; mène à sc2, sc7, sc8, sc9, sc13 et sc16, et ouvre sc10 ; montre la progression de l'espace (sc15) ; marque l'écran courant (`experience#q14`) |
| Bouton de connexion | sc11 | Un seul bouton, « Se connecter avec GitHub », qui mène au SSO de l'entreprise ; un compte hors de l'organisation de l'entreprise est refusé par un message d'état (`adr-041`) |
| Étape du setup | sc12 | Une étape par point (connexions, repositories liés, inbox, configuration, démarrage), dans l'ordre ; chacune explique ce qu'elle fait avant de le faire ; une étape faite est marquée comme telle pour tous les membres ; le setup se reprend là où l'équipe l'a laissé, et peut être sauté (`cap-administration#d5`, `jrn-012`) |
| Champ de jeton | sc13 | Saisie masquée ; le jeton n'est jamais réaffiché après l'enregistrement, seule sa date d'expiration l'est ; le jeton des repositories de code est refusé s'il donne un droit d'écriture ; un jeton refusé par GitLab est nommé dans un message d'état (`jrn-011#s4`, `adr-052`) |
| Choix des repositories | sc13 | Liste les repositories que le vault déclare, avec le rôle de chacun lu dans l'architecture ; le tech lead coche ceux à lier, pas forcément tous (`cap-administration`, `adr-050`) |
| Panneau de conversation | sc10 | À côté de l'artefact sans le masquer, ou en page entière ; un bouton passe de l'un à l'autre sans perdre la conversation ; les messages ont une largeur limitée pour rester lisibles `[document]` (design.visa.com, Toyota design system) ; l'artefact lu est donné à l'agent comme contexte |
| Message d'agent | sc10 | Un retour visible en 1 s au plus après l'envoi, puis le début de la réponse ; au-delà de 10 s, une phrase de progression et un bouton « Interrompre » (`req-039`) ; chaque message montre qui l'a écrit, membre ou agent |
| Inviter un membre | sc10 | Propose les membres de l'espace ; un membre invité voit toute la conversation et peut écrire (`jrn-014`) ; tranche partagée seulement (`prd#d32`) |
| Relecture des changements | sc14 | Montre chaque artefact touché avec ses passages ajoutés et retirés, en diff en ligne, sans mot de git ; un seul bouton principal, « OK », que **n'importe quel participant** de la conversation peut cliquer ; « OK » lance les contrôles puis la fusion ; une correction se demande à l'agent dans la conversation (`cap-super-agent#d4`, `adr-049`) |
| Progression | sc2, sc15, navigation | Liste les types d'artefacts de la connaissance produit dans l'ordre de la méthode (PRD, capabilities, journeys, architecture…), chacun fait ou à faire ; un type à faire ouvre une conversation avec le super agent ; l'ensemble fait affiche « Documentation complète » ; elle ne bloque ni une conversation ni une feature (`jrn-012#d1`, `cap-administration#d6`) |
| Ligne de conversation | sc16 | Montre le sujet, l'artefact de départ, les participants et l'état (en cours, en attente de « OK », abandonnée) ; un clic ou Entrée reprend la conversation, sauf si sa branche est supprimée après 7 jours (`jrn-013#d2`) |
| Ligne de lien | sc5 | Montre l'ID, le titre et la pastille de statut de l'artefact lié (`req-020#ac1`, `req-021#ac1`) ; un ID absent du vault est suivi de « introuvable » (`req-020#ac3`) ; la ligne ne s'ouvre pas `[observé]` (`experience#d10`) |
| Choix de deux versions | sc6 | Désigne deux entrées de la frise de l'historique (`req-025`) ; le geste et la paire par défaut ne sont pas fixés (`experience#q18`) |
| Panneau latéral | sc4, sc5 | À côté de l'artefact, sans le masquer ; il porte la liste des liens sortants, celle des liens entrants et le graphe local (`req-020`, `req-021`, `req-022`) ; les listes précèdent le graphe |
| Nœud et lien du graphe | sc5, sc8 | Un clic ou Entrée sur un nœud ouvre la page de l'artefact (`req-022#ac2`, `req-023#ac3`) ; un nœud se focalise au clavier ; le graphe local montre l'artefact et ses voisins directs, dans le sens des liens (`req-022#ac1`) ; un lien vers un ID absent est un point marqué « introuvable » (`req-022#ac4`, `req-023#ac4`) `[hypothèse]` ; deux champs qui lient la même paire ne donnent qu'un trait (`req-022#ac5`, `req-023#ac5`) |
| Diff en ligne | sc6 | Lecture seule ; se déduit de deux versions choisies dans l'historique (`req-025`, `experience#q18`) ; chaque passage ajouté ou retiré est annoncé comme tel au lecteur d'écran ; un changement du champ `status` entre les deux versions s'affiche en deux pastilles de statut, l'ancienne puis la nouvelle, au-dessus des passages du corps (`req-025#ac4`) ; tout autre changement du frontmatter n'est pas montré dans le diff, car il sort de `ftr-003` |
| Frise des modifications et des décisions | sc6, sc7 | La plus récente d'abord (`req-024#ac1`, `req-026#ac2`) ; une modification de sc6 montre sa date, son résumé et son auteur (`experience#q33`) ; une entrée remplacée montre celle qui la remplace (`req-026#ac1`) ; chaque entrée du journal montre l'artefact dont elle vient dans un tag (`req-026`), et une question montre son état, `answered`, `dropped` ou `moved` (`req-026#ac3`, `req-026#ac6`) |
| Message d'état | sc1 à sc9 | Dit ce qui se passe en une phrase, avec une sortie : retour à la liste ou, dans la tranche partagée, choix d'un autre espace ; il sert aussi au chargement, par la phrase « Chargement… » ; annoncé poliment au lecteur d'écran `[hypothèse]` |
| Rendu du markdown | sc4 | Rend le corps de l'artefact ; assainit le contenu avant affichage (`ck:7-securite#7-5-securite-frontend-typescript`) ; l'artefact affiché montre le chemin de son fichier source (`req-019`) |
| Ligne de repository lié | sc9 | Lecture seule : nom, remote et branch, dont le nom dans l'interface reste ouvert (`req-027#ac1`, `experience#q29`) ; relue à chaque ouverture (`req-027#ac3`) |

## États

| ID | Écran | État | Traitement |
|---|---|---|---|
| st1 | sc1 | Chargement de l'espace déclaré | Message d'état « Chargement… » à la place de l'aperçu `[hypothèse]` |
| st2 | sc1 | Aucun espace déclaré | Message d'état « Aucun espace n'est déclaré. » `[hypothèse]` ; aucun requirement ne le décrit (`experience#q15`) |
| st3 | sc1 | L'espace déclaré ne s'ouvre pas | Message d'état qui nomme l'espace et dit pourquoi : dossier introuvable, dossier qui n'est pas un vault, ou liste des artefacts illisible ou plus longue que 10 s (délai que le requirement marque `[hypothèse]`) ; aucun artefact d'un autre espace, et la page n'est pas vide (`req-028#ac3`, `req-028#ac4`, `req-028#ac5`) `[document]`. Dans la tranche partagée, les autres espaces restent proposés |
| st4 | sc2 | Chargement | Message d'état « Chargement… » à la place de l'aperçu `[hypothèse]` |
| st5 | sc2, sc3 | Vault sans artefact | Message d'état « Ce vault ne contient aucun artefact. » ; aucun compte, et la liste n'a rien à montrer (`req-015#ac3`, `req-030#ac3`) |
| st6 | sc4 | Chargement | Message d'état « Chargement… » à la place du corps `[hypothèse]` |
| st7 | sc4 | Artefact introuvable | Message d'état « Aucun artefact ne correspond à » suivi du titre choisi, avec un retour à la liste ; aucune page vide (`req-016#ac2`) |
| st8 | sc5 | Aucun lien sortant | La phrase « Cet artefact n'a aucun lien sortant. » (`req-020#ac2`) |
| st9 | sc5 | Aucun lien entrant | La phrase « Aucun artefact ne pointe vers celui-ci. » (`req-021#ac3`) |
| st10 | sc5 | Lien vers un ID absent du vault | L'ID s'affiche marqué « introuvable », à côté des liens qui se résolvent (`req-020#ac3`), et le graphe local montre un point « introuvable » relié à l'artefact (`req-022#ac4`) `[hypothèse]` |
| st11 | sc5 | Artefact sans lien | Le graphe local montre un seul point, l'artefact lui-même (`req-022#ac3`) |
| st12 | sc6 | Aucune modification enregistrée | Message d'état « Aucune modification n'est enregistrée pour cet artefact. », avec un retour à l'artefact (`req-024#ac3`) |
| st13 | sc6 | Deux versions identiques | La phrase « Aucune différence entre ces deux versions. » (`req-025#ac3`) |
| st14 | sc6 | Historique illisible | Message d'état sans modification ni diff ; la méthode n'a pas de script pour l'historique d'un fichier (`cap-historique#q1`, `experience#q15`) |
| st15 | sc7 | Journal vide | Message d'état « Le journal des décisions est vide. » (`req-026#ac4`) |
| st16 | sc8 | Vault sans lien | Un point par artefact, isolés, et aucun trait (`req-023#ac2`) |
| st17 | sc8 | Lien vers un ID absent du vault | Un point « introuvable » relié à l'artefact qui cite l'ID (`req-023#ac4`) `[hypothèse]` ; `jrn-009#q1` reste à confirmer |
| st18 | sc9 | Aucun repository lié | Message d'état « Aucun repository n'est lié à ce vault. » (`req-027#ac2`) |
| st19 | sc1 à sc9 | Lecture en échec, hors cas ci-dessus | Non décrit par les sources (`experience#q15`) |
| st20 | sc3, sc5 à sc9 | Chargement | Message d'état « Chargement… » à la place du contenu `[hypothèse]` |
| st21 | sc4 | Propriétés de l'artefact illisibles | Message d'état « Les propriétés de cet artefact sont illisibles. » au-dessus du corps, qui s'affiche quand même (`req-017#ac6`) `[hypothèse]` pour la phrase |
| st22 | sc4 | Statut sans couleur définie | Pastille de couleur neutre qui écrit le mot du statut (`req-017#ac5`) |
| st23 | sc6 | Vault qui n'est pas un repository git | Message d'état « Aucun historique n'est disponible pour ce vault. » ; la page de l'artefact reste accessible (`req-024#ac4`) `[hypothèse]` pour la phrase |
| st24 | sc6 | Une seule version | La phrase « Première version de l'artefact. » (`req-025#ac5`) `[hypothèse]` |
| st25 | sc7 | Vault sans artefact | Message d'état « Le journal des décisions est vide. » (`req-026#ac4`) |
| st26 | sc8 | Vault sans artefact | Message d'état « Ce vault ne contient aucun artefact. » ; aucun point ni trait (`req-023#ac6`) |
| st27 | sc8 | Graphe très grand | Non décrit par les sources (`design#q12`, `experience#q23`) |
| st28 | sc11 | Compte hors de l'organisation de l'entreprise | Message d'état qui dit que ce compte GitHub n'a pas accès à agf-studio ; aucun espace n'est montré (`adr-041`) |
| st29 | sc1 | Aucune habilitation | Message d'état qui dit que l'utilisateur n'a accès à aucun espace et qu'il faut demander l'habilitation agf-studio de son trigramme (`prd#d28`) `[hypothèse]` pour la phrase |
| st30 | sc13 | Jeton des repositories de code avec un droit d'écriture | Message d'état « Ce jeton donne un droit d'écriture sur le code. Utilisez un jeton en lecture seule. » ; rien n'est enregistré (`jrn-011#s4`) |
| st31 | sc13 | Jeton refusé par GitLab | Message d'état qui dit lequel des deux jetons est refusé et pourquoi (expiré, droits insuffisants, mauvais repository) (`jrn-011`) |
| st32 | sc13, navigation | Jeton qui expire bientôt | Message d'état qui donne la date d'expiration et mène au remplacement (`adr-052`) ; le délai d'alerte n'est pas fixé (`experience#q28` à venir) |
| st33 | sc13 | Aucun repository de code lié | La phrase « Aucun repository de code n'est lié. » ; le setup continue (`jrn-011`) `[hypothèse]` pour la phrase |
| st34 | sc10 | Réponse de l'agent au-delà de 10 s | Phrase « L'agent travaille encore… » et bouton « Interrompre » (`req-039`) |
| st35 | sc14 | Conflit que l'agent ne sait pas résoudre | Message d'état du conflit ; rien n'est fusionné ; la conversation reste ouverte (`prd#d30`) |
| st36 | sc14 | Contrôle en échec avant la fusion, ID en double compris | Message d'état qui dit ce qui bloque ; rien n'est fusionné ; l'agent corrige avant un nouvel « OK » (`adr-049`) |
| st37 | sc16 | Aucune conversation | La phrase « Aucune conversation pour l'instant. » `[hypothèse]` |
| st38 | sc16 | Conversation abandonnée | La ligne montre l'état « abandonnée » et la date jusqu'à laquelle elle est gardée, 7 jours après son abandon ; passé cette date, la conversation ne peut plus être reprise (`jrn-013#d2`) |
| st39 | sc12 | Setup sauté | L'espace s'ouvre sur sc2 ; la progression reste visible et le setup peut reprendre (`jrn-012`) |
| st40 | sc15 | Documentation complète | « Documentation complète » ; rien d'autre ne change, la progression ne bloque rien (`cap-administration#d6`) |

## Identifiants de test

| Écran | Élément | data-testid |
|---|---|---|
| sc1 | Liste des vaults configurés (tranche partagée) | `vault-picker-list` |
| sc1 | Un vault de la liste (tranche partagée) | `vault-picker-item` |
| sc1 | Message d'un vault qui ne s'ouvre pas (tranche partagée) | `vault-picker-error-message` |
| sc2 | Aperçu du vault | `vault-home-overview` |
| sc2 | Tuile d'indicateur d'un groupe de statuts | `vault-home-count-tile` |
| sc2 | Compte d'un type pour un statut | `vault-home-type-status-count` |
| sc2 | Choix d'un statut | `vault-home-status-filter` |
| sc2 | Liste des artefacts du statut choisi | `vault-home-status-list` |
| sc2 | Message de vault vide | `vault-home-empty-message` |
| sc3 | Liste des artefacts | `artifact-list-items` |
| sc3 | Ligne d'artefact | `artifact-list-row` |
| sc3 | Type d'une ligne | `artifact-list-row-type` |
| sc3 | Titre d'une ligne | `artifact-list-row-title` |
| sc3 | Pastille de statut d'une ligne | `artifact-list-row-status` |
| sc3 | Chemin du fichier source d'une ligne | `artifact-list-row-source-path` |
| sc3 | Message d'un vault sans artefact | `artifact-list-empty-message` |
| sc4 | Titre de l'artefact | `artifact-page-title` |
| sc4 | Pastille de statut de l'artefact | `artifact-page-status-badge` |
| sc4 | Tag de frontmatter | `artifact-page-tag` |
| sc4 | Corps rendu | `artifact-page-body` |
| sc4 | Chemin du fichier source | `artifact-page-source-path` |
| sc4 | Lien vers l'historique | `artifact-page-history-link` |
| sc4 | Message d'artefact introuvable | `artifact-page-not-found-message` |
| sc4 | Message de propriétés illisibles | `artifact-page-frontmatter-unreadable-message` |
| sc5 | Liste des liens sortants | `artifact-links-outgoing` |
| sc5 | Liste des liens entrants | `artifact-links-incoming` |
| sc5 | Une ligne de lien | `artifact-links-item` |
| sc5 | ID d'une ligne de lien | `artifact-links-item-id` |
| sc5 | Titre d'une ligne de lien | `artifact-links-item-title` |
| sc5 | Statut d'une ligne de lien | `artifact-links-item-status` |
| sc5 | Lien marqué introuvable | `artifact-links-missing-link` |
| sc5 | Message d'absence de lien sortant | `artifact-links-outgoing-empty-message` |
| sc5 | Message d'absence de lien entrant | `artifact-links-incoming-empty-message` |
| sc5 | Graphe local | `artifact-local-graph` |
| sc5 | Nœud du graphe local | `artifact-local-graph-node` |
| sc6 | Liste des modifications | `artifact-history-list` |
| sc6 | Une modification | `artifact-history-entry` |
| sc6 | Date d'une modification | `artifact-history-entry-date` |
| sc6 | Auteur d'une modification | `artifact-history-entry-author` |
| sc6 | Message d'absence de modification | `artifact-history-empty-message` |
| sc6 | Choix de deux versions | `artifact-history-version-chooser` |
| sc6 | Message de vault sans repository git | `artifact-history-no-git-message` |
| sc6 | Message de première version | `artifact-history-first-version-message` |
| sc6 | Diff en ligne | `artifact-history-diff` |
| sc6 | Passage ajouté | `artifact-history-diff-added` |
| sc6 | Passage retiré | `artifact-history-diff-removed` |
| sc6 | Changement de statut (groupe des deux pastilles) | `artifact-history-diff-status` |
| sc6 | Pastille d'un changement de statut | `artifact-history-diff-status-badge` |
| sc6 | Message d'absence de différence | `artifact-history-no-difference-message` |
| sc7 | Liste du journal des décisions | `decision-log-list` |
| sc7 | Une entrée du journal | `decision-log-entry` |
| sc7 | Date d'une entrée | `decision-log-entry-date` |
| sc7 | Texte d'une entrée | `decision-log-entry-text` |
| sc7 | Rôle d'une entrée | `decision-log-entry-role` |
| sc7 | État ou raison d'une entrée | `decision-log-entry-state` |
| sc7 | Artefact d'origine d'une entrée | `decision-log-entry-origin-artifact` |
| sc7 | Mention de la décision remplacée | `decision-log-entry-replaces` |
| sc7 | Message de journal vide | `decision-log-empty-message` |
| sc8 | Graphe global | `global-graph` |
| sc8 | Nœud du graphe global | `global-graph-node` |
| sc8 | Message de vault sans artefact | `global-graph-empty-message` |
| sc9 | Liste des repositories liés | `linked-repositories-list` |
| sc9 | Un repository lié | `linked-repositories-row` |
| sc9 | Nom d'un repository lié | `linked-repositories-row-name` |
| sc9 | Remote d'un repository lié | `linked-repositories-row-remote` |
| sc9 | Branch d'un repository lié | `linked-repositories-row-branch` |
| sc9 | Message d'absence de repository | `linked-repositories-empty-message` |
| sc9 | Rôle d'un repository lié | `linked-repositories-row-role` |
| sc1 | Liste des espaces (tranche partagée) | `space-picker-list` |
| sc1 | Un espace de la liste (tranche partagée) | `space-picker-item` |
| sc1 | Message sans habilitation (tranche partagée) | `space-picker-no-access-message` |
| sc10 | Panneau de conversation | `conversation-panel` |
| sc10 | Bouton panneau ou page entière | `conversation-expand-toggle` |
| sc10 | Champ de message | `conversation-input` |
| sc10 | Un message | `conversation-message` |
| sc10 | Auteur d'un message | `conversation-message-author` |
| sc10 | Indication que l'agent travaille | `conversation-agent-working` |
| sc10 | Bouton Interrompre | `conversation-interrupt-button` |
| sc10 | Bouton Inviter un membre | `conversation-invite-button` |
| sc10 | Liste des participants | `conversation-participants` |
| sc11 | Bouton Se connecter avec GitHub | `login-github-button` |
| sc11 | Message de compte refusé | `login-denied-message` |
| sc12 | Liste des étapes du setup | `setup-steps` |
| sc12 | Une étape du setup | `setup-step` |
| sc12 | Bouton Passer le setup | `setup-skip-button` |
| sc13 | Champ du jeton du vault | `space-admin-vault-token-input` |
| sc13 | Champ du jeton du code | `space-admin-code-token-input` |
| sc13 | Date d'expiration d'un jeton | `space-admin-token-expiry` |
| sc13 | Message de jeton refusé | `space-admin-token-error-message` |
| sc13 | Liste des repositories à lier | `space-admin-repository-choice` |
| sc13 | Case d'un repository | `space-admin-repository-checkbox` |
| sc14 | Liste des artefacts touchés | `change-review-artifacts` |
| sc14 | Diff d'un artefact | `change-review-diff` |
| sc14 | Bouton OK | `change-review-ok-button` |
| sc14 | Message de conflit | `change-review-conflict-message` |
| sc14 | Message de contrôle en échec | `change-review-check-error-message` |
| sc15 | Progression | `space-progress` |
| sc15 | Un type d'artefact de la progression | `space-progress-type` |
| sc15 | Mention Documentation complète | `space-progress-complete` |
| sc16 | Liste des conversations | `conversation-list` |
| sc16 | Une conversation | `conversation-list-row` |
| sc16 | État d'une conversation | `conversation-list-row-state` |
| sc16 | Message sans conversation | `conversation-list-empty-message` |

## Interactions

- Un clic ou Entrée sur une ligne d'artefact ou sur un nœud ouvre la page visée (`req-016#ac1`, `req-022#ac2`, `req-023#ac3`) ; il n'y a pas de double clic.
- Chaque ouverture d'un écran relit le vault : un lien retiré ou un repository ajouté apparaît à l'ouverture suivante (`req-021#ac2`, `req-027#ac3`).
- La seule action qui écrit dans le vault est « OK » dans sc14, après une relecture ; n'importe quel participant de la conversation peut la faire, et le commit porte son identité [déclaré] (product owner d'agf-studio, 2026-10-20 ; `adr-048`).
- Un jeton enregistré n'est jamais réaffiché ; le remplacer demande d'en saisir un nouveau (`adr-052`).
- Après « OK », la page de l'artefact montre la version fusionnée à son ouverture suivante (`adr-048`).

**Interdit partout :** l'édition à la main d'un artefact `[document]` (`product-knowledge/PRD.md`, Hors périmètre), un jeton ou un secret affiché (`req-032`), une information portée par la seule couleur, un émoji `[document]` (`inbox/design-system-agentic-factory.md`, sections Color et Iconography), un écran vide sans message (`req-016#ac2`).

### Règles d'expérience : fluide, clair, soigné

Elles traduisent l'intention du product owner `[déclaré]` (2026-10-21, `inbox/intention-ux-agf-studio-2026-10-21.md`, `experience#d13`) en contrôles qu'un relecteur applique à un écran.
Chaque règle est une `[hypothèse]` en attente de confirmation (`experience#q30`) ; la colonne de droite dit la source qu'elle prolonge.

| Règle | Un écran échoue si | Prolonge |
|---|---|---|
| **Pas de rechargement dans un espace :** passer d'un écran à un autre garde la navigation et le contexte de l'artefact lu | la page se recharge, la navigation disparaît ou se redessine, ou l'artefact lu est perdu en changeant d'écran | `req-037` (Interaction to Next Paint, Cumulative Layout Shift) ; le front est une application à routes, sans rechargement `[observé]` (agf-studio-front:src/app/app.routes.ts), mais sans navigation d'espace à ce jour (`experience#q14`) |
| **Un changement demandé apparaît là où l'utilisateur regarde :** la proposition de l'agent se montre dans le texte de l'artefact lu, et la réponse dans le panneau de conversation, sans déplacer le défilement | l'utilisateur doit changer d'écran ou chercher la proposition, ou le texte qu'il lisait saute | `prd#d12`, `cap-super-agent#d4`, `req-037` (Cumulative Layout Shift de 0,1 au plus) |
| **Une attente montre ce qui charge, à sa place :** le contenu attendu est annoncé aux dimensions qu'il aura (un squelette, à dessiner : `design#q15`), pas une roue au centre de la page ; pour l'agent, un retour en 1 s au plus, le début de la réponse en 10 s au plus, puis une phrase de progression et « Interrompre » | une roue ou une page vide seule, un contenu qui se décale à son arrivée, ou un agent muet au-delà de 1 s | `req-039`, `req-037` ; aujourd'hui la phrase « Chargement… » à la place du contenu (st1, st4, st6, st20) reste en vigueur tant que le squelette n'est pas défini |
| **Un état vide dit ce que l'écran montrera et comment y arriver :** une phrase de ce qui manque, puis ce que l'utilisateur peut faire (demander à l'agent, ouvrir un autre écran) quand il peut agir | un écran vide, un « Aucun résultat », ou une phrase sans sortie là où une sortie existe ; une phrase qu'un requirement fixe n'est pas modifiée, la sortie s'ajoute après elle | message d'état (cp8) : une phrase avec une sortie ; `req-016#ac2`, `req-015#ac3` |
| **Une action principale au plus par écran, nommée par un verbe :** « OK » sur sc14, « Se connecter avec GitHub » sur sc11, un verbe de la méthode ailleurs | deux boutons `sun` sur un écran, ou un bouton principal dont le libellé n'est pas un verbe (« OK » est l'exception fixée par `experience#d3`) | `design` (cp17), design system, section Buttons `[document]` |
| **Le clavier mène partout :** chaque liste (artefacts, liens, frise, conversations) et le graphe se parcourent au clavier, dans l'ordre de lecture, avec un focus toujours visible | une action qu'on ne peut faire qu'à la souris, un focus invisible ou un ordre de tabulation qui saute | `req-038`, « Accessibilité » ci-dessous ; la navigation du graphe est ouverte (`experience#q23`) |
| **Aucun mot technique :** ni mot de git, ni mot de markdown, ni code d'erreur, ni terme d'administration | un écran montre « commit », « diff », « frontmatter », « 404 », « erreur 403 » ou « paramètres » | « Ton et formulations » ; restent ouverts le remote et la branch (`experience#q29`), le sujet des modifications (`experience#q33`) et l'auteur (`experience#d12`) |

### La conversation (sc10, sc14) : l'impression recherchée

Ces lignes décrivent la sensation que l'intention du product owner implique, avec les composants que le design a déjà (cp17 à cp20, cp26) ; tout élément qu'ils ne couvrent pas va dans `design#q15` et `design#q20`, et rien ne s'invente ici `[hypothèse]` (`experience#q30`).

- La réponse de l'agent s'écrit au fil de l'eau (`adr-055`), mot après mot, dans le panneau, sous son auteur ; le texte s'allonge sans autre mouvement.
- Les changements proposés sont le texte de l'artefact avec ses passages ajoutés et retirés en place (cp6, cp26), jamais un diff de code ; aucun mot de git (`req-025#ac2`).
- « OK » est un seul geste calme : un seul bouton principal sous la relecture, sans fenêtre de confirmation, et une phrase dit le résultat (la demande est enregistrée, ou ce qui bloque) ; l'agent « happy » (cp20) peut s'afficher, sans autre fête.
- Une fois « OK » cliqué, le texte fusionné prend la place de la proposition, là où elle se lisait, sans changer d'écran `[hypothèse]` ; la section « Interactions » dit seulement que la page montre la version fusionnée à son ouverture suivante (`adr-048`).
- Un conflit ou un contrôle en échec se dit en une phrase au-dessus du bouton, avec l'agent « oops » (cp26, st35, st36) : la conversation reste ouverte et rien n'est perdu.

## Accessibilité

- **Niveau visé :** WCAG 2.2 niveau AA (`req-038`), standard du marché, les contraintes d'entreprise n'en disant rien.
- Les messages d'un agent qui arrivent au fil de l'eau sont annoncés poliment au lecteur d'écran, sans voler le focus du champ de message `[hypothèse]`.
- Tout se manie au clavier et se lit au lecteur d'écran, ce que `cap-nfr` pose comme intention `[document]`.
- Le focus est toujours visible : anneau `focus` en `navy`, décalé de 2 px (`design`, Élévation et profondeur).
- Un statut n'est jamais porté par la seule couleur : la pastille de statut écrit le mot (`design#cp1`).
- Les liens sortants et entrants de sc5 sont la version en texte du graphe local, qui les précède dans l'ordre de lecture `[hypothèse]` (`experience#q23`).
- Les passages ajoutés et retirés du diff en ligne sont annoncés comme tels, car la couleur ne suffit pas (`design#cp6`) `[hypothèse]`.
- La langue de la page est le français.
- Le soin inclut l'accessibilité : un écran qui respecte les règles d'expérience ci-dessus mais échoue au clavier ou au lecteur d'écran n'est pas fini (`req-038`, `experience#d13`).

## Décisions

- **d1** · 2026-10-20 · L'experience est réécrite pour agf-studio le 2026-10-20 : elle décrit une application de lecture d'un vault agf-method (dix écrans dont la discussion, plus tard), à la place des écrans, des états et de l'accessibilité de BMAD-IHM. Décision de la demande de réécriture, [déclaré].
  - Raison : Cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, inbox/cadrage-agf-studio-2026-10-20.md), réorientation prd#d2, et exception au design system de l'entreprise design#d1. Ce qu'on abandonne : les écrans par rôle, la validation, l'export forensique, les demandes de modification et l'onboarding. Les lignes sc1 à sc17, st1 à st42 et les identifiants de test de l'ancienne direction ne sont pas repris ; la numérotation sc1…, st1… recommence pour les écrans d'agf-studio, qu'aucun ticket ne cite encore.
  - Décidé par : exécution headless
- **d2** · 2026-10-20 · Les statuts de l'aperçu du vault sont regroupés comme dans req-030 : en cours = in-progress, exploring, ready, validated ; prévu = draft, proposed, new ; en vigueur = active, done. C'est une [hypothèse] que le product owner confirme ; les autres statuts sont comptés par statut sans groupe.
  - Raison : Correction 2 de la coordination à la suite de la revue 07r, constat 2 : req-030 existe et pose ces trois groupes, ce qui répond à experience#q17. La confirmation du product owner reste à faire.
  - Alternatives écartées : Laisser q17 ouverte sans groupes : écarté, req-030 les pose.
  - Décidé par : exécution headless
- **d3** · 2026-10-20 · L'experience passe à la plateforme : sc1 devient le choix de l'espace, sc9 montre les seuls repositories liés avec leur rôle, sc10 devient la conversation avec les agents (panneau à côté de l'artefact qui s'agrandit en page entière, plusieurs membres, n'importe quel participant peut cliquer « OK »), et six écrans s'ajoutent : connexion (sc11), setup guidé (sc12), administration de l'espace (sc13), relecture des changements (sc14), progression (sc15, sur l'accueil et dans la navigation), mes conversations (sc16) ; l'interdiction de modifier un artefact devient l'interdiction de l'éditer à la main.
  - Raison : Réorientation en plateforme (prd#d12) et réponses du product owner d'agf-studio [déclaré] (2026-10-20) : modèle hybride recommandé d'après les pratiques courantes [document] (composite.com, design.visa.com), progression aux deux endroits, conversations reprises depuis une liste, interaction avec les membres de l'espace, « OK » ouvert à tout participant ; journeys jrn-011 à jrn-014, NFR req-037 à req-039.
  - Alternatives écartées : Conversation en panneau seulement, ou en page seulement : écartées ; « OK » réservé à celui qui a ouvert la conversation : écarté par le product owner.
  - Décidé par : product owner d'agf-studio
- **d4** · 2026-10-20 · sc10 est la conversation avec le super agent seul, dont la réponse s'affiche au fil de l'eau ; « Inviter un membre », st40 et la progression suivent prd#d34, prd#d32 et cap-administration#d6 ; les écrans sc11 à sc13, sc16 pour plusieurs membres et les graphes sont de la tranche partagée.
  - Raison : Décisions du product owner d'agf-studio [déclaré] (2026-10-20) : un seul agent (prd#d34), deux tranches (prd#d32), progression simplifiée (cap-administration#d6) ; affichage au fil de l'eau : adr-055.
  - Décidé par : product owner d'agf-studio
- **d5** · 2026-10-21 · Le diff en ligne (sc6) montre un changement de statut en deux pastilles, l'ancienne puis la nouvelle, avec les identifiants de test `artifact-history-diff-status` pour le groupe et `artifact-history-diff-status-badge` pour chaque pastille, afin que req-025#ac4 soit testable `[déclaré]` (product owner d'agf-studio, 2026-10-21)
  - Raison : Question bloquante sty-016#q1 et ftr-003#q7 : l'expérience ne donnait aucun identifiant de test aux pastilles de changement de statut, et le testeur n'en crée pas
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d6** · 2026-10-21 · agf-studio prend en charge les versions courantes de Chrome, d'Edge et de Firefox sur un poste de travail, avec une largeur d'écran minimale de 1280 px ; en dessous, la mise en page n'est pas garantie et rien ne s'adapte `[déclaré]` (product owner d'agf-studio, 2026-10-21)
  - Raison : Réponse à experience#q25 : aucune source ne fixait les navigateurs ni la largeur minimale, et les contraintes d'entreprise ne les couvrent pas (non documenté)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d7** · 2026-10-21 · L'interface affiche les dates en JJ/MM/AAAA, le format que le design system donne pour les tables et les champs ; les artefacts gardent AAAA-MM-JJ dans leurs fichiers `[déclaré]` (product owner d'agf-studio, 2026-10-21)
  - Raison : Réponse à experience#q20 : l'experience écrivait JJ/MM/AAAA dans ses exemples par hypothèse, alors que les artefacts et le glossaire de la méthode écrivent AAAA-MM-JJ
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d8** · 2026-10-21 · Pour le premier écran de conversation (sty-020), sc10 est une page entière provisoire (sc10 en mode page entière) ; le panneau à côté de l'artefact arrive avec sty-027 `[déclaré]` (product owner d'agf-studio, 2026-10-21)
  - Raison : Réponse à la question sty-020#q1 adressée à l'UX Designer : le premier écran de conversation est-il une page entière provisoire ou le panneau ?
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d9** · 2026-10-21 · Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : la liste des artefacts est plate, une ligne par artefact avec son type, son titre, son ID, sa pastille de statut et le chemin de son fichier source, dans l'ordre que le back end donne, type puis titre ; elle n'est ni regroupée ni triable, et n'a pas de recherche ; elle ne se restreint à un statut que par le choix fait dans l'aperçu `[observé]` (agf-studio-front:src/app/artifacts/artifact-list.component.html ; agf-studio-front:src/app/artifacts/artifact-list.service.ts ; agf-studio-front:src/app/artifacts/vault-page.component.ts)
  - Raison : Réponse à experience#q16 : req-015 classe par type puis par titre sans tri, filtre ni recherche, et le cadrage parlait d'une liste par type et par statut ; le build a livré une liste plate
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d10** · 2026-10-21 · Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : un ID d'une ligne de lien (sc5) et le tag de type de la page d'un artefact (sc4) ne s'ouvrent pas, ce sont du texte sans lien ni action ; seul le titre d'une ligne de la liste (sc3) ouvre la page de l'artefact `[observé]` (agf-studio-front:src/app/artifacts/artifact-links.component.html ; agf-studio-front:src/app/artifacts/artifact-page.component.html ; agf-studio-front:src/app/artifacts/artifact-list.component.html)
  - Raison : Réponse à experience#q26 (qui reprend jrn-007#q1) : req-020 et req-021 listent les liens sans dire que la ligne s'ouvre, et l'experience posait par hypothèse qu'elle ne s'ouvre pas ; le build a livré cette hypothèse
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d11** · 2026-10-21 · Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : dans l'aperçu du vault, le statut se choisit par une rangée de boutons, un par statut présent dans le vault, dans l'ordre d'apparition ; le bouton choisi est marqué comme pressé, un nouveau clic sur lui lève le choix, et la liste des artefacts du statut s'affiche sous l'aperçu à la place de la liste entière `[observé]` (agf-studio-front:src/app/artifacts/vault-overview.component.html, groupe « Lister les artefacts d'un statut » ; agf-studio-front:src/app/artifacts/vault-overview.component.ts, `toggle` ; agf-studio-front:src/app/artifacts/vault-page.component.ts)
  - Raison : Réponse à experience#q27 : req-030#ac2 dit que l'utilisateur choisit un statut sans dire le geste ; le build a livré des boutons à bascule
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d12** · 2026-10-21 · Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : pour l'auteur d'une modification, l'interface montre le nom de l'auteur tel que git l'enregistre, à côté de la date, sans le traduire en rôle ; pour les valeurs de statut, elle montre la valeur en anglais telle que la méthode l'écrit (`in-progress`), dans la pastille de statut (`design#d5`) `[observé]` (agf-studio-front:src/app/artifacts/artifact-history.component.html, `commit.author` ; agf-studio-front:src/app/artifacts/status-badge.component.ts) ; la part de la question sur le remote et la branch d'un repository lié reste ouverte tant que sc9 n'est pas construit (`experience#q29`)
  - Raison : Réponse à experience#q22 pour l'auteur et les statuts : le brouillon du kit antérieur demande aucun mot de git dans l'interface, le glossaire de la méthode garde les statuts en anglais ; le build a livré l'auteur de git et le statut en anglais
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d13** · 2026-10-21 · L'experience d'agf-studio porte l'intention du product owner : « tout doit être fluide, clair et soigné », un produit qui paraît « moderne, vraiment moderne » parce qu'il offre une nouvelle façon de travailler, et qui ne tombe pas dans « l'apparence basique, vue partout » `[déclaré]` (product owner d'agf-studio, 2026-10-21, inbox/intention-ux-agf-studio-2026-10-21.md) ; les règles d'expérience et la sensation de la conversation écrites le 2026-10-21 sont des propositions `[hypothèse]` en attente de la confirmation du product owner (experience#q30), avec l'accueil de l'espace (experience#q31), la place de la conversation (experience#q32) et le sujet des modifications dans l'historique (experience#q33)
  - Raison : Le product owner a nommé quatre qualités et un refus, pas les moyens : les règles prolongent req-037, req-038, req-039 et le design system pour les rendre vérifiables, et restent des hypothèses ; rien n'est tranché au-delà de l'intention elle-même
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)

## Questions ouvertes

- **q14** · 2026-10-20 · open · Comment l'utilisateur passe-t-il d'un écran d'un vault à un autre (aperçu, journal des décisions, graphe global, repositories liés) : une navigation du vault présente partout, et que montre sc1 quand un seul vault est configuré ? Aucune source ne décrit la navigation ; l'experience la pose comme une navigation du vault sur tous ses écrans [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q15** · 2026-10-20 · open · Quels requirements décrivent les comportements que l'experience pose sans en avoir : l'écran sans vault configuré, la lecture de l'historique d'un fichier qui échoue, et le chargement ou l'échec de lecture d'un écran ? Ce sont des constats pour agf-capability ; l'experience ne les invente pas, ses états st2, st14 et st19 les marquent non décrits. L'aperçu du vault est décrit par req-030, qui répond à cette partie de la question.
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
- **q23** · 2026-10-20 · open · Quelle alternative en texte pour les graphes local et global (liste des voisins, résumé lu par le lecteur d'écran, navigation au clavier de nœud en nœud) ? L'experience pose les listes de liens de sc5 comme version en texte du graphe local [hypothèse] ; le graphe global, de plus de cent nœuds, n'a pas de version en texte, hors la liste des artefacts de sc3.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q28** · 2026-10-20 · open · Combien de temps avant l'expiration d'un jeton GitLab l'espace prévient-il ses membres, et où (navigation, administration de l'espace, les deux) ? adr-052 demande l'alerte sans en fixer le délai.
  - Posée par : UX Designer
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q29** · 2026-10-21 · open · Comment nomme-t-on dans l'interface le remote et la branch d'un repository lié (req-027#ac1, sc9) ? Le brouillon du kit antérieur demande aucun mot de git dans l'interface [document], req-027 demande le remote et la branche, et le glossaire de la méthode garde ces mots en anglais. Cette part de experience#q22 reste ouverte tant que sc9 n'est pas construit.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q30** · 2026-10-21 · open · Le product owner confirme-t-il les règles d'expérience écrites le 2026-10-21 d'après son intention « fluide, clair, soigné » (experience#d13) : pas de rechargement entre les écrans d'un espace, un changement demandé qui apparaît là où l'utilisateur regarde, une attente qui montre ce qui charge à sa place, un état vide qui dit ce que l'écran montrera, une action principale par écran nommée par un verbe de la méthode, le clavier partout, aucun mot technique ? Elles prolongent des sources (req-037, req-038, req-039, design system) mais le product owner a nommé les qualités, pas les moyens. Proposition : les confirmer telles quelles, en commençant par la règle de l'attente (un squelette du contenu, jamais une roue au centre de la page) [hypothèse].
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q31** · 2026-10-21 · open · Que voit l'utilisateur en premier à l'ouverture de son espace : l'aperçu du produit (les comptes par type et par statut, sc2), la progression de l'espace (sc15), ses dernières conversations (sc16), ou la conversation avec le super agent ? Les journeys jrn-013 et jrn-014 commencent par l'aperçu (jrn-013#s1), le cadrage veut « se retrouver sans effort dans les artefacts » (prd, Utilisateurs). Proposition : l'accueil reste l'aperçu de sc2, avec en haut la reprise de la dernière conversation en cours quand il y en a une, et la progression en version courte dans la navigation (cp12) ; rien d'autre n'est ajouté à l'accueil [hypothèse].
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q32** · 2026-10-21 · open · La conversation avec le super agent est-elle l'entrée principale du produit, ou un panneau à côté de l'artefact parmi d'autres entrées ? experience#d8 fixe seulement que le premier écran de conversation est une page entière provisoire et que le panneau arrive avec sty-027 ; le product owner dit que le produit offre « une toute nouvelle façon de travailler », ce qui peut vouloir dire que la demande à l'agent passe avant la navigation. Proposition : la lecture reste l'entrée de l'utilisateur, et la conversation est toujours à portée : un champ de message ou un bouton dans la navigation de l'espace, présent sur chaque écran, qui ouvre le panneau à côté de l'artefact lu (sc10) ; la page entière sert aux sessions longues (setup, documentation) [hypothèse].
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q33** · 2026-10-21 · open · Une ligne de l'historique d'un artefact (sc6) garde-t-elle le sujet du commit à côté de la date et de l'auteur ? La construction de ftr-003 l'affiche [observé] (agf-studio-front:src/app/artifacts/artifact-history.component.html, `commit.subject`), sc6 ne le décrit pas, et le sujet d'un commit est une notion de git, alors que l'interface n'emploie aucun mot de git. Les messages de commit de la méthode sont des phrases d'une ligne en français qui se lisent comme un résumé du changement. Proposition : il reste, présenté comme le résumé de la modification, sans le mot « commit » ni identifiant technique ; un sujet vide ou illisible n'est pas affiché [hypothèse].
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
