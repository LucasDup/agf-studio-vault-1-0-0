# Historique : experience

Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, corrigées ou jugées utiles à tous.
Ce fichier est écrit par les scripts, jamais à la main.

## Décisions

Origine : experience · replaced · - · - · r1
- **d1** · 2026-10-20 · L'experience est réécrite pour agf-studio le 2026-10-20 : elle décrit une application de lecture d'un vault agf-method (dix écrans dont la discussion, plus tard), à la place des écrans, des états et de l'accessibilité de BMAD-IHM. Décision de la demande de réécriture, [déclaré].
  - Raison : Cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, src-001), réorientation prd#d2, et exception au design system de l'entreprise design#d1. Ce qu'on abandonne : les écrans par rôle, la validation, l'export forensique, les demandes de modification et l'onboarding. Les lignes sc-001 à sc-017, st1 à st42 et les identifiants de test de l'ancienne direction ne sont pas repris ; la numérotation sc-001…, st1… recommence pour les écrans d'agf-studio, qu'aucun ticket ne cite encore.
  - Décidé par : exécution headless
  - Remplacée par : experience#d14

Origine : experience · replaced · - · - · r1
- **d4** · 2026-10-20 · sc-010 est la conversation avec le super agent seul, dont la réponse s'affiche au fil de l'eau ; « Inviter un membre », `sc-015#st1` et la progression suivent prd#d34, prd#d32 et cap-administration#d6 ; les écrans sc-011 à sc-013, sc-016 pour plusieurs membres et les graphes sont de la tranche partagée.
  - Raison : Décisions du product owner d'agf-studio [déclaré] (2026-10-20) : un seul agent (prd#d34), deux tranches (prd#d32), progression simplifiée (cap-administration#d6) ; affichage au fil de l'eau : adr-021.
  - Décidé par : product owner d'agf-studio
  - Remplacée par : experience#d16

Origine : experience · replaced · 2026-10-23 · UX Designer · r1
- **d9** · 2026-10-21 · Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : la liste des artefacts est plate, une ligne par artefact avec son type, son titre, son ID, sa pastille de statut et le chemin de son fichier source, dans l'ordre que le back end donne, type puis titre ; elle n'est ni regroupée ni triable, et n'a pas de recherche ; elle ne se restreint à un statut que par le choix fait dans l'aperçu `[observé]` (agf-studio-front:src/app/artifacts/artifact-list.component.html ; agf-studio-front:src/app/artifacts/artifact-list.service.ts ; agf-studio-front:src/app/artifacts/vault-page.component.ts)
  - Raison : Réponse à experience#q16 : req-015 classe par type puis par titre sans tri, filtre ni recherche, et le cadrage parlait d'une liste par type et par statut ; le build a livré une liste plate
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
  - Remplacée par : experience#d18

Origine : experience · replaced · 2026-10-29 · product owner d’agf-studio · r1
- **d18** · 2026-10-23 · La liste des artefacts (sc-003) est groupée par type, un groupe repliable par type (design#cp30) : à l'ouverture de l'aperçu tous les groupes sont repliés, chacun montre son type et son nombre d'artefacts, et un clic, Entrée ou Espace sur son en-tête l'ouvre ou le replie ; les lignes d'un groupe gardent l'ordre du back end, par titre, avec le type, le titre, l'ID, la pastille de statut et le chemin du fichier source ; quand un statut est choisi dans l'aperçu, la liste ne montre que les groupes qui ont des artefacts de ce statut, ouverts ; une phrase donne le nombre d'artefacts listés (« 308 artefacts ») au-dessus des groupes ; la liste reste sans tri ni recherche `[hypothèse]` (design#d12).
  - Raison : experience#d9 fixait la liste plate parce que la construction de ftr-003 l'avait livrée ainsi, sans en faire un choix de conception ; le 2026-10-23 le product owner juge l'interface « horrible » (src-009) et l'audit mesure 308 lignes sur 21 934 px à 1440 px, sans titre de section, la page la plus longue du produit. Les groupes ne changent ni req-015 (lister par type, titre et statut) ni req-016 (ouvrir un artefact depuis la liste). Ce qui renverserait la décision : le product owner veut la liste plate et complète, ou une recherche et un tri à la place des groupes, ou des essais d'usage montrent qu'on retrouve moins vite un artefact replié.
  - Alternatives écartées : Garder la liste plate : écarté, 22 000 px sans repère. Paginer : écarté, un artefact est retrouvé par son type plus facilement que par une page, et le design n'a pas de pagination (design#q15). Ajouter une recherche : hors périmètre de req-015.
  - Remplace : experience#d9
  - Décidé par : UX Designer
  - Remplacée par : experience#d19

Origine : experience · replaced · 2026-10-29 · product owner d’agf-studio · r1
- **d11** · 2026-10-21 · Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : dans l'aperçu du vault, le statut se choisit par une rangée de boutons, un par statut présent dans le vault, dans l'ordre d'apparition ; le bouton choisi est marqué comme pressé, un nouveau clic sur lui lève le choix, et la liste des artefacts du statut s'affiche sous l'aperçu à la place de la liste entière `[observé]` (agf-studio-front:src/app/artifacts/vault-overview.component.html, groupe « Lister les artefacts d'un statut » ; agf-studio-front:src/app/artifacts/vault-overview.component.ts, `toggle` ; agf-studio-front:src/app/artifacts/vault-page.component.ts)
  - Raison : Réponse à experience#q27 : req-030#ac2 dit que l'utilisateur choisit un statut sans dire le geste ; le build a livré des boutons à bascule
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
  - Remplacée par : experience#d20

