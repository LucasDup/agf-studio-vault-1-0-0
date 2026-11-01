# Historique : prd

Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, corrigées ou jugées utiles à tous.
Ce fichier est écrit par les scripts, jamais à la main.

## Décisions

Origine : prd · replaced · - · - · r1
- **d1** · 2026-10-20 · Revue critique du PRD en l'état draft : aucun constat critique ; le PRD tient comme base de travail, avec sept questions ouvertes non bloquantes et un tag [hypothèse].
  - Raison : Checklist du PRD parcourue puis revue critique, exécutées l'une après l'autre en exécution headless ; les écarts entre les documents de planification et le code sont portés par les questions q2, q3, q4 et q5.
  - Décidé par : exécution headless
  - Remplacée par : prd#d2

Origine : prd · replaced · - · - · r1
- **d3** · 2026-10-20 · Le produit s'appelle agf-studio.
  - Raison : Décision 2 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20) : nom choisi après un brainstorming de noms (la lecture d'un corpus, la trame des liens, l'orientation, la lumière sur le vault) ; la forme agf-<mot> suit les repositories de la factory (agf-method, agf-builder, agf-tester, agf-orchestrator).
  - Alternatives écartées : agf-trame et agf-atlas, les deux autres finalistes du brainstorming.
  - Décidé par : exécution headless
  - Remplacée par : prd#d9

Origine : prd · replaced · - · - · r1
- **d10** · 2026-10-20 · Le travail de delivery de l'ancienne direction est remis à plat : les features ftr-001 à ftr-004 et leurs stories sont dropped, leurs requirements retired, les opportunities opp-001 à opp-012 dropped ; aucun fichier n'est supprimé.
  - Raison : Décision 4 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, src-001). Ce qu'on abandonne : livrer la chaîne de preuve de BMAD-IHM.
  - Décidé par : coordinateur
  - Remplacée par : prd#d11

Origine : prd · corrected · - · - · r1
- **d11** · 2026-10-20 · Toute la livraison est retirée du vault : les dossiers des features et de leurs stories sont supprimés, ainsi que les contrats OpenAPI de la dernière feature ; les requirements ne sont plus rangés dans aucune feature et gardent leur statut ; les opportunities restent comme d'avance. La livraison reprendra une fois la connaissance produit terminée.
  - Raison : Demande du product owner d'agf-studio [déclaré] (2026-10-20) : finir la connaissance produit avant toute livraison, et supprimer les fichiers plutôt que de les passer en dropped, par exception à la règle de la méthode. La décision remplacée disait qu'aucun fichier n'était supprimé.
  - Remplace : prd#d10
  - Décidé par : product owner d'agf-studio

Origine : prd · replaced · - · - · r1
- **d7** · 2026-10-20 · La discussion avec le super agent est dans le périmètre du PRD mais hors de la première feature ; son runtime est une question ouverte pour l'Architect.
  - Raison : Décision 7 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20) : le runtime envisagé (Claude Agent SDK, Copilot SDK, proxy LiteLLM de l'entreprise) reste à trancher. Ce qu'on diffère : l'interaction directe avec les artefacts, au profit d'une première feature de lecture.
  - Décidé par : exécution headless
  - Remplacée par : prd#d12

Origine : prd · replaced · - · - · r1
- **d2** · 2026-10-20 · Le produit est réorienté : BMAD-IHM, surcouche de gouvernance pour une banque régulée, devient agf-studio, application de lecture d'un vault agf-method pour les product owners et les business analysts, dans le même vault et le même produit.
  - Raison : Décision 1 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, src-001) : le PRD est réécrit, l'ancien brief et l'ancien PRD BMAD restent cités comme documents d'origine du code, et le verdict de revue du PRD de BMAD-IHM (prd#d1) ne porte plus sur la direction du produit.
  - Remplace : prd#d1
  - Décidé par : exécution headless
  - Remplacée par : prd#d19

Origine : prd · corrected · - · - · r1
- **d17** · 2026-10-20 · agf-studio tourne d'abord en local sur le poste du product owner, puis est hébergé sur AWS : le back end sur EKS et le front derrière CloudFront ; l'Architect en tire le déploiement dans l'architecture.
  - Raison : Réponse du product owner d'agf-studio [déclaré] (2026-10-20) à prd#q11. Que le compte AWS soit celui de l'entreprise, et donc soumis à ses contraintes de sécurité et à son réseau, est une [hypothèse] que l'Architect confirme.
  - Décidé par : product owner d'agf-studio

