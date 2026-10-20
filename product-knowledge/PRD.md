---
type: prd
title: "agf-studio"
status: draft
template_version: 2
---

# PRD : agf-studio

## Finalité

agf-studio est la plateforme où les product owners et les business analysts travaillent avec agf-method, sans VS Code ni configuration propre à chacun `[déclaré]` (product owner d'agf-studio, 2026-10-20).
Ils se connectent à un espace, qui leur donne les agents de la méthode, les skills et leur personnalisation, la connaissance produit et la livraison de leur produit, et les liens vers les sources externes `[déclaré]` (même source).
Ils y discutent avec les agents pour faire évoluer le produit ou lui poser des questions, et lisent les artefacts dans un outil convivial : le frontmatter en tags et en pastilles de statut, les artefacts reliés en graphe, l'historique d'un artefact en diff en ligne `[déclaré]` (même source ; Cadrage d'agf-studio, 2026-10-20, `inbox/cadrage-agf-studio-2026-10-20.md`).

**Le problème résolu.**
Aujourd'hui, la méthode s'utilise dans VS Code : c'est lourd, et chaque utilisateur a sa propre configuration, difficile à gérer `[déclaré]` (product owner d'agf-studio, 2026-10-20).

Ce PRD est lu par l'équipe produit et par les agents qui en dérivent les capabilities, l'experience et l'architecture.

**Ce que le produit fait aujourd'hui.**
Le code de départ est celui de BMAD-IHM, une application avec un front Angular et un back end Spring Boot `[observé]` (`bmad-ihm:frontend/src/app/app.routes.ts`, `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/indexing/ArtifactIndexingService.java`).
Il clone un repository git en lecture seule, indexe les fichiers markdown et analyse leur frontmatter `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/git/GitCloneAdapter.java`, `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/indexing/ArtifactIndexingService.java`).
Il présente la liste des repositories indexés, la liste des artefacts de chacun et la page d'un artefact, avec le frontmatter dans un panneau latéral et le corps rendu selon le type de l'artefact `[observé]` (`bmad-ihm:frontend/src/app/shared/components/project-tile/project-tile.component.ts`, `bmad-ihm:frontend/src/app/features/artifacts/artifact-detail/artifact-detail.component.ts`, `bmad-ihm:frontend/src/app/shared/components/frontmatter-sidebar/frontmatter-sidebar.component.ts`, `bmad-ihm:frontend/src/app/shared/components/markdown-polymorphic-renderer/markdown-polymorphic-renderer.component.ts`).
Il ne lit pas encore un vault agf-method : l'indexation ne retient que les fichiers sous `_bmad-output/`, convention de BMAD, et le rendu ne connaît que les types d'artefacts de BMAD `[observé]` (même `ArtifactIndexingService.java` et même `markdown-polymorphic-renderer.component.ts`).
Les routes ne portent ni vue de graphe ni discussion avec un agent `[observé]` (`bmad-ihm:frontend/src/app/app.routes.ts`).
L'application actuelle exige une connexion et quatre rôles (lecture, validation, audit, administration), avec des écrans d'onboarding `[observé]` (`bmad-ihm:frontend/src/app/app.routes.ts`).
Le reste du code est la chaîne de preuve de BMAD-IHM (approbation, journal chaîné et archivé, export forensique, demandes de modification) `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/auditor/ForensicExportController.java`, `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/worm/S3ObjectLockWormWriterAdapter.java`, `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/artifact/ChangeRequestController.java`) : ce n'est plus la direction du produit, et ce code sert de référence plus que de produit `[déclaré]` (Cadrage d'agf-studio).

**D'où vient le code.**
Le code est né de BMAD-IHM, pensé par l'auteur initial du produit comme une surcouche de gouvernance aux artefacts de BMad-Method pour une banque régulée, où un auditeur revoit le travail après coup `[document]` (Product Brief : BMAD-IHM, 2026-05-10, `bmad-ihm:_bmad-output/planning-artifacts/product-brief-ProjetBMADIHM.md` ; PRD BMAD, 2026-10-14, `bmad-ihm:_bmad-output/planning-artifacts/prd.md`).
Ces deux documents décrivent l'origine du code, pas la direction actuelle du produit.

## Vision

