---
type: experience
title: Experience de BMAD-IHM
status: draft
template_version: 4
---

# Experience de BMAD-IHM

## Fondations

- **Support :** application web monopage Angular, utilisée sur poste de travail après connexion à l'annuaire de la banque ; navigateurs Chrome, Edge, Firefox et Safari dans leurs deux dernières versions majeures ; pas d'application mobile ni de mode hors ligne `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/ux-design-specification.md`, section Platform Strategy, 2026-05-10).
  Sous 1024 px de large, la page d'un artefact affiche un message de petit écran à la place du contenu `[observé]` (`bmad-ihm:frontend/src/app/shared/components/app-shell/app-shell.component.html`).
- **Socle :** voir `design` (Marque et style).

| Standard | Version | S'applique à |
|---|---|---|
| `ck:6-developpement-frontend-angular` | `7599d1c` | Framework de l'interface et design system, que le produit ne suit pas en entier (`design#q1`) |
| `ck:2-architecture#2-2-architecture-hexagonale-angular` | `57ef422` | Découpage du code de l'interface en couches ; sans effet sur ce que voit l'utilisateur |
| `ck:7-securite#7-5-securite-frontend-typescript` | `43cd2ce` | Prévention des injections dans l'affichage du contenu rendu, stockage des tokens côté client |
| `ck:7-securite#7-6-oidc-oauth2` | `6630f5f` | Connexion de l'utilisateur par Authorization Code avec PKCE |

Les contraintes d'entreprise ne disent rien de l'accessibilité, du RGAA ni du ton des messages : non documenté dans les contraintes d'entreprise.

## Architecture de l'information

| ID | Écran | Accès depuis | Rôle | Journeys |
|---|---|---|---|---|
| sc1 | Mes projets | Racine, pour le rôle Lecteur `[observé]` (`bmad-ihm:frontend/src/app/core/auth/dashboard-redirect.guard.ts`) | Voir les projets accessibles, l'intégrité de la chaîne et ouvrir un projet | — |
| sc2 | Mes artefacts à valider | Racine, pour le rôle Validateur | Voir les artefacts en revue sur tous les projets et en ouvrir un | jrn-002 |
| sc3 | Cockpit forensique | Racine, pour le rôle Auditeur | Superviser les projets, l'intégrité de la chaîne, les logs système, ouvrir un projet | jrn-001, jrn-004 |
| sc4 | Liste des artefacts d'un projet | Une tuile de projet des écrans sc1, sc2 et sc3, ou le rail de projets de cet écran | Filtrer, rechercher et ouvrir un artefact ; lancer l'export forensique | jrn-001, jrn-002, jrn-004, jrn-006 |
| sc5 | Page d'un artefact | Une carte d'artefact de sc4, une ligne de sc2 ou de sc6 | Lire le contenu, ses métadonnées et son historique ; commenter, approuver, rejeter, demander une modification | jrn-001, jrn-002, jrn-003, jrn-004, jrn-006 |
| sc6 | Changements en cours | L'icône à côté d'un projet du rail de sc4, visible s'il y a au moins une demande de modification en cours | Lister les demandes de modification d'un projet | jrn-006 |
| sc7 | Provisioning | Racine, pour le rôle Admin ; retour de sc8 et de sc10 | Voir les projets onboardés, lancer l'onboarding, ouvrir le journal système | jrn-005 |
| sc8 | Assistant d'onboarding | Le bouton « Onboarder un nouveau projet » de sc7 | Raccorder un projet en quatre étapes | jrn-005 |
| sc9 | Détail d'un projet (administration) | Une tuile de projet de sc7 | Voir l'état du dépôt et faire tourner les credentials Git | — |
| sc10 | Journal système | Le bouton « Journal système » de sc7 | Filtrer, rechercher et exporter en CSV les événements système | — |
| sc11 | À propos | Aucun lien trouvé ; adresse `/about` seule | Lire la résidence des données, la conformité et la mention juridique des approbations | — |
| sc12 | Fenêtre de motif du rejet | Le bouton « Rejeter » de sc5 | Motiver un rejet | jrn-002 |
| sc13 | Fenêtre de refus d'approbation | Un refus du serveur sur « Approuver » dans sc5 | Comprendre le refus et envoyer à un autre Validateur | jrn-003 |
| sc14 | Fenêtre de demande de modification | Le bouton « Demander modification » de sc5 | Créer une demande de modification | jrn-006 |
| sc15 | Fenêtre de rotation des credentials | Le bouton « Faire tourner les credentials Git » de sc9 | Confirmer la rotation | — |
| sc16 | Guide du rôle | L'icône d'aide de la barre d'outils, sur tous les écrans | Lire les actions attendues de son rôle | — |
| sc17 | Page de blocage d'accès | Toute route, quand le rôle est introuvable ou l'authentification indisponible | Savoir quoi faire : contacter l'Admin ou réessayer | — |

