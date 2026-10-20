---
type: design
title: Design de BMAD-IHM
status: draft
template_version: 2
---

# Design de BMAD-IHM

## Marque et style

- **Socle :** Angular Material 20.2 (thème Material 3) et Angular CDK 20.2 `[observé]` (`bmad-ihm:frontend/package.json`, `bmad-ihm:frontend/src/styles.scss`).
  Le design system de l'entreprise, déclaré obligatoire pour toute UI dans `ck:6-developpement-frontend-angular` · `7599d1c` `[document]`, n'est pas employé : aucune exception n'est écrite (`design#q1`).

BMAD-IHM est un outil de gouvernance pour une banque régulée : un « document enterprise sobre » dont l'historique d'événements reste toujours visible à côté du contenu `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/ux-design-specification.md`, 2026-05-10, section Chosen Direction).
Il doit donner une impression de sobriété confiante : neutres froids dominants, un seul bleu institutionnel, des couleurs réservées à des états et jamais décoratives `[document]` (même source, section Color System).
Il s'inspire de Stripe, Linear et Vercel sans prétendre à leur finition `[document]` (même source, section Design System Foundation).
Il n'est pas une application grand public : pas de bouton d'action flottant, pas de feuille modale basse, pas de coin très arrondi, pas de dégradé saturé, pas de mode sombre en v1 `[document]` (même source, sections Customization Strategy et Évolution 2026-09-02) ; le code est mono-thème clair `[observé]` (`bmad-ihm:frontend/src/styles.scss`, `color-scheme: light`).
Les tokens vivent dans `frontend/src/styles/tokens/` ; les noms ci-dessous sont ceux du code, sans le préfixe `--` (`design#q2`).

## Couleurs