Origine : prd · replaced · - · - · r1
- **d8** · 2026-10-20 · Revue critique du PRD d'agf-studio en l'état draft : verdict bon, aucun constat critique ni élevé ; le PRD tient comme base de travail, avec six questions ouvertes non bloquantes et trois tags [hypothèse].
  - Raison : Checklist du PRD parcourue puis revue critique, exécutées l'une après l'autre en exécution headless. Constats moyens : l'exclusion de l'édition à la main s'appuie sur un brouillon écrit pour un autre kit ; la finalité et le périmètre décrivent des affichages, à la limite du haut niveau ; l'absence de graphe et de chat dans le code ne se lit que dans les routes. Les hypothèses sur les artefacts BMAD et les rôles lecteurs sont reportées en prd#q12 et prd#q13.
  - Décidé par : exécution headless
  - Remplacée par : prd#d20

Origine : prd · corrected · - · - · r1
- **d20** · 2026-10-20 · Revue critique du PRD réorienté (lentille adversarial) : verdict passable, aucun constat critique ; les trois constats élevés et les quatre moyens sont traités avant le passage en active, le constat faible (technologies nommées dans prd#d17 et prd#d5) est reporté.
  - Raison : Constats élevés : contradiction entre prd#d2 et prd#d12 (corrigée par prd#d19) ; écriture des agents non cadrée (prd#q17) ; données des conversations (prd#q18). Constats moyens : exclusion de l'équipe dans kpi-001 (retirée) ; tag [hypothèse] dans prd#d17 (corrigé, porté par prd#q15) ; q10 décalée (remplacée par prd#q19) ; administration des espaces (prd#q16). Le verdict remplace celui de l'orientation en lecture seule.
  - Remplace : prd#d8
  - Décidé par : product owner d'agf-studio

Origine : prd · replaced · - · - · r2
- **d17** · 2026-10-20 · agf-studio tourne d'abord en local sur le poste du product owner, puis est hébergé sur AWS : le back end sur EKS et le front derrière CloudFront ; l'Architect en tire le déploiement dans l'architecture, et confirme le compte AWS visé (prd#q15).
  - Raison : Réponse du product owner d'agf-studio [déclaré] (2026-10-20) à prd#q11. Que le compte AWS soit celui de l'entreprise, et donc soumis à ses contraintes de sécurité et à son réseau, est une [hypothèse] que l'Architect confirme.
  - Décidé par : product owner d'agf-studio
  - Remplacée par : prd#d21

Origine : prd · replaced · - · - · r2
- **d20** · 2026-10-20 · Revue critique du PRD réorienté (lentille adversarial) : verdict passable, aucun constat critique ; les trois constats élevés et les quatre moyens sont traités avant le passage en active, le constat faible (technologies nommées dans prd#d17 et prd#d5) est reporté.
  - Raison : Constats élevés : contradiction entre prd#d2 et prd#d12 (corrigée par prd#d19) ; écriture des agents non cadrée (prd#q17) ; données des conversations (prd#q18). Constats moyens : exclusion de l'équipe dans kpi-001 (retirée) ; tag [hypothèse] dans prd#d17 (corrigé, porté par prd#q15) ; q10 décalée (remplacée par prd#q19) ; administration des espaces (prd#q16). Le verdict remplace celui de l'orientation en lecture seule.
  - Remplace : prd#d8
  - Décidé par : product owner d'agf-studio
  - Remplacée par : prd#d22

Origine : prd · replaced · - · - · r1
- **d26** · 2026-10-20 · Entrent dans l'espace d'un trigramme les personnes membres d'un groupe de l'annuaire de l'entreprise attaché à ce trigramme ; agf-studio ne tient pas sa propre liste d'utilisateurs.
  - Raison : Réponse du product owner d'agf-studio [déclaré] (2026-10-20) à prd#q20 : l'accès suit l'annuaire de l'entreprise, déjà tenu pour les autres outils.
  - Alternatives écartées : Une liste tenue par le tech lead dans agf-studio, une équipe GitHub tenue à la main, l'accès au repository du vault dans GitLab : non retenus.
  - Décidé par : product owner d'agf-studio
  - Remplacée par : prd#d27

Origine : prd · replaced · - · - · r1
- **d27** · 2026-10-20 · Entrent dans l'espace d'un trigramme les personnes qui ont l'habilitation « agf-studio » de ce trigramme : demandée dans l'outil d'habilitations de l'entreprise, elle place la personne dans le groupe de l'annuaire attaché au trigramme ; agf-studio ne tient pas sa propre liste d'utilisateurs et n'a qu'un niveau d'accès par espace.
  - Raison : Précision du product owner d'agf-studio [déclaré] (2026-10-20) : l'accès se fait « en fonction d'un droit », une habilitation qui alimente le groupe de l'annuaire. Cette entrée remplace prd#d26 pour dire d'où vient le groupe.
  - Alternatives écartées : Plusieurs niveaux d'accès par espace (lecture, écriture par les agents, administration), chacun lié à un droit : non retenu.
  - Remplace : prd#d26
  - Décidé par : product owner d'agf-studio
  - Remplacée par : prd#d28

Origine : prd · replaced · - · - · r1
- **d24** · 2026-10-20 · Le MVP sur serveur sépare deux identités : l'utilisateur se connecte à agf-studio avec son compte GitHub d'entreprise (comptes gérés, authentifiés par le SSO de l'entreprise), et ce même accès porte sa licence Copilot pour faire tourner les agents ; les repositories sont lus et écrits par agf-studio avec deux jetons GitLab propres à l'espace, l'un en lecture et écriture sur le repository du vault, l'autre en lecture seule sur les repositories de code ; ce qui est écrit part sur une branche de travail avec une merge request, jamais directement sur la branche principale, et nomme l'utilisateur qui l'a demandé. La délégation GitLab par utilisateur viendra quand l'outil s'ouvrira au-delà du premier cercle.
  - Raison : Choix du product owner d'agf-studio [déclaré] (2026-10-20) pour ne pas porter toute la sécurité d'une délégation par utilisateur dès le MVP : un seul secret GitLab par espace, aucun jeton utilisateur durable. Les comptes GitHub de l'entreprise sont des comptes gérés, connectés par le SSO [déclaré] (le product owner saisit son matricule sur GitHub) ; le Copilot SDK facture l'usage à l'abonnement de chaque utilisateur [document] (docs.github.com, Copilot SDK, GitHub OAuth). Ce que l'architecture doit prouver est porté par architecture#q24 et la question d'identité de l'architecture.
  - Alternatives écartées : Délégation GitLab par utilisateur dès le MVP (commits à la vraie identité, mais deux jetons par utilisateur à protéger) : reportée. Un seul compte Copilot partagé : écarté, ce serait partager une licence. MVP local sans serveur : écarté par le product owner.
  - Décidé par : product owner d'agf-studio
  - Remplacée par : prd#d30

Origine : prd · replaced · - · - · r2
- **d11** · 2026-10-20 · Toute la livraison est retirée du vault : les dossiers des features et de leurs stories sont supprimés, ainsi que les contrats OpenAPI de la dernière feature ; les requirements ne sont plus rangés dans aucune feature et gardent leur statut ; les opportunities restent inchangées. La livraison reprendra une fois la connaissance produit terminée.
  - Raison : Demande du product owner d'agf-studio [déclaré] (2026-10-20) : finir la connaissance produit avant toute livraison, et supprimer les fichiers plutôt que de les passer en dropped, par exception à la règle de la méthode. La décision remplacée disait qu'aucun fichier n'était supprimé.
  - Remplace : prd#d10
  - Décidé par : product owner d'agf-studio
  - Remplacée par : prd#d33

Origine : prd · replaced · - · - · r1
- **d33** · 2026-10-20 · La livraison reprend maintenant, avec une première feature de la tranche locale ; les dossiers supprimés (ftr-001 à ftr-005, leurs stories et leurs contrats) ne sont pas restaurés, et les requirements gardent leur statut.
  - Raison : Décision du product owner d'agf-studio [déclaré] (2026-10-20) : il veut essayer une autre approche du découpage et du build de cette application, et la connaissance produit a aujourd'hui au moins un artefact de chaque type (jrn-012#d1), ce qui lève la condition posée par prd#d11 ; la méthode elle-même demande de ne pas tout documenter avant de commencer (agf-method/help/progressive-documentation.md).
  - Alternatives écartées : Restaurer ftr-005 et ses stories depuis git : écarté par le product owner.
  - Remplace : prd#d11
  - Décidé par : product owner d'agf-studio
  - Remplacée par : prd#d35

Origine : prd · replaced · - · - · r1
- **d32** · 2026-10-20 · Le produit se livre en deux tranches : d'abord la tranche locale, un seul espace (celui d'agf-studio, prd#d16) sur le poste, sans connexion, l'équipe pour utilisateurs, où l'on lit le vault et où l'on fait écrire le super agent avec relecture et « OK » ; puis la tranche partagée sur serveur : connexion GitHub et habilitation, administration des jetons GitLab, chiffrement, mesure d'usage complète, journal des décisions, graphes, setup guidé, invitations. Les décisions prd#d21, prd#d25, prd#d28 à prd#d31 et les capabilities restent ; chacune dit à quelle tranche elle appartient.
  - Raison : Revue du MVP par le coordinateur, acceptée par le product owner d'agf-studio [déclaré] (2026-10-20) : le premier utilisateur de kpi-001 est l'équipe sur son propre vault, et la délégation GitLab par utilisateur attend déjà que l'outil s'ouvre au-delà du premier cercle (prd#d30) ; la connexion, l'habilitation et l'hébergement ne sont donc pas sur le chemin du premier utilisateur.
  - Alternatives écartées : Livrer la plateforme d'un bloc, connexion et serveur compris : écarté, trop long avant un premier utilisateur et dépendant d'équipes externes (sécurité, ABD, AWS).
  - Décidé par : product owner d'agf-studio
  - Remplacée par : prd#d39

Origine : prd · replaced · - · - · r1
- **d39** · 2026-10-22 · Le produit se livre en deux tranches : d'abord la tranche locale, un seul espace (celui d'agf-studio, prd#d16) sur le poste, sans connexion, l'équipe pour utilisateurs, où l'on lit le vault, y compris le graphe local à côté d'un artefact (req-022) et le journal des décisions (req-026), et où l'on fait écrire le super agent avec relecture et « OK » ; puis la tranche partagée sur serveur : connexion GitHub et habilitation, administration des jetons GitLab, chiffrement, mesure d'usage complète, graphe global, setup guidé, invitations. Les décisions prd#d21, prd#d25, prd#d28 à prd#d31 et les capabilities restent ; chacune dit à quelle tranche elle appartient.
  - Raison : Le graphe local et le journal des décisions ne font que lire le vault : ils ne demandent ni connexion ni serveur et prolongent les liens et l'historique que ftr-003 a construits ; la factory a besoin de travail prêt pendant que la tranche partagée attend ses décisions, et la capability sera améliorée ensuite [déclaré] (product owner d'agf-studio, 2026-10-22).
  - Alternatives écartées : Les garder dans la tranche partagée : écarté, rien de technique ne les retient et la tranche locale n'aurait plus rien à découper après ftr-002 et ftr-005. Avancer aussi le graphe global (req-023) : écarté pour l'instant, le product owner commence par le graphe local.
  - Remplace : prd#d32
  - Décidé par : product owner d'agf-studio
  - Remplacée par : prd#d40

Origine : prd · replaced · - · - · r1
- **d40** · 2026-10-22 · Le produit se livre en deux tranches : d'abord la tranche locale, sur le poste, l'équipe pour utilisateurs, où l'on lit le vault, y compris le graphe local à côté d'un artefact (req-022) et le journal des décisions (req-026), où l'on fait écrire le super agent avec relecture et « OK », et où l'on peut se connecter par un jeton GitHub personnel pour entrer dans l'espace d'un trigramme « démo » dont la configuration du poste donne la liste des comptes autorisés ; puis la tranche partagée sur serveur : connexion GitHub par le SSO de l'entreprise et habilitation par l'annuaire (prd#d28), administration des jetons GitLab, chiffrement, mesure d'usage complète, graphe global, setup guidé, invitations. Les décisions prd#d21, prd#d25, prd#d28 à prd#d31 et les capabilities restent ; chacune dit à quelle tranche elle appartient.
  - Raison : Le product owner veut une connexion légère sur le poste, avec un jeton GitHub et un trigramme de démonstration, avant la tranche partagée [déclaré] (product owner d'agf-studio, 2026-10-22). La liste de comptes de la configuration tient lieu d'habilitation pour le seul trigramme démo ; prd#d28 reste la règle de la tranche partagée.
  - Alternatives écartées : Attendre ftr-001 et la tranche partagée : écarté, la connexion se montre et s'essaie dès maintenant. La connexion GitHub OAuth d'adr-003 sur le poste : écartée, le jeton collé suffit à une démonstration sans application OAuth à enregistrer.
  - Remplace : prd#d39
  - Décidé par : product owner d'agf-studio
  - Remplacée par : prd#d41

Origine : prd · replaced · - · - · r1
- **d38** · 2026-10-21 · La vision de l'état final d'agf-studio est consignée dans le PRD : être l'outil que tout le monde utilise, en sept thèmes (l'onglet toujours ouvert des gens du produit, le poste de travail du business analyst, la vue des techniques, un serveur MCP et un front, les agents membres visibles de l'équipe, des agents personnalisables, des agents à qui l'on confie du travail), avec l'ambition « Nous écrivons la façon dont le logiciel se fabrique demain ». Elle ne change ni les tranches (prd#d32) ni les premiers utilisateurs (prd#d14) ; les sept thèmes deviennent les opportunities opp-022 à opp-028. [déclaré] (product owner d'agf-studio, 2026-10-21, src-002)
  - Raison : Déclaration écrite du product owner le 2026-10-21, transmise par le coordinateur. Le septième thème (confier une feature découpée à un agent) ferait d'agf-studio le point d'entrée de la factory : il croise prd#d13 et la frontière de l'orchestrateur (ADR 04 de l'umbrella) et appelle une décision d'architecture avant toute feature [hypothèse]. Les thèmes ne sont pas dans le périmètre : ce sont des opportunities.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
  - Remplacée par : prd#d43

Origine : prd · replaced · - · - · r1
- **d41** · 2026-10-22 · Le produit se livre en deux tranches : d'abord la tranche locale, sur le poste, l'équipe pour utilisateurs, où l'on lit le vault, y compris le graphe local à côté d'un artefact (req-022) et le journal des décisions (req-026), où l'on fait écrire le super agent avec relecture et « OK », où l'on se connecte par un jeton GitHub personnel pour entrer dans l'espace d'un trigramme « démo » dont la configuration du poste donne la liste des comptes autorisés, et où l'on saisit les jetons GitLab de cet espace, chiffrés et suivis jusqu'à leur expiration ; puis la tranche partagée sur serveur : connexion GitHub par le SSO de l'entreprise et habilitation par l'annuaire (prd#d28), mesure d'usage complète, graphe global, setup guidé, invitations. Les décisions prd#d21, prd#d25, prd#d28 à prd#d31 et les capabilities restent ; chacune dit à quelle tranche elle appartient.
  - Raison : Le product owner veut sur le poste tout le branchement de l'espace sauf le SSO, qui est la partie difficile ; la saisie des jetons GitLab est simple et entre dans la tranche locale [déclaré] (product owner d'agf-studio, 2026-10-22). La liste de comptes de la configuration tient lieu d'habilitation pour le seul trigramme démo ; prd#d28 reste la règle de la tranche partagée. Un spike de ftr-001 essaie la connexion GitHub par le SSO pour savoir s'il faut demander l'ouverture à l'équipe de l'entreprise.
  - Alternatives écartées : prd#d40, connexion légère sans les jetons GitLab : remplacée le jour même, le product owner veut les jetons. Attendre ftr-001 : écarté.
  - Remplace : prd#d40
  - Décidé par : product owner d'agf-studio
  - Remplacée par : prd#d44

Origine : prd · replaced · 2026-10-31 · product owner d'agf-studio · r1
- **d12** · 2026-10-20 · agf-studio devient la plateforme où les product owners et les business analysts travaillent avec agf-method, dimension agentique comprise dès le début : ils se connectent à un espace qui porte les agents, les skills, leur personnalisation, la connaissance produit, la livraison et les liens vers les sources externes ; VS Code disparaît pour ces deux rôles ; la discussion avec les agents n'est plus différée.
  - Raison : Déclaration du product owner d'agf-studio [déclaré] (2026-10-20) : la méthode s'utilise aujourd'hui dans VS Code, ce qui est lourd et difficile à gérer parce que chacun a sa configuration ; la plateforme doit simplifier cela. La décision remplacée mettait la discussion avec le super agent hors de la première feature.
  - Alternatives écartées : Garder agf-studio comme simple vue en lecture du vault, avec la discussion plus tard : écarté, car cela ne règle pas le problème de configuration dans VS Code.
  - Remplace : prd#d7
  - Décidé par : product owner d'agf-studio
  - Remplacée par : prd#d45

Origine : prd · replaced · 2026-10-31 · product owner d'agf-studio · r1
- **d14** · 2026-10-20 · Au départ, seuls les product owners et les business analysts sont utilisateurs d'agf-studio ; l'Architect, l'UX Designer et les développeurs ne sont pas une cible et gardent leurs outils.
  - Raison : Réponse du product owner d'agf-studio [déclaré] (2026-10-20) à prd#q13.
  - Décidé par : product owner d'agf-studio
  - Remplacée par : prd#d46

Origine : prd · replaced · 2026-11-01 · product owner d'agf-studio · r1
- **d29** · 2026-10-20 · Pour le MVP, l'administration de l'espace d'un trigramme (saisie et remplacement des jetons GitLab) n'a pas de droit distinct : toute personne qui a l'habilitation « agf-studio » du trigramme peut le faire ; un droit d'administration propre viendra après le MVP.
  - Raison : Réponse du product owner d'agf-studio [déclaré] (2026-10-20) à prd#q21 : « idem pour l'instant, on reste MVP ». Risque accepté : un membre de l'espace peut remplacer les jetons de l'espace.
  - Alternatives écartées : Une seconde habilitation réservée au tech lead : reportée après le MVP.
  - Décidé par : product owner d'agf-studio
  - Remplacée par : prd#d51

## Questions ouvertes

Origine : prd · corrected · - · - · r1
- **q1** · 2026-10-20 · open · Quel KPI de succès (north star) retenir pour BMAD-IHM ? Deux candidats viennent des sources : le cycle de préparation d'audit divisé par 5 (brief, 2026-05-10, indicateur primaire) et l'usage spontané de l'export auditeur par la Direction des Risques et de la Conformité lors d'un audit réel (PRD BMAD, 2026-10-14, « seule métrique qui prouve la valeur »). Aucune référence chiffrée du cycle actuel n'existe dans les sources : « plusieurs semaines » n'est pas une mesure.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non

Origine : prd · dropped · - · - · r2
- **q1** · 2026-10-20 · dropped · Quel KPI de succès (north star) retenir pour BMAD-IHM ? Deux candidats viennent des sources : le cycle de préparation d'audit divisé par 5 (brief, 2026-05-10, indicateur primaire) et l'usage spontané de l'export forensique par la Direction des Risques et de la Conformité lors d'un audit réel (PRD BMAD, 2026-10-14, « seule métrique qui prouve la valeur »). Aucune référence chiffrée du cycle actuel n'existe dans les sources : « plusieurs semaines » n'est pas une mesure.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question de l'ancienne direction (BMAD-IHM) : la réorientation vers agf-studio (prd#d2) la rend caduque ; un KPI de succès est reposé pour agf-studio.

Origine : prd · dropped · - · - · r1
- **q2** · 2026-10-20 · dropped · Le produit est-il mono-projet ou multi-projet aujourd'hui ? Le brief et le PRD BMAD disent mono-projet en v1 et multi-projet en v2, mais le code stocke plusieurs projets onboardés (table des projets, routes par identifiant de projet, vue « Mes projets ») sans limite visible à un seul.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question de l'ancienne direction (BMAD-IHM) sur le nombre de projets du code hérité : la réorientation vers agf-studio (prd#d2) la rend caduque.

Origine : prd · dropped · - · - · r1
- **q3** · 2026-10-20 · dropped · Un même utilisateur peut-il cumuler les rôles Lecteur et Validateur ? Le PRD BMAD (matrice des rôles) l'autorise pour les BA, PO et PM, mais le code rejette tout cumul de deux rôles ou plus et traite les quatre rôles comme strictement exclusifs.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question de l'ancienne direction (BMAD-IHM) sur le cumul des rôles Lecteur et Validateur : la réorientation vers agf-studio (prd#d2) abandonne la séparation des tâches.

Origine : prd · dropped · - · - · r1
- **q4** · 2026-10-20 · dropped · Le produit est-il « read-only » vis-à-vis du dépôt Git source ? Le PRD BMAD annonce en périmètre MVP des connecteurs read-only sans aucun connecteur d'écriture, alors que l'arbitrage du 2026-08-07 et le code autorisent un commentaire sur le commit de l'artefact (permission d'écriture de contenu accordée à l'application, limitée par un test d'architecture). La frontière à poser dans le périmètre est à confirmer.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question de l'ancienne direction (BMAD-IHM) sur l'écriture dans le repository git source : agf-studio est une vue en lecture (prd#d2), la frontière est posée dans le périmètre.

Origine : prd · dropped · - · - · r1
- **q5** · 2026-10-20 · dropped · Quel document fait foi sur l'intention produit : le brief (2026-05-10) ou le PRD BMAD (révisé jusqu'au 2026-10-14) ? Le brief n'a pas suivi les révisions du PRD : il décrit encore une Pull Request générée pour chaque demande de modification, une séparation des tâches sur deux couches, des connecteurs en lecture et écriture et trois scénarios d'acceptation, là où le PRD décrit un objet natif sans écriture Git, une couche unique et quatre scénarios.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question de l'ancienne direction (BMAD-IHM) sur le document qui fait foi entre le brief et le PRD BMAD : le cadrage d'agf-studio (2026-10-20) devient la source, et les deux documents ne restent cités que comme origine du code.

Origine : prd · dropped · - · - · r1
- **q6** · 2026-10-20 · dropped · Le produit est-il déjà utilisé par de vrais utilisateurs, et combien de projets sont onboardés ? Le README annonce « Epic 1 en cours » alors que le suivi de livraison marque les cinq epics en cours avec toutes leurs stories terminées ; aucune source ne donne de mesure d'usage, ce qui empêche de fixer une référence pour les indicateurs d'adoption.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question de l'ancienne direction (BMAD-IHM) sur l'usage réel du produit hérité : la réorientation vers agf-studio (prd#d2) la rend caduque.

Origine : prd · dropped · - · - · r1
- **q7** · 2026-10-20 · dropped · Quelle échéance pour les engagements que le code ne peut pas livrer : registre des tiers ICT, audit d'accessibilité par un tiers, pré-revue par la Direction des Risques et de la Conformité, identification du responsable sécurité pour la validation de la chaîne de preuve ? Les sources les listent comme actions du sponsor sans date.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question de l'ancienne direction (BMAD-IHM) sur les engagements réglementaires du sponsor : auditeurs et régulateurs ne sont plus une cible d'agf-studio (prd#d2).

Origine : prd · corrected · - · - · r1
- **q11** · 2026-10-20 · open · agf-studio doit-il tourner dans le réseau de la banque, ou peut-il être hébergé hors de ce réseau ? Le cadrage ne le dit pas, et la réponse décide de ce que le socle technique peut garder (accès aux repositories, runtime de l'agent).
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non

Origine : prd · answered · - · - · r1
- **q13** · 2026-10-20 · answered · L'UX Designer, l'Architect et le PM lisent-ils agf-studio comme les product owners et les business analysts, ou ont-ils des besoins de lecture propres ? Le PRD les place parmi les lecteurs par déduction [hypothèse] : le cadrage ne cible que les product owners et les business analysts.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - Réponse : prd#d14
  - Texte de la réponse : Au départ, seuls les product owners et les business analysts sont utilisateurs d'agf-studio ; l'Architect, l'UX Designer et les développeurs ne sont pas une cible et gardent leurs outils.

Origine : prd · answered · - · - · r1
- **q8** · 2026-10-20 · answered · Quel KPI de succès (north star) retenir pour agf-studio ? Aucune source ne donne de résultat à mesurer ni de référence : le cadrage décrit ce que l'application montre, pas le changement attendu chez un product owner ou un business analyst (par exemple le temps pour retrouver pourquoi un artefact dit ce qu'il dit).
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - Réponse : prd#d15
  - Texte de la réponse : Le KPI north star d'agf-studio est kpi-001, le nombre de product owners et de business analysts actifs avec un agent chaque semaine ; l'adoption (utilisateurs actifs par semaine, rétention à 4 semaines, espaces actifs) y contribue.

Origine : prd · answered · - · - · r1
- **q9** · 2026-10-20 · answered · Quels vaults agf-studio ouvre-t-il en premier ? Le vault d'agf-studio lui-même est le premier, mais c'est une déduction [hypothèse] : le cadrage ne nomme pas d'autre vault ni de produit pilote.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - Réponse : prd#d16
  - Texte de la réponse : Le premier espace ouvert dans agf-studio est celui d'agf-studio lui-même : l'équipe travaille son propre produit dans la plateforme.

Origine : prd · answered · - · - · r2
- **q11** · 2026-10-20 · answered · agf-studio doit-il tourner dans le réseau de l'entreprise, ou peut-il être hébergé hors de ce réseau ? Le cadrage ne le dit pas [hypothèse], et la réponse décide de ce que le socle technique peut garder (accès aux repositories, runtime de l'agent).
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - Réponse : prd#d17
  - Texte de la réponse : agf-studio tourne d'abord en local sur le poste du product owner, puis est hébergé sur AWS : le back end sur EKS et le front derrière CloudFront ; l'Architect en tire le déploiement dans l'architecture.

Origine : prd · answered · - · - · r1
- **q12** · 2026-10-20 · answered · agf-studio ne lit-il vraiment que des vaults agf-method, sans artefacts BMAD ? Le PRD l'écrit comme une déduction [hypothèse] du cadrage, qui parle d'artefacts de product knowledge et de product delivery sans dire que ceux de BMAD sont écartés.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - Réponse : prd#d18
  - Texte de la réponse : agf-studio ne sert que des espaces agf-method : il ne lit aucun artefact BMAD, et le code hérité de BMAD-IHM qui les lit est abandonné.

Origine : prd · dropped · - · - · r1
- **q10** · 2026-10-20 · dropped · Quel runtime pour la discussion avec le super agent : Claude Agent SDK, Copilot SDK ou proxy LiteLLM de l'entreprise ? Le cadrage (décision 7) laisse le choix à l'Architect, qui le consigne en décision d'architecture.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - Raison : Décalée par rapport à prd#d13 (revue critique, 2026-10-20) : elle proposait des SDK et un proxy et ne visait que le super agent ; remplacée par une question sur le harnais existant à réutiliser pour tous les agents.

Origine : prd · dropped · - · - · r1
- **q19** · 2026-10-20 · dropped · Quel harnais d'agents existant agf-studio réutilise-t-il pour faire tourner tous les agents de la méthode, en n'en abstrayant que le terminal (prd#d13) ? Les skills de la méthode ne tournent aujourd'hui que dans Claude Code ou Copilot (agf-method/help/agents.md), et le choix dépend des modèles joignables depuis l'hébergement (prd#d17).
  - Posée par : revue critique
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Raison : Doublon : le choix du harnais existant à réutiliser est une question d'architecture, portée par architecture#q24 avec la piste du Copilot SDK.

Origine : prd · answered · - · - · r1
- **q18** · 2026-10-20 · answered · Qui crée un espace et y donne accès, et un espace correspond-il toujours à un seul vault ? Aucun rôle d'administration n'est listé parmi les utilisateurs.
  - Posée par : revue critique
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Réponse : prd#d25
  - Texte de la réponse : Un trigramme correspond à un produit, donc à un espace et à un vault ; l'espace d'un trigramme est ouvert par son tech lead, qui génère dans GitLab les deux jetons de l'espace et les saisit dans un écran d'administration d'agf-studio, jamais dans une discussion avec un agent.

Origine : prd · answered · - · - · r1
- **q20** · 2026-10-20 · answered · Parmi les personnes connectées avec leur compte GitHub d'entreprise, qui peut entrer dans l'espace d'un trigramme : une liste tenue par son tech lead, un groupe de l'annuaire, une équipe GitHub, ou l'accès au repository du vault dans GitLab ?
  - Posée par : product owner d'agf-studio
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Réponse : prd#d26
  - Texte de la réponse : Entrent dans l'espace d'un trigramme les personnes membres d'un groupe de l'annuaire de l'entreprise attaché à ce trigramme ; agf-studio ne tient pas sa propre liste d'utilisateurs.

Origine : prd · answered · - · - · r1
- **q21** · 2026-10-20 · answered · Comment agf-studio reconnaît-il le tech lead qui administre l'espace d'un trigramme (saisie et remplacement des jetons GitLab, prd#d25) : une seconde habilitation, un autre groupe de l'annuaire, ou autre chose ?
  - Posée par : product owner d'agf-studio
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Réponse : prd#d29
  - Texte de la réponse : Pour le MVP, l'administration de l'espace d'un trigramme (saisie et remplacement des jetons GitLab) n'a pas de droit distinct : toute personne qui a l'habilitation « agf-studio » du trigramme peut le faire ; un droit d'administration propre viendra après le MVP.

Origine : prd · answered · - · - · r1
- **q16** · 2026-10-20 · answered · Comment est encadré ce que les agents écrivent dans un espace : qui valide ce qu'un agent a écrit, comment c'est enregistré dans git (agf-git ne fait jamais de push ni de merge), et que se passe-t-il quand deux utilisateurs du même espace font écrire les agents en même temps ?
  - Posée par : revue critique
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Réponse : prd#d30
  - Texte de la réponse : Le MVP sur serveur sépare deux identités : l'utilisateur se connecte à agf-studio avec son compte GitHub d'entreprise (comptes gérés, authentifiés par le SSO de l'entreprise), et ce même accès porte sa licence Copilot pour faire tourner les agents ; les repositories sont lus et écrits par agf-studio avec deux jetons GitLab propres à l'espace, l'un en lecture et écriture sur le repository du vault, l'autre en lecture seule sur les repositories de code. Chaque conversation avec un agent travaille sur sa propre branche ; à la fin de la conversation, le bot fusionne cette branche dans la branche principale, l'agent résout les conflits, et un conflit qu'il ne sait pas résoudre bloque la fusion et est signalé à l'utilisateur dans la conversation ; chaque commit porte l'identité de l'utilisateur qui l'a demandé. La délégation GitLab par utilisateur viendra quand l'outil s'ouvrira au-delà du premier cercle.

Origine : prd · answered · - · - · r1
- **q17** · 2026-10-20 · answered · Que garde-t-on des conversations avec les agents pour l'analyse fine : leur contenu, ou seulement des métadonnées (durée, agent, skill, issue), et les utilisateurs sont-ils pseudonymisés ? La méthode ne journalise jamais le texte de l'utilisateur ni le contenu des documents, et suivre des utilisateurs nommés touche aux données personnelles.
  - Posée par : revue critique
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Réponse : prd#d31
  - Texte de la réponse : Pour l'analyse fine des conversations avec les agents, agf-studio garde tout leur contenu, mais les utilisateurs y sont pseudonymisés.

Origine : prd · answered · - · - · r1
- **q23** · 2026-10-20 · answered · Quelle cible chiffrée et quelle date pour kpi-001 ? La tranche locale vise l'équipe d'agf-studio au complet chaque semaine, la tranche partagée un premier trigramme pilote [hypothèse] ; sans cible ni date, rien ne dit quand le MVP a réussi.
  - Posée par : coordinateur
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Réponse : kpi-001#d1
  - Texte de la réponse : La cible de kpi-001 est fixée : tranche locale, chaque membre de l'équipe d'agf-studio actif avec le super agent chaque semaine pendant quatre semaines consécutives, comptées à partir de la première semaine entière qui suit le passage de ftr-002 à done ; tranche partagée, un trigramme pilote actif chaque semaine, sa date fixée au démarrage de la tranche partagée. La période est confirmée : semaine calendaire, du lundi au dimanche, fuseau Europe/Paris. Le responsable des données est confirmé : le product owner d'agf-studio. [déclaré] (product owner d'agf-studio, 2026-10-21)