- Chaque rôle arrive sur son écran d'entrée par la racine ; un rôle qui ouvre l'adresse d'un autre rôle est renvoyé à la racine, puis à son écran `[observé]` (`bmad-ihm:frontend/src/app/core/auth/role.guard.ts`, `bmad-ihm:frontend/src/app/core/auth/admin.guard.ts`).
- Le fil d'Ariane de la page d'un artefact est tronqué quand il est trop long `[observé]` (`bmad-ihm:frontend/src/app/shared/components/app-shell/breadcrumb.util.ts`).
- La barre d'outils, avec le titre « BMAD-IHM » qui ramène à son écran d'entrée, le nom de l'utilisateur, le guide et la pastille de rôle, est commune à tous les écrans `[observé]` (`bmad-ihm:frontend/src/app/app.component.html`).
- Une boîte de dialogue ne s'ouvre jamais au-dessus d'une autre `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/ux-design-specification.md`, section Modal & Overlay Patterns).
- Les filtres, la recherche et la page de la liste des artefacts sont portés par l'adresse, pour partager une vue `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.ts`).
- Les écrans sc1, sc9, sc10, sc15 et sc16 n'appartiennent à aucune journey ; sc11 n'est atteint par aucun lien (`experience#q1`, `experience#q2`).

## Ton et formulations