| Token | Valeur | Usage | Jamais pour |
|---|---|---|---|
| `md-sys-color-primary` | #1e40af | Action primaire, liens, anneau de focus, surtitre de page, projet actif `[observé]` (`bmad-ihm:frontend/src/styles/tokens/colors.scss`, `bmad-ihm:frontend/src/styles/patterns.scss`) | Un état (réussite, alerte, erreur) [hypothèse] |
| `md-sys-color-on-primary` | #ffffff | Texte sur `md-sys-color-primary` | Texte sur un autre fond [hypothèse] |
| `md-sys-color-primary-container` | #dbeafe | Statuts « Prêt pour dev » et « Validé », survol d'un bouton secondaire, sélection de texte `[observé]` (`bmad-ihm:frontend/src/styles/tokens/colors.scss`) | Une alerte [hypothèse] |
| `md-sys-color-on-primary-container` | #1e3a8a | Texte sur `md-sys-color-primary-container` | Texte sur un autre fond [hypothèse] |
| `md-sys-color-surface` | #ffffff | Cartes, tables, feuille de contenu | Le fond de l'application, qui est `bmad-ground` [hypothèse] |
| `md-sys-color-on-surface` | #0f172a | Texte principal | Une information secondaire [hypothèse] |
| `md-sys-color-on-surface-variant` | #475569 | Texte secondaire, métadonnées, en-têtes de table | Une action [hypothèse] |
| `md-sys-color-outline` | #94a3b8 | Statut « Brouillon », filets, mentions discrètes | Du texte courant [hypothèse] |
| `bmad-ground` | #f6f8fb | Fond de l'application, en-têtes de table, survol de ligne `[observé]` (`bmad-ihm:frontend/src/styles/tokens/colors.scss`) | Le fond d'une carte [hypothèse] |
| `bmad-ground-2` | #eef2f8 | Pastille atténuée, statut « Non validé », fonds de puces | Un état d'alerte [hypothèse] |
| `bmad-border` | #e2e8f0 | Filets de tables, de cartes et de séparation | Un état [hypothèse] |
| `bmad-border-strong` | #cbd5e1 | Bordure des boutons secondaires | Un état [hypothèse] |
| `bmad-text-secondary` | héritée de `md-sys-color-on-surface-variant` | Alias gouverné du texte secondaire | Une valeur propre [hypothèse] |
| `md-sys-color-success` | #15803d | Chaîne intègre, statut « Terminé », approbation complète | Un avertissement ou une action [hypothèse] |
| `md-sys-color-success-container` | #dcfce7 | Fond des puces de réussite | Un avertissement [hypothèse] |
| `md-sys-color-on-success-container` | #14532d | Texte sur `md-sys-color-success-container` | Texte sur un autre fond [hypothèse] |
| `md-sys-color-warning` | #b45309 | Dépôt injoignable, mode dégradé, statut « En cours » | Une erreur bloquante ; la spécification interdit le rouge pour un avertissement `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/ux-design-specification.md`, section Feedback Patterns) |
| `md-sys-color-warning-container` | #fef3c7 | Fond des puces et bandeaux d'avertissement | Une erreur [hypothèse] |
| `md-sys-color-on-warning-container` | #78350f | Texte sur `md-sys-color-warning-container` | Texte sur un autre fond [hypothèse] |
| `md-sys-color-error` | #b91c1c | Rupture de chaîne, erreur de champ | Un fond plein sur une grande surface `[document]` (même source, section Color System) |
| `md-sys-color-error-container` | #fee2e2 | Fond de la puce d'erreur | Un avertissement [hypothèse] |
| `md-sys-color-on-error-container` | #7f1d1d | Texte sur `md-sys-color-error-container` | Texte sur un autre fond [hypothèse] |
| `md-sys-color-tertiary-auditor` | #7c3aed | Statut « En revue », compteur d'artefacts en revue | Un état de réussite ou d'erreur [hypothèse] |
| `md-sys-color-tertiary-auditor-container` | #ede9fe | Fond de la puce « En revue » | Un avertissement [hypothèse] |
| `md-sys-color-on-tertiary-auditor-container` | #4c1d95 | Texte sur `md-sys-color-tertiary-auditor-container` | Texte sur un autre fond [hypothèse] |
| `md-sys-color-partial` | #c2410c | Approbation partielle (validation à quatre yeux non atteinte) `[observé]` (`bmad-ihm:frontend/src/styles/tokens/colors.scss`) | Un statut du cycle de vie ; sa teinte est distincte de « En cours » et de « En revue » à dessein |
| `md-sys-color-partial-container` | #ffedd5 | Fond de la puce d'approbation partielle | Un avertissement [hypothèse] |
| `md-sys-color-on-partial-container` | #7c2d12 | Texte sur `md-sys-color-partial-container` | Texte sur un autre fond [hypothèse] |

La colonne « Jamais pour » marquée `[hypothèse]` est déduite de l'« usage exclusif » que la spécification donne à chaque couleur ; aucune source ne la formule couleur par couleur.
Les alias de statut (`bmad-status-*`, `bmad-chain-state-*`) reprennent les valeurs ci-dessus `[observé]` (`bmad-ihm:frontend/src/styles/tokens/colors.scss`).
Des couleurs sont écrites en dur dans des composants, hors tokens (`design#q4`) : voir « Composants ».

- `md-sys-color-on-primary` sur `md-sys-color-primary` : contraste visé 4,5:1 (8,59:1 annoncé par la spécification `[document]`).
- `md-sys-color-on-surface` sur `md-sys-color-surface` : contraste visé 4,5:1.
- `md-sys-color-on-surface-variant` sur `md-sys-color-surface` : contraste visé 4,5:1.
- Chaque couleur `on-…-container` sur son conteneur : contraste visé 4,5:1, vérifié par un test `[observé]` (`bmad-ihm:frontend/src/styles/tokens/colors.spec.ts`).

## Typographie

