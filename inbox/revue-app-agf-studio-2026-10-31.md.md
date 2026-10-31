---
digest_of: revue-app-agf-studio-2026-10-31.md
source_sha256: 9a2ace998bf963868be5949cd91840afffb4ea8371144fbddbffa285968dec4b
digested: 2026-10-31
---
# Revue de l'interface d'agf-studio, écran par écran, avec le product owner

## Source

`inbox/revue-app-agf-studio-2026-10-31.md`, note Markdown déposée le 2026-10-31 à l'issue d'une séance de revue de l'application ; digérée le 2026-10-31.
Elle renvoie à un dossier voisin, `revue-app-agf-studio-2026-10-31/`, qui porte 28 captures (`avant-*` de l'application construite, `apres-*` de la maquette retenue) et une maquette HTML cliquable ; ces fichiers ne sont pas résumés ici et restent sur le poste qui les a déposés.

## Qui

- Le product owner d'agf-studio, responsable de l'Agentic Factory : a mené la revue, donné ses demandes en anglais et validé chaque écran sur la maquette.
- Un agent de code, hors de l'équipe de la méthode : a observé l'application, construit la maquette et rédigé la note.

## Ce que dit le document

- La revue porte sur agf-studio-front `bd19903` et agf-studio-back `2f2a11b` avec agf-method 0.11.0 ; le mobile n'est pas une cible du produit, qui se lit sur un poste de travail seulement (en-tête de la note) `[déclaré]`.
- Accueil : le product owner veut un écran minimal qui invite à reprendre le travail, sans bandeau, avec une zone de saisie « Quelle est la suite ? », des métriques en graphiques verts et des suggestions, et trois panneaux (navigation, lecture, conversation) qui s'ouvrent, se ferment et se redimensionnent ; les « Questions à poursuivre » sont retirées (§ 1) `[déclaré]`.
- Navigation : deux sections Connaissance et Livraison, plus d'entrée « Accueil », pas de chevrons ni de filtre ; l'arbre construit suit les dossiers du vault et répète chaque feature (§ 2) `[déclaré]` `[observé]`.
- Page d'un artefact : en-tête jugé peu cohérent, liens, propriétés et graphe local en sous-onglets, historique sur le modèle du journal, coloration des blocs de code ; l'application construite ne rend ni les blocs gherkin ni les diagrammes mermaid et n'affiche pas le front matter (§ 3) `[déclaré]` `[observé]`.
- Conversation : le product owner veut l'affichage habituel d'un agent (réflexion, outils, skills), une barre repliable « Relire / Valider » au-dessus de la saisie, une relecture aux couleurs de git avec un arbre des fichiers, et « à publier » seulement quand tout est validé ; le flux reçoit des événements `voice`, `tool` et `changes` que le panneau construit n'affiche pas (§ 4) `[déclaré]` `[observé]`.
- La logique retenue : une conversation est une branche Git ; les changements d'un tour s'accumulent jusqu'à « Valider », qui commite l'instantané relu, puis « Publier » fusionne dans main (§ 4, d'après sc-010, sc-014 et `adr-082`) `[document]`.
- Repositories et états : lier et délier un repository depuis sa page, sous Méthode seulement ; les erreurs tiennent en une phrase, sans encadré ni recherche ; l'application construite affiche l'erreur d'un espace trois fois (§ 5) `[déclaré]` `[observé]`.
- Méthode : agents illustrés et colorés par rôle, mentionnables avec `@` dans la conversation ; une carte interactive des types et de leurs liens avec un bandeau des documents vivants ; aucun chiffre dans la section ; l'application n'a aujourd'hui qu'une entrée « Aide méthode à venir », alors que `sty-077` est `ready` (§ 6) `[déclaré]` `[observé]`.
- Ce que la maquette propose écran par écran est une proposition validée par le product owner, pas une décision du vault (§ 1 à § 6, « Retenu ») `[hypothèse]`.
- La note liste dix décisions du vault que ces choix changent, dont `sc-002#d4`, le principe « aucun graphique » du design, les composants cp9, cp12, cp31 et cp34, `experience#d21` et `experience#d28`, sc-009, et la règle d'illustration du design system (§ 7) `[document]`.
- Huit défauts de l'application construite, dont le texte brut d'un journal d'agent affiché comme question, le bouton flottant qui masque le contenu et les dates de l'historique contraires à `experience#d7` (§ 8) `[observé]`.

## Pistes

- Une ou plusieurs features d'interface qui reprennent l'accueil, la navigation, la page d'un artefact, la conversation et la relecture, les repositories et les états, et la Méthode, chacune avec les écrans validés en référence.
- Des tickets `bug` pour les huit défauts observés (§ 8).
- Des décisions à enregistrer dans `design` et `experience` pour chaque choix qui renverse une décision existante (§ 7), et dans le design system Agentic Factory pour les couleurs des agents.
- Des requirements nouveaux : mention d'un agent avec `@`, carte des liens entre types, lier et délier un repository, affichage des événements `tool` et `voice`.
- Un complément au contrat `method-help` de `sty-077` : description de chaque type, liens entre types, apparence des agents.

## Questions ouvertes

- Le type « roadmap » n'existe pas dans le vault ; la suggestion « Ajuster la roadmap » reste un emplacement réservé (§ 9).
- L'API ne donne ni l'identité de l'utilisateur, ni l'activité par jour, ni le nombre de conversations (§ 9).
- Largeur de lecture : environ 92 caractères ou toute la largeur, comme le dit cp9 (§ 7, § 9).
- Lier un repository depuis sa page ou depuis l'administration de l'espace, sc-013 (§ 9).
- Couleurs à ajouter au design : vert et rouge de git, coloration syntaxique, `sun` pour « À publier », couleurs des agents (§ 9).
- Titre d'une conversation rédigé par l'agent, noms des outils selon Copilot CLI, verbes des trois liens absents du schéma de la méthode (§ 9).