| À écrire | À ne pas écrire |
|---|---|
| « Vous êtes à jour » suivi de « Aucun artefact n'est actuellement en attente de validation. » `[observé]` (`bmad-ihm:frontend/src/app/features/dashboard/validator-dashboard/validator-dashboard.component.html`) | « Bravo ! » ou tout message de félicitation `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/ux-design-specification.md`, section Feedback Patterns) |
| « Aucun projet ne vous est encore accessible — contactez votre Admin BMAD-IHM. » `[observé]` (même fichier) | Un écran vide sans explication |
| « Commentaire non synchronisé », puis la raison, puis « Réessayer » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/approval-cta-cluster/approval-cta-cluster.component.html`) | « Erreur » seul ou un code technique |
| « Approbation enregistrée — entrée tracée journal » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/approval-cta-cluster/approval-cta-cluster.component.ts`) | Un message qui ne dit pas que l'approbation est tracée `[document]` (spécification, section Feedback Patterns) |
| « Rien n'est tracé tant que le miroir a échoué. » : dire ce qui n'est pas enregistré | Laisser croire qu'une action a abouti quand le dépôt Git a refusé |
| « Envoyer à un autre Validateur » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/sod-rejection-banner/sod-rejection-banner.component.html`) | « OK », « Confirmer » ou « Soumettre » seuls, que la spécification écarte mais que le code emploie (`experience#q11`) |
| Le mot « Admin », « Auditeur », « Validateur », « Lecteur » | Un synonyme que le product glossary donne à éviter pour l'un de ces rôles |
| « Dépôt Git inaccessible » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/repo-status-badge/repo-status-badge.component.html`) | « Dépôt supprimé » : le produit ne distingue pas les deux cas (jrn-004#q1) |

## Comportement des composants

| Composant | Où | Règles de comportement |
|---|---|---|
| Shell de l'artefact | sc5 | Trois états de taille : à partir de 1920 px, 1366 px et 1024 px ; sous 1024 px, un message de petit écran remplace tout et porte `role="alert"` `[observé]` (`bmad-ihm:frontend/src/app/shared/components/app-shell/app-shell.component.ts`) |
| Cluster d'actions de l'artefact | sc5 | Visible pour le Validateur ; pour un Lecteur auteur du commit, un seul bouton « ↩ Répondre » ; absent pour tout autre cas, par choix de masquer plutôt que de griser `[observé]` (`bmad-ihm:frontend/src/app/shared/components/approval-cta-cluster/approval-cta-cluster.component.ts`) ; ordre de focus : Commenter, Rejeter, Approuver ; « Approuver » est désactivé, avec la raison en infobulle et lue au lecteur d'écran, quand l'utilisateur est l'auteur, quand son identité Git manque ou quand le seuil de la validation à quatre yeux est atteint ; le commentaire (2000 caractères au plus) reste saisi après un échec, et Échap referme la saisie sans rien envoyer ; une mention juridique discrète signale que l'approbation est un enregistrement d'audit horodaté et non une preuve électronique qualifiée |
| Sélecteur de type d'approbation | sc5 | S'ouvre sur place au clic sur « Approuver » ; « Confirmer » envoie, « Annuler » referme ; « Approuvé — » suivi du type s'affiche dès l'envoi et disparaît si le dépôt Git refuse `[observé]` (même fichier) |
| Fenêtre de refus d'approbation | sc13 | Piège le focus, focus initial sur « Envoyer à un autre Validateur » ; Échap ou « Fermer » la ferme sans rien envoyer ; « Pourquoi ? » déplie l'explication de la séparation des tâches ; la liste « Envoyer à » enregistre l'artefact au nom du Validateur choisi `[observé]` (`bmad-ihm:frontend/src/app/shared/components/sod-rejection-banner/sod-rejection-banner.component.html`) |
| Fenêtre de motif du rejet | sc12 | « Soumettre » reste indisponible tant que le motif n'est pas valide ; le compteur de caractères est annoncé ; un échec garde la saisie et propose « Réessayer » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/rejection-dialog/rejection-dialog.component.html`) |
| Panneau d'historique d'événements | sc5 | Un résumé de quelques événements avec « Voir tout l'historique », puis « Charger plus » ; au-delà de 50 événements affichés, défilement virtuel ; un commentaire long est replié avec « voir plus » ; les filtres (type d'approbation, dates, état de chaîne) n'apparaissent que pour l'Auditeur en vue étendue `[observé]` (`bmad-ihm:frontend/src/app/shared/components/audit-trail-panel/audit-trail-panel.component.html`) |
| Badge d'état de chaîne | sc3, sc1, sc2, sc4, sc5 | Visible pour l'Auditeur et l'Admin seulement ; trois formes : panneau sous l'historique, icône avec infobulle dans une ligne, synthèse agrégée dans un tableau de bord ; le libellé d'état précède le compteur dès que l'agrégat n'est pas intègre, pour qu'un compteur à zéro ne se lise pas comme une rupture `[observé]` (`bmad-ihm:frontend/src/app/shared/components/chain-state-badge/chain-state-badge.component.html`) |
| Révélateur d'empreinte | sc5 | S'ouvre au clic, piège le focus, se ferme sur Échap ou clic hors de la fenêtre ; « Copier » affiche « Copié ! » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/crypto-disclosure/crypto-disclosure.component.html`) |
| Panneau de métadonnées | sc5 | Lecture seule ; les liens vers le dépôt s'ouvrent dans un nouvel onglet `[observé]` (`bmad-ihm:frontend/src/app/shared/components/frontmatter-sidebar/frontmatter-sidebar.component.html`) |
| Rendu d'artefact | sc5 | Un artefact long est découpé en sections repliables, la première ouverte, chacune avec un bouton qui copie le lien de la section ; un artefact de type inconnu est rendu avec l'avertissement « Type non reconnu » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/markdown-polymorphic-renderer/markdown-polymorphic-renderer.component.html`) |
| Tuile de projet | sc1, sc2, sc3, sc7 | Se comporte comme un bouton : Entrée ou Espace l'active ; son nom accessible résume le projet `[observé]` (`bmad-ihm:frontend/src/app/shared/components/project-tile/project-tile.component.html`) |
| Badge d'état du dépôt | sc1, sc2, sc3, sc7, sc9 | N'apparaît que si le dépôt est injoignable ; « En savoir plus » déplie ou replie le détail `[observé]` (`bmad-ihm:frontend/src/app/shared/components/repo-status-badge/repo-status-badge.component.html`) |
| Pastille de rôle | Barre d'outils | Annonce le rôle effectif ; lecture seule `[observé]` (`bmad-ihm:frontend/src/app/shared/components/role-chip/role-chip.component.html`) |
| Guide du rôle | Barre d'outils | Panneau non modal, sans piège de focus ; Échap ou clic à l'extérieur le ferme et rend le focus au bouton d'aide ; ne présente que les actions du rôle effectif `[observé]` (`bmad-ihm:frontend/src/app/shared/components/role-guide-panel/role-guide-panel.component.ts`) |
| Bandeau de mode dégradé | Tous les écrans | Annonce poliment que Ping Identity est indisponible et que le mode est en lecture seule ; ne désactive aucun bouton aujourd'hui (`experience#q6`) `[observé]` (`bmad-ihm:frontend/src/app/app.component.html`) |
| Bandeau d'erreur | sc5, sc8, sc12, sc13, sc14 | Annoncé immédiatement ; dit ce qui n'est pas enregistré ; « Pourquoi ? » déplie la raison ; « Réessayer » relance l'action `[observé]` (`bmad-ihm:frontend/src/app/shared/components/stripe-error-banner/stripe-error-banner.component.html`) |
| Erreur de champ | sc8, sc12, sc14 | Apparaît sous le champ après sa première visite, ou dès que la valeur est invalide ; le champ passe en invalide `[observé]` (`bmad-ihm:frontend/src/app/features/admin/onboarding-wizard/steps/project-identity-step/project-identity-step.component.html`) |
| État vide | sc1, sc2, sc3, sc7 | Remplace la zone vide par un titre et une phrase ; annoncé poliment `[observé]` (`bmad-ihm:frontend/src/app/shared/components/empty-state/empty-state.component.html`) |
| Formulaire de demande de modification | sc14 | Titre et description obligatoires ; impact par bascule ; l'artefact parent n'est pas modifiable ; « Créer la demande » reste indisponible tant que le formulaire est invalide ; un échec garde la saisie `[observé]` (`bmad-ihm:frontend/src/app/shared/components/change-request-form/change-request-form.component.html`) |
| Lien de demande de modification | sc5, sc6 | Lie l'artefact et sa demande dans les deux sens ; avec plusieurs demandes, un compteur ouvre une liste ; un lien rompu s'affiche en avertissement `[observé]` (`bmad-ihm:frontend/src/app/shared/components/change-link-badge/change-link-badge.component.html`) |
| Fenêtre de confirmation | sc8 | Demande « Abandonner l'onboarding ? » avant de quitter l'assistant ; « Continuer le wizard » reprend `[observé]` (`bmad-ihm:frontend/src/app/features/admin/onboarding-wizard/onboarding-wizard.component.ts`) |
| Page de blocage d'accès | sc17 | Annonce immédiatement le problème ; le rôle introuvable renvoie à l'Admin, l'authentification indisponible propose « Réessayer » `[observé]` (`bmad-ihm:frontend/src/app/app.component.html`) |
| Carte d'artefact | sc4 | Le bouton « Ouvrir » ouvre la page de l'artefact ; désactivé, avec « Non applicable — rôle Administrateur » en infobulle, pour l'Admin `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.html`) |
| Rail de filtres | sc4 | Les filtres cochables s'appliquent sans bouton de validation ; la recherche attend 300 ms ; « Réinitialiser » n'apparaît que si un filtre est actif ; le filtre de statut démarre sur « En revue » pour tous les rôles ; le filtre de validation est absent pour l'Admin ; les filtres sans résultat sont masqués jusqu'à « Afficher les filtres vides » `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.ts`) |
| En-tête de page | sc1, sc2, sc3, sc7, sc8, sc9, sc10 | Surtitre, titre de premier niveau et phrase de contexte ; aucune action `[observé]` (`bmad-ihm:frontend/src/app/features/dashboard/reader-dashboard/reader-dashboard.component.html`) |
| Bandeau de synthèse | sc1, sc3 | Lecture seule ; la carte « Dépôts injoignables » apparaît sur sc1 seulement quand il y en a, et reste toujours sur sc3 `[observé]` (`bmad-ihm:frontend/src/app/features/dashboard/auditor-dashboard/auditor-dashboard.component.html`) |
| Table de données | sc2, sc6, sc10 | En-têtes de colonne déclarés comme tels ; une ligne se survole sans devenir cliquable : l'action passe par son bouton `[observé]` (`bmad-ihm:frontend/src/app/features/dashboard/validator-dashboard/validator-dashboard.component.html`) |
| Bouton du produit | Tous les écrans | Un clic lance l'action ; désactivé, il n'agit pas ; un seul bouton primaire par zone d'actions `[observé]` (`bmad-ihm:frontend/src/styles/patterns.scss`) |