| Token | Police | Taille | Graisse | Interlignage | Usage |
|---|---|---|---|---|---|
| `md-sys-typescale-font-family-plain` | Inter, puis polices système | — | — | — | Tout le texte `[observé]` (`bmad-ihm:frontend/src/styles/tokens/typography.scss`) |
| `md-sys-typescale-font-family-mono` | JetBrains Mono, puis polices à chasse fixe | — | — | — | Empreintes, horodatages, identifiants `[observé]` (`bmad-ihm:frontend/src/app/shared/components/crypto-disclosure/crypto-disclosure.component.html`) |
| `md-sys-typescale-display-small` | Inter | 36 px | non définie | 1,5 | Titre de tableau de bord rare `[observé]` (`bmad-ihm:frontend/src/styles/tokens/typography.scss`) |
| `md-sys-typescale-headline-large` | Inter | 28 px | non définie | 1,5 | Titre d'un artefact ouvert |
| `md-sys-typescale-title-large` | Inter | 18 px | non définie | 1,6 | Titres de cartes et de panneaux |
| `md-sys-typescale-body-medium` | Inter | 14 px | non définie | 1,6 | Texte courant de l'interface |
| `md-sys-typescale-body-small` | Inter | 12 px | non définie | 1,6 | Métadonnées, légendes, horodatages |

Les polices sont servies par le produit, sans chargement tiers `[observé]` (`bmad-ihm:frontend/public/fonts`, `bmad-ihm:frontend/src/styles/fonts.scss`).
Des tailles propres aux écrans sont écrites en dur dans `bmad-ihm:frontend/src/styles/patterns.scss` : titre de page 26 px en 700, surtitre 11 px en 700 et en capitales, titre de section 15 px en 700, valeur d'indicateur 28 px en 700 (`design#q3`).

## Mise en page et espacements

| Token | Valeur | Usage |
|---|---|---|
| `space-1` | 4 px | Écart minimal entre une icône et son libellé |
| `space-2` | 8 px | Remplissage compact, écart entre boutons |
| `space-3` | 12 px | Écart entre éléments alignés |
| `space-4` | 16 px | Remplissage de carte |
| `space-5` | 20 px | Écart vertical entre champs |
| `space-6` | 24 px | Écart entre composants, marge de page |
| `space-8` | 32 px | Écart entre blocs, remplissage de la feuille de contenu |
| `space-10` | 40 px | Écart entre sections |
| `space-12` | 48 px | Marges principales |
| `space-16` | 64 px | Respiration des tableaux de bord |

Échelle de base 4 px `[observé]` (`bmad-ihm:frontend/src/styles/tokens/spacing.scss`) ; les usages viennent de la spécification `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/ux-design-specification.md`, section Spacing & Layout Foundation).
La page d'un artefact est une feuille blanche de 880 px au plus, posée sur le fond `bmad-ground`, à côté d'un panneau d'historique de 320 px, porté à 360 px à partir de 1920 px et réduit à 280 px sous 1366 px `[observé]` (`bmad-ihm:frontend/src/app/shared/components/app-shell/app-shell.component.scss`).
La liste des artefacts d'un projet est une grille de trois colonnes : un rail de 280 px, le contenu, un panneau de 320 px `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.scss`).
La spécification prévoit aussi une table des matières à gauche de l'artefact `[document]` ; le code n'en porte pas (`experience#q8`).

## Élévation et profondeur

| Token | Valeur | Usage |
|---|---|---|
| `md-sys-elevation-0` | aucune ombre | Surfaces à plat |
| `md-sys-elevation-1` | `0 1px 2px` et `0 1px 3px`, teinte #0f172a à 6 % et 10 % | Cartes, tables, indicateurs, feuille de contenu |
| `md-sys-elevation-2` | `0 2px 4px` et `0 4px 8px`, teinte #0f172a à 6 % et 10 % | Survol d'un bouton primaire |
| `md-sys-elevation-4` | `0 4px 8px` et `0 8px 16px`, teinte #0f172a à 8 % et 12 % | Aucun usage trouvé dans les styles lus |