Origine : experience · replaced · 2026-10-29 · product owner d’agf-studio · r1
- **d8** · 2026-10-21 · Pour le premier écran de conversation (sty-020), sc-010 est une page entière provisoire (sc-010 en mode page entière) ; le panneau à côté de l'artefact arrive avec sty-027 `[déclaré]` (product owner d'agf-studio, 2026-10-21)
  - Raison : Réponse à la question sty-020#q1 adressée à l'UX Designer : le premier écran de conversation est-il une page entière provisoire ou le panneau ?
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
  - Remplacée par : experience#d21

Origine : experience · corrected · 2026-10-29 · UX Designer · r1
- **d19** · 2026-10-29 · [déclaré] La navigation de l’espace est un arbre à gauche avec trois sections : Méthode (équipe des agents, artefacts et cycles de vie expliqués de manière interactive, personnalisation), Product Knowledge et Product Delivery. Les artefacts du produit se retrouvent dans cet arbre et par une recherche sur leur titre ou leur ID, même partiel ; le contenu des documents n’est pas recherché. Un lien d’artefact du chat, l’arbre et un résultat de recherche ouvrent le même panneau central : sélectionner l’onglet existant ou en ouvrir un sans doublon, et rouvrir le panneau s’il est masqué. La liste sous l’aperçu n’est plus l’entrée de navigation de la cible.
  - Raison : Choix du product owner dans la séance du 2026-10-29 : les artefacts dispersés en bas de l’accueil rendent la méthode difficile à comprendre ; la recherche est limitée au titre et à l’ID. Le détail de la hiérarchie de l’arbre et des pages Méthode reste à préciser.
  - Remplace : experience#d18
  - Décidé par : product owner d’agf-studio

Origine : experience · corrected · 2026-10-29 · UX Designer · r1
- **d21** · 2026-10-29 · [déclaré] L’espace de travail comporte l’arbre à gauche, les artefacts dans des onglets au centre et le chat à droite. Le panneau artefact et le chat se masquent puis se rouvrent à la demande ; le panneau restant récupère l’espace. Masquer conserve les onglets, leurs positions de lecture, la conversation, sa position et le brouillon du message ; cela n’abandonne pas la conversation et n’interrompt pas l’agent. Le contexte de travail du chat reste explicite et stable pendant la consultation d’autres artefacts ; le changer demande une action explicite. Les références cliquables du chat ouvrent l’artefact au centre. Le product owner demande un accès de réouverture du chat en bas à droite ; le bouton flottant restaurant le même panneau est la proposition UX, dont les états de notification restent à préciser.
  - Raison : Le product owner décrit la confusion dans VS Code entre arbre, mauvais fichier ouvert et chat. Il retient une disposition flexible à trois zones, approuve les onglets sans doublon et la séparation entre artefact consulté et sujet du chat, puis demande de rouvrir les panneaux par les liens, l’arbre, la recherche et un accès de chat en bas à droite.
  - Remplace : experience#d8
  - Décidé par : product owner d’agf-studio

Origine : experience · replaced · 2026-10-29 · UX designer, délégation du product owner · r1
- **d24** · 2026-10-29 · [déclaré] Mission 01 : ftr-012 livre seulement la navigation sur les API existantes ; ftr-011 conserve la cible conversationnelle. Navigation commune : Aperçu, Tous les artefacts, Repositories liés, Journal des décisions, historique depuis la lecture. Le filtre reste sous les comptes au centre. La mémoire de navigation est limitée au seul espace ouvert ; changement d'espace ou rechargement la réinitialisent hors cible explicite de l'adresse.
  - Raison : Choix réversibles délégués ; préserver les accès actuels et isoler les espaces sans dépendre de la conversation.
  - Décidé par : UX et produit, délégation du product owner
  - Remplacée par : experience#d26