Pour un product owner ou un business analyst, agf-studio est le seul endroit où travailler son produit avec la méthode, avec une utilisation fluide et la plus agréable possible `[déclaré]` (Cadrage d'agf-studio ; product owner d'agf-studio, 2026-10-20).
La configuration de la méthode est portée par l'espace, plus par le poste de chacun `[déclaré]` (product owner d'agf-studio, 2026-10-20).

## Utilisateurs

- **Product owners et business analysts** : les seuls utilisateurs au départ ; ils travaillent la méthode entièrement dans agf-studio, et VS Code disparaît pour eux `[déclaré]` (product owner d'agf-studio, 2026-10-20).
  Le succès pour eux : se retrouver sans effort dans les artefacts, et gagner beaucoup de temps pour faire évoluer leur produit ou lui poser des questions `[déclaré]` (même source).
- **Les agents de la méthode** : ils écrivent les artefacts de l'espace, à la demande de l'utilisateur qui discute avec eux dans agf-studio `[déclaré]` (même source).

**Pas encore utilisateurs.**
Les autres rôles de la méthode (Architect, UX Designer, développeurs) ne sont pas une cible au départ et gardent leurs outils `[déclaré]` (product owner d'agf-studio, 2026-10-20).

**Non-utilisateurs.**
Les auditeurs et les régulateurs ne sont plus une cible : la chaîne de preuve de BMAD-IHM n'est plus la direction du produit `[déclaré]` (Cadrage d'agf-studio, décision 3).

## Périmètre

**Dans le périmètre**

- Lire un vault agf-method : les artefacts de `product-knowledge/` et de `product-delivery/`, documents vivants compris, listés par titre, type et statut, chacun montrant son fichier source `[document]` (`inbox/prd-suggestion.md`).
- Rendre le frontmatter en tags et en pastilles de statut à code couleur (`active`, `in-progress`…), et rendre le corps de l'artefact `[déclaré]` (Cadrage d'agf-studio).
- Montrer les artefacts reliés, dans les deux sens, avec un graphe local à côté de l'artefact, puis un graphe global de tous les artefacts `[déclaré]` (même source) ; les liens se lisent par ID, et les liens inverses se calculent `[document]` (`agf-method/help/artefacts.md`).
- Montrer l'historique d'un artefact, tiré de git, comme un diff en ligne, lisible sans être technique, avec qui l'a modifié et quand `[déclaré]` (Cadrage d'agf-studio, décision 3).
- Montrer le journal des décisions : les entrées de `product-delivery/history/` ; si la façon dont la méthode construit cet historique s'y prête mal, un gap est ouvert dans l'inbox de l'umbrella, pas contourné dans le produit `[déclaré]` (même source, décision 3).
- Montrer les repositories liés au produit `[déclaré]` (même source).
- Les espaces : les créer, y donner accès, et y porter la personnalisation de la méthode `[déclaré]` (product owner d'agf-studio, 2026-10-20).
- Discuter avec les agents de la méthode, le super agent en tête, dès le début, y compris à côté d'un artefact ; les agents écrivent les artefacts de l'espace `[déclaré]` (même source).
- Mesurer l'usage : l'adoption (espaces, connexions), l'usage des fonctions, les irritants, et une analyse fine des conversations avec les agents `[déclaré]` (même source).

**Hors périmètre**

- La chaîne de preuve de BMAD-IHM : journal chaîné et archivé, export forensique, validation à quatre yeux, demandes de modification `[déclaré]` (Cadrage d'agf-studio, décision 3).
- Éditer le markdown à la main dans le produit : ce sont les agents qui écrivent les artefacts `[document]` (`inbox/prd-suggestion.md`, section Non-goals ; product owner d'agf-studio, 2026-10-20).
- Construire un harnais d'agents : agf-studio en réutilise un existant et n'en abstrait que le terminal `[déclaré]` (product owner d'agf-studio, 2026-10-20).
- Lire des artefacts BMAD : seul le vault agf-method est lu `[hypothèse]`.
- Intégrer Jira ou gérer des tickets d'un outil de suivi `[document]` (`inbox/prd-suggestion.md`, section Non-goals).

## Décisions

- **d2** · 2026-10-20 · Le produit est réorienté : BMAD-IHM, surcouche de gouvernance pour une banque régulée, devient agf-studio, application de lecture d'un vault agf-method pour les product owners et les business analysts, dans le même vault et le même produit.
  - Raison : Décision 1 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, inbox/cadrage-agf-studio-2026-10-20.md) : le PRD est réécrit, l'ancien brief et l'ancien PRD BMAD restent cités comme documents d'origine du code, et le verdict de revue du PRD de BMAD-IHM (prd#d1) ne porte plus sur la direction du produit.
  - Remplace : prd#d1
  - Décidé par : exécution headless
_4 décisions remplacées, voir l'historique._

- **d4** · 2026-10-20 · Le socle technique reste léger : Angular et Spring Boot sont conservés pour l'instant, et le reste de la pile héritée (base PostgreSQL, Vault, copie WORM S3, annuaire) n'est gardé que si le périmètre d'agf-studio en a besoin.
  - Raison : Décision 5 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20) ; c'est à l'Architect de dire ce qui reste et de l'enregistrer en décision d'architecture. Ce qu'on abandonne : réutiliser telle quelle toute la pile de la chaîne de preuve.
  - Décidé par : exécution headless
- **d5** · 2026-10-20 · agf-studio lit un vault par les scripts d'agf-method quand ils existent (links.py pour les liens inverses et l'aperçu, resolve.py, vault_git.py, catalogue.py) ; l'analyse du frontmatter ne sert qu'au rendu, et une lacune des scripts est remontée comme feedback à agf-method, pas comblée dans agf-studio.
  - Raison : Décision 6 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20) : c'est la règle que la factory s'applique à elle-même (ADR 04 de l'umbrella). Ce qu'on abandonne : la liberté d'interpréter le format du vault dans le produit.
  - Décidé par : exécution headless
- **d6** · 2026-10-20 · Le design system « Agentic Factory » est utilisé à titre exceptionnel pour agf-studio, à la place du design system de l'entreprise (Propulsion) que ck:6-developpement-frontend-angular déclare obligatoire ; l'exception répond à design#q1, que l'UX designer doit confirmer dans le design.
  - Raison : Décision 8 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20) : l'exception est actée par le product owner le 2026-10-20 ; la copie du design system est dans inbox/design-system-agentic-factory.md. Ce qu'on abandonne : la conformité au design system imposé de l'entreprise.
  - Décidé par : exécution headless
