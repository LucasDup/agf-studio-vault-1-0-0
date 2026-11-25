---
type: prd
title: "agf-studio"
status: active
template_version: 4
---

# PRD : agf-studio

## Finalité

agf-studio est le support d'agf-method pour les profils fonctionnels, product owners, business analysts et product managers : il porte à leur place ce qui les encombre, git et le partage du vault, la configuration de la méthode et les connexions aux repositories et à Neurones, et applique les garde-fous de la méthode sur un serveur sécurisé `[déclaré]` (product owner d'agf-studio, 2026-10-31).
Il leur laisse une seule chose à faire : travailler leur produit avec le super agent, relire ce qu'il propose, et dire « OK » `[déclaré]` (même source).
Ils se connectent à un espace, qui leur donne les agents de la méthode, les skills et leur personnalisation, la connaissance produit et la livraison de leur produit, et les liens vers les sources externes `[déclaré]` (product owner d'agf-studio, 2026-10-20).
Ils y lisent les artefacts dans un outil convivial : le frontmatter en tags et en pastilles de statut, les artefacts reliés en graphe, l'historique d'un artefact en diff en ligne `[déclaré]` (Cadrage d'agf-studio, 2026-10-20, `src-001`).
La traçabilité est un plus, pas la raison d'être : le vault dans git fait foi, chaque commit porte le nom de l'utilisateur qui l'a demandé, et l'historique se lit dans le produit `[déclaré]` (product owner d'agf-studio, 2026-10-31).

**Le problème résolu.**
Aujourd'hui, la méthode s'utilise dans VS Code, avec git et une configuration par poste : pour un profil fonctionnel, c'est lourd, et la complexité de git et de la méthode se met entre lui et son produit `[déclaré]` (product owner d'agf-studio, 2026-10-20 et 2026-10-31).
Concrètement, il ne doit plus jamais : cloner un repository au bon endroit, voir les fichiers de configuration de la méthode, lire du markdown brut ou naviguer à la main dans les fichiers, configurer lui-même les connexions GitLab ou Neurones, ni déposer des documents « au hasard » `[déclaré]` (product owner d'agf-studio, 2026-10-31).
Ce qu'il doit toujours voir : l'état de son produit (ses artefacts, leurs statuts, leurs liens), ce que l'agent a changé avant de dire « OK », et qui a changé quoi et quand ; jamais la mécanique, toujours le résultat et la trace `[déclaré]` (même source).

Ce PRD est lu par l'équipe produit et par les agents qui en dérivent les capabilities, l'experience et l'architecture.

**Ce que le produit fait aujourd'hui.**
agf-studio compte trois repositories : un back end Spring Boot, un front end Angular et les tests d'acceptation `[observé]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/AgfStudioBackApplication.java`, `agf-studio-front:src/app/app.routes.ts`, `agf-studio-acceptance:src/test/resources/features/ftr-003/sty-008.feature`).
Il ouvre le vault que sa configuration déclare et liste ses artefacts par type, titre et statut, chacun avec son fichier source `[observé]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/ConfiguredVaultCatalogAdapter.java`, `agf-studio-front:src/app/artifacts/artifact-list.component.html`).
Il montre l'aperçu du vault par type et par statut `[observé]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/GetVaultOverviewService.java`, `agf-studio-front:src/app/artifacts/vault-overview.component.ts`).
La page d'un artefact montre son frontmatter en tags et en pastille de statut, son corps assaini, ses liens sortants et ses liens entrants `[observé]` (`agf-studio-front:src/app/artifacts/artifact-page.component.html`, `agf-studio-front:src/app/artifacts/markdown.ts`, `agf-studio-front:src/app/artifacts/artifact-links.component.html`).
Elle donne aussi l'historique git de l'artefact, avec la date et l'auteur de chaque modification `[observé]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/JGitArtifactHistoryAdapter.java`, `agf-studio-front:src/app/artifacts/artifact-history.component.html`).
Il montre le graphe local d'un artefact et le journal des décisions, et l'historique d'un artefact en diff `[observé]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/ArtifactDiffController.java`, `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/DecisionLogController.java`).
Sur le poste, dans la première version locale, une conversation avec le super agent existe en prototype : le front a sa zone de conversation, le back end lance un Copilot CLI dans un conteneur de session et fait relire l'index puis enregistrer le commit approuvé `[observé]` (`agf-studio-front:src/app/conversation/`, `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/agent/`, `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/local/`) ; rien n'est encore fusionné dans un vault par un utilisateur, donc out-001 est à zéro.

**D'où vient le code.**
Le code est né de BMAD-IHM, une surcouche de gouvernance aux artefacts de BMad-Method pour une banque régulée, où un auditeur revoit le travail après coup `[document]` (Product Brief : BMAD-IHM, 2026-05-10, `bmad-ihm:_bmad-output/planning-artifacts/product-brief-ProjetBMADIHM.md` ; PRD BMAD, 2026-10-14, `bmad-ihm:_bmad-output/planning-artifacts/prd.md`).
C'est l'origine seulement : ces documents ne disent pas la direction du produit, et le code de BMAD-IHM n'est plus cité comme celui d'agf-studio `[déclaré]` (Cadrage d'agf-studio ; `prd#d36`).

## Vision

Pour un product owner, un business analyst ou un product manager, agf-studio est le seul endroit où travailler son produit avec la méthode, avec une utilisation fluide et la plus agréable possible `[déclaré]` (Cadrage d'agf-studio ; product owner d'agf-studio, 2026-10-20).
Git, le partage, la configuration de la méthode et les connexions sont portés par l'espace et par le serveur, plus par le poste de chacun ; VS Code disparaît pour ces profils comme conséquence, pas comme but `[déclaré]` (product owner d'agf-studio, 2026-10-20 et 2026-10-31).
Parce que le code tourne sur un serveur sécurisé, les garde-fous de la méthode y sont appliqués plus fermement qu'ils ne le sont sur un poste : le contrôle de cohérence avant toute fusion, l'écriture des artefacts par les seuls skills, l'identité de l'utilisateur sur chaque commit `[déclaré]` (product owner d'agf-studio, 2026-10-31).
L'expérience doit être fluide, claire et soignée, et paraître vraiment moderne, parce que le produit offre une toute nouvelle façon de travailler, sans tomber dans l'apparence basique que l'on voit partout `[déclaré]` (product owner d'agf-studio, 2026-10-21, `src-003`).
Le design et l'experience portent le comment (`product-knowledge/DESIGN.md`, `product-knowledge/experience/EXPERIENCE.md`).

**Où l'on va.**
Le product owner d'agf-studio dit l'état final qu'il vise : « L'objectif final est bien plus ambitieux : je veux que ce soit L'outil que tout le monde utilise. » `[déclaré]` (product owner d'agf-studio, 2026-10-21, traduction de travail du coordinateur, `src-002`).
Il le décrit en sept thèmes `[déclaré]` (même source), chacun noté en opportunity `[hypothèse]` :

1. Les gens du produit gardent l'onglet toujours ouvert : capter une demande du métier, déposer des notes de réunion, poser une question, regarder leur roadmap, rédiger un e-mail à partir de la connaissance du produit, dans une expérience additive, fluide et compréhensible (`opp-022`).
2. Les business analysts l'ont ouvert pour relire ce qu'ils ont écrit, s'assurer que les règles métier sont bien implémentées et trouver la réponse à toute question (`opp-023`).
3. Les techniques y voient le graphe du code relié au graphe de la connaissance, pour vérifier l'architecture, ce qui est en place, le runbook et si tout est à jour (`opp-024`).
4. Un serveur MCP et un front : tout ce que l'on voit est disponible partout où l'on va (`opp-025`).
5. Les agents sont des membres visibles de l'équipe (`opp-026`).
6. Ils démarrent génériques et soignés, puis l'équipe les personnalise : nouvelle connaissance, instructions propres, façon de travailler (`opp-027`) ; l'espace porte déjà la configuration d'agf-method de l'équipe (`cap-administration#d3`).
7. On leur confie du travail, une tâche ou un workflow : une feature découpée est prise par un agent pour exécution, comme un développeur prend un ticket (`opp-028`).

Le product owner ajoute : « Et ce doit être notre ambition, rien de moins. Nous écrivons la façon dont le logiciel se fabrique demain. » `[déclaré]` (même source, texte original : « And that should be our ambition, nothing less. We are writing how software engineering is made tomorrow. »).

Le septième thème ferait d'agf-studio le point d'entrée de la factory pour l'équipe `[hypothèse]` : la factory prend déjà une feature `validated` pour la concevoir puis la construire, et sa frontière est fixée `[document]` (`~/dev/agentic-factory/README.md`, `~/dev/agentic-factory/architecture/adr/adr-04-orchestrator-scope-and-boundary.md`).
Cela touche `prd#d13` (pas de harnais construit dans agf-studio) et appelle une décision d'architecture avant toute feature `[hypothèse]`.

Ces sept thèmes décrivent la cible, pas le premier pas : la première étape reste la tranche locale (`prd#d41`) et les premiers utilisateurs restent les product owners et les business analysts (`prd#d14`).

## Utilisateurs

- **Product owners, business analysts et product managers** : les profils fonctionnels qui écrivent avec le super agent ; ils travaillent la méthode entièrement dans agf-studio, et VS Code disparaît pour eux `[déclaré]` (product owner d'agf-studio, 2026-10-20 et 2026-10-31).
  Le succès pour eux : se retrouver sans effort dans les artefacts, et gagner beaucoup de temps pour faire évoluer leur produit ou lui poser des questions, sans jamais toucher à git, à la configuration de la méthode ni aux connexions `[déclaré]` (même source).
- **Le sponsor métier et le chef de produit**, ensuite, en mode question seulement : ils lisent le produit et posent des questions au vault par le super agent, sans rien écrire `[déclaré]` (product owner d'agf-studio, 2026-10-31).
- **Le super agent** : le seul agent avec lequel l'utilisateur discute ; il prend la voix des autres agents de la méthode selon la demande et écrit les artefacts de l'espace pour l'utilisateur `[déclaré]` (product owner d'agf-studio, 2026-10-20, `prd#d34`).
- **L'utilisateur de l'espace** : il branche l'espace de son trigramme (jetons GitLab, repositories liés), le met en route avec son équipe, converse avec le super agent et approuve par « OK » ; c'est l'un des deux rôles de l'espace, le tech lead n'existant plus comme rôle `[déclaré]` (product owner d'agf-studio, 2026-11-01, `prd#d51` ; avant : 2026-10-20, `prd#d25`, `cap-administration#d5`).
- **Le viewer de l'espace** : il lit la connaissance de l'espace, la progression et le résultat des conversations, sans rien écrire ni brancher `[hypothèse]` (`prd#d51`, `prd#q25`).

**Pas encore utilisateurs.**
Les autres rôles de la méthode (Architect, UX Designer, développeurs) ne sont pas une cible au départ et gardent leurs outils `[déclaré]` (product owner d'agf-studio, 2026-10-20).
L'état final visé les fait entrer : les techniques viennent pour le graphe du code relié au graphe de la connaissance, l'architecture et le runbook `[déclaré]` (product owner d'agf-studio, 2026-10-21, `src-002`) ; cela ne change pas `prd#d14` pour le départ.

**Non-utilisateurs.**
Les auditeurs et les régulateurs ne sont plus une cible : la chaîne de preuve de BMAD-IHM n'est plus la direction du produit `[déclaré]` (Cadrage d'agf-studio, décision 3).

## Périmètre

**Dans le périmètre**

Le produit est destiné au navigateur sur poste de travail uniquement `[déclaré]` (`prd#d52`, confirmation directe du product owner ; `src-010`). L'accessibilité, le clavier et le redimensionnement normal d'une fenêtre de bureau restent requis ; aucune nouvelle largeur minimale n'est fixée.

*Livré*

- Lire un vault agf-method : les artefacts de `product-knowledge/` et de `product-delivery/`, documents vivants compris, listés par titre, type et statut, chacun montrant son fichier source `[document]` (`src-004`) `[observé]` (`agf-studio-front:src/app/artifacts/`).
- Rendre le frontmatter en tags et en pastilles de statut à code couleur (`active`, `in-progress`…), et rendre le corps de l'artefact `[déclaré]` (Cadrage d'agf-studio) `[observé]` (même emplacement).
- Montrer les artefacts reliés, dans les deux sens, avec un graphe local à côté de l'artefact `[observé]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/`) ; les liens se lisent par ID, et les liens inverses se calculent `[document]` (`agf-method/help/artefacts.md`).
- Montrer l'historique d'un artefact, tiré de git, comme un diff lisible, avec qui l'a modifié et quand, et le journal des décisions tiré de `product-delivery/history/` `[observé]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/ArtifactDiffController.java`, `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/DecisionLogController.java`).
- Montrer les repositories liés au produit `[observé]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/ListVaultRepositoriesService.java`).

