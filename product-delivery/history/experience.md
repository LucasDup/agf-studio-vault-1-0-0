# Historique : experience

Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, corrigées ou jugées utiles à tous.
Ce fichier est écrit par les scripts, jamais à la main.

## Décisions

## Questions ouvertes

Origine : experience · corrected
- **q7** · 2026-10-20 · open · Le guide du rôle contient des consignes qui ne correspondent plus aux écrans ni au PRD : il demande à l'Admin d'utiliser « Ajouter un projet » (le bouton s'appelle « Onboarder un nouveau projet »), dit qu'une demande de modification « génère automatiquement une PR Git » (le produit n'écrit rien dans le dépôt, q4 du PRD), renvoie à une section « Changements appliqués sur ce projet » (le cockpit affiche « Changements appliqués » avec un texte provisoire) et à des ordres de dashboard à vérifier (bmad-ihm:frontend/src/app/shared/components/role-guide-panel/role-guide-panel.component.ts). Qui met à jour ce contenu et d'après quelle source ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non

Origine : experience · corrected
- **q11** · 2026-10-20 · open · Plusieurs libellés de l'interface s'écartent du product glossary ou de la spécification UX : « Administrateur » (pastille de rôle) pour Admin, « Ségrégation des Devoirs » pour séparation des tâches, « four-eyes » pour validation à quatre yeux, « Change proposal » et « Changements en cours » pour demande de modification, et des boutons « OK », « Confirmer » et « Soumettre » que la spécification proscrit au profit de l'action précise. Le message de succès de l'approbation n'a pas non plus la forme de la spécification (« entrée tracée journal » au lieu de « dans le journal »). Quels libellés l'équipe veut-elle retenir ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non

Origine : experience · corrected
- **q10** · 2026-10-20 · open · Les identifiants de test de ce document sont à ajouter dans le code : une seule balise data-testid existe aujourd'hui, export-forensic-button, sur le bouton d'export de la liste des artefacts (bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.html), et son nom ne suit pas la forme <écran>-<élément>. Garde-t-on ce nom tel quel, puisqu'un test peut déjà le cibler, et qui ajoute les autres au fil des tickets ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non

Origine : experience · dropped
- **q1** · 2026-10-20 · dropped · L'écran « À propos » (route /about, qui détaille la résidence des données, la conformité et la mention juridique des approbations) n'est atteint par aucun lien de l'interface ni par aucune journey : comment l'utilisateur y accède-t-il, et à qui s'adresse-t-il ? Rien dans les templates ne pointe vers cette route (bmad-ihm:frontend/src/app/app.routes.ts, bmad-ihm:frontend/src/app/app.component.html).
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : L'écran « À propos » (résidence des données, conformité, mention juridique des approbations) appartient à la chaîne de preuve de BMAD-IHM, hors périmètre d'agf-studio (prd#d2) ; l'experience ne le reprend pas.

Origine : experience · dropped
- **q2** · 2026-10-20 · dropped · Quelles journeys passent par les écrans Mes projets (Lecteur), Détail d'un projet en administration (rotation des credentials Git), Journal système et Guide du rôle ? Aucune journey ne les atteint aujourd'hui : faut-il écrire une journey pour le Lecteur et pour l'exploitation par l'Admin, ou ces écrans sont-ils des surfaces d'appui ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Les écrans Mes projets, Détail d'un projet en administration, Journal système et Guide du rôle sont ceux des rôles de l'ancienne direction ; ils ne font plus partie d'agf-studio (prd#d2) et les journeys jrn-001 à jrn-006 sont retired. Les quatre journeys d'agf-studio (jrn-007 à jrn-010) atteignent les écrans sc1 à sc9.

Origine : experience · dropped
- **q3** · 2026-10-20 · dropped · L'équipe confirme-t-elle WCAG 2.1 niveau AA et RGAA 4 comme niveau d'accessibilité visé ? Seule la spécification UX (2026-05-10) le pose ; les contraintes d'entreprise ne disent rien de l'accessibilité (non documenté) et aucun audit par un tiers n'a eu lieu. Une fois confirmé, ce niveau est à enregistrer comme décision.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Question reprise par cap-nfr#q4, qui demande la norme d'accessibilité d'agf-studio au product owner ; le niveau WCAG 2.1 AA et RGAA 4 venait de la spécification UX de BMAD-IHM, qui n'est plus la source de l'experience.

Origine : experience · dropped
- **q4** · 2026-10-20 · dropped · Les raccourcis clavier (? pour la liste, g puis d, g puis l, j et k, c pour commenter) et les liens d'évitement (« Aller au contenu principal », « Aller à l'audit trail ») prévus par la spécification UX sont absents du code (aucun gestionnaire de touche global ni lien d'évitement dans bmad-ihm:frontend/src/app). Restent-ils voulus pour le produit ? Le constat 10 de l'audit préliminaire du 2026-09-07 signale aussi l'absence de lien d'évitement.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Les raccourcis clavier et les liens d'évitement venaient de la spécification UX de BMAD-IHM ; aucune source d'agf-studio ne les demande. Si le product owner les veut, une nouvelle question les posera.

Origine : experience · dropped
- **q5** · 2026-10-20 · dropped · Que voit l'utilisateur quand sa session approche de l'expiration ? La spécification UX prévoit une alerte 5 minutes avant, avec une option « Prolonger » ; le code renvoie simplement à la connexion sur une réponse 401 (bmad-ihm:frontend/src/app/core/auth/auth.interceptor.ts). Une saisie en cours (commentaire, motif) est-elle perdue dans ce cas ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : L'expiration de session suppose une connexion par l'annuaire de l'entreprise, que l'ancienne direction exigeait ; agf-studio ne sait pas encore s'il exige une connexion (cap-acces#q4).

Origine : experience · dropped
- **q6** · 2026-10-20 · dropped · Le mode dégradé (Ping Identity indisponible) doit-il désactiver les actions qui modifient (Approuver, Rejeter, Commenter, Exporter, Onboarder, Demander modification) ? Le bandeau annonce « mode lecture seule actif » et une directive existe pour désactiver ces boutons (bmad-ihm:frontend/src/app/shared/a11y/disable-in-degraded-mode.directive.ts), mais aucun template ne l'emploie : les boutons restent actifs. Ce comportement est à confirmer, puis à décrire par un requirement de cap-acces.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Le mode dégradé concernait l'indisponibilité de l'annuaire et la désactivation des actions de validation, de rejet et d'export, qui n'existent plus dans agf-studio, vue en lecture (prd#d2).

Origine : experience · dropped
- **q7** · 2026-10-20 · dropped · Le guide du rôle contient des consignes qui ne correspondent plus aux écrans ni au PRD : il demande à l'Admin d'utiliser « Ajouter un projet » (le bouton s'appelle « Onboarder un nouveau projet »), dit qu'une demande de modification « génère automatiquement une PR Git » (le produit n'écrit rien dans le dépôt, q4 du PRD) et renvoie à une section « Changements appliqués sur ce projet » (le cockpit affiche « Changements appliqués » avec un texte provisoire) (bmad-ihm:frontend/src/app/shared/components/role-guide-panel/role-guide-panel.component.ts). Qui met à jour ce contenu et d'après quelle source ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Le guide du rôle est un écran de l'ancienne direction, lié aux quatre rôles applicatifs retirés (cap-acces, d1) ; l'experience ne le reprend pas.

Origine : experience · dropped
- **q8** · 2026-10-20 · dropped · La table des matières à gauche de l'artefact et la disposition en trois zones prévues par la spécification UX (table des matières, contenu, historique) sont-elles toujours voulues ? Le code n'a que deux zones, contenu et historique, et la cible de la table des matières (tiroir sous 1366 px) n'existe pas (bmad-ihm:frontend/src/app/shared/components/app-shell/app-shell.component.html).
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : La table des matières et la disposition en trois zones venaient de la spécification UX de BMAD-IHM et du shell de l'artefact du code hérité ; la page d'un artefact d'agf-studio se compose de sc4 et de son panneau latéral sc5, sans table des matières demandée par une source.

Origine : experience · dropped
- **q9** · 2026-10-20 · dropped · Le bloc « Changements appliqués » du Cockpit forensique affiche « Aucun changement à afficher pour le moment (Epic 5) » : ce texte provisoire, qui cite un epic du suivi de livraison, est visible de l'Auditeur alors que le suivi de livraison marque l'epic terminé (bmad-ihm:frontend/src/app/features/dashboard/auditor-dashboard/auditor-dashboard.component.html). Le bloc doit-il lister les demandes de modification terminées, comme la spécification UX le prévoit, ou être retiré ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Le bloc « Changements appliqués » du Cockpit forensique appartient à l'écran de l'auditeur et aux demandes de modification, retirés d'agf-studio (prd#d2).

Origine : experience · dropped
- **q10** · 2026-10-20 · dropped · Les identifiants de test de ce document sont à ajouter dans le code : une seule balise data-testid existe aujourd'hui, export-forensic-button, sur le bouton d'export de la liste des artefacts (bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.html), et son nom ne suit pas la forme écran puis élément. Garde-t-on ce nom tel quel, puisqu'un test peut déjà le cibler, et qui ajoute les autres au fil des tickets ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : La seule balise data-testid du code hérité, export-forensic-button, est celle de l'export forensique, retiré d'agf-studio ; les identifiants de test d'agf-studio sont écrits dans le tableau « Identifiants de test » pour ses écrans sc1 à sc9.

Origine : experience · dropped
- **q11** · 2026-10-20 · dropped · Plusieurs libellés de l'interface s'écartent du product glossary ou de la spécification UX : « Administrateur » (pastille de rôle) pour Admin, « Ségrégation des Devoirs » pour séparation des tâches, « four-eyes » pour validation à quatre yeux, « Changements en cours » et le titre anglais d'une demande de modification pour demande de modification, et des boutons « OK », « Confirmer » et « Soumettre » que la spécification proscrit au profit de l'action précise. Le message de succès de l'approbation n'a pas non plus la forme de la spécification (« entrée tracée journal » au lieu de « dans le journal »). Quels libellés l'équipe veut-elle retenir ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Les libellés en cause (Administrateur, Ségrégation des Devoirs, four-eyes, demande de modification, boutons OK et Soumettre) appartiennent à des écrans et à des termes de l'ancienne direction, retirés du product glossary (product-glossary#d1) ; les formulations d'agf-studio sont dans « Ton et formulations ».

Origine : experience · dropped
- **q12** · 2026-10-20 · dropped · Le message de petit écran n'existe que dans la page d'un artefact (shell de l'artefact) : sous 1024 px, les autres écrans (tableaux de bord, liste des artefacts, administration) s'affichent sans garde. La spécification prévoit un message bloquant pour tout le produit, avec un texte différent (« optimisé pour poste fixe (≥ 1024px) »). Où doit-il s'appliquer, et avec quel texte ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Le message de petit écran était celui du shell de l'artefact du code hérité (seuil de 1024 px) ; la largeur minimale d'agf-studio et son comportement en dessous sont posés par une nouvelle question.

Origine : experience · dropped
- **q13** · 2026-10-20 · dropped · Quels états de chargement et d'erreur les écrans Mes projets, Cockpit forensique (indicateurs et tuiles) et Provisioning doivent-ils montrer ? Leurs templates n'en portent aucun : seul le tableau de bord du Validateur a « Chargement… » et « Erreur de chargement » (bmad-ihm:frontend/src/app/features/dashboard/reader-dashboard/reader-dashboard.component.html, bmad-ihm:frontend/src/app/features/admin/provisioning/provisioning.component.html). La liste des artefacts a aussi un filtre de statut qui démarre sur « En revue » pour tous les rôles, alors que la spécification donne « tous statuts » à l'Auditeur.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Les écrans Mes projets, Cockpit forensique et Provisioning, et le filtre de statut « En revue » de la liste, sont ceux de l'ancienne direction ; les états de chargement, vide et erreur d'agf-studio sont dans le tableau « États » et leurs lacunes dans une nouvelle question.

Origine : experience · corrected
- **q15** · 2026-10-20 · open · Quels requirements décrivent les comportements que l'experience pose sans en avoir : l'aperçu du vault (comptes par type et par statut, sans requirement), l'écran sans vault configuré, la lecture de l'historique d'un fichier qui échoue, et le chargement ou l'échec de lecture d'un écran ? Ce sont des constats pour agf-capability ; l'experience ne les invente pas, ses états st2, st14 et st19 les marquent non décrits.
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non

Origine : experience · answered
- **q17** · 2026-10-20 · answered · Quels statuts comptent pour « ce qui est en cours » et pour « ce qui est prévu » dans l'aperçu du vault ? Le cadrage parle de ce qui existe, de ce qui est en cours et de ce qui est prévu [déclaré] sans lier ces mots aux statuts de la méthode ; les familles de pastilles du design (cp1) sont une hypothèse de rangement, non une définition de ces trois mots.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - Réponse : experience#d2
  - Texte de la réponse : Les statuts de l'aperçu du vault sont regroupés comme dans req-030 : en cours = in-progress, exploring, ready, validated ; prévu = draft, proposed, new ; en vigueur = active, done. C'est une [hypothèse] que le product owner confirme ; les autres statuts sont comptés par statut sans groupe.

Origine : experience · corrected
- **q23** · 2026-10-20 · open · Quelle alternative en texte pour les graphes local et global (liste des voisins, résumé lu par le lecteur d'écran, parcours au clavier de nœud en nœud) ? L'experience pose les listes de liens de sc5 comme version en texte du graphe local [hypothèse] ; le graphe global, de plus de cent nœuds, n'a pas de version en texte, hors la liste des artefacts de sc3.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non

Origine : experience · answered
- **q24** · 2026-10-20 · answered · Où et comment s'ouvre la discussion avec le super agent (panneau à côté de l'artefact, ouverture et fermeture, conversation gardée d'un artefact à l'autre) ? req-029 la pose à côté de l'artefact sans plus ; elle est pour plus tard et aucune journey ne l'atteint, si bien que sc10 n'a ni état ni identifiant de test.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse : experience#d3
  - Texte de la réponse : L'experience passe à la plateforme : sc1 devient le choix de l'espace, sc9 montre les seuls repositories liés avec leur rôle, sc10 devient la conversation avec les agents (panneau à côté de l'artefact qui s'agrandit en page entière, plusieurs membres, n'importe quel participant peut cliquer « OK »), et six écrans s'ajoutent : connexion (sc11), setup guidé (sc12), administration de l'espace (sc13), relecture des changements (sc14), progression (sc15, sur l'accueil et dans la navigation), mes conversations (sc16) ; l'interdiction de modifier un artefact devient l'interdiction de l'éditer à la main.

Origine : experience · answered
- **q21** · 2026-10-20 · answered · Un écran d'agf-studio a-t-il une action principale, donc un bouton principal en sun ? Le design system veut un seul bouton principal par vue et agf-studio est une vue en lecture : aucun écran décrit ici n'en porte, et les ouvertures de page passent par des lignes et des liens.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - Réponse : experience#d3
  - Texte de la réponse : L'experience passe à la plateforme : sc1 devient le choix de l'espace, sc9 montre les seuls repositories liés avec leur rôle, sc10 devient la conversation avec les agents (panneau à côté de l'artefact qui s'agrandit en page entière, plusieurs membres, n'importe quel participant peut cliquer « OK »), et six écrans s'ajoutent : connexion (sc11), setup guidé (sc12), administration de l'espace (sc13), relecture des changements (sc14), progression (sc15, sur l'accueil et dans la navigation), mes conversations (sc16) ; l'interdiction de modifier un artefact devient l'interdiction de l'éditer à la main.