- **d8** · 2026-10-20 · Revue critique du PRD d'agf-studio en l'état draft : verdict bon, aucun constat critique ni élevé ; le PRD tient comme base de travail, avec six questions ouvertes non bloquantes et trois tags [hypothèse].
  - Raison : Checklist du PRD parcourue puis revue critique, exécutées l'une après l'autre en exécution headless. Constats moyens : l'exclusion de l'édition à la main s'appuie sur un brouillon écrit pour un autre kit ; la finalité et le périmètre décrivent des affichages, à la limite du haut niveau ; l'absence de graphe et de chat dans le code ne se lit que dans les routes. Les hypothèses sur les artefacts BMAD et les rôles lecteurs sont reportées en prd#q12 et prd#q13.
  - Décidé par : exécution headless
- **d9** · 2026-10-20 · Le produit s'appelle agf-studio.
  - Raison : Décision 2 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20) : nom choisi après un brainstorming de noms (la lecture d'un corpus, la trame des liens, l'orientation, la lumière sur le vault) ; la forme « agf- suivi d'un mot » suit les repositories de la factory (agf-method, agf-builder, agf-tester, agf-orchestrator). Cette entrée remplace prd#d3 pour en retirer un texte entre chevrons que le contrôle de gate lit comme un texte à remplacer.
  - Alternatives écartées : agf-trame et agf-atlas, les deux autres finalistes du brainstorming.
  - Remplace : prd#d3
  - Décidé par : exécution headless
- **d11** · 2026-10-20 · Toute la livraison est retirée du vault : les dossiers des features et de leurs stories sont supprimés, ainsi que les contrats OpenAPI de la dernière feature ; les requirements ne sont plus rangés dans aucune feature et gardent leur statut ; les opportunities restent inchangées. La livraison reprendra une fois la connaissance produit terminée.
  - Raison : Demande du product owner d'agf-studio [déclaré] (2026-10-20) : finir la connaissance produit avant toute livraison, et supprimer les fichiers plutôt que de les passer en dropped, par exception à la règle de la méthode. La décision remplacée disait qu'aucun fichier n'était supprimé.
  - Remplace : prd#d10
  - Décidé par : product owner d'agf-studio