Ombres doubles et diffuses, limitées à trois niveaux `[observé]` (`bmad-ihm:frontend/src/styles/tokens/elevation.scss`).

## Formes

| Token | Valeur | Usage |
|---|---|---|
| `md-sys-shape-corner-extra-small` | 4 px | Aucun usage précisé par les sources ; l'anneau de focus écrit 4 px en dur |
| `md-sys-shape-corner-small` | 8 px | Cartes et conteneurs selon la spécification `[document]` |
| `md-sys-shape-corner-medium` | 12 px | Boutons selon la spécification `[document]` |
| `md-sys-shape-corner-large` | 16 px | Aucun usage précisé par les sources |

Pas de rayon de 24 px ou plus, pour ne pas ressembler à une application grand public `[observé]` (`bmad-ihm:frontend/src/styles/tokens/shape.scss`).
Le code écrit en dur 8 px sur les boutons du produit, 12 px sur les cartes et tables, 14 px sur la feuille de contenu et 999 px sur les pastilles `[observé]` (`bmad-ihm:frontend/src/styles/patterns.scss`, `bmad-ihm:frontend/src/app/shared/components/app-shell/app-shell.component.scss`) (`design#q5`).

## Composants

Repris du socle sans changement : barre d'outils, carte, champ de formulaire, liste de choix, case à cocher, bouton à bascule, table et pagination, assistant par étapes, boîte de dialogue, message bref, infobulle, panneau déroulant, barre et indicateur de progression, icône `[observé]` (`bmad-ihm:frontend/src/app/app.component.html`, `bmad-ihm:frontend/src/app/features/admin/onboarding-wizard/onboarding-wizard.component.html`).
Un bouton d'action flottant et une feuille modale basse sont interdits `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/ux-design-specification.md`, section Customization Strategy).