## États

| ID | Écran | État | Traitement |
|---|---|---|---|
| st1 | Mes projets | Aucun projet accessible | « Aucun projet accessible — contactez votre Admin BMAD-IHM. » remplace le contenu `[observé]` (`bmad-ihm:frontend/src/app/features/dashboard/reader-dashboard/reader-dashboard.component.html`) |
| st2 | Mes projets | Dépôt injoignable sur au moins un projet | Une carte d'indicateur « Dépôts injoignables » apparaît ; la tuile du projet porte « Dépôt Git inaccessible » |
| st3 | Mes artefacts à valider | Chargement | « Chargement… » à la place du tableau `[observé]` (`bmad-ihm:frontend/src/app/features/dashboard/validator-dashboard/validator-dashboard.component.html`) |
| st4 | Mes artefacts à valider | Erreur de chargement | « Erreur de chargement » et « Impossible de charger vos artefacts à valider — réessayez dans un instant. », puis le bouton « Réessayer » |
| st5 | Mes artefacts à valider | Rien à valider | « Vous êtes à jour » et « Aucun artefact n'est actuellement en attente de validation. » |
| st6 | Mes artefacts à valider | Aucun projet accessible | Même message que st1 |
| st7 | Mes artefacts à valider | Suite des artefacts disponible | Le bouton « Charger plus » ajoute des lignes ; il est désactivé pendant le chargement |
| st8 | Cockpit forensique | Aucun projet accessible | Même message que st1 `[observé]` (`bmad-ihm:frontend/src/app/features/dashboard/auditor-dashboard/auditor-dashboard.component.html`) |
| st9 | Cockpit forensique | Export impossible depuis le cockpit | Le bouton « Exporter pour audit » est désactivé, avec « Ouvrez un projet ci-dessous pour lancer son export forensique » en infobulle |
| st10 | Cockpit forensique | Export en cours | Le bouton affiche « Export en cours… » et reste désactivé ; rien ne permet d'annuler `[observé]` (même fichier) |
| st11 | Cockpit forensique | Échec de l'export | Un message bref « Échec du téléchargement de l'archive forensique. » ; l'utilisateur relance l'export (jrn-001) |
| st12 | Cockpit forensique | Logs système en chargement, en erreur ou vides | « Chargement des logs système... », puis « Impossible de charger les logs système. » avec « Réessayer », ou « Aucun log système pour le moment. » |
| st13 | Cockpit forensique | Chaîne rompue ou anormale | Le badge d'état de chaîne affiche « Rupture détectée » ou « Anomalie » ; ce que l'Auditeur fait ensuite n'est pas décrit (jrn-001#q2) |
| st14 | Liste des artefacts d'un projet | Chargement | « Chargement… » annoncé poliment `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.html`) |
| st15 | Liste des artefacts d'un projet | Aucun résultat | « Aucun artefact ne correspond à ces critères. » |
| st16 | Liste des artefacts d'un projet | Échec du chargement | Un message bref « Échec du chargement de la liste des artefacts. » ; sur un refus d'accès, retour à la racine |
| st17 | Liste des artefacts d'un projet | Export en cours | « Export en cours… » ; l'export est réservé à l'Auditeur, désactivé pour les autres avec « Non applicable — rôle Auditeur uniquement » |
| st18 | Liste des artefacts d'un projet | Indicateurs non développés | Les cartes « Taux d'approbation (30 j) » et « Taux de rejet (30 j) » affichent « À venir — indicateur non développé » |
| st19 | Page d'un artefact | Chargement | « Chargement… » annoncé poliment `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-detail/artifact-detail.component.html`) |
| st20 | Page d'un artefact | Contenu introuvable | « Impossible de charger le contenu de l'artefact. », annoncé immédiatement |
| st21 | Page d'un artefact | Historique vide | « Aucun événement enregistré pour cet artefact pour le moment. » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/audit-trail-panel/audit-trail-panel.component.html`) |
| st22 | Page d'un artefact | Historique en chargement ou en erreur | Trois lignes de squelette, puis « Impossible de charger l'historique d'événements. » avec « Réessayer » |
| st23 | Page d'un artefact | Utilisateur auteur du commit | « Approuver » est désactivé avant tout clic, avec la raison en infobulle (jrn-003) |
| st24 | Page d'un artefact | Seuil de la validation à quatre yeux atteint | « Approuver » est désactivé, « Déjà approuvé — le seuil four-eyes requis est atteint pour cette version du document » |
| st25 | Page d'un artefact | Synchronisation avec le dépôt Git en échec | « Commentaire non synchronisé » ou « Approbation non synchronisée », avec « Réessayer » ; rien n'est tracé (jrn-002) |
| st26 | Page d'un artefact | Première approbation sans seuil atteint | Statut agrégé « partiellement approuvé » : ce que voit l'utilisateur n'est pas décrit par les sources (jrn-002#q1) |
| st27 | Page d'un artefact | Petit écran | « BMAD-IHM n'est pas encore optimisé pour les petits écrans — veuillez utiliser un poste de travail. » |
| st28 | Page d'un artefact | Rôle sans action | Le cluster d'actions est absent pour l'Auditeur, l'Admin et le Lecteur non auteur |
| st29 | Page d'un artefact | Artefact terminé | Le bouton « Demander modification » apparaît, sauf pour l'Auditeur et l'Admin `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-detail/artifact-detail.component.html`) |
| st30 | Changements en cours | Aucune demande en cours | « Aucun changement en cours » et « Il n'y a pas de demande de modification en attente pour ce projet. » `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/changes-list/changes-list.component.html`) |
| st31 | Provisioning | Aucun projet onboardé | « Aucun projet onboardé » et « Onboardez un premier projet pour le voir apparaître ici. » `[observé]` (`bmad-ihm:frontend/src/app/features/admin/provisioning/provisioning.component.html`) |
| st32 | Assistant d'onboarding | Nom déjà pris, requis, vérification en cours ou échouée | « Ce nom de projet est déjà utilisé par un autre projet. », « Le nom du projet est requis. », « Vérification du nom… », « Vérification du nom échouée — réessayez. » `[observé]` (`bmad-ihm:frontend/src/app/features/admin/onboarding-wizard/steps/project-identity-step/project-identity-step.component.html`) |
| st33 | Assistant d'onboarding | Adresse du dépôt invalide ou connexion refusée | Message « URL invalide » avec les deux formes acceptées, ou bandeau d'erreur avec « Réessayer » ; l'étape reste incomplète |
| st34 | Assistant d'onboarding | Groupe introuvable | Bandeau d'erreur avec « Réessayer » ; l'étape reste incomplète |
| st35 | Assistant d'onboarding | Onboarding en cours, réussi ou en échec | Barre de progression ; puis « Projet » suivi de son nom, « onboardé — » et le nombre d'artefacts indexés sur le total, avec le nombre d'avertissements ; ou bandeau d'erreur avec « Réessayer » `[observé]` (`bmad-ihm:frontend/src/app/features/admin/onboarding-wizard/steps/review-step/review-step.component.html`) |
| st36 | Détail d'un projet (administration) | Projet introuvable ou inaccessible | « Projet introuvable ou inaccessible. » `[observé]` (`bmad-ihm:frontend/src/app/features/admin/project-detail/project-detail.component.html`) |
| st37 | Détail d'un projet (administration) | Rotation en échec | Bandeau d'alerte avec le titre, le détail, « Réessayer » et « ou contactez votre SRE Vault » |
| st38 | Journal système | Aucun événement | « Aucun événement pour ces filtres. » `[observé]` (`bmad-ihm:frontend/src/app/features/admin/system-logs/system-logs.component.html`) |
| st39 | Tous | Authentification indisponible | La page de blocage affiche le problème et « Réessayer » |
| st40 | Tous | Aucun rôle | La page de blocage affiche le problème et « Contactez votre Admin BMAD-IHM » |
| st41 | Tous | Mode dégradé | Le bandeau signale la lecture seule ; les boutons restent actifs (`experience#q6`) |
| st42 | Tous | Session expirée | Une réponse 401 renvoie à la racine, donc à la connexion `[observé]` (`bmad-ihm:frontend/src/app/core/auth/auth.interceptor.ts`) |