Origine : experience · replaced · 2026-11-02 · exécution headless · r1
- **d28** · 2026-10-29 · [déclaré] Les liens sortants et entrants et le graphe local de sc-005 rejoignent la navigation gauche existante, dans « Liens de cet artefact », repliable, identifié par le titre et la clé de l’artefact courant. Les listes précèdent le graphe. Arbre, recherche, Méthode, Product Knowledge et Product Delivery restent accessibles ; aucune quatrième colonne ni panneau de liens à droite. Changer d’onglet actualise ce contexte sans changer celui de la conversation ; masquer la lecture conserve sa dernière cible, et un espace sans artefact courant ne montre pas les liens d’un autre artefact. Sur grand écran, le corps bénéficie de toute la largeur ainsi libérée. À 700 px et moins, la commande de navigation existante montre la navigation gauche et son contexte ; sélectionner un artefact revient au lecteur. Navigation et lecture restent toutes deux accessibles par cette commande, avec focus utilisable. Entre 701 et 800 px, la navigation reste présente et le lecteur garde ses espacements compacts. Cette adaptation ne vaut que pour la composition lecture/navigation demandée : elle remplace ici l’ancienne exclusion sous 1280 px, sans promettre une refonte mobile générale. Historique et Journal des décisions se trouvent tous deux après le corps Markdown complet dans la lecture de l’artefact ; le journal est fermé par défaut, avec les états vide, indisponible et Réessayer distincts. Son ouverture et la position du lecteur se conservent lors du masquage/restauration ; une ancre explicite du corps garde sa priorité. Les entrées courantes, historiques et les questions ouvertes restent accessibles, filtrées par l’origine exacte de l’artefact. Le texte long et les métadonnées du journal se replient sans troncature ni débordement du lecteur. Aucun regroupement Git/méthode n’est implicitement adopté par ce placement.
  - Raison : F2 corrigé dans les règles courantes ; experience#d6 est conservée comme décision historique, sa restriction de largeur est dépassée pour cette seule composition. Report34 a depuis conclu PASS borné sur 5849729 pour footer/journal/table ; la future navigation gauche et le nouveau remplissage restent à implémenter par frontend38.
  - Décidé par : UX designer, correction auteur de mission 36
  - Remplacée par : experience#d31

Origine : experience · replaced · 2026-11-03 · UX designer, réconciliation des demandes du product owner · r1
- **d31** · 2026-11-02 · [déclaré] Les liens sortants et entrants et le graphe local de sc-005 restent dans la navigation gauche existante, dans « Liens de cet artefact », repliable et identifié par le titre et la clé de l’artefact courant. Le graphe interactif précède son complément de liens textuels accessibles, conformément à experience#d30 et sc-005#d4. Arbre, recherche, Méthode, Product Knowledge et Product Delivery restent accessibles ; aucune quatrième colonne ni panneau de liens à droite. Changer d’onglet actualise ce contexte sans changer celui de la conversation ; masquer la lecture conserve sa dernière cible, et un espace sans artefact courant ne montre pas les liens d’un autre artefact. Le corps bénéficie de la largeur ainsi libérée. La cible est le navigateur sur poste de travail uniquement (prd#d52) : les prescriptions spécifiques de navigation à 700 px et moins ne sont plus des obligations produit ni des critères de livraison. Le redimensionnement d’une fenêtre de bureau, l’accès aux commandes, le clavier et le focus restent dans le périmètre, sans nouvelle largeur minimale. Historique et Journal des décisions restent après le corps Markdown complet de l’artefact ; le journal est fermé par défaut, avec les états vide, indisponible et Réessayer distincts. Son ouverture et la position du lecteur se conservent lors du masquage/restauration ; une ancre explicite du corps garde sa priorité. Les entrées courantes, historiques et les questions ouvertes restent accessibles, filtrées par l’origine exacte de l’artefact. Le texte long et les métadonnées se replient sans troncature ni débordement. Aucun regroupement Git/méthode n’est implicitement adopté.
  - Raison : Confirmation directe du product owner : « No mobile, we don't want mobile » (prd#d52), déjà documentée par src-010. La décision remplacée est conservée dans l’historique ; les autres comportements de navigation, de lecture et d’accessibilité sont maintenus.
  - Remplace : experience#d28
  - Décidé par : exécution headless
  - Remplacée par : experience#d32

Origine : experience · replaced · 2026-11-03 · UX designer, réconciliation des demandes du product owner · r1
- **d29** · 2026-10-29 · Mission 44 : navigation par dossiers sourcePath sans type synthétique, cinq living à la racine avec leur casse, clé redondante masquée et commandes attachées aux onglets selon design. La conversation locale signale sa durée limitée au serveur et distingue redémarrage de simple masquage/reconnexion ; fichiers et Git restent sur disque. Aucun nouvel écran de récupération ; chronologie unifiée non adoptée.
  - Raison : [déclaré] Choix utilisateur local sans persistance et direction UI ; état des implémentations non évalué ici.
  - Décidé par : UX designer, auteur mission 44
  - Remplacée par : experience#d33

## Questions ouvertes