| ID | Composant | Anatomie et tokens | États visuels |
|---|---|---|---|
| cp1 | Shell de l'artefact | Fil d'Ariane de 48 px, feuille de contenu `md-sys-color-surface` sur `bmad-ground`, panneau d'historique de fond #fbfcfe écrit en dur `[observé]` (`bmad-ihm:frontend/src/app/shared/components/app-shell/app-shell.component.scss`) | Trois largeurs de panneau selon la taille d'écran ; sous 1024 px, le message de petit écran remplace tout |
| cp2 | Cluster d'actions de l'artefact | Groupe de boutons « Commenter », « Rejeter », « Approuver » : secondaire, secondaire, primaire ; zone de saisie de commentaire avec compteur `[observé]` (`bmad-ihm:frontend/src/app/shared/components/approval-cta-cluster/approval-cta-cluster.component.html`) | « Approuver » désactivé avec raison en infobulle ; confirmation « Approuvé — » en cours d'envoi ; « Envoi… » pendant l'envoi ; réponse seule en bouton secondaire |
| cp3 | Sélecteur de type d'approbation | Groupe de boutons radio « Design », « Compliance », « Architecture », puis « Annuler » et « Confirmer » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/approval-type-selector/approval-type-selector.component.html`) | Coché ou non ; « Envoi… » pendant l'envoi |
| cp4 | Fenêtre de refus d'approbation | Titre, raison, détail « Pourquoi ? » repliable, bouton primaire « Envoyer à un autre Validateur », bouton secondaire « Fermer », liste « Envoyer à » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/sod-rejection-banner/sod-rejection-banner.component.html`) | Chargement des Validateurs ; liste vide ; envoi en cours ; échec avec bandeau d'erreur |
| cp5 | Panneau d'historique d'événements | Titre, filtres de l'Auditeur, ligne par événement : point, icône d'origine, initiales, acteur, puce du type d'événement, horodatage, commentaire, empreinte `[observé]` (`bmad-ihm:frontend/src/app/shared/components/audit-trail-panel/audit-trail-panel.component.html`) | Squelette de trois lignes ; erreur avec « Réessayer » ; vide ; point vert pour une approbation ; commentaire replié ou déplié |
| cp6 | Badge d'état de chaîne | Icône, libellé, nombre d'entrées, date de vérification ; variantes panneau, ligne de liste et synthèse de tableau de bord `[observé]` (`bmad-ihm:frontend/src/app/shared/components/chain-state-badge/chain-state-badge.component.html`) | « Chaîne intègre » #D1FAE5 sur #065F46 ; « Rupture détectée » #FEE2E2 sur #7F1D1D ; « Vérification en cours » #F3F4F6 sur #374151 ; « Anomalie » #FEF3C7 sur #78350F, valeurs écrites en dur (`bmad-ihm:frontend/src/app/shared/components/chain-state-badge/chain-state-badge.colors.ts`) |
| cp7 | Révélateur d'empreinte | Bouton portant l'empreinte tronquée en `md-sys-typescale-font-family-mono` et un caret ; fenêtre avec type, horodatages UTC et local, empreinte complète, « Copier » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/crypto-disclosure/crypto-disclosure.component.html`) | Fermé ; ouvert, caret retourné ; « Copié ! » après copie |
| cp8 | Panneau de métadonnées | Puce de statut de validation, puce d'approbation, liste clé-valeur, lien d'empreinte `[observé]` (`bmad-ihm:frontend/src/app/shared/components/frontmatter-sidebar/frontmatter-sidebar.component.html`) | Valeur tronquée avec infobulle ; valeur inerte |
| cp9 | Rendu d'artefact | Bandeau de type, corps Markdown ; pour un long artefact, panneaux déroulants par section avec lien d'ancre ; en-tête propre à une demande de modification `[observé]` (`bmad-ihm:frontend/src/app/shared/components/markdown-polymorphic-renderer/markdown-polymorphic-renderer.component.html`) | Type reconnu ou « Type non reconnu » avec avertissement ; première section ouverte |
| cp10 | Tuile de projet | Carte cliquable : nom, nombre d'artefacts en revue, badge d'état du dépôt `[observé]` (`bmad-ihm:frontend/src/app/shared/components/project-tile/project-tile.component.html`) | Normale ; dépôt injoignable (modificateur dédié) ; focus au clavier |
| cp11 | Badge d'état du dépôt | Icône d'avertissement, libellé « Dépôt Git inaccessible », bouton « En savoir plus » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/repo-status-badge/repo-status-badge.component.html`) | Absent si le dépôt est actif ; détail replié ou déplié ; couleurs `md-sys-color-warning-container` et `md-sys-color-on-warning-container` (#FEF3C7, #78350F) |
| cp12 | Pastille de rôle | Libellé du rôle sur fond plein `[observé]` (`bmad-ihm:frontend/src/app/shared/components/role-chip/role-chip.colors.ts`) | Lecteur #37474F, Validateur #1B5E20, Auditeur #BF360C, Admin #4A148C, texte #FFFFFF, valeurs écrites en dur |
| cp13 | Guide du rôle | Bouton d'aide dans la barre d'outils, panneau flottant non modal titré « Guide — » suivi du rôle, avec des listes numérotées `[observé]` (`bmad-ihm:frontend/src/app/shared/components/role-guide-panel/role-guide-panel.component.html`) | Fermé ; ouvert sur fond transparent |
| cp14 | Bandeau de mode dégradé | Bande de texte « Ping Identity temporairement indisponible — mode lecture seule actif » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/degraded-mode-banner/degraded-mode-banner.component.html`) | Un seul état, #FEF3C7 sur #78350F |
| cp15 | Bandeau d'erreur | Titre, détail, « Pourquoi ? » repliable, « Réessayer » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/stripe-error-banner/stripe-error-banner.component.html`) | Un seul état, annoncé immédiatement |
| cp16 | Erreur de champ | Message court sous le champ en `md-sys-color-error` `[observé]` (`bmad-ihm:frontend/src/app/shared/components/inline-field-error/inline-field-error.component.html`) | Affiché ou absent |
| cp17 | État vide | Titre et message centrés `[observé]` (`bmad-ihm:frontend/src/app/shared/components/empty-state/empty-state.component.html`) | Un seul état |
| cp18 | Formulaire de demande de modification | Fenêtre : titre, description, bascule d'impact, artefact parent non modifiable, « Annuler » et « Créer la demande » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/change-request-form/change-request-form.component.html`) | Champ invalide ; compteur de caractères ; « Création en cours… » ; bandeau d'erreur |
| cp19 | Lien de demande de modification | Bouton portant une flèche et le titre, en variantes parent, enfant, multiple et lien rompu `[observé]` (`bmad-ihm:frontend/src/app/shared/components/change-link-badge/change-link-badge.component.html`) | Chargement (squelette) ; fenêtre de liste ouverte ; lien rompu avec avertissement |
| cp20 | Fenêtre de motif du rejet | Titre « Motif du rejet », zone de saisie avec compteur, « Annuler » et « Soumettre » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/rejection-dialog/rejection-dialog.component.html`) | Saisie invalide avec message ; « Envoi… » ; bandeau d'erreur |
| cp21 | Fenêtre de confirmation | Titre, message, bouton d'annulation, bouton de confirmation en couleur d'alerte du socle `[observé]` (`bmad-ihm:frontend/src/app/shared/components/confirm-dialog/confirm-dialog.component.html`) | Un seul état |
| cp22 | Page de blocage d'accès | Carte centrée : titre de premier niveau, détail, et soit « Contactez votre Admin BMAD-IHM », soit « Réessayer » `[observé]` (`bmad-ihm:frontend/src/app/shared/components/no-role-error/no-role-error.component.html`, `bmad-ihm:frontend/src/app/shared/components/ping-identity-unavailable/ping-identity-unavailable.component.html`) | Deux variantes : aucun rôle, authentification indisponible |
| cp23 | En-tête de page | Surtitre, titre de premier niveau, sous-titre de 62 caractères au plus `[observé]` (`bmad-ihm:frontend/src/styles/patterns.scss`) | Un seul état |
| cp24 | Bandeau de synthèse | Rangée de cartes : libellé, valeur, mention, filet d'accent à gauche `[observé]` (`bmad-ihm:frontend/src/styles/patterns.scss`) | Filet neutre, `md-sys-color-success`, `md-sys-color-tertiary-auditor`, `md-sys-color-warning` ou `md-sys-color-error` |
| cp25 | Table de données | Table à filets discrets, en-têtes en petites capitales sur `bmad-ground` `[observé]` (`bmad-ihm:frontend/src/styles/patterns.scss`) | Survol d'une ligne en `bmad-ground` ; sans transition si l'utilisateur réduit les animations |
| cp26 | Bouton du produit | Hauteur de 36 px (`design#q6`), coin de 8 px, deux variantes : primaire (`md-sys-color-primary`) et secondaire à bordure `bmad-border-strong` `[observé]` (`bmad-ihm:frontend/src/styles/patterns.scss`) | Survol ; désactivé à 50 % d'opacité ; appui décalé d'un pixel ; focus par anneau de 2 px |
| cp27 | Carte d'artefact | Colonne de type et de phase, titre avec mise en évidence de la recherche, auteur et ancienneté, puces de statut, de validation et de chaîne, bouton « Ouvrir » `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.html`) | Une couleur par statut ; « Ouvrir » désactivé pour l'Admin |
| cp28 | Rail de filtres | Trois zones : Projets, filtres cochables (Statut, Phase, Type, Validation), Auteur et Période `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.html`) | Filtre sans résultat atténué ; filtres vides masqués ou affichés ; « Réinitialiser » visible si un filtre est actif |