## Identifiants de test

| Écran | Élément | data-testid |
|---|---|---|
| sc2 | Tableau « À valider » | `validator-dashboard-artifacts-table` |
| sc2 | Bouton « Ouvrir » d'une ligne | `validator-dashboard-open-button` |
| sc2 | Message « Vous êtes à jour » | `validator-dashboard-empty-message` |
| sc2 | Bouton « Charger plus » | `validator-dashboard-load-more-button` |
| sc3 | Bouton « Exporter pour audit » | `auditor-dashboard-export-button` |
| sc3 | Synthèse de l'intégrité de la chaîne | `auditor-dashboard-chain-summary` |
| sc3 | Tuile d'un projet | `auditor-dashboard-project-tile` |
| sc4 | Bouton « Exporter pour audit » de l'en-tête | `export-forensic-button` |
| sc4 | Rail de projets | `artifact-list-project-rail` |
| sc4 | Filtre de statut | `artifact-list-status-filter` |
| sc4 | Filtre de validation | `artifact-list-validation-filter` |
| sc4 | Champ de recherche | `artifact-list-search-field` |
| sc4 | Carte d'artefact | `artifact-list-card` |
| sc4 | Message « Aucun artefact ne correspond à ces critères. » | `artifact-list-empty-message` |
| sc4 | Bouton « Ouvrir » d'une carte | `artifact-list-open-button` |
| sc5 | Contenu rendu de l'artefact | `artifact-detail-content` |
| sc5 | Bouton « Commenter » | `artifact-detail-comment-button` |
| sc5 | Bouton « Rejeter » | `artifact-detail-reject-button` |
| sc5 | Bouton « Approuver » | `artifact-detail-approve-button` |
| sc5 | Zone de saisie du commentaire | `artifact-detail-comment-field` |
| sc5 | Bouton « Publier le commentaire » | `artifact-detail-comment-submit-button` |
| sc5 | Choix du type d'approbation | `artifact-detail-approval-type-choice` |
| sc5 | Historique d'événements | `artifact-detail-audit-trail` |
| sc5 | Badge d'état de chaîne | `artifact-detail-chain-state-badge` |
| sc5 | Bouton « Demander modification » | `artifact-detail-change-request-button` |
| sc12 | Zone de saisie du motif | `rejection-dialog-reason-field` |
| sc12 | Bouton « Soumettre » | `rejection-dialog-submit-button` |
| sc13 | Bouton « Envoyer à un autre Validateur » | `sod-refusal-reroute-button` |
| sc13 | Liste « Envoyer à » | `sod-refusal-target-select` |
| sc14 | Champ « Titre » | `change-request-title-field` |
| sc14 | Champ « Description » | `change-request-description-field` |
| sc14 | Bouton « Créer la demande » | `change-request-submit-button` |
| sc6 | Tableau des demandes de modification | `changes-list-table` |
| sc6 | Message « Aucun changement en cours » | `changes-list-empty-message` |
| sc7 | Bouton « Onboarder un nouveau projet » | `provisioning-onboard-button` |
| sc7 | Tuile d'un projet | `provisioning-project-tile` |
| sc8 | Champ « Nom du projet » | `onboarding-name-field` |
| sc8 | Bouton « Tester la connexion » | `onboarding-test-connection-button` |
| sc8 | Bouton « Confirmer l'onboarding » | `onboarding-confirm-button` |
| sc9 | Bouton « Faire tourner les credentials Git » | `project-detail-rotate-button` |
| sc10 | Tableau des événements système | `system-logs-table` |
| sc10 | Bouton « Exporter en CSV » | `system-logs-export-button` |