Origine : experience · corrected · - · - · r1
- **q7** · 2026-10-20 · open · Le guide du rôle contient des consignes qui ne correspondent plus aux écrans ni au PRD : il demande à l'Admin d'utiliser « Ajouter un projet » (le bouton s'appelle « Onboarder un nouveau projet »), dit qu'une demande de modification « génère automatiquement une PR Git » (le produit n'écrit rien dans le dépôt, q4 du PRD), renvoie à une section « Changements appliqués sur ce projet » (le cockpit affiche « Changements appliqués » avec un texte provisoire) et à des ordres de dashboard à vérifier (bmad-ihm:frontend/src/app/shared/components/role-guide-panel/role-guide-panel.component.ts). Qui met à jour ce contenu et d'après quelle source ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non

Origine : experience · corrected · - · - · r1
- **q11** · 2026-10-20 · open · Plusieurs libellés de l'interface s'écartent du product glossary ou de la spécification UX : « Administrateur » (pastille de rôle) pour Admin, « Ségrégation des Devoirs » pour séparation des tâches, « four-eyes » pour validation à quatre yeux, « Change proposal » et « Changements en cours » pour demande de modification, et des boutons « OK », « Confirmer » et « Soumettre » que la spécification proscrit au profit de l'action précise. Le message de succès de l'approbation n'a pas non plus la forme de la spécification (« entrée tracée journal » au lieu de « dans le journal »). Quels libellés l'équipe veut-elle retenir ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non

Origine : experience · corrected · - · - · r1
- **q10** · 2026-10-20 · open · Les identifiants de test de ce document sont à ajouter dans le code : une seule balise data-testid existe aujourd'hui, export-forensic-button, sur le bouton d'export de la liste des artefacts (bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.html), et son nom ne suit pas la forme <écran>-<élément>. Garde-t-on ce nom tel quel, puisqu'un test peut déjà le cibler, et qui ajoute les autres au fil des tickets ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non

Origine : experience · dropped · - · - · r1
- **q1** · 2026-10-20 · dropped · L'écran « À propos » (route /about, qui détaille la résidence des données, la conformité et la mention juridique des approbations) n'est atteint par aucun lien de l'interface ni par aucune journey : comment l'utilisateur y accède-t-il, et à qui s'adresse-t-il ? Rien dans les templates ne pointe vers cette route (bmad-ihm:frontend/src/app/app.routes.ts, bmad-ihm:frontend/src/app/app.component.html).
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : L'écran « À propos » (résidence des données, conformité, mention juridique des approbations) appartient à la chaîne de preuve de BMAD-IHM, hors périmètre d'agf-studio (prd#d2) ; l'experience ne le reprend pas.

Origine : experience · dropped · - · - · r1
- **q2** · 2026-10-20 · dropped · Quelles journeys passent par les écrans Mes projets (Lecteur), Détail d'un projet en administration (rotation des credentials Git), Journal système et Guide du rôle ? Aucune journey ne les atteint aujourd'hui : faut-il écrire une journey pour le Lecteur et pour l'exploitation par l'Admin, ou ces écrans sont-ils des surfaces d'appui ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Les écrans Mes projets, Détail d'un projet en administration, Journal système et Guide du rôle sont ceux des rôles de l'ancienne direction ; ils ne font plus partie d'agf-studio (prd#d2) et les journeys jrn-001 à jrn-006 sont retired. Les quatre journeys d'agf-studio (jrn-007 à jrn-010) atteignent les écrans sc-001 à sc-009.

Origine : experience · dropped · - · - · r1
- **q3** · 2026-10-20 · dropped · L'équipe confirme-t-elle WCAG 2.1 niveau AA et RGAA 4 comme niveau d'accessibilité visé ? Seule la spécification UX (2026-05-10) le pose ; les contraintes d'entreprise ne disent rien de l'accessibilité (non documenté) et aucun audit par un tiers n'a eu lieu. Une fois confirmé, ce niveau est à enregistrer comme décision.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Question reprise par cap-nfr#q4, qui demande la norme d'accessibilité d'agf-studio au product owner ; le niveau WCAG 2.1 AA et RGAA 4 venait de la spécification UX de BMAD-IHM, qui n'est plus la source de l'experience.

Origine : experience · dropped · - · - · r1
- **q4** · 2026-10-20 · dropped · Les raccourcis clavier (? pour la liste, g puis d, g puis l, j et k, c pour commenter) et les liens d'évitement (« Aller au contenu principal », « Aller à l'audit trail ») prévus par la spécification UX sont absents du code (aucun gestionnaire de touche global ni lien d'évitement dans bmad-ihm:frontend/src/app). Restent-ils voulus pour le produit ? Le constat 10 de l'audit préliminaire du 2026-09-07 signale aussi l'absence de lien d'évitement.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Les raccourcis clavier et les liens d'évitement venaient de la spécification UX de BMAD-IHM ; aucune source d'agf-studio ne les demande. Si le product owner les veut, une nouvelle question les posera.

Origine : experience · dropped · - · - · r1
- **q5** · 2026-10-20 · dropped · Que voit l'utilisateur quand sa session approche de l'expiration ? La spécification UX prévoit une alerte 5 minutes avant, avec une option « Prolonger » ; le code renvoie simplement à la connexion sur une réponse 401 (bmad-ihm:frontend/src/app/core/auth/auth.interceptor.ts). Une saisie en cours (commentaire, motif) est-elle perdue dans ce cas ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : L'expiration de session suppose une connexion par l'annuaire de l'entreprise, que l'ancienne direction exigeait ; agf-studio ne sait pas encore s'il exige une connexion (cap-acces#q4).

Origine : experience · dropped · - · - · r1
- **q6** · 2026-10-20 · dropped · Le mode dégradé (Ping Identity indisponible) doit-il désactiver les actions qui modifient (Approuver, Rejeter, Commenter, Exporter, Onboarder, Demander modification) ? Le bandeau annonce « mode lecture seule actif » et une directive existe pour désactiver ces boutons (bmad-ihm:frontend/src/app/shared/a11y/disable-in-degraded-mode.directive.ts), mais aucun template ne l'emploie : les boutons restent actifs. Ce comportement est à confirmer, puis à décrire par un requirement de cap-acces.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Le mode dégradé concernait l'indisponibilité de l'annuaire et la désactivation des actions de validation, de rejet et d'export, qui n'existent plus dans agf-studio, vue en lecture (prd#d2).

Origine : experience · dropped · - · - · r2
- **q7** · 2026-10-20 · dropped · Le guide du rôle contient des consignes qui ne correspondent plus aux écrans ni au PRD : il demande à l'Admin d'utiliser « Ajouter un projet » (le bouton s'appelle « Onboarder un nouveau projet »), dit qu'une demande de modification « génère automatiquement une PR Git » (le produit n'écrit rien dans le dépôt, q4 du PRD) et renvoie à une section « Changements appliqués sur ce projet » (le cockpit affiche « Changements appliqués » avec un texte provisoire) (bmad-ihm:frontend/src/app/shared/components/role-guide-panel/role-guide-panel.component.ts). Qui met à jour ce contenu et d'après quelle source ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Le guide du rôle est un écran de l'ancienne direction, lié aux quatre rôles applicatifs retirés (cap-acces, d1) ; l'experience ne le reprend pas.

Origine : experience · dropped · - · - · r1
- **q8** · 2026-10-20 · dropped · La table des matières à gauche de l'artefact et la disposition en trois zones prévues par la spécification UX (table des matières, contenu, historique) sont-elles toujours voulues ? Le code n'a que deux zones, contenu et historique, et la cible de la table des matières (tiroir sous 1366 px) n'existe pas (bmad-ihm:frontend/src/app/shared/components/app-shell/app-shell.component.html).
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : La table des matières et la disposition en trois zones venaient de la spécification UX de BMAD-IHM et du shell de l'artefact du code hérité ; la page d'un artefact d'agf-studio se compose de sc-004 et de son panneau latéral sc-005, sans table des matières demandée par une source.

Origine : experience · dropped · - · - · r1
- **q9** · 2026-10-20 · dropped · Le bloc « Changements appliqués » du Cockpit forensique affiche « Aucun changement à afficher pour le moment (Epic 5) » : ce texte provisoire, qui cite un epic du suivi de livraison, est visible de l'Auditeur alors que le suivi de livraison marque l'epic terminé (bmad-ihm:frontend/src/app/features/dashboard/auditor-dashboard/auditor-dashboard.component.html). Le bloc doit-il lister les demandes de modification terminées, comme la spécification UX le prévoit, ou être retiré ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Le bloc « Changements appliqués » du Cockpit forensique appartient à l'écran de l'auditeur et aux demandes de modification, retirés d'agf-studio (prd#d2).

Origine : experience · dropped · - · - · r2
- **q10** · 2026-10-20 · dropped · Les identifiants de test de ce document sont à ajouter dans le code : une seule balise data-testid existe aujourd'hui, export-forensic-button, sur le bouton d'export de la liste des artefacts (bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.html), et son nom ne suit pas la forme écran puis élément. Garde-t-on ce nom tel quel, puisqu'un test peut déjà le cibler, et qui ajoute les autres au fil des tickets ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : La seule balise data-testid du code hérité, export-forensic-button, est celle de l'export forensique, retiré d'agf-studio ; les identifiants de test d'agf-studio sont écrits dans le tableau « Identifiants de test » pour ses écrans sc-001 à sc-009.

Origine : experience · dropped · - · - · r2
- **q11** · 2026-10-20 · dropped · Plusieurs libellés de l'interface s'écartent du product glossary ou de la spécification UX : « Administrateur » (pastille de rôle) pour Admin, « Ségrégation des Devoirs » pour séparation des tâches, « four-eyes » pour validation à quatre yeux, « Changements en cours » et le titre anglais d'une demande de modification pour demande de modification, et des boutons « OK », « Confirmer » et « Soumettre » que la spécification proscrit au profit de l'action précise. Le message de succès de l'approbation n'a pas non plus la forme de la spécification (« entrée tracée journal » au lieu de « dans le journal »). Quels libellés l'équipe veut-elle retenir ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Les libellés en cause (Administrateur, Ségrégation des Devoirs, four-eyes, demande de modification, boutons OK et Soumettre) appartiennent à des écrans et à des termes de l'ancienne direction, retirés du product glossary (product-glossary#d1) ; les formulations d'agf-studio sont dans « Ton et formulations ».

Origine : experience · dropped · - · - · r1
- **q12** · 2026-10-20 · dropped · Le message de petit écran n'existe que dans la page d'un artefact (shell de l'artefact) : sous 1024 px, les autres écrans (tableaux de bord, liste des artefacts, administration) s'affichent sans garde. La spécification prévoit un message bloquant pour tout le produit, avec un texte différent (« optimisé pour poste fixe (≥ 1024px) »). Où doit-il s'appliquer, et avec quel texte ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Le message de petit écran était celui du shell de l'artefact du code hérité (seuil de 1024 px) ; la largeur minimale d'agf-studio et son comportement en dessous sont posés par une nouvelle question.

Origine : experience · dropped · - · - · r1
- **q13** · 2026-10-20 · dropped · Quels états de chargement et d'erreur les écrans Mes projets, Cockpit forensique (indicateurs et tuiles) et Provisioning doivent-ils montrer ? Leurs templates n'en portent aucun : seul le tableau de bord du Validateur a « Chargement… » et « Erreur de chargement » (bmad-ihm:frontend/src/app/features/dashboard/reader-dashboard/reader-dashboard.component.html, bmad-ihm:frontend/src/app/features/admin/provisioning/provisioning.component.html). La liste des artefacts a aussi un filtre de statut qui démarre sur « En revue » pour tous les rôles, alors que la spécification donne « tous statuts » à l'Auditeur.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Les écrans Mes projets, Cockpit forensique et Provisioning, et le filtre de statut « En revue » de la liste, sont ceux de l'ancienne direction ; les états de chargement, vide et erreur d'agf-studio sont dans le tableau « États » et leurs lacunes dans une nouvelle question.

Origine : experience · corrected · - · - · r1
- **q15** · 2026-10-20 · open · Quels requirements décrivent les comportements que l'experience pose sans en avoir : l'aperçu du vault (comptes par type et par statut, sans requirement), l'écran sans vault configuré, la lecture de l'historique d'un fichier qui échoue, et le chargement ou l'échec de lecture d'un écran ? Ce sont des constats pour agf-capability ; l'experience ne les invente pas, ses états st2, st14 et st19 les marquent non décrits.
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non

Origine : experience · answered · - · - · r1
- **q17** · 2026-10-20 · answered · Quels statuts comptent pour « ce qui est en cours » et pour « ce qui est prévu » dans l'aperçu du vault ? Le cadrage parle de ce qui existe, de ce qui est en cours et de ce qui est prévu [déclaré] sans lier ces mots aux statuts de la méthode ; les familles de pastilles du design (cp1) sont une hypothèse de rangement, non une définition de ces trois mots.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - Réponse : experience#d2
  - Texte de la réponse : Les statuts de l'aperçu du vault sont regroupés comme dans req-030 : en cours = in-progress, exploring, ready, validated ; prévu = draft, proposed, new ; en vigueur = active, done. C'est une [hypothèse] que le product owner confirme ; les autres statuts sont comptés par statut sans groupe.

Origine : experience · corrected · - · - · r1
- **q23** · 2026-10-20 · open · Quelle alternative en texte pour les graphes local et global (liste des voisins, résumé lu par le lecteur d'écran, parcours au clavier de nœud en nœud) ? L'experience pose les listes de liens de sc-005 comme version en texte du graphe local [hypothèse] ; le graphe global, de plus de cent nœuds, n'a pas de version en texte, hors la liste des artefacts de sc-003.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non

Origine : experience · answered · - · - · r1
- **q24** · 2026-10-20 · answered · Où et comment s'ouvre la discussion avec le super agent (panneau à côté de l'artefact, ouverture et fermeture, conversation gardée d'un artefact à l'autre) ? req-029 la pose à côté de l'artefact sans plus ; elle est pour plus tard et aucune journey ne l'atteint, si bien que sc-010 n'a ni état ni identifiant de test.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse : experience#d3
  - Texte de la réponse : L'experience passe à la plateforme : sc-001 devient le choix de l'espace, sc-009 montre les seuls repositories liés avec leur rôle, sc-010 devient la conversation avec les agents (panneau à côté de l'artefact qui s'agrandit en page entière, plusieurs membres, n'importe quel participant peut cliquer « OK »), et six écrans s'ajoutent : connexion (sc-011), setup guidé (sc-012), administration de l'espace (sc-013), relecture des changements (sc-014), progression (sc-015, sur l'accueil et dans la navigation), mes conversations (sc-016) ; l'interdiction de modifier un artefact devient l'interdiction de l'éditer à la main.

Origine : experience · answered · - · - · r1
- **q21** · 2026-10-20 · answered · Un écran d'agf-studio a-t-il une action principale, donc un bouton principal en sun ? Le design system veut un seul bouton principal par vue et agf-studio est une vue en lecture : aucun écran décrit ici n'en porte, et les ouvertures de page passent par des lignes et des liens.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse : experience#d3
  - Texte de la réponse : L'experience passe à la plateforme : sc-001 devient le choix de l'espace, sc-009 montre les seuls repositories liés avec leur rôle, sc-010 devient la conversation avec les agents (panneau à côté de l'artefact qui s'agrandit en page entière, plusieurs membres, n'importe quel participant peut cliquer « OK »), et six écrans s'ajoutent : connexion (sc-011), setup guidé (sc-012), administration de l'espace (sc-013), relecture des changements (sc-014), progression (sc-015, sur l'accueil et dans la navigation), mes conversations (sc-016) ; l'interdiction de modifier un artefact devient l'interdiction de l'éditer à la main.

Origine : experience · answered · - · - · r1
- **q25** · 2026-10-20 · answered · Quels navigateurs et quelle largeur minimale d'écran agf-studio prend-il en charge, et que voit-on en dessous ? Aucune source d'agf-studio ne le dit : « poste de travail » vient du brief de cette réécriture et de l'ancienne direction [hypothèse], et les contraintes d'entreprise ne le couvrent pas (non documenté).
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - Réponse : experience#d6
  - Texte de la réponse : agf-studio prend en charge les versions courantes de Chrome, d'Edge et de Firefox sur un poste de travail, avec une largeur d'écran minimale de 1280 px ; en dessous, la mise en page n'est pas garantie et rien ne s'adapte `[déclaré]` (product owner d'agf-studio, 2026-10-21)

Origine : experience · answered · - · - · r1
- **q20** · 2026-10-20 · answered · Quel format de date l'interface affiche-t-elle : JJ/MM/AAAA, que le design system donne pour les tables et les champs, ou AAAA-MM-JJ, celui des artefacts et du glossaire de la méthode ? L'experience écrit JJ/MM/AAAA dans ses exemples [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse : experience#d7
  - Texte de la réponse : L'interface affiche les dates en JJ/MM/AAAA, le format que le design system donne pour les tables et les champs ; les artefacts gardent AAAA-MM-JJ dans leurs fichiers `[déclaré]` (product owner d'agf-studio, 2026-10-21)

Origine : experience · answered · - · - · r1
- **q16** · 2026-10-20 · answered · Comment la liste des artefacts se regroupe-t-elle (par type, par statut, ou l'un dans l'autre), dans quel ordre, et avec ou sans recherche ? Le cadrage et le brief parlent d'une liste par type et par statut, req-015 la laisse sans tri, filtre ni recherche, et le design system trie ses lignes de feuille de route du bloqué au reste ; le design system n'a pas d'arbre.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse : experience#d9
  - Texte de la réponse : Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : la liste des artefacts est plate, une ligne par artefact avec son type, son titre, son ID, sa pastille de statut et le chemin de son fichier source, dans l'ordre que le back end donne, type puis titre ; elle n'est ni regroupée ni triable, et n'a pas de recherche ; elle ne se restreint à un statut que par le choix fait dans l'aperçu `[observé]` (agf-studio-front:src/app/artifacts/artifact-list.component.html ; agf-studio-front:src/app/artifacts/artifact-list.service.ts ; agf-studio-front:src/app/artifacts/vault-page.component.ts)

Origine : experience · answered · - · - · r1
- **q26** · 2026-10-20 · answered · Un ID d'un champ de lien ouvre-t-il l'artefact visé, qu'il soit sur une ligne de la liste des liens ou dans un tag ? req-017#ac2 ne rend plus les champs de lien en tags, req-020 liste les liens sortants et req-021 les liens entrants sans dire que la ligne s'ouvre ; seul le graphe ouvre un voisin (req-022#ac2). Cette question reprend jrn-007#q1 pour l'experience [hypothèse : la ligne ne s'ouvre pas].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse : experience#d10
  - Texte de la réponse : Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : un ID d'une ligne de lien (sc-005) et le tag de type de la page d'un artefact (sc-004) ne s'ouvrent pas, ce sont du texte sans lien ni action ; seul le titre d'une ligne de la liste (sc-003) ouvre la page de l'artefact `[observé]` (agf-studio-front:src/app/artifacts/artifact-links.component.html ; agf-studio-front:src/app/artifacts/artifact-page.component.html ; agf-studio-front:src/app/artifacts/artifact-list.component.html)

Origine : experience · answered · - · - · r1
- **q27** · 2026-10-20 · answered · Comment l'utilisateur choisit-il un statut dans l'aperçu du vault pour en lister les artefacts (req-030#ac2) : un clic sur le compte d'un statut, une liste de choix, ou autre ? req-030 dit qu'il choisit un statut sans le geste ; le design system n'a ni liste de choix ni filtre (design#q15), et cp15 ne fixe pas l'état du contrôle [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse : experience#d11
  - Texte de la réponse : Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : dans l'aperçu du vault, le statut se choisit par une rangée de boutons, un par statut présent dans le vault, dans l'ordre d'apparition ; le bouton choisi est marqué comme pressé, un nouveau clic sur lui lève le choix, et la liste des artefacts du statut s'affiche sous l'aperçu à la place de la liste entière `[observé]` (agf-studio-front:src/app/artifacts/vault-overview.component.html, groupe « Lister les artefacts d'un statut » ; agf-studio-front:src/app/artifacts/vault-overview.component.ts, `toggle` ; agf-studio-front:src/app/artifacts/vault-page.component.ts)

Origine : experience · answered · - · - · r1
- **q22** · 2026-10-20 · answered · Comment nomme-t-on dans l'interface les notions de git et du vault qu'une règle d'interface écarte : le remote et la branch d'un repository lié (req-027), l'auteur d'une modification, les valeurs de statut en anglais (in-progress) ? Le brouillon du kit antérieur demande aucun mot de git ni de markdown dans l'interface [document], req-027 demande le remote et la branche, et le glossaire de la méthode garde ces mots en anglais.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse : experience#d12
  - Texte de la réponse : Ce que la construction de ftr-003 a livré fait foi `[déclaré]` (product owner d'agf-studio, 2026-10-21) : pour l'auteur d'une modification, l'interface montre le nom de l'auteur tel que git l'enregistre, à côté de la date, sans le traduire en rôle ; pour les valeurs de statut, elle montre la valeur en anglais telle que la méthode l'écrit (`in-progress`), dans la pastille de statut (`design#d5`) `[observé]` (agf-studio-front:src/app/artifacts/artifact-history.component.html, `commit.author` ; agf-studio-front:src/app/artifacts/status-badge.component.ts) ; la part de la question sur le remote et la branch d'un repository lié reste ouverte tant que sc-009 n'est pas construit (`experience#q29`)

Origine : experience · answered · - · - · r1
- **q28** · 2026-10-20 · answered · Combien de temps avant l'expiration d'un jeton GitLab l'espace prévient-il ses membres, et où (navigation, administration de l'espace, les deux) ? adr-019 demande l'alerte sans en fixer le délai.
  - Posée par : UX Designer
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
  - Réponse : experience#d17
  - Texte de la réponse : Un jeton GitLab prévient les membres de l'espace dès que son échéance est à 14 jours ou moins, à l'ouverture de l'espace et dans l'administration de l'espace (sc-013#st3, sc-013#st16), avec un accès direct à son remplacement.

Origine : experience · answered · 2026-10-29 · product owner · r1
- **q31** · 2026-10-21 · answered · Que voit l'utilisateur en premier à l'ouverture de son espace : l'aperçu du produit (les comptes par type et par statut, sc-002), la progression de l'espace (sc-015), ses dernières conversations (sc-016), ou la conversation avec le super agent ? Les journeys jrn-013 et jrn-014 commencent par l'aperçu (jrn-013#s1), le cadrage veut « se retrouver sans effort dans les artefacts » (prd, Utilisateurs). Proposition : l'accueil reste l'aperçu de sc-002, avec en haut la reprise de la dernière conversation en cours quand il y en a une, et la progression en version courte dans la navigation (cp12) ; rien d'autre n'est ajouté à l'accueil [hypothèse].
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - Réponse : experience#d20
  - Texte de la réponse : [déclaré] L’espace s’ouvre sur un aperçu du produit qui résume où en est le travail et incite à le reprendre. Une invitation à reprendre mène d’abord à l’artefact concerné, où l’utilisateur peut ensuite interagir avec le super agent. L’exemple retenu est de continuer à répondre aux questions ouvertes d’une capability, sérieusement et point par point. La résolution des questions et les conditions de passage au statut active restent deux informations distinctes ; la composition détaillée du récapitulatif et le devenir de son filtre par statut restent à préciser.

Origine : experience · answered · 2026-10-29 · product owner · r1
- **q32** · 2026-10-21 · answered · La conversation avec le super agent est-elle l'entrée principale du produit, ou un panneau à côté de l'artefact parmi d'autres entrées ? experience#d8 fixe seulement que le premier écran de conversation est une page entière provisoire et que le panneau arrive avec sty-027 ; le product owner dit que le produit offre « une toute nouvelle façon de travailler », ce qui peut vouloir dire que la demande à l'agent passe avant la navigation. Proposition : la lecture reste l'entrée de l'utilisateur, et la conversation est toujours à portée : un champ de message ou un bouton dans la navigation de l'espace, présent sur chaque écran, qui ouvre le panneau à côté de l'artefact lu (sc-010) ; la page entière sert aux sessions longues (setup, documentation) [hypothèse].
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - Réponse : experience#d21
  - Texte de la réponse : [déclaré] L’espace de travail comporte l’arbre à gauche, les artefacts dans des onglets au centre et le chat à droite. Le panneau artefact et le chat se masquent puis se rouvrent à la demande ; le panneau restant récupère l’espace. Masquer conserve les onglets, leurs positions de lecture, la conversation, sa position et le brouillon du message ; cela n’abandonne pas la conversation et n’interrompt pas l’agent. Le contexte de travail du chat reste explicite et stable pendant la consultation d’autres artefacts ; le changer demande une action explicite. Les références cliquables du chat ouvrent l’artefact au centre. Le product owner demande un accès de réouverture du chat en bas à droite ; le bouton flottant restaurant le même panneau est la proposition UX, dont les états de notification restent à préciser.

Origine : experience · corrected · 2026-10-29 · UX Designer · r1
- **q35** · 2026-10-29 · open · Quels requirements et quelle feature portent la navigation en arbre, les onglets, la recherche par titre ou ID, la reprise depuis l’aperçu et le contexte stable du chat retenus par experience#d19, experience#d20 et experience#d21 ? Réconcilier notamment req-015, req-016, req-029 et req-030 avec cette cible avant réalisation ; les choix UX ne valent pas critères d’acceptation.
  - Posée par : UX Designer
  - Responsable : Business Analyst
  - Bloquante : non

Origine : experience · answered · 2026-10-29 · UX Designer · r2
- **q35** · 2026-10-29 · answered · Quels requirements et quelle feature portent la navigation en arbre, les onglets, la recherche par titre ou ID, la reprise depuis l’aperçu et le contexte stable du panneau de conversation retenus par experience#d19, experience#d20 et experience#d21 ? Réconcilier notamment req-015, req-016, req-029 et req-030 avec cette cible avant réalisation ; les choix UX ne valent pas critères d’acceptation.
  - Posée par : UX Designer
  - Responsable : Business Analyst
  - Bloquante : non
  - Réponse : experience#d23
  - Texte de la réponse : La traduction des choix de navigation, de reprise et de conversation est portée par ftr-011 et req-076 à req-085, tous nouveaux et proposés. Les requirements existants req-015, req-016, req-029 et req-030 restent applicables ; les nouveaux critères les complètent. La relecture Git de d22 est également comprise. Les choix UX détaillés et les contrats restent à résoudre dans les questions de ftr-011 avant validation.