*Visé*

- Porter git à la place de l'utilisateur : chaque conversation sur sa propre branche, chaque changement relu et approuvé, la fusion dans la branche principale au « OK », les conflits arbitrés en texte et jamais en git `[déclaré]` (product owner d'agf-studio, 2026-10-31 ; `prd#d30`).
- Porter la configuration de la méthode et les connexions : l'espace porte la personnalisation de la méthode et clone lui-même le vault et les repositories liés ; l'utilisateur de l'espace branche une fois les jetons GitLab et les liens Neurones, jamais le profil fonctionnel `[déclaré]` (product owner d'agf-studio, 2026-10-20 et 2026-10-31 ; `prd#d25`).
- Appliquer les garde-fous de la méthode sur le serveur : le contrôle de cohérence avant toute fusion, l'écriture des artefacts par les seuls skills, l'identité de l'utilisateur sur chaque commit `[déclaré]` (product owner d'agf-studio, 2026-10-31).
- Les espaces : les créer, y donner accès, et guider l'équipe par la progression de l'espace, qui suit l'ordre conseillé par la méthode sans rien bloquer `[déclaré]` (product owner d'agf-studio, 2026-10-20 ; `cap-administration#d6`).
- Discuter avec le super agent, y compris à côté d'un artefact ; il porte la voix des autres agents de la méthode et écrit les artefacts de l'espace, que l'utilisateur relit et valide d'un « OK » `[déclaré]` (même source ; `prd#d34`, `cap-super-agent#d4`) ; plus tard, un mode question pour le sponsor métier et le chef de produit, qui lisent et interrogent sans écrire `[déclaré]` (product owner d'agf-studio, 2026-10-31).
- Le graphe global de tous les artefacts `[déclaré]` (Cadrage d'agf-studio).
- Recevoir les documents de l'équipe à un endroit prévu, jamais « au hasard » ; la règle de ce dépôt (où, qui range, ce qu'il devient) reste à écrire `[déclaré]` (product owner d'agf-studio, 2026-10-31).
- Mesurer l'usage : d'abord `out-001` seul, calculé sur les conversations ; puis l'adoption (espaces, connexions), l'usage des fonctions, les irritants et une analyse fine des conversations `[déclaré]` (product owner d'agf-studio, 2026-10-20 ; `cap-mesure-usage#d2`).

**Deux tranches** (`prd#d41`). La tranche locale, sur le poste, l'équipe pour utilisateurs : on y lit le vault, avec le graphe local d'un artefact et le journal des décisions, et on y fait écrire le super agent, avec relecture et « OK » ; on peut s'y connecter par un jeton GitHub personnel pour entrer dans l'espace du trigramme « démo », qui ouvre le vault d'agf-studio (`prd#d42`), et y saisir les jetons GitLab de l'espace, chiffrés et suivis jusqu'à leur expiration. La tranche partagée, sur serveur : la connexion GitHub par le SSO de l'entreprise et l'habilitation par l'annuaire, la mesure d'usage complète, le graphe global et les invitations.

**Hors périmètre**

- Le support mobile, ses adaptations d'interface et ses critères de livraison spécifiques `[déclaré]` (`prd#d52`). Les essais historiques sur téléphone restent des preuves passées, pas des obligations pour les prochaines livraisons.

- La chaîne de preuve de BMAD-IHM : journal chaîné et archivé, export forensique, validation à quatre yeux, demandes de modification `[déclaré]` (Cadrage d'agf-studio, décision 3).
- Éditer le markdown à la main dans le produit : ce sont les agents qui écrivent les artefacts `[document]` (`src-004`, section Non-goals ; product owner d'agf-studio, 2026-10-20).
- Construire un harnais d'agents : agf-studio en réutilise un existant et n'en abstrait que le terminal `[déclaré]` (product owner d'agf-studio, 2026-10-20).
- Lire des artefacts BMAD : agf-studio ne sert que des espaces agf-method `[déclaré]` (product owner d'agf-studio, 2026-10-20).
- Intégrer Jira ou gérer des tickets d'un outil de suivi `[document]` (`src-004`, section Non-goals).
- Une vue d'équipe (ce qui est en cours, ce qui attend une relecture, qui fait quoi) : le produit montre le produit et sa trace, pas l'équipe `[déclaré]` (product owner d'agf-studio, 2026-10-31).
- Une piste d'audit à part : la traçabilité est celle de git, l'historique et le journal des décisions ; aucun journal signé ni export forensique `[déclaré]` (même source ; Cadrage d'agf-studio, décision 3).

## Outcomes

| Outcome | Rôle | Indicateur (version · unité) | Cible | Date cible |
|---|---|---|---|---|
| out-001 « Product owners et business analysts actifs avec un agent chaque semaine » | north star | v1 · nombre d'utilisateurs, entier. | tranche locale : chaque membre de l'équipe d'agf-studio actif avec le super agent chaque semaine, pendant quatre semaines consécutives ; tranche partagée : un trigramme pilote actif chaque semaine `[déclaré]` (product owner d'agf-studio, 2026-10-21 ; `prd#q23`) | tranche locale : quatre semaines consécutives comptées à partir de la première semaine entière qui suit le passage de ftr-002 à `done` ; tranche partagée : la date est fixée au démarrage de la tranche partagée `[déclaré]` (même source) |

## Décisions

_21 décisions remplacées, voir l'historique._

- **d4** · 2026-10-20 · Le socle technique reste léger : Angular et Spring Boot sont conservés pour l'instant, et le reste de la pile héritée (base PostgreSQL, Vault, copie WORM S3, annuaire) n'est gardé que si le périmètre d'agf-studio en a besoin.
  - Raison : Décision 5 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20) ; c'est à l'Architect de dire ce qui reste et de l'enregistrer en décision d'architecture. Ce qu'on abandonne : réutiliser telle quelle toute la pile de la chaîne de preuve.
  - Décidé par : exécution headless
- **d5** · 2026-10-20 · agf-studio lit un vault par les scripts d'agf-method quand ils existent (links.py pour les liens inverses et l'aperçu, resolve.py, vault_git.py, catalogue.py) ; l'analyse du frontmatter ne sert qu'au rendu, et une lacune des scripts est remontée comme feedback à agf-method, pas comblée dans agf-studio.
  - Raison : Décision 6 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20) : c'est la règle que la factory s'applique à elle-même (ADR 04 de l'umbrella). Ce qu'on abandonne : la liberté d'interpréter le format du vault dans le produit.
  - Décidé par : exécution headless
- **d6** · 2026-10-20 · Le design system « Agentic Factory » est utilisé à titre exceptionnel pour agf-studio, à la place du design system de l'entreprise (Propulsion) que ck:6-developpement-frontend-angular déclare obligatoire ; l'exception répond à design#q1, que l'UX designer doit confirmer dans le design.
  - Raison : Décision 8 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20) : l'exception est actée par le product owner le 2026-10-20 ; la copie du design system est dans src-005. Ce qu'on abandonne : la conformité au design system imposé de l'entreprise.
  - Décidé par : exécution headless
- **d9** · 2026-10-20 · Le produit s'appelle agf-studio.
  - Raison : Décision 2 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20) : nom choisi après un brainstorming de noms (la lecture d'un corpus, la trame des liens, l'orientation, la lumière sur le vault) ; la forme « agf- suivi d'un mot » suit les repositories de la factory (agf-method, agf-builder, agf-tester, agf-orchestrator). Cette entrée remplace prd#d3 pour en retirer un texte entre chevrons que le contrôle de gate lit comme un texte à remplacer.
  - Alternatives écartées : agf-trame et agf-atlas, les deux autres finalistes du brainstorming.
  - Remplace : prd#d3
  - Décidé par : exécution headless
- **d13** · 2026-10-20 · agf-studio ne construit pas de harnais d'agents : il réutilise un harnais existant et n'en abstrait que le terminal pour l'utilisateur ; le choix du harnais revient à l'Architect (prd#q10).
  - Raison : Déclaration du product owner d'agf-studio [déclaré] (2026-10-20) : ne pas refaire un harnais.
  - Alternatives écartées : Construire un harnais propre à agf-studio : écarté par le product owner.
  - Décidé par : product owner d'agf-studio
- **d15** · 2026-10-20 · Le KPI north star d'agf-studio est out-001, le nombre de product owners et de business analysts actifs avec un agent chaque semaine ; l'adoption (utilisateurs actifs par semaine, rétention à 4 semaines, espaces actifs) y contribue.
  - Raison : Réponse du product owner d'agf-studio [déclaré] (2026-10-20) à prd#q8 : le succès est que les utilisateurs se retrouvent sans effort et gagnent du temps en travaillant avec la méthode dans agf-studio ; le KPI mesure directement que ce travail quitte VS Code.
  - Alternatives écartées : Le temps pour répondre à une question sur le produit, mesuré en sessions chronométrées : écarté pour l'instant, jugé insuffisant (prd#q14).
  - Décidé par : product owner d'agf-studio
- **d16** · 2026-10-20 · Le premier espace ouvert dans agf-studio est celui d'agf-studio lui-même : l'équipe travaille son propre produit dans la plateforme.
  - Raison : Réponse du product owner d'agf-studio [déclaré] (2026-10-20) à prd#q9.
  - Alternatives écartées : Un produit pilote d'une autre équipe : non retenu pour le premier espace.
  - Décidé par : product owner d'agf-studio
- **d18** · 2026-10-20 · agf-studio ne sert que des espaces agf-method : il ne lit aucun artefact BMAD, et le code hérité de BMAD-IHM qui les lit est abandonné.
  - Raison : Confirmation du product owner d'agf-studio [déclaré] (2026-10-20) à prd#q12 : la plateforme fait tourner les agents d'agf-method, elle n'a donc de sens que pour ses vaults.
  - Alternatives écartées : Garder la lecture des artefacts BMAD hérités de BMAD-IHM : écarté.
  - Décidé par : product owner d'agf-studio
- **d19** · 2026-10-20 · Le produit est réorienté : BMAD-IHM, surcouche de gouvernance pour une banque régulée, devient agf-studio, dans le même vault et le même produit ; ce qu'agf-studio est aujourd'hui est fixé par prd#d12.
  - Raison : Revue critique du PRD (2026-10-20), constat élevé : prd#d2 décrivait encore agf-studio comme une application de lecture d'un vault, en contradiction avec prd#d12. Cette décision garde ce qui reste vrai de prd#d2 (l'origine du code, le même vault) et retire la lecture seule.
  - Remplace : prd#d2
  - Décidé par : product owner d'agf-studio
- **d21** · 2026-10-20 · agf-studio tourne d'abord en local sur le poste du product owner, puis est hébergé sur AWS : le back end sur EKS et le front derrière CloudFront ; l'Architect en tire le déploiement dans l'architecture, et confirme le compte AWS visé (prd#q15).
  - Raison : Réponse du product owner d'agf-studio [déclaré] (2026-10-20) à prd#q11. Le compte AWS visé n'est pas précisé : prd#q15 le porte. Cette entrée remplace prd#d17 pour en retirer un tag d'hypothèse, relevé par la revue critique.
  - Remplace : prd#d17
  - Décidé par : product owner d'agf-studio
- **d22** · 2026-10-20 · Revue critique du PRD réorienté (lentille adversarial) : verdict passable, aucun constat critique ; les trois constats élevés et les quatre moyens sont traités avant le passage en active, le constat faible (technologies nommées dans les décisions d'hébergement et de lecture du vault) est reporté.
  - Raison : Constats élevés : contradiction entre prd#d2 et prd#d12 (corrigée par prd#d19) ; écriture des agents non cadrée (prd#q16) ; données des conversations (prd#q17). Constats moyens : exclusion de l'équipe dans out-001 (retirée) ; tag d'hypothèse dans la décision d'hébergement (retiré, porté par prd#q15) ; q10 décalée (remplacée par prd#q19) ; administration des espaces (prd#q18). Cette entrée remplace prd#d20, dont la raison citait les mauvaises questions.
  - Remplace : prd#d20
  - Décidé par : product owner d'agf-studio
- **d23** · 2026-10-20 · Passage au statut active confirmé : Aucun texte à remplacer ni étiquette `[HYPOTHÈSE]` ne reste non résolu : chacun est confirmé, ou déplacé dans `## Questions ouvertes` avec un responsable. ; L'objectif, les utilisateurs et le périmètre inclus et exclu sont renseignés, et la checklist est validée.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d25** · 2026-10-20 · Un trigramme correspond à un produit, donc à un espace et à un vault ; l'espace d'un trigramme est ouvert par son tech lead, qui génère dans GitLab les deux jetons de l'espace et les saisit dans un écran d'administration d'agf-studio, jamais dans une discussion avec un agent.
  - Raison : Réponse du product owner d'agf-studio [déclaré] (2026-10-20) à la partie « qui crée un espace » et « un espace pour un vault » de prd#q18 ; qui peut entrer dans l'espace reste ouvert (nouvelle question).
  - Décidé par : product owner d'agf-studio
- **d28** · 2026-10-20 · Entrent dans l'espace d'un trigramme les personnes qui ont l'habilitation « agf-studio » de ce trigramme : demandée dans l'outil d'habilitations de l'entreprise, elle place la personne dans le groupe de l'annuaire attaché au trigramme ; agf-studio ne tient pas sa propre liste d'utilisateurs.
  - Raison : Précision du product owner d'agf-studio [déclaré] (2026-10-20) : l'accès se fait « en fonction d'un droit », une habilitation qui alimente le groupe de l'annuaire. Cette entrée remplace prd#d27, qui affirmait à tort un seul niveau d'accès par espace alors que le tech lead administre les jetons (prd#d25) ; ce point est posé en question.
  - Remplace : prd#d27
  - Décidé par : product owner d'agf-studio
- **d30** · 2026-10-20 · Le MVP sur serveur sépare deux identités : l'utilisateur se connecte à agf-studio avec son compte GitHub d'entreprise (comptes gérés, authentifiés par le SSO de l'entreprise), et ce même accès porte sa licence Copilot pour faire tourner les agents ; les repositories sont lus et écrits par agf-studio avec deux jetons GitLab propres à l'espace, l'un en lecture et écriture sur le repository du vault, l'autre en lecture seule sur les repositories de code. Chaque conversation avec un agent travaille sur sa propre branche ; à la fin de la conversation, le bot fusionne cette branche dans la branche principale, l'agent résout les conflits, et un conflit qu'il ne sait pas résoudre bloque la fusion et est signalé à l'utilisateur dans la conversation ; chaque commit porte l'identité de l'utilisateur qui l'a demandé. La délégation GitLab par utilisateur viendra quand l'outil s'ouvrira au-delà du premier cercle.
  - Raison : Réponse du product owner d'agf-studio [déclaré] (2026-10-20) à prd#q16 : « pas parfait mais c'est un début ». Écart assumé avec la règle d'agf-method selon laquelle la fusion reste à l'équipe (agf-git ne fait jamais de merge) : une plateforme partagée doit fusionner ; à revoir après le MVP. Cette entrée remplace prd#d24, qui envoyait chaque changement en merge request relue par un humain.
  - Alternatives écartées : Une merge request fusionnée par un humain dans GitLab (prd#d24) : écartée pour le MVP, trop lourde pour des product owners et des business analysts. Forcer la fusion en cas de conflit non résolu : écarté.
  - Remplace : prd#d24
  - Décidé par : product owner d'agf-studio
- **d31** · 2026-10-20 · Pour l'analyse fine des conversations avec les agents, agf-studio garde tout leur contenu, mais les utilisateurs y sont pseudonymisés.
  - Raison : Réponse du product owner d'agf-studio [déclaré] (2026-10-20) à prd#q17. Points de vigilance : le texte des conversations peut contenir des données personnelles ou sensibles, que la pseudonymisation de l'utilisateur ne retire pas ; la branche d'une conversation et ses commits portent l'identité de l'utilisateur (prd#d30), ce qui permet de lever la pseudonymisation ; la règle d'agf-method qui interdit de journaliser le texte de l'utilisateur vise la télémétrie de la méthode, pas ce produit.
  - Alternatives écartées : Ne garder que des métadonnées (durée, agent, skill, artefacts touchés, issue) : écarté, l'analyse fine demande le contenu.
  - Décidé par : product owner d'agf-studio
- **d34** · 2026-10-20 · L'utilisateur ne discute qu'avec le super agent, qui prend la voix des autres agents de la méthode (PM, Business Analyst, Architect, UX Designer) selon la demande et exécute leurs skills ; agf-studio n'a pas de sélecteur d'agent.
  - Raison : Décision du product owner d'agf-studio [déclaré] (2026-10-20), en réponse à la question du changement d'agent dans une conversation. Écart avec la méthode, où le Supervisor n'écrit aucun artefact et oriente l'utilisateur vers l'agent qu'il choisit (agf-method/help/agents.md) : la configuration de l'espace le porte (architecture), et un feedback est donné à agf-method.
  - Alternatives écartées : Un sélecteur d'agent comme dans VS Code : écarté, c'est ce que les utilisateurs trouvent lourd. Un super agent qui passe la main à un autre agent dans la même conversation : écarté, la voix suffit.
  - Décidé par : product owner d'agf-studio
- **d35** · 2026-10-20 · La livraison reprend maintenant, avec une première feature de la tranche locale ; les dossiers de features supprimés le 2026-10-20 (cinq features, leurs stories et leurs contrats) ne sont pas restaurés, et les requirements gardent leur statut.
  - Raison : Décision du product owner d'agf-studio [déclaré] (2026-10-20) : il veut essayer une autre approche du découpage et du build de cette application, et la connaissance produit a aujourd'hui au moins un artefact de chaque type (jrn-012#d1), ce qui lève la condition posée par la décision remplacée ; la méthode elle-même demande de ne pas tout documenter avant de commencer (agf-method/help/progressive-documentation.md). Cette entrée remplace prd#d33, dont le texte citait l'identifiant d'une feature supprimée, lu comme un lien cassé par check.py.
  - Alternatives écartées : Restaurer l'ancienne feature de lecture et ses stories depuis git : écarté par le product owner.
  - Remplace : prd#d33
  - Décidé par : product owner d'agf-studio
- **d36** · 2026-10-21 · La section « Ce que le produit fait aujourd'hui » décrit désormais le code d'agf-studio lui-même (agf-studio-back, agf-studio-front, agf-studio-acceptance) ; le code de bmad-ihm n'est plus cité comme celui du produit, seulement comme son origine. [déclaré] (product owner d'agf-studio, 2026-10-21)
  - Raison : Le produit a ses trois repositories et sa première feature de lecture est presque construite (ftr-003) : décrire le produit par le code de bmad-ihm ne dit plus ce qu'il fait. Les décisions du PRD ne changent pas.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d37** · 2026-10-21 · La Vision retient l'intention d'expérience du product owner : fluide, claire et soignée, vraiment moderne parce que le produit offre une nouvelle façon de travailler, et sans l'apparence basique vue partout ; le design et l'experience portent le comment. [déclaré] (product owner d'agf-studio, 2026-10-21, src-003)
  - Raison : Déclaration écrite du product owner le 2026-10-21, déposée dans l'inbox. Il ne nomme ni ce qui est « vu partout » ni ce qui ferait la différence : c'est aux artefacts design et experience de le proposer, en hypothèses, et au product owner de trancher.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d42** · 2026-10-22 · Le trigramme « démo » de la tranche locale (prd#d41) pointe sur le vault d'agf-studio lui-même, cloné sur le poste : l'espace démo est le premier espace ouvert, celui d'agf-studio (prd#d16), et l'équipe y travaille son propre produit avec la connexion par jeton.
  - Raison : Réponse du product owner d'agf-studio [déclaré] (2026-10-22) : prd#d41 nomme un trigramme « démo » sans dire quel vault il ouvre ; prd#d16 fait du produit agf-studio le premier espace, et l'espace démo le prolonge sur le poste.
  - Alternatives écartées : Un vault de démonstration à part : non retenu.
  - Décidé par : product owner d'agf-studio
- **d43** · 2026-10-22 · La vision de l'état final d'agf-studio est consignée dans le PRD : être l'outil que tout le monde utilise, en sept thèmes (l'onglet toujours ouvert des gens du produit, le poste de travail du business analyst, la vue des techniques, un serveur MCP et un front, les agents membres visibles de l'équipe, des agents personnalisables, des agents à qui l'on confie du travail), avec l'ambition « Nous écrivons la façon dont le logiciel se fabrique demain ». Elle ne change ni les tranches (prd#d41) ni les premiers utilisateurs (prd#d14) ; les sept thèmes deviennent les opportunities opp-022 à opp-028. [déclaré] (product owner d'agf-studio, 2026-10-21, src-002)
  - Raison : Reprend prd#d38 à l'identique, sauf la citation des tranches : prd#d32 est remplacée par prd#d39, prd#d40 puis prd#d41. Raison d'origine : déclaration écrite du product owner le 2026-10-21, transmise par le coordinateur. Le septième thème (confier une feature découpée à un agent) ferait d'agf-studio le point d'entrée de la factory : il croise prd#d13 et la frontière de l'orchestrateur (ADR 04 de l'umbrella) et appelle une décision d'architecture avant toute feature [hypothèse]. Les thèmes ne sont pas dans le périmètre : ce sont des opportunities.
  - Remplace : prd#d38
  - Décidé par : PM (agf-feature, séance du product owner d'agf-studio)
- **d44** · 2026-10-22 · Le produit se livre en deux tranches : d'abord la tranche locale, sur le poste, l'équipe pour utilisateurs, où l'on lit le vault, y compris le graphe local à côté d'un artefact (req-022) et le journal des décisions (req-026), où l'on fait écrire le super agent avec relecture et « OK », où l'on suit le guide de premier usage et la progression de l'espace (ftr-004), et où l'on branche l'espace de deux façons : connexion allumée, par un jeton GitHub personnel collé pour entrer dans l'espace du trigramme « démo » dont la configuration du poste donne la liste des comptes autorisés, avec les jetons GitLab saisis, chiffrés et suivis jusqu'à leur expiration ; connexion éteinte, sans écran de connexion, avec le jeton GitHub et les deux jetons GitLab donnés par la configuration du poste, ce qui ouvre toutes les fonctionnalités, push du vault compris ; puis la tranche partagée sur serveur : connexion GitHub par le SSO de l'entreprise et habilitation par l'annuaire (prd#d28), mesure d'usage complète, graphe global, invitations. Les décisions prd#d21, prd#d25, prd#d28 à prd#d31 et les capabilities restent ; chacune dit à quelle tranche elle appartient.
  - Raison : Réponses du product owner le 2026-10-22 : le guide et la progression vont dans la tranche locale, connexion allumée ; connexion éteinte, il donne lui-même le jeton GitHub et les deux jetons GitLab, pour contourner la connexion tout en gardant toutes les fonctionnalités [déclaré].
  - Alternatives écartées : Garder le setup guidé dans la tranche partagée : écarté. Connexion éteinte sans jeton GitLab ni push (adr-025) : écarté.
  - Remplace : prd#d41
  - Décidé par : product owner d'agf-studio
- **d45** · 2026-10-31 · agf-studio est le support d'agf-method pour les profils fonctionnels : il porte à leur place git et le partage du vault, la configuration de la méthode et les connexions aux repositories et à Neurones, applique les garde-fous de la méthode sur un serveur sécurisé (contrôle de cohérence avant toute fusion, écriture des artefacts par les seuls skills, identité de l'utilisateur sur chaque commit), et leur laisse une seule chose à faire : travailler leur produit avec le super agent, relire, dire « OK ». Un profil fonctionnel ne doit jamais cloner un repository, voir les fichiers de configuration de la méthode, lire du markdown brut ni naviguer dans les fichiers, configurer les connexions GitLab ou Neurones, ni déposer des documents au hasard ; il voit toujours l'état de son produit, ce que l'agent a changé avant le « OK », et qui a changé quoi et quand. La traçabilité est un plus : le vault dans git fait foi, sans piste d'audit à part. VS Code disparaît pour ces profils comme conséquence, pas comme but ; la dimension agentique reste première.
  - Raison : Déclaration du product owner d'agf-studio [déclaré] (2026-10-31) après dix jours de construction et la revue de la maquette : le problème n'est plus « VS Code est lourd » mais « git et la méthode sont trop complexes pour un fonctionnel » ; les garde-fous renforcés côté serveur deviennent une raison d'être, pas un détail d'architecture. Remplace prd#d12, qui fondait la finalité sur la disparition de VS Code et de la configuration par poste.
  - Remplace : prd#d12
  - Décidé par : product owner d'agf-studio
- **d46** · 2026-10-31 · Les utilisateurs qui écrivent avec le super agent sont les product owners, les business analysts et les product managers ; viendront ensuite le sponsor métier et le chef de produit, en mode question seulement : ils lisent le produit et interrogent le vault par le super agent, sans rien écrire. L'Architect, l'UX Designer et les développeurs ne sont pas une cible et gardent leurs outils ; le tech lead branche l'espace sans utiliser la méthode dans agf-studio (prd#d25).
  - Raison : Réponse du product owner d'agf-studio [déclaré] (2026-10-31) : « BA / PM qui écrivent avec l'agent ; viendra ensuite sponsor métier ou chef de produit, uniquement en mode question ». Remplace prd#d14, qui limitait les utilisateurs aux product owners et business analysts.
  - Remplace : prd#d14
  - Décidé par : product owner d'agf-studio
- **d47** · 2026-10-31 · L'ordre de livraison suit la finalité (prd#d45) : d'abord le cycle complet « conversation → relecture → OK » sur la version locale, porté par ftr-011 puis ftr-002, relues contre adr-024 à adr-024 ; puis l'identité et les connexions qui ouvrent la tranche partagée (ftr-008, ftr-007) ; puis la clôture de la lecture (ftr-006, ftr-003, ftr-012, ftr-005). ftr-004 (guide), ftr-013 (accueil), ftr-010 (design), ftr-009 (Neurones) et ftr-001 (connexion partagée) attendent : aucune ne porte git ni la méthode à la place du profil fonctionnel. Les opportunities de la vision du 21 (opp-022 à opp-028) restent new ; opp-022 et opp-026 sont hors de la finalité d'aujourd'hui, opp-023 et opp-025 la prolongent, opp-028 attend la frontière avec la factory.
  - Raison : Accord du product owner d'agf-studio [déclaré] (2026-10-31) sur la proposition du PM : ce qui porte git et la méthode à la place du profil fonctionnel passe avant ce qui guide, décore ou relie ; la lecture est déjà largement livrée. Ce qu'on abandonne : livrer le guide, l'accueil et le design avant que le cycle de conversation soit complet.
  - Décidé par : product owner d'agf-studio
- **d48** · 2026-11-01 · Les explications de la section Méthode d'agf-studio viennent toujours de la méthode installée dans le vault (ses agents, ses types d'artefacts, ses statuts, ses transitions et ses gates), jamais d'un contenu générique ou écrit à la main dans le produit. Décision de ftr-011#d8, reprise ici parce qu'elle vaut pour tout le produit. Approuvé par le product owner le 2026-11-01 [déclaré].
  - Raison : Le produit documente la méthode de chaque équipe telle qu'elle est installée ; un contenu générique deviendrait faux dès que la méthode ou sa personnalisation change.
  - Décidé par : PM
- **d49** · 2026-11-01 · Une conversation avec un agent se termine par la fin de workflow de l'utilisateur (ses changements approuvés sont fusionnés) ou par son abandon explicite ; une conversation sans activité au-delà de la rétention passe à « abandonnée » ; une conversation abandonnée dont la rétention n'est pas finie se reprend depuis la liste des conversations ; la rétention est de 7 jours, valeur de configuration de la plateforme (jrn-013#d2). Décision de ftr-002#d14 [déclaré] (product owner d'agf-studio, 2026-10-21), reprise ici parce qu'elle vaut pour tout le produit. Elle concerne la reprise d'une conversation, pas la durée de conservation du contenu pour l'analyse (prd#d31), qui reste la question prd#q22. La reprise et la rétention sont livrées dans la tranche plateforme (ftr-014).
  - Raison : Le cycle de vie d'une conversation est une règle du produit entier ; il n'était écrit que dans une décision de feature.
  - Décidé par : PM
- **d50** · 2026-11-01 · Les conditions d'utilisation de GitHub Copilot ne bloquent pas le mode d'usage d'agf-studio : l'entreprise détient des licences GitHub Copilot Enterprise et une session d'agf-studio n'est qu'un autre accès à la licence de l'utilisateur qui la demande, avec son propre jeton (prd#d30). Restent du ressort de l'administration de l'organisation GitHub, hors des conditions d'utilisation : l'autorisation du CLI, des modèles et des fonctions en préversion comme le SDK Java, à prouver depuis EKS (architecture#q28). Décision de ftr-002#d35 [déclaré] (product owner d'agf-studio, 2026-10-23), reprise ici parce qu'elle vaut pour tout le produit.
  - Raison : La base de licence du produit est une règle du produit entier ; elle n'était écrite que dans une décision de feature.
  - Décidé par : PM
- **d51** · 2026-11-01 · Un espace a deux rôles : l'utilisateur de l'espace et le viewer de l'espace, et il n'y a plus de rôle de tech lead dans le produit. L'utilisateur de l'espace fait tout ce que faisaient le tech lead et les membres : il saisit, renouvelle ou supprime les deux jetons GitLab de l'espace (dans l'écran d'administration, jamais dans une discussion avec un agent), choisit et délie les repositories de code liés, suit le guide de premier usage, converse avec le super agent et approuve par « OK ». Le viewer de l'espace est en lecture seule [hypothèse] : il lit la connaissance de l'espace, la progression et le résultat des conversations ; il ne saisit pas de jeton, ne lie pas de repository, ne démarre pas de conversation qui écrit et n'appuie pas sur « OK ». « Membre de l'espace » reste le mot générique pour une personne qui a l'un ou l'autre rôle.
  - Raison : Décision du product owner d'agf-studio [déclaré] (2026-11-01) : « Pour l'instant nous utiliserons 2 rôles : utilisateur de l'espace et viewer de l'espace. Ce sera l'utilisateur ici. » en réponse à la question de savoir qui saisit les deux jetons GitLab d'un espace. Remplace prd#d29 (un seul droit, pas de droit distinct pour l'administration) ; prd#d25 (un trigramme, un espace, un vault ; jetons saisis dans un écran d'administration) et prd#d28 (l'habilitation donne l'entrée dans l'espace) restent en vigueur, la mention du tech lead de prd#d25 se lit désormais comme l'utilisateur de l'espace. Le périmètre du viewer n'est pas décidé : voir la question ouverte.
  - Remplace : prd#d29
  - Décidé par : product owner d'agf-studio
- **d52** · 2026-11-02 · [déclaré] agf-studio est destiné au navigateur sur poste de travail uniquement. Le product owner confirme explicitement : « No mobile, we don't want mobile ». Le mobile ne fait partie ni de la cible produit ni des critères de livraison ; aucune adaptation, campagne de tests ou preuve spécifique au téléphone n'est demandée. L'accessibilité, le clavier, le redimensionnement normal d'une fenêtre de bureau et les exigences fonctionnelles restent dans le périmètre. Cette clarification ne fixe aucune nouvelle largeur minimale ni matrice de navigateurs.
  - Raison : Instruction directe du product owner dans la conversation de livraison ; confirme l'exclusion déjà consignée dans src-010 et corrige les prescriptions compactes ambiguës des documents UX. Les anciennes preuves restent historiques et ne deviennent pas des obligations mobiles.
  - Décidé par : exécution headless
- **d53** · 2026-11-03 · Le MCP est reporté pour le moment [déclaré] (product owner, 2026-11-03). La réalisation continue sur le produit sans travaux MCP ; la cible est conservée pour un réexamen explicite du product owner. Cette pause est portée par ftr-022#d1 et opp-025, sans retrait définitif du besoin.
  - Raison : Instruction du product owner pendant le nettoyage et la reprise de la réalisation. Le report temporaire précise la priorité actuelle sans réécrire la vision historique.
  - Décidé par : PM
- **d54** · 2026-11-05 · [déclaré] agf-studio est un viewer posé sur agf-method et n'ajoute aucune logique propre (product owner, 2026-11-05) : « agf-studio is a viewer on top of agf-method, it should not include or add any extra logic. » Les statuts, les types, les transitions, les libellés et les règles sont ceux de la méthode installée dans le vault ; agf-studio affiche et exécute ce que cette méthode définit, par ses commandes. Tout libellé, toute explication ou toute formulation d'un type, d'un statut ou d'une transition vient des définitions, du glossaire et de l'aide de la méthode installée, lus par les commandes `agf-method`, jamais d'un dictionnaire ou d'une traduction écrits dans agf-studio. Un libellé ou une explication manquant, par exemple des libellés français voulus dans l'interface, est un feedback à agf-method (un libellé dans ses définitions), pas une couche de traduction dans le produit. Étend prd#d5 (le vault est lu par les scripts d'agf-method, une lacune est remontée) et prd#d48 (les explications de la section Méthode viennent de la méthode installée) à tout ce que le produit affiche. Tranche la décision 7 de src-013 § 5 : les valeurs de la méthode s'affichent telles quelles.
  - Raison : Précepte du product owner d'agf-studio donné en répondant à ftr-028#q1 : un produit qui réécrit les mots ou les règles de la méthode diverge dès que la méthode change ou se personnalise ; le viewer reste vrai en lisant la méthode installée.
  - Décidé par : product owner d'agf-studio
- **d55** · 2026-11-05 · [déclaré] L'ordre de livraison de prd#d47 est étendu, non remplacé (product owner, 2026-11-05) : ftr-028 (comprendre et démarrer au premier usage) vient juste après les travaux Kubernetes et ftr-015, comme première feature d'interface, avant ftr-004 (guide de mise en route, qui reste, plus tard), les suites de ftr-013 et le reste du travail d'interface. L'accueil du premier usage suit la décision 8.4.1 de src-013 (« Un accueil qui part du produit ») et précède le guide de ftr-004 [hypothèse] : le product owner a répondu « oui » à une question qui posait ensemble le respect de 8.4.1 et la précédence sur ftr-004 ; seule la précédence est lue ici, à confirmer lors de l'écriture des requirements. Le panneau d'une conversation indisponible s'adresse à un product owner seul, en mots simples, sans prérequis technique supposé.
  - Raison : Réponses du product owner du 2026-11-05 à ftr-028#q2, #q3 et #q5 (« lone PO, it has to be understandable by anyone »), après la demande de continuer vers la meilleure UI / UX une fois les travaux Kubernetes finis ; prd#d47 ne connaissait pas ftr-028.
  - Décidé par : product owner d'agf-studio

## Questions ouvertes

- **q14** · 2026-10-20 · open · Comment mesurer le gain de temps d'un product owner ou d'un business analyst qui fait évoluer son produit ou lui pose une question dans agf-studio ? Le product owner veut ce KPI, mais juge insuffisante la seule mesure du temps entre l'ouverture et l'arrivée sur l'artefact cherché [déclaré] (2026-10-20) ; la question est reportée.
  - Posée par : product owner d'agf-studio
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-12-01
- **q15** · 2026-10-20 · open · Le compte AWS qui hébergera agf-studio (EKS et CloudFront, prd#d17) est-il celui de l'entreprise, et donc soumis à ses contraintes de sécurité et à son réseau ? Le product owner ne l'a pas précisé ; c'est une [hypothèse].
  - Posée par : product owner d'agf-studio
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q22** · 2026-10-20 · open · Combien de temps les conversations gardées pour l'analyse (prd#d31) sont-elles conservées, qui peut les lire, et que disent les contraintes de l'entreprise sur les données personnelles et la sécurité pour ce stockage ? La pseudonymisation se lève en rapprochant une conversation des commits de sa branche, qui portent l'identité de l'utilisateur (prd#d30).
  - Posée par : product owner d'agf-studio
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q24** · 2026-10-31 · open · Où un document de l'équipe (compte rendu, export, note) arrive-t-il dans agf-studio, qui le range et ce qu'il devient ? Le product owner veut qu'aucun document ne soit déposé « au hasard » ; aujourd'hui le dépôt se fait dans inbox/ du vault, les fichiers joints d'une conversation (adr-007) sont mis de côté, et une piste est un dépôt dans la conversation puis une conservation hors du vault (S3) avec un résumé. À trancher avant la feature qui portera le dépôt de documents.
  - Posée par : PM
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q25** · 2026-11-01 · open · Que peut faire exactement le viewer de l'espace ? Hypothèse : il lit la connaissance de l'espace, la progression et le résultat des conversations ; il ne peut ni saisir les jetons, ni lier un repository, ni démarrer une conversation qui écrit, ni appuyer sur « OK ». Faut-il aussi lui laisser poser des questions au super agent (mode question seulement, prd#d46), et comment une personne reçoit-elle l'un ou l'autre rôle ?
  - Posée par : Analyst
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