## Interactions

- Un clic sur une tuile de projet, sur « Ouvrir » ou sur une ligne d'un tableau ouvre la cible ; il n'y a pas de double clic.
  Entrée et Espace activent une tuile `[observé]` (`bmad-ihm:frontend/src/app/shared/components/project-tile/project-tile.component.html`).
- Échap ferme la saisie d'un commentaire, le guide du rôle, le révélateur d'empreinte et la fenêtre de refus d'approbation `[observé]` (`bmad-ihm:frontend/src/app/shared/components/approval-cta-cluster/approval-cta-cluster.component.html`, `bmad-ihm:frontend/src/app/shared/components/role-guide-panel/role-guide-panel.component.ts`).
- Les filtres cochables et le choix de période s'appliquent sans bouton de validation ; la recherche attend 300 ms `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.ts`).
- Les listes de plus de 50 éléments sont paginées par curseur, 50 par page `[observé]` (même fichier).
- Un message bref disparaît seul après 4 à 8 secondes selon l'action et propose « Fermer » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/approval-cta-cluster/approval-cta-cluster.component.ts`).
- L'approbation, le rejet et l'export demandent chacun un geste explicite et distinct ; le rejet passe par une fenêtre qui demande un motif, l'abandon de l'onboarding par une fenêtre de confirmation.
- Les raccourcis clavier de la spécification (`?`, `g` puis `d`, `g` puis `l`, `j` et `k`, `c`) ne sont pas dans le code (`experience#q4`).

**Interdit partout :** un bouton d'action flottant, une feuille modale basse, une boîte de dialogue ouverte au-dessus d'une autre, un raccourci clavier pour « Approuver », une confirmation par double clic, une erreur qui disparaît seule, une information portée par la seule couleur `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/ux-design-specification.md`, sections Button Hierarchy, Feedback Patterns et Accessibility Considerations).