## À faire, à éviter

| À faire | À éviter |
|---|---|
| Employer un token pour toute couleur, taille ou ombre `[document]` (`bmad-ihm:frontend/src/styles/tokens/tokens.md`) | Écrire une valeur hexadécimale directement dans un composant |
| Doubler la couleur d'un état par une icône et un libellé `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/ux-design-specification.md`, section Accessibility Considerations) | Porter un état par la seule couleur |
| Réserver `md-sys-color-error` à une erreur ou une rupture, en accent ou en bordure | Un fond rouge sur une grande surface |
| Garder `md-sys-color-warning` pour un avertissement non bloquant | Employer le rouge pour un avertissement |
| Un seul bouton primaire par écran, sauf cas justifié `[document]` (même source, section Button Hierarchy) | Plusieurs boutons primaires en concurrence |
| Garder un anneau de focus de 2 px en `md-sys-color-primary` avec un retrait de 2 px | Supprimer l'anneau de focus sans équivalent visible |
| Donner à « partiellement approuvé » sa teinte propre `md-sys-color-partial` | La confondre avec « En cours » ou « En revue » |

## Questions ouvertes

- **q1** · 2026-10-20 · open · Le design system de l'entreprise (Propulsion 8.1.0, déclaré obligatoire pour toute UI dans ck:6-developpement-frontend-angular@7599d1c) n'est pas utilisé : le produit s'appuie sur Angular Material 20.2 avec des tokens propres (bmad-ihm:frontend/package.json, bmad-ihm:frontend/src/styles.scss). Le produit relève-t-il de ce standard ? Si oui, quelle exception acter, avec sa raison et une date de revue, ou quelle migration prévoir ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : oui
- **q2** · 2026-10-20 · open · Les tokens du code portent les noms de Material 3 et du produit (md-sys-color-primary, bmad-ground, space-4), alors que la convention de la méthode demande un préfixe de groupe (couleur-, espace-, rayon-, ombre-) pour un token propre au produit. Faut-il garder les noms du code, que les builders et les tests retrouvent dans le CSS, ou renommer ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q3** · 2026-10-20 · open · Quelle typographie fait foi ? La spécification UX donne des graisses (600 et 400) et des interlignages en pixels (44 px pour 36 px, 24 px pour 16 px), alors que le code ne définit que des rapports d'interlignage (1,5 et 1,6), aucune graisse dans les tokens, et écrit en dur des tailles propres aux écrans (26, 15, 11 et 28 px) dans bmad-ihm:frontend/src/styles/patterns.scss. Les rôles typographiques manquants (titres de section, surtitre, valeur d'indicateur) doivent-ils devenir des tokens ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q4** · 2026-10-20 · open · Des couleurs sont écrites en dur hors des tokens, alors que la spécification et la gouvernance des tokens l'interdisent : pastilles de rôle (#37474F, #1B5E20, #BF360C, #4A148C), états de chaîne (#D1FAE5, #065F46, #FEE2E2, #7F1D1D, #F3F4F6, #374151), fond du panneau d'historique (#fbfcfe). Faut-il les promouvoir en tokens, et les pastilles de rôle gardent-elles des couleurs hors de la palette ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q5** · 2026-10-20 · open · Quels rayons de coin font foi ? La spécification fixe 8 px pour les cartes et 12 px pour les boutons, alors que le code écrit en dur 8 px sur les boutons du produit, 12 px sur les cartes et tables, 14 px sur la feuille de contenu et 999 px sur les pastilles (bmad-ihm:frontend/src/styles/patterns.scss, bmad-ihm:frontend/src/app/shared/components/app-shell/app-shell.component.scss).
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q6** · 2026-10-20 · open · Quelle taille minimale pour les cibles cliquables ? La spécification annonce 44 px par 44 px pour l'accessibilité et 40 px de hauteur minimale pour les boutons, alors que le bouton du produit mesure 36 px de haut (bmad-ihm:frontend/src/styles/patterns.scss).
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