- **d12** · 2026-10-20 · agf-studio devient la plateforme où les product owners et les business analysts travaillent avec agf-method, dimension agentique comprise dès le début : ils se connectent à un espace qui porte les agents, les skills, leur personnalisation, la connaissance produit, la livraison et les liens vers les sources externes ; VS Code disparaît pour ces deux rôles ; la discussion avec les agents n'est plus différée.
  - Raison : Déclaration du product owner d'agf-studio [déclaré] (2026-10-20) : la méthode s'utilise aujourd'hui dans VS Code, ce qui est lourd et difficile à gérer parce que chacun a sa configuration ; la plateforme doit simplifier cela. La décision remplacée mettait la discussion avec le super agent hors de la première feature.
  - Alternatives écartées : Garder agf-studio comme simple vue en lecture du vault, avec la discussion plus tard : écarté, car cela ne règle pas le problème de configuration dans VS Code.
  - Remplace : prd#d7
  - Décidé par : product owner d'agf-studio
- **d13** · 2026-10-20 · agf-studio ne construit pas de harnais d'agents : il réutilise un harnais existant et n'en abstrait que le terminal pour l'utilisateur ; le choix du harnais revient à l'Architect (prd#q10).
  - Raison : Déclaration du product owner d'agf-studio [déclaré] (2026-10-20) : ne pas refaire un harnais.
  - Alternatives écartées : Construire un harnais propre à agf-studio : écarté par le product owner.
  - Décidé par : product owner d'agf-studio
- **d14** · 2026-10-20 · Au départ, seuls les product owners et les business analysts sont utilisateurs d'agf-studio ; l'Architect, l'UX Designer et les développeurs ne sont pas une cible et gardent leurs outils.
  - Raison : Réponse du product owner d'agf-studio [déclaré] (2026-10-20) à prd#q13.
  - Décidé par : product owner d'agf-studio
- **d15** · 2026-10-20 · Le KPI north star d'agf-studio est kpi-001, le nombre de product owners et de business analysts actifs avec un agent chaque semaine ; l'adoption (utilisateurs actifs par semaine, rétention à 4 semaines, espaces actifs) y contribue.
  - Raison : Réponse du product owner d'agf-studio [déclaré] (2026-10-20) à prd#q8 : le succès est que les utilisateurs se retrouvent sans effort et gagnent du temps en travaillant avec la méthode dans agf-studio ; le KPI mesure directement que ce travail quitte VS Code.
  - Alternatives écartées : Le temps pour répondre à une question sur le produit, mesuré en sessions chronométrées : écarté pour l'instant, jugé insuffisant (prd#q14).
  - Décidé par : product owner d'agf-studio

## Questions ouvertes

- **q9** · 2026-10-20 · open · Quels vaults agf-studio ouvre-t-il en premier ? Le vault d'agf-studio lui-même est le premier, mais c'est une déduction [hypothèse] : le cadrage ne nomme pas d'autre vault ni de produit pilote.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q10** · 2026-10-20 · open · Quel runtime pour la discussion avec le super agent : Claude Agent SDK, Copilot SDK ou proxy LiteLLM de l'entreprise ? Le cadrage (décision 7) laisse le choix à l'Architect, qui le consigne en décision d'architecture.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
- **q11** · 2026-10-20 · open · agf-studio doit-il tourner dans le réseau de l'entreprise, ou peut-il être hébergé hors de ce réseau ? Le cadrage ne le dit pas [hypothèse], et la réponse décide de ce que le socle technique peut garder (accès aux repositories, runtime de l'agent).
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q12** · 2026-10-20 · open · agf-studio ne lit-il vraiment que des vaults agf-method, sans artefacts BMAD ? Le PRD l'écrit comme une déduction [hypothèse] du cadrage, qui parle d'artefacts de product knowledge et de product delivery sans dire que ceux de BMAD sont écartés.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q14** · 2026-10-20 · open · Comment mesurer le gain de temps d'un product owner ou d'un business analyst qui fait évoluer son produit ou lui pose une question dans agf-studio ? Le product owner veut ce KPI, mais juge insuffisante la seule mesure du temps entre l'ouverture et l'arrivée sur l'artefact cherché [déclaré] (2026-10-20) ; la question est reportée.
  - Posée par : product owner d'agf-studio
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-12-01