## Accessibilité

- **Niveau visé :** WCAG 2.1 niveau AA et RGAA 4 `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/ux-design-specification.md`, section Accessibility Strategy, 2026-05-10) ; les contraintes d'entreprise n'en disent rien (non documenté), et le niveau reste à confirmer comme choix de l'équipe (`experience#q3`).
- La langue de la page est le français et le titre de page est descriptif `[observé]` (`bmad-ihm:frontend/src/index.html`).
- Un anneau de focus de 2 px en `md-sys-color-primary` apparaît sur les liens, boutons et éléments focalisables, au clavier seulement `[observé]` (`bmad-ihm:frontend/src/styles.scss`).
- L'ordre de focus du cluster d'actions est Commenter, Rejeter, Approuver ; la page d'un artefact expose un fil d'Ariane, une zone principale et un panneau complémentaire, chacun nommé `[observé]` (`bmad-ihm:frontend/src/app/shared/components/app-shell/app-shell.component.html`).
- Les fenêtres de refus d'approbation et du révélateur d'empreinte piègent le focus ; le guide du rôle ne le piège pas, par choix `[observé]` (`bmad-ihm:frontend/src/app/shared/components/sod-rejection-banner/sod-rejection-banner.component.html`).
- Une erreur grave est annoncée immédiatement, une mise à jour courante poliment ; un état n'est jamais porté par la seule couleur : badge de chaîne et badge du dépôt portent une icône, un libellé et un nom accessible complet `[observé]` (`bmad-ihm:frontend/src/app/shared/components/chain-state-badge/chain-state-badge.component.html`).
- Un bouton désactivé porte sa raison, lue au lecteur d'écran, pour « Approuver » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/approval-cta-cluster/approval-cta-cluster.component.html`).
- Les animations sont retirées quand l'utilisateur les réduit `[observé]` (`bmad-ihm:frontend/src/styles/patterns.scss`).
- Les champs du formulaire de demande de modification et du motif de rejet sont reliés à leur compteur et à leur état invalide ; ceux de l'assistant d'onboarding ne relient pas leurs messages d'erreur à leur champ `[observé]` (`bmad-ihm:frontend/src/app/shared/components/change-request-form/change-request-form.component.html`, `bmad-ihm:frontend/src/app/features/admin/onboarding-wizard/steps/role-mapping-step/role-mapping-step.component.html`).
- L'audit préliminaire par lecture du code du 2026-09-07 relève des écarts (étapes de l'assistant non annoncées, liens externes sans mention, absence de lien d'évitement) `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/audit-rgaa-preliminaire-code-2026-09-07.md`) ; deux de ses constats majeurs, la langue et le titre de page, sont corrigés dans le code.
  L'audit par un tiers n'a pas eu lieu (PRD, `prd#q7`).
- Les liens d'évitement et l'alerte avant expiration de session prévus par la spécification sont absents du code (`experience#q4`, `experience#q5`).

## Adaptation aux écrans

| Taille ou appareil | Comportement |
|---|---|
| 1920 px et plus | Le panneau d'historique de la page d'un artefact passe à 360 px `[observé]` (`bmad-ihm:frontend/src/app/shared/components/app-shell/app-shell.component.scss`) |
| De 1366 à 1919 px | Disposition standard, panneau d'historique de 320 px |
| De 1024 à 1365 px | Panneau d'historique réduit à 280 px |
| Sous 1024 px | La page d'un artefact affiche le message de petit écran à la place du contenu ; les autres écrans n'ont pas ce garde (`experience#q12`) |
| Sous 1280 px | Dans la liste des artefacts, le panneau « Vue d'ensemble » passe sous le contenu, en pleine largeur `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.scss`) |
| Sous 960 px | Dans la liste des artefacts, le rail passe au-dessus du contenu, sur une seule colonne |

## Questions ouvertes

