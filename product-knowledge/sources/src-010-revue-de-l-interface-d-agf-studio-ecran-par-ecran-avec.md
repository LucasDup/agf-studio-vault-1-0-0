---
id: src-010
type: source
title: "Revue de l'interface d'agf-studio, écran par écran, avec le product owner"
status: active
template_version: 1
origin: stakeholder-claim
dated: 2026-10-31
from: "inbox/revue-app-agf-studio-2026-10-31.md"
sha256: "9a2ace998bf963868be5949cd91840afffb4ea8371144fbddbffa285968dec4b"
author: "responsable produit, Agentic Factory"
replaces: null
---

# src-010 · Revue de l'interface d'agf-studio, écran par écran, avec le product owner

## Résumé

### Qui

- Le product owner d'agf-studio, responsable de l'Agentic Factory : a mené la revue, donné ses demandes en anglais et validé chaque écran sur la maquette.
- Un agent de code, hors de l'équipe de la méthode : a observé l'application, construit la maquette et rédigé la note.

### Ce que dit le document

- La revue porte sur agf-studio-front `bd19903` et agf-studio-back `2f2a11b` avec agf-method 0.11.0 ; le mobile n'est pas une cible du produit, qui se lit sur un poste de travail seulement (en-tête de la note) `[déclaré]`.
- Accueil : le product owner veut un écran minimal qui invite à reprendre le travail, sans bandeau, avec une zone de saisie « Quelle est la suite ? », des métriques en graphiques verts et des suggestions, et trois panneaux (navigation, lecture, conversation) qui s'ouvrent, se ferment et se redimensionnent ; les « Questions à poursuivre » sont retirées (§ 1) `[déclaré]`.
- Navigation : deux sections Connaissance et Livraison, plus d'entrée « Accueil », pas de chevrons ni de filtre ; l'arbre construit suit les dossiers du vault et répète chaque feature (§ 2) `[déclaré]` `[observé]`.
- Page d'un artefact : en-tête jugé peu cohérent, liens, propriétés et graphe local en sous-onglets, historique sur le modèle du journal, coloration des blocs de code ; l'application construite ne rend ni les blocs gherkin ni les diagrammes mermaid et n'affiche pas le front matter (§ 3) `[déclaré]` `[observé]`.
- Conversation : le product owner veut l'affichage habituel d'un agent (réflexion, outils, skills), une barre repliable « Relire / Valider » au-dessus de la saisie, une relecture aux couleurs de git avec un arbre des fichiers, et « à publier » seulement quand tout est validé ; le flux reçoit des événements `voice`, `tool` et `changes` que le panneau construit n'affiche pas (§ 4) `[déclaré]` `[observé]`.
- La logique retenue : une conversation est une branche Git ; les changements d'un tour s'accumulent jusqu'à « Valider », qui commite l'instantané relu, puis « Publier » fusionne dans main (§ 4, d'après sc-010, sc-014 et `adr-084`) `[document]`.
- Repositories et états : lier et délier un repository depuis sa page, sous Méthode seulement ; les erreurs tiennent en une phrase, sans encadré ni recherche ; l'application construite affiche l'erreur d'un espace trois fois (§ 5) `[déclaré]` `[observé]`.
- Méthode : agents illustrés et colorés par rôle, mentionnables avec `@` dans la conversation ; une carte interactive des types et de leurs liens avec un bandeau des documents vivants ; aucun chiffre dans la section ; l'application n'a aujourd'hui qu'une entrée « Aide méthode à venir », alors que `sty-077` est `ready` (§ 6) `[déclaré]` `[observé]`.
- Ce que la maquette propose écran par écran est une proposition validée par le product owner, pas une décision du vault (§ 1 à § 6, « Retenu ») `[hypothèse]`.
- La note liste dix décisions du vault que ces choix changent, dont `sc-002#d4`, le principe « aucun graphique » du design, les composants cp9, cp12, cp31 et cp34, `experience#d21` et `experience#d28`, sc-009, et la règle d'illustration du design system (§ 7) `[document]`.
- Huit défauts de l'application construite, dont le texte brut d'un journal d'agent affiché comme question, le bouton flottant qui masque le contenu et les dates de l'historique contraires à `experience#d7` (§ 8) `[observé]`.

### Pistes

- Une ou plusieurs features d'interface qui reprennent l'accueil, la navigation, la page d'un artefact, la conversation et la relecture, les repositories et les états, et la Méthode, chacune avec les écrans validés en référence.
- Des tickets `bug` pour les huit défauts observés (§ 8).
- Des décisions à enregistrer dans `design` et `experience` pour chaque choix qui renverse une décision existante (§ 7), et dans le design system Agentic Factory pour les couleurs des agents.
- Des requirements nouveaux : mention d'un agent avec `@`, carte des liens entre types, lier et délier un repository, affichage des événements `tool` et `voice`.
- Un complément au contrat `method-help` de `sty-077` : description de chaque type, liens entre types, apparence des agents.

### Questions ouvertes

- Le type « roadmap » n'existe pas dans le vault ; la suggestion « Ajuster la roadmap » reste un emplacement réservé (§ 9).
- L'API ne donne ni l'identité de l'utilisateur, ni l'activité par jour, ni le nombre de conversations (§ 9).
- Largeur de lecture : environ 92 caractères ou toute la largeur, comme le dit cp9 (§ 7, § 9).
- Lier un repository depuis sa page ou depuis l'administration de l'espace, sc-013 (§ 9).
- Couleurs à ajouter au design : vert et rouge de git, coloration syntaxique, `sun` pour « À publier », couleurs des agents (§ 9).
- Titre d'une conversation rédigé par l'agent, noms des outils selon Copilot CLI, verbes des trois liens absents du schéma de la méthode (§ 9).

## Texte promu

```text
# Revue de l'interface d'agf-studio · séance avec le product owner · 2026-10-31

Document source déposé dans l'inbox le 2026-10-31, à l'issue d'une séance de revue de l'application menée écran par écran avec le product owner d'agf-studio.
Il contient les mots du product owner, cités tels quels en anglais avec un résumé en français `[déclaré]`, ce qui a été vu sur l'application construite `[observé]`, et ce que la maquette propose `[hypothèse]`.
Chaque écran a été validé par le product owner sur une maquette cliquable : ce qui est dit « retenu » ci-dessous est ce qu'il a validé.
Les agents la citent, ils ne la modifient pas.

Version revue : agf-studio-front `bd19903`, agf-studio-back `2f2a11b` (profil `local`), agf-method 0.11.0, vault de 363 artefacts.
Captures à 1440 px de large, dans `revue-app-agf-studio-2026-10-31/captures/` : `avant-*` pour l'application construite, `apres-*` pour la maquette retenue.
Maquette cliquable dans `revue-app-agf-studio-2026-10-31/maquette/index.html`, construite sur les vraies données du vault (artefacts, front matter, historique git).
Elle charge mermaid et highlight.js depuis un CDN ; le bouton « Maquette · états », en bas à gauche, montre les états d'erreur et le vault vide.
Les quatre façons de distinguer les agents sont comparées dans `revue-app-agf-studio-2026-10-31/maquette/agents-variantes.html` (variante D retenue).
Captures et maquette restent sur le poste du product owner : le vault ne versionne que les fichiers `.md` de l'inbox (`.gitignore`).
Le mobile n'est pas une cible d'agf-studio `[déclaré]` (« No mobile », confirmé : l'application se lit sur un poste de travail seulement) ; la revue n'a donc porté sur aucune largeur de téléphone.

## 1. Accueil (sc-002)

Demande du product owner `[déclaré]` :

> Here is what I have in mind for the homescreen : I connect and I see a minimal screen that is calling me to "resume my work", because work is actually very smooth in this app. The header is too cluttered indeed, I don't wanna see it. The navigation bar on the side can be collapased by that should not be done with a "Masquer la navigation button". I don't wanna see a list of boring question, I want a chat box, asking me "So what's next {name} ?" and a few fancy metrics and charts under it […] With a few suggestions under like "Works on a new feature ? " "Adjust the roadmap ? "

> my app is made of 3 panes, the sidebar, the artefact pane, the chat pane. When I open it, I only have sidebar + homepage, when I start typing I have the chat pane that appears and take the full space, when I click on a artefact, the artefact pane is introduced (smooth animation) in the middle and the chat one is pushed on the side. I can then close any pane and the other one will take the full space. I also wanna be able to resize both.

En résumé : un accueil minimal qui invite à reprendre le travail, sans bandeau, avec une zone de saisie « Quelle est la suite, {prénom} ? », quelques métriques en graphiques et des suggestions ; trois panneaux (navigation, artefact, conversation) qui s'ouvrent, se ferment et se redimensionnent.
Réponses du product owner sur les détails : le prénom vient de l'authentification GitHub ; la roadmap est un emplacement réservé, elle sera ajoutée au vault ; les « Questions à poursuivre » sont retirées de l'accueil (« Drop them ») ; les graphiques sont verts ; l'activité combine conversations, commits et artefacts sur 60 jours, sans coupure de mois.

Constats sur l'application construite `[observé]` (`avant-02-accueil.png`) :

- deux barres empilées en haut (bandeau, puis « Masquer la navigation »), deux liens « Aperçu » ;
- du texte brut de journal d'agent apparaît comme une question à poursuivre (« return 1 to design ended blocked: … ») ;
- le bouton flottant « Conversation » couvre le contenu en bas à droite ;
- l'API n'a ni identité de l'utilisateur, ni activité par jour, ni nombre de conversations.

Retenu `[hypothèse]` (`apres-01-accueil.png`) :

- aucun bandeau ; la marque photon en haut de la navigation ramène à l'accueil ;
- « Quelle est la suite, Lucas ? », une zone de saisie avec un bouton d'envoi rond ; la frappe ouvre la conversation en pleine largeur ;
- une ligne de trois suggestions : « Avancer sur ftr-011 » (ou « Reprendre : … » quand une conversation existe), « Nouvelle feature », « Ajuster la roadmap » marqué « bientôt » ;
- « Activité », « Octobre 2026 », une bande de 60 jours (conversations, commits et artefacts cumulés, chiffres au survol seulement), puis trois tuiles alignées (Conversations, Commits, Artefacts produits) avec des barres vertes sur le mois ;
- trois panneaux : navigation, lecture au centre, conversation à droite ; séparateur déplaçable, chaque panneau se ferme et se rouvre par une languette sur son bord (⌘B, ⌘\, ⌘J) ; fermer les deux panneaux ramène à l'accueil.

## 2. Navigation (sc-017, cp31, cp33)

Demande du product owner `[déclaré]` :

> We don't need Accueil > Click on the icon will do
> I wanna split Connaissance from Livraison in 2 main sections
> No arrows, a click on a section should expand it
> No filters for now
> Oh make the scroll bar smaller on side bar

Constats `[observé]` :

- l'arbre suit les dossiers du vault : les branches portent les slugs bruts (`capabilities` › `cap-navigation`, `features` › `ftr-011-se-reperer-…`) et une feature apparaît deux fois (son dossier et son `feature.md`) ;
- environ 470 artefacts sans statut ni compte visibles ;
- « Liens de cet artefact » s'insère en tête de la navigation et pousse l'arbre ;
- « Aide méthode à venir » est une entrée morte ; aucune conversation n'est accessible depuis la navigation.

Retenu `[hypothèse]` (`apres-02-navigation.png`) :

- en tête : la marque (accueil), « agf-studio ▾ » (menu de l'espace), replier ; recherche ⌘K ;
- Conversations : les trois dernières, « + », « Tout voir · 21 », marques « à relire » / « à publier » ;
- Connaissance (260) : les documents vivants (PRD, Architecture, Design, Experience, Glossaire), puis Capabilities, Parcours, Opportunités, Décisions, Écrans, Sources, KPI avec leur compte ;
- Livraison (98) : les features avec « terminées / total » de leurs stories ;
- Méthode, repliée : Équipe des agents, Artefacts et cycles de vie, Personnalisation, Repositories liés (§6) ;
- un point de statut par famille sur chaque ligne ; pas de chevrons : un clic sur un en-tête plie ou déplie, un clic sur une feature ou une capability l'ouvre et la déplie, un second clic la replie ; pas de filtre ; barre de défilement fine.

## 3. Page d'un artefact (sc-004, sc-005, sc-006, cp9)

Demande du product owner `[déclaré]` :

> PRD Active prd > this doesn't feel very cohesive
> I think links should be a sub-tab too
> I like "Demander un changement" but drop the ... after.
> What about the properties of a file ?
> And the code blocks is not properly rendered
> I want a graph of the link on top of the "sortant" / "entrant" section
> I like the line, but I feed having the status as a badge looks better
> The historique doesn't look very good compared to journal. Maybe we could re-use the shape ?
> For code blocs I'd love some language based coloring.
> Graph is good but we don't need "Entrant" / "Sortant" written in the graph. Remove the "lien dans les 2 sens " legend entry. Right align "Modifié le 22/10/2026 par Lucas DUPENLOUP"

Constats `[observé]` (`avant-04-artefact-story.png`, `avant-08-historique.png`) :

- « Retour à l'aperçu » au-dessus de chaque artefact, en double avec les onglets et la navigation ;
- l'en-tête mêle trois styles (étiquette de type, pastille de statut, clé) et répète le mot sur les documents vivants (« PRD Active prd ») ;
- les ID cités dans le texte (`req-082`, `experience#d20`) ne sont pas des liens ; les marques de la méthode (`[déclaré]`, `[hypothèse]`) s'affichent brutes ;
- les blocs de code sont rendus par `marked` en texte préformaté : les 442 blocs `gherkin` des requirements restent du code, les 2 diagrammes `mermaid` d'ARCHITECTURE restent leur source, aucune coloration ; les critères des stories en gherkin forment un paragraphe dense ;
- le front matter n'est visible qu'en type et statut ; `depends_on`, `role`, `repositories`, `kind`… sont invisibles ;
- l'historique est une autre route qui quitte les onglets ; dates en AAAA-MM-JJ (contraire à `experience#d7`), une case « Comparer cette version » sur chaque ligne ;
- le corps court sur toute la largeur : environ 150 caractères par ligne à 1440 px.

Retenu `[hypothèse]` (`apres-03` à `apres-08`) :

- en-tête : titre, puis une ligne : statut en badge (« Brouillon », « Actif »…), type, clé (masquée quand elle répète le type), et « Modifié le JJ/MM/AAAA par … » aligné à droite ;
- sous-onglets « Contenu | Propriétés | Liens n | Historique n | Journal n » et « Demander un changement » seul à droite (ouvre la conversation avec un brouillon « À propos de <ID> : », jamais envoyé) ; « Retour à l'aperçu » et le menu « ⋯ » retirés ;
- Contenu : texte limité à environ 92 caractères par ligne ; ID vivants (lien, aperçu au survol, ID absent en pointillés) ; marques de méthode en petites étiquettes ; gherkin en blocs de scénario (mots-clés en colonne) ; mermaid dessiné, avec « Voir le code du diagramme » ; autres blocs avec langue, « Copier », coloration syntaxique aux couleurs des jetons et pastilles de couleur à côté des valeurs hexadécimales ;
- Propriétés : chaque champ du front matter avec un libellé français, les ID en puces cliquables avec statut et titre, puis « Fichier » (chemin et « Copier », créé le, modifié le) et « Voir le front matter brut » ;
- Liens : un graphe local au-dessus des listes (cet artefact au centre, entrants à gauche, sortants à droite, trait plein pour un champ de lien, pointillé pour une citation, au plus 28 nœuds), puis « Sortants » groupés par champ et « Entrants » groupés par champ qui pointe ici ;
- Historique et Journal ont la même forme de frise ; chaque modification porte son type, son sha, sa date, son message et « Voir les changements » qui déplie le diff dans l'entrée ;
- les sections « Décisions » et « Questions ouvertes » quittent le corps pour l'onglet Journal ;
- artefact introuvable : une phrase d'erreur, sans onglet ouvert.

## 4. Conversation et relecture (sc-010, sc-014, sc-016)

Demande du product owner `[déclaré]` :

> I want the usual agent display : tool called, thinking process, skills used, etc..
> I like the card but that's too complex, make it stick on top of the chat box. Foldable, with 2 buttons : Relire / Valider. Display {n} changements only.
> In the middle, but let's review the colors. I want it to feel like git with green / red. Do not display "Text rendu" vs "source" > only "Texte rendu"
> I don't want "Sujet ftr-11" , I want a clear display of git branch glyph {branch} name
> Yep, and we may actually wanna remove the branch from the conversation pannel then
> And overall for the Review tab : we need a foldable file tree to navigate among the modified ones
> I like the file tree, but idealy I wanna be able to open /close a file while I'm on it.
> I think à publier shoud only appear once everything was validated

Question du product owner `[déclaré]` : « what's the logic for what needs review ? 1 conversation = 1 branch with potential changes either for review of for merge ? »
Réponse donnée, d'après sc-010, sc-014 et `adr-084` : une conversation est une branche Git ; un tour qui modifie des fichiers laisse des changements non commités, cumulés jusqu'à « Valider », qui commite exactement l'instantané relu ; les commits validés attendent « Publier », qui synchronise main, fusionne et pousse.

Constats `[observé]` (code de `side-chat.component.html` et `change-review.component.html`, le back étant arrêté) :

- le panneau empile une note « Conversation temporaire », une liste déroulante de conversations, une création qui demande un nom de branche Git, « Sujet de travail : FTR-011 », des « Détails » (id, branche, runtime, HEAD), un état texte, puis les messages et « Votre message » ;
- les messages sont du texte brut (« Vous » / « Super agent ») ; les références sont listées à part ;
- le flux porte des événements `voice`, `tool` et `changes`, que le panneau n'affiche pas ;
- la relecture est une page à part : diff2html du markdown brut, plusieurs « Détails techniques », « Valider et enregistrer le commit », « Terminer et publier ».

Retenu `[hypothèse]` (`apres-09` à `apres-13`) :

- en-tête : le sujet de la conversation ▾ (conversations récentes, « Toutes les conversations », « Nouvelle conversation »), « + », fermer ; ni branche ni contexte dans l'en-tête ; le sujet de travail ne reste que dans l'invite de saisie (« Répondre au super agent sur ftr-011… ») ;
- un tour de l'agent s'affiche comme le font les agents : « Réflexion… » (repliée ensuite en « Réflexion · 4 s »), une ligne par outil (`Read`, `Grep`, `Write`, `Edit` + l'ID et le fichier + le résultat), une ligne par skill (`Skill agf-breakdown`), puis la réponse, rendue comme la page d'un artefact ; « Super agent · voix Product manager » ; une ligne `Edit` déplie son propre diff ; pendant le tour, le bouton d'envoi devient « Interrompre » ;
- au-dessus de la zone de saisie, une barre repliable : « {n} changements · Relire · Valider » tant qu'il reste des changements à relire, puis seulement « {k} commits à publier · Publier » ; validation et publication laissent une ligne dans le fil (« Commit <sha> validé · 2 fichiers », « Publié sur main · <sha> ») ; aucun sha avant une validation ;
- relecture dans un onglet du panneau central, texte rendu uniquement, couleurs de git (ajouts sur vert, suppressions sur rouge, `+` / `−` en marge) ; en tête la branche et « À valider · n fichiers » ou « À publier · k commits » ; un arbre des fichiers repliable à gauche (A/M, +n −m) ; chaque fichier s'ouvre et se ferme sur place, l'arbre ouvre le fichier choisi et ferme les autres, l'en-tête du fichier ouvert reste visible en haut pendant la lecture ; pied « Valider » et « Demander une correction », puis « Publier » ;
- statuts d'une conversation : En cours, À relire, À publier, Publiée, Abandonnée ; la liste « Conversations » s'ouvre en onglet au centre (statut, sujet, branche, date) ;
- trombone pour joindre un fichier (`req-067`) ; une nouvelle conversation rappelle que le redémarrage du serveur efface les conversations, pas les fichiers ni les commits (sc-010#st36).

## 5. Repositories liés et états (sc-009, sc-001)

Demande du product owner `[déclaré]` :

> Drop "Stories qui le nomment" + stats
> I want a way to add / remove repositories
> ONly in Method, becasue they are link to a workspace only
> too complex, why don't need a box for that + a search bar ref. Just an error

Le product owner n'a pas trouvé la page quand elle était dans le menu de l'espace (« I cannot find the page anymore ») : il la cherchait sous Méthode `[observé]`.

Constats `[observé]` (`avant-09-repositories.png`, `avant-11-vault-inconnu.png`, `avant-12-route-inconnue.png`) :

- une ligne de texte par repository, « Remote : https://… · Branch : main · Rôle : … », adresse non cliquable, « Branch » en anglais ;
- un espace qui ne s'ouvre pas affiche la même erreur trois fois (deux dans la navigation, chacune avec « Réessayer », une au centre), alors que la page continue d'afficher « Reprendre le travail » et « Ouvrir la conversation » ;
- une route inconnue fait disparaître toute la coque.

Retenu `[hypothèse]` (`apres-14` à `apres-17`) :

- Méthode › « Repositories liés » ouvre un onglet : une carte par repository (nom, rôle tiré de l'architecture, branche, lien GitHub, date et auteur du dernier commit, sans compte) ; « Délier » sur chaque carte avec confirmation (« Le super agent ne lira plus son code. Le repository n'est pas supprimé sur GitHub. ») ; « Lier un repository » ouvre un formulaire (adresse GitHub, branche), puis « Clonage en cours… » ; un repository que l'architecture ne nomme pas le dit (sc-009#st2) ; aucun repository : « Aucun repository n'est lié à ce vault. » ;
- erreurs en une phrase, sans encadré ni champ de recherche : « L'espace « zzz » ne s'ouvre pas : son dossier est introuvable. », « Cette page n'existe pas. », « Aucun artefact ne correspond à « req-999 ». » ; la coque reste ;
- connexion perdue : une ligne au-dessus de la zone de saisie, « Connexion au serveur perdue · reconnexion… », puis « Reconnecté » ;
- serveur redémarré : « Cette conversation n'est plus disponible » et « Nouvelle conversation » (sc-010#st37) ;
- erreurs de l'agent dans le fil, en bloc rouge : « Copilot refuse votre jeton GitHub » (sc-010#st2), « Un secret a été trouvé dans les changements » (sc-010#st4) ;
- vault vide : « Aucun artefact dans ce vault. » et « Cadrer le produit » dans la navigation ; tuiles à 0 ; suggestions « Cadrer le produit » et « Importer un document ».

## 6. Méthode (req-083, sty-077, experience#d19)

Demande du product owner `[déclaré]` :

> Écrit > list artefacts types, not values. Ce qu'il sait faire > rename to "skills". Overall I'm wondering if I should turn them into cute agents ? Using the ones we have from the design system
> Yes, I actually wanna be able to @ them in the conversation
> And I don't see artefacts links anywhere. I think you build a cool html showcasing that, where you could click on an artefact and see all its related neighbours
> yes but we need to simplify. Overall we need to drop all the numbers from the "Method" section, that's too much
> Yes, but we need a hilgh level description of the artefact too.
> Remove sources, that's good otherwise

Choix du product owner sur les agents : « I was thinking about coloring the agent itself » ; sur les documents vivants : un bandeau à part au-dessus de la carte des types.

Constats `[observé]` :

- la section Méthode de l'application ne contient que « Repositories liés » et « Aide méthode à venir », une entrée morte ;
- le vault décrit trois rubriques lues dans la méthode installée, sans contenu générique et sans édition (`req-083`) ; `sty-077` est `ready` et son contrat `method-help` (rubriques `agents`, `lifecycles`, `customization`) n'est construit ni dans le back ni dans le front ;
- la méthode installée (agf-method 0.11.0) donne tout ce qu'il faut : six agents avec prénom, icône, mission, principes et skills (`.github/agents`), dix-sept types avec statuts, passages et conditions (`artefact.toml`, `agf-method/help/cycles-de-vie.md`), une description d'une ligne par type (`help/artefacts.md`), le schéma des liens entre types (`help/artefact-links.png`) et l'aide sur la personnalisation (`help/customization.md`) ; ce vault n'a pas de dossier `agf-method/custom/`.

Retenu `[hypothèse]` (`apres-18` à `apres-22`) :

- Méthode dans la navigation : Équipe des agents, Artefacts et cycles de vie, Personnalisation, Repositories liés ; chaque rubrique ouvre un onglet au centre ; aucun chiffre dans toute la section ;
- Équipe des agents : une carte par agent avec l'agent du design system coloré selon son rôle (Supervisor vert, Product Manager jaune, Business Analyst navy, UX Designer rose, Architect cyan, Developer orange ; l'œil et les accessoires gardent leurs couleurs), « Alex · Supervisor », la mention `@Supervisor`, son rôle en une phrase, « Écrit » avec les types dont il est responsable, « Skills » (code, libellé, skill) et « Sa façon de travailler » ; « Lui demander » prépare `@Product Manager` dans une nouvelle conversation ;
- mention dans la conversation : `@` ouvre la liste des agents ; la mention s'affiche en puce avec l'agent, et la réponse porte sa voix et son illustration ;
- Artefacts et cycles de vie : un bandeau « Documents vivants · un seul par produit » (PRD, Architecture, Design, Experience, Product glossary, avec leur description), puis une carte interactive des onze types qui ont un ID, reprise du schéma de la méthode (Connaissance à gauche, Livraison à droite, verbes « alimente », « contient », « livrée par », « couverte par »…) ; un clic sur un type éclaire ses voisins et ouvre son détail : description, agent responsable, liens en phrases (« Requirement couverte par Story, Spike et Bug »), cycle de vie à taille fixe, et pour le statut choisi la liste des conditions pour y passer ;
- trois verbes ne sont pas dans le schéma de la méthode et sont proposés `[hypothèse]` : Screen « montre » Journey, ADR « encadre » Requirement, Feature « découpée en » Story, Spike et Bug ;
- Personnalisation : « Aucune personnalisation dans ce vault. La méthode suit les réglages livrés. » et « Demander au Supervisor » (brouillon jamais envoyé), puis l'aide installée ; rien ne s'édite depuis ces pages (`req-083#ac4`) ;
- source illisible : une phrase, par exemple « Les définitions des agents sont illisibles. ».

## 7. Décisions du vault que ces choix changent

- `sc-002#d4` et la composition de sc-002 : l'accueil n'a plus « Questions à poursuivre » ni volumes ; la zone de saisie au centre ouvre la conversation (touche aussi `experience#d20` et `experience#d25`).
- `design` : « ni un tableau de bord de santé de projet », ChartStyle « non employé, car aucun graphique de données n'est prévu » ; l'accueil a désormais une bande d'activité et des barres, en vert (`photon` et `chart-*`), au-delà de l'usage réservé du photon.
- `design` cp12 : plus de bandeau ; cp31 : l'arbre suit les concepts de la méthode, plus les dossiers ; cp34 : le bouton fixe « Ouvrir la conversation » est remplacé par une languette sur le bord du panneau.
- `experience#d28` et `design#d20` : les liens et le graphe quittent la navigation pour l'onglet « Liens » de l'artefact.
- `design` cp9 et sc-004 (« le corps utilise toute la largeur disponible », « aucun plafond de 72 caractères ») : la maquette limite le texte à environ 92 caractères ; le product owner ne l'a pas contesté, la question reste à trancher.
- `design`, principe « Les mots du vault » : la maquette traduit les statuts (« Brouillon », « Actif ») et les champs du front matter ; la valeur brute reste visible dans Propriétés.
- `design` : rouge et vert de git (`#e6f4e2` / `#2f6f26`, `#fbeaea` / `#af282c`), couleurs de coloration syntaxique et `sun` pour « À publier » ne sont pas dans la palette.
- `experience#d21` et sc-010#st33 : le repère du sujet de travail quitte l'en-tête de la conversation ; seul l'indice de saisie le porte.
- sc-009 (lecture seule) : lier et délier un repository se fait depuis la page des repositories ; le vault plaçait ces gestes dans sc-013 (Administration de l'espace).
- Mobile : `experience` dit déjà que l'application se lit sur un poste de travail, mais `experience` et `design` décrivent encore une disposition « à 700 px et moins » et un remplissage « en compact » (cp9) ; le product owner exclut le mobile, ces règles n'ont plus de raison d'être.
- Design system Agentic Factory, section Illustration : « No other colour enters an illustration » ; l'agent prend une couleur par rôle (l'œil n'est pas recoloré, la règle « never recolour the eye » est tenue).
- `req-083` parle de « Artefacts et cycles de vie » ; la rubrique ajoute la carte des liens entre types, que le requirement ne demande pas.

## 8. Tri

Défauts de l'application construite `[observé]` :

- texte brut de journal d'agent affiché comme question à l'accueil ;
- bouton flottant « Conversation » qui masque le contenu ;
- erreur d'espace affichée trois fois, et accueil qui fait comme si l'espace fonctionnait ;
- route inconnue sans coque ; artefact introuvable dont la sortie mène à une liste qui n'existe plus ;
- dates de l'historique en AAAA-MM-JJ, contraires à `experience#d7` ;
- « Branch » en anglais sur la page des repositories ;
- événements `voice`, `tool` et `changes` du flux reçus et non affichés ;
- entrée « Aide méthode à venir » morte dans la navigation.

Améliorations, à porter par des opportunités, des features ou l'UX `[hypothèse]` : l'accueil (§1), la navigation (§2), la page d'un artefact (§3), la conversation et la relecture (§4), les repositories et les états (§5), la Méthode (§6).

Déjà couvert par le vault : trois panneaux masquables (`experience#d21`), graphe local (`req-022`), liens sortants et entrants (`req-020`, `req-021`), diff lu comme du texte (`req-075`, `req-025`), journal des décisions (`req-026`), fichier joint (`req-067`), relecture, commit et publication séparés (`adr-084`, sc-010#d5), états sc-009#st1, #st2 et sc-010#st2, #st4, #st36, #st37, rubriques Méthode (`req-083`, `sty-077` et son contrat `method-help`).

## 9. Questions ouvertes

- Le type « roadmap » n'existe pas dans le vault ; la suggestion « Ajuster la roadmap » reste un emplacement réservé.
- L'API ne donne ni l'identité de l'utilisateur, ni l'activité par jour, ni le nombre de conversations, dont l'accueil a besoin ; les chiffres de conversations de la maquette sont fictifs.
- Le titre d'une conversation : la maquette prend le début du premier message ; faut-il que l'agent le rédige ?
- Les noms des outils dans le fil (`Read`, `Grep`…) dépendent des événements de Copilot CLI.
- Largeur de lecture : environ 92 caractères ou toute la largeur (cp9) ?
- Lier un repository depuis la page des repositories ou depuis l'administration de l'espace (sc-013) ?
- Couleurs à ajouter au design : vert et rouge de git, coloration syntaxique, `sun` pour « À publier ».
- Couleurs des agents : à confirmer dans le design system Agentic Factory, qui interdit aujourd'hui toute couleur dans une illustration ; le product owner les juge « good enough for now ».
- Le contrat `method-help` ne prévoit ni la description d'une ligne par type, ni le schéma des liens entre types, ni l'humeur ou la couleur de chaque agent ; la mention `@agent` demande aussi que le back sache adresser un agent nommé.
- Verbes des trois liens absents du schéma de la méthode (Screen, ADR, Feature) : à valider avec la méthode.
```