- **q1** · 2026-10-20 · open · L'écran « À propos » (route /about, qui détaille la résidence des données, la conformité et la mention juridique des approbations) n'est atteint par aucun lien de l'interface ni par aucune journey : comment l'utilisateur y accède-t-il, et à qui s'adresse-t-il ? Rien dans les templates ne pointe vers cette route (bmad-ihm:frontend/src/app/app.routes.ts, bmad-ihm:frontend/src/app/app.component.html).
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q2** · 2026-10-20 · open · Quelles journeys passent par les écrans Mes projets (Lecteur), Détail d'un projet en administration (rotation des credentials Git), Journal système et Guide du rôle ? Aucune journey ne les atteint aujourd'hui : faut-il écrire une journey pour le Lecteur et pour l'exploitation par l'Admin, ou ces écrans sont-ils des surfaces d'appui ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q3** · 2026-10-20 · open · L'équipe confirme-t-elle WCAG 2.1 niveau AA et RGAA 4 comme niveau d'accessibilité visé ? Seule la spécification UX (2026-05-10) le pose ; les contraintes d'entreprise ne disent rien de l'accessibilité (non documenté) et aucun audit par un tiers n'a eu lieu. Une fois confirmé, ce niveau est à enregistrer comme décision.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q4** · 2026-10-20 · open · Les raccourcis clavier (? pour la liste, g puis d, g puis l, j et k, c pour commenter) et les liens d'évitement (« Aller au contenu principal », « Aller à l'audit trail ») prévus par la spécification UX sont absents du code (aucun gestionnaire de touche global ni lien d'évitement dans bmad-ihm:frontend/src/app). Restent-ils voulus pour le produit ? Le constat 10 de l'audit préliminaire du 2026-09-07 signale aussi l'absence de lien d'évitement.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q5** · 2026-10-20 · open · Que voit l'utilisateur quand sa session approche de l'expiration ? La spécification UX prévoit une alerte 5 minutes avant, avec une option « Prolonger » ; le code renvoie simplement à la connexion sur une réponse 401 (bmad-ihm:frontend/src/app/core/auth/auth.interceptor.ts). Une saisie en cours (commentaire, motif) est-elle perdue dans ce cas ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q6** · 2026-10-20 · open · Le mode dégradé (Ping Identity indisponible) doit-il désactiver les actions qui modifient (Approuver, Rejeter, Commenter, Exporter, Onboarder, Demander modification) ? Le bandeau annonce « mode lecture seule actif » et une directive existe pour désactiver ces boutons (bmad-ihm:frontend/src/app/shared/a11y/disable-in-degraded-mode.directive.ts), mais aucun template ne l'emploie : les boutons restent actifs. Ce comportement est à confirmer, puis à décrire par un requirement de cap-acces.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q7** · 2026-10-20 · open · Le guide du rôle contient des consignes qui ne correspondent plus aux écrans ni au PRD : il demande à l'Admin d'utiliser « Ajouter un projet » (le bouton s'appelle « Onboarder un nouveau projet »), dit qu'une demande de modification « génère automatiquement une PR Git » (le produit n'écrit rien dans le dépôt, q4 du PRD) et renvoie à une section « Changements appliqués sur ce projet » (le cockpit affiche « Changements appliqués » avec un texte provisoire) (bmad-ihm:frontend/src/app/shared/components/role-guide-panel/role-guide-panel.component.ts). Qui met à jour ce contenu et d'après quelle source ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q8** · 2026-10-20 · open · La table des matières à gauche de l'artefact et la disposition en trois zones prévues par la spécification UX (table des matières, contenu, historique) sont-elles toujours voulues ? Le code n'a que deux zones, contenu et historique, et la cible de la table des matières (tiroir sous 1366 px) n'existe pas (bmad-ihm:frontend/src/app/shared/components/app-shell/app-shell.component.html).
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q9** · 2026-10-20 · open · Le bloc « Changements appliqués » du Cockpit forensique affiche « Aucun changement à afficher pour le moment (Epic 5) » : ce texte provisoire, qui cite un epic du suivi de livraison, est visible de l'Auditeur alors que le suivi de livraison marque l'epic terminé (bmad-ihm:frontend/src/app/features/dashboard/auditor-dashboard/auditor-dashboard.component.html). Le bloc doit-il lister les demandes de modification terminées, comme la spécification UX le prévoit, ou être retiré ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q10** · 2026-10-20 · open · Les identifiants de test de ce document sont à ajouter dans le code : une seule balise data-testid existe aujourd'hui, export-forensic-button, sur le bouton d'export de la liste des artefacts (bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.html), et son nom ne suit pas la forme écran puis élément. Garde-t-on ce nom tel quel, puisqu'un test peut déjà le cibler, et qui ajoute les autres au fil des tickets ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q11** · 2026-10-20 · open · Plusieurs libellés de l'interface s'écartent du product glossary ou de la spécification UX : « Administrateur » (pastille de rôle) pour Admin, « Ségrégation des Devoirs » pour séparation des tâches, « four-eyes » pour validation à quatre yeux, « Changements en cours » et le titre anglais d'une demande de modification pour demande de modification, et des boutons « OK », « Confirmer » et « Soumettre » que la spécification proscrit au profit de l'action précise. Le message de succès de l'approbation n'a pas non plus la forme de la spécification (« entrée tracée journal » au lieu de « dans le journal »). Quels libellés l'équipe veut-elle retenir ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q12** · 2026-10-20 · open · Le message de petit écran n'existe que dans la page d'un artefact (shell de l'artefact) : sous 1024 px, les autres écrans (tableaux de bord, liste des artefacts, administration) s'affichent sans garde. La spécification prévoit un message bloquant pour tout le produit, avec un texte différent (« optimisé pour poste fixe (≥ 1024px) »). Où doit-il s'appliquer, et avec quel texte ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q13** · 2026-10-20 · open · Quels états de chargement et d'erreur les écrans Mes projets, Cockpit forensique (indicateurs et tuiles) et Provisioning doivent-ils montrer ? Leurs templates n'en portent aucun : seul le tableau de bord du Validateur a « Chargement… » et « Erreur de chargement » (bmad-ihm:frontend/src/app/features/dashboard/reader-dashboard/reader-dashboard.component.html, bmad-ihm:frontend/src/app/features/admin/provisioning/provisioning.component.html). La liste des artefacts a aussi un filtre de statut qui démarre sur « En revue » pour tous les rôles, alors que la spécification donne « tous statuts » à l'Auditeur.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
