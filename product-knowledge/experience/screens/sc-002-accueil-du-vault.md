---
id: sc-002
type: screen
title: "Accueil du vault"
status: draft
template_version: 2
journeys: [jrn-007, jrn-009, jrn-010]
prototype: null
---

# sc-002 · Accueil du vault

## Rôle

Lire l'aperçu : le nombre d'artefacts par type et par statut, regroupés en cours, prévu et en vigueur, et lister les artefacts d'un statut (`req-030`)
La cible est un récapitulatif de l'état du produit qui incite à reprendre un travail concret, par exemple répondre aux questions ouvertes d'une capability ; une invitation ouvre d'abord l'artefact concerné (`experience#d20`).
L’arbre remplace la liste exhaustive systématique. L’accueil livré commence par une demande de conversation ; les reprises, l’activité et les volumes restent des données réelles distinctes, sans envoi ni attribution personnelle supposés.

## Composition de l’accueil

[déclaré] L’alignement demandé reprend la maquette de référence (src-010, src-013) avec les données réellement disponibles. [observé] Front `4140e0b`, `vault-page`, `vault-overview` et `vault-activity`.

0. Bloc de bienvenue, au premier usage seulement (`req-103`, `ftr-028#d3`, `src-013` § 8.4.1) : en quatre phrases au plus, ce qu'est agf-studio et ce que contient le vault de l'espace d'après son état (le nombre d'artefacts, sans ID ni chemin de fichier), puis trois gestes dont le premier est le prochain pas calculé sur l'état du vault : ouvrir l'artefact de la première invitation de reprise avec son titre, sinon le PRD du produit ; les deux autres ouvrent le PRD puis la conversation. Un viewer n'a que deux gestes, sans la conversation. Un vault vide dit qu'il est vide et propose de commencer par la conversation. Le bloc se masque, et se retrouve par le lien « Bienvenue » de sc-017 ; il n'envoie rien et ne bloque rien. Les mots sont ceux d'un product owner seul : aucun mot de la méthode n'y est employé sans son explication à la demande (sc-017#st18). Son texte est un texte du produit, pas un mot de la méthode : `prd#d54` ne s'y applique pas.
1. Identité du produit et demande libre dans une colonne centrale aérée ; l’envoi est explicite, avec un bouton circulaire et un contexte de travail visible.
2. « Questions à poursuivre » : au plus trois liens compacts vers les références sélectionnées par le serveur. Le texte complet se lit dans l’artefact ciblé ; aucune attribution personnelle ni attente d’agent n’est déduite.
3. « Activité » : période de 60 jours UTC, bande quotidienne et trois tuiles avec petits histogrammes. « Vos conversations » porte sur la session authentifiée courante ; « Commits » sur l’historique principal du vault ; « Artefacts produits » sur les créations encore présentes dans le catalogue. Un renommage ne constitue pas une création. Ce n’est pas une mesure globale de tous les membres ni un indicateur de performance.
4. « Artefacts du produit » conserve les volumes par type/statut et le filtre vers sc-003. La progression de la méthode reste consultable séparément ; aucun pourcentage de réalisation n’est déduit de l’activité.

Le chargement des invitations, de l’activité Git et des conversations est indépendant. Une source inconnue ou indisponible affiche son état, jamais un faux zéro ; la bande indique quand ses données sont partielles. Les dates et comptes quotidiens sont lisibles au clavier et par leur nom accessible. Une petite commande Actualiser est proposée lorsqu’une lecture doit être reprise. Aucune note d’implémentation Git ne surcharge le bas des tuiles.

Sur une fenêtre de bureau compacte, les blocs s’empilent sans débordement du document. La navigation, la saisie et les liens restent utilisables au clavier.

## Accès depuis

L'espace ouvert par sc-001 ; la navigation commune de sc-017 (`experience#d20`).

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Chargement | Message d'état « Chargement… » à la place de l'aperçu `[hypothèse]` |
| st2 | Vault sans artefact | Message d'état « Ce vault ne contient aucun artefact. » ; aucun compte, et la liste n'a rien à montrer (`req-015#ac3`, `req-030#ac3`) (vaut aussi pour la liste de sc-003) |
| st3 | Activité en lecture | Période et attente annoncées, aucun zéro provisoire. |
| st4 | Activité partielle ou indisponible | Chaque source conserve son état ; les comptes connus restent distincts des tirets et du message d’indisponibilité. |
| st5 | Session ou espace changé, autorisation de lancement requise | Les lectures actives sont annulées et les anciens résultats effacés ; aucune activité de la session précédente n’est présentée. |
| st6 | Premier usage | Le bloc de bienvenue est le premier de l'accueil, au-dessus de la reprise du travail ; trois gestes, le premier étant le prochain pas du vault (`req-103#ac1`, `req-103#ac2`) |
| st7 | Premier usage, sans question à reprendre | Le premier geste ouvre le PRD du produit ; aucun geste ne désigne un travail inexistant (`req-103#ac3`) |
| st8 | Premier usage, vault vide | Le bloc dit que le vault est vide, sans compte ; le premier geste est d'ouvrir la conversation pour commencer (`req-103#ac4`, st2) |
| st9 | Premier usage, viewer | Deux gestes, sans la conversation ; aucune écriture n'est proposée (`req-103#ac5`) |
| st10 | Bienvenue masquée | L'accueil commence par la reprise du travail ; le lien « Bienvenue » de sc-017 rouvre le bloc (`req-103#ac6`, sc-017#st21) |
| st11 | Chiffres expliqués | Chaque tuile écrit ce qu'elle compte et les statuts qu'elle additionne ; chaque compte d'un type a pour nom accessible son compte, son type et son statut (`req-104#ac1`, `req-104#ac2`, `req-104#ac3`) |
| st12 | ID cité, titre connu ou non | Chaque ID cité dans une invitation est suivi du titre de son artefact ; un ID inconnu du catalogue reste seul, sans lien ni titre inventé (`req-106#ac1`, `req-106#ac2`, `req-106#ac3`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Aperçu du vault | `vault-home-overview` |
| Tuile d'indicateur d'un groupe de statuts | `vault-home-count-tile` |
| Ligne d'un type dans le décompte par type | `vault-home-type-row` |
| Nom d'un type dans sa ligne du décompte | `vault-home-type-name` |
| Compte d'un type pour un statut | `vault-home-type-status-count` |
| Choix d'un statut | `vault-home-status-filter` |
| Liste des artefacts du statut choisi | `vault-home-status-list` |
| Message de vault vide | `vault-home-empty-message` |
| Invitation à reprendre un travail sur un artefact (proposé) | `vault-home-resume-artifact` |
| Bloc unique des questions | `vault-home-resume-section` |
| État de la lecture des invitations | `vault-home-resume-status` |
| Relancer la lecture | `vault-home-resume-retry` |
| Question courante ou archivée dans la lecture centrale | `artifact-resolved-question` |
| Activité des 60 jours (présent dans le code) | `vault-activity` |
| Période d’activité (présent dans le code) | `activity-period` |
| Conversations de la session (présent dans le code) | `activity-conversations` |
| Commits du vault (présent dans le code) | `activity-commits` |
| Artefacts produits (présent dans le code) | `activity-artifacts` |
| Actualiser l’activité (présent dans le code) | `activity-retry` |
| Bloc de bienvenue du premier usage (proposé) | `vault-home-welcome` |
| Texte du bloc de bienvenue (proposé) | `vault-home-welcome-intro` |
| Un geste proposé par la bienvenue (proposé) | `vault-home-welcome-step` |
| Masquer la bienvenue (proposé) | `vault-home-welcome-dismiss` |
| Ce que compte une tuile : unité et statuts additionnés (proposé) | `vault-home-count-tile-scope` |
| ID cité dans une invitation (proposé) | `vault-home-ref-id` |
| Titre de l'artefact cité dans une invitation (proposé) | `vault-home-ref-title` |

## Interactions

L'invitation à reprendre ouvre l'artefact dans le panneau central selon les règles communes de sc-017, avant l'interaction avec l'agent.
Le nombre de questions résolues ne constitue pas une validation automatique de la capability ; la méthode garde ses conditions de passage au statut active (`experience#d20`).
Pour ftr-013 : au plus trois invitations, une par artefact ; questions bloquantes, puis anciennes, puis clé/question (ordre lexicographique des chaînes). Le serveur sélectionne ; le front conserve cet ordre. Ouvrir résout à nouveau la référence, sans message envoyé, dans le même onglet selon sc-017.

Une question ouverte devient visible. Une question répondue, abandonnée ou déplacée montre son état réel et son texte ; archivée, elle figure dans un encart « Question dans l’historique » du même onglet, même si le corps courant ne la contient plus. Réponse ou destination du déplacement apparaît si présente ; aucune destination n’est suivie automatiquement.

| Situation | Traitement de la reprise |
|---|---|
| Chargement | « Recherche des questions à poursuivre… », aucun zéro provisoire ; comptes indépendants |
| Disponible sans question | « Aucune question ouverte », accès aux artefacts conservé ; aucune activation déduite |
| Vault sans artefact confirmé | Message de st2, aucune invitation |
| Lecture incomplète, échec ou délai dépassé | « Les questions sont indisponibles pour le moment », « Réessayer » ; pas de sélection partielle présentée comme complète |
| Question devenue introuvable | « Cette question n’est plus disponible » ; artefact consultable s’il existe |
| Artefact disparu | État introuvable existant, sans redirection silencieuse |
| Résolution au clic indisponible | Erreur réessayable dans la lecture ciblée ; jamais assimilée à une question close ou ouverte |
| Nouvelle sélection ou changement d’espace | Les réponses dépassées ne changent ni espace, ni onglet actif, ni focus, conformément à req-087 |

Pour ftr-028 : une tuile écrit son chiffre, puis en petit « artefacts » et les statuts qu'elle additionne, tels que la méthode les écrit ; le compte d'un type reste une pastille suivie de son compte, avec un nom accessible complet. Les types et les statuts de l'accueil portent le contrôle d'explication de sc-017#st18, qui ne change pas le choix de statut. Les invitations écrivent chaque ID suivi du titre de son artefact (`design#cp13` pour la ligne de lien).

Les raccourcis conversationnels suivent req-080 : contexte visible, confirmation avant changement avec brouillon ; Annuler conserve contexte et brouillon précédents. Une invitation seule ne déplace jamais le contexte de conversation.

## Décisions

- **d1** · 2026-10-21 · L'état sc-002#st2 (vault sans artefact) reste sur sc-002 et vaut aussi pour la liste de sc-003 ; le tag [hypothèse] de la migration est retiré.
  - Raison : Il vient d'un état qui nommait sc-002 et sc-003 `[observé]` (experience d'avant la migration, commit 66f9d50). Son texte parle de l'aperçu (« aucun compte ») avant de parler de la liste, et sc-002 porte le message de vault vide de l'aperçu (`vault-home-empty-message`) : l'état se lit juste sur sc-002. Le message de la liste de sc-003 (`artifact-list-empty-message`) est celui de cet état, ce que la ligne écrit maintenant.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d2** · 2026-10-23 · Le décompte par type de ftr-010 ajoute deux éléments testables : la ligne d'un type (`vault-home-type-row`) et son nom (`vault-home-type-name`) ; `vault-home-type-status-count` reste l'identifiant du compte d'un statut dans cette ligne.
  - Raison : Le juge de test de ftr-010 a marqué à clarifier req-068#ac5, req-070#ac1, req-070#ac4, req-072#ac2, req-072#ac3, req-072#ac4 et req-073#ac5, dont les scénarios lisent la ligne et le nom d'un type que le catalogue ne déclarait pas (req-072#ac2 « Le décompte par type, en pastilles »). La ligne est un élément que le nouveau design ajoute (design#cp15), le compte déclaré ne suffit pas à la désigner.
  - Décidé par : UX designer
- **d3** · 2026-10-29 · [déclaré] Les comptes et le filtre restent dans l'aperçu ; la liste filtrée est au centre. Dans ftr-011 seulement, au plus trois invitations, une par artefact, triées bloquantes puis anciennes puis clé/question ; données indisponibles distinctes de zéro question. Ouvrir n'envoie rien.
  - Raison : Mission 01 ; req-082 précise les critères sans modifier req-030.
  - Décidé par : UX et produit, délégation du product owner
- **d5** · 2026-11-03 · [déclaré] L’accueil reprend la composition de la maquette avec demande libre en premier, liens compacts vers les questions à poursuivre, activité réelle puis volumes d’artefacts. [observé] Les trois tuiles et la bande portent sur 60 jours UTC : conversations de la session courante, commits du vault et artefacts créés encore présents. Les sources restent indépendantes ; indisponibilité ou lecture partielle ne devient jamais zéro. Aucun score ou consommation n’est inventé.
  - Raison : Alignement demandé sur la maquette et demande explicite de graphiques d’activité ; front 4140e0b, composants vault-page/vault-overview/vault-activity. Les invitations gardent leur résolution exacte, leur ordre et l’absence d’envoi implicite.
  - Remplace : sc-002#d4
  - Décidé par : UX designer, réconciliation des demandes du product owner
_1 décision remplacée, voir l'historique._

- **d6** · 2026-11-05 · [déclaré] L'accueil du premier usage ajoute un bloc de bienvenue en tête (sc-002#st6 à st10) : en quatre phrases au plus, ce qu'est agf-studio et ce que contient le vault d'après son état, puis trois gestes dont le premier est le prochain pas calculé sur l'état du vault ; un viewer n'a pas le geste de conversation ; le bloc se masque et se retrouve par un lien « Bienvenue ». Les tuiles disent ce qu'elles comptent (st11) et chaque ID cité porte le titre de son artefact (st12). Sept identifiants de test s'ajoutent. Le masquage est une commodité du navigateur de la personne [hypothèse] : agf-studio n'écrit rien dans le vault pour cela. Les trois gestes concilient « trois premiers gestes » de ftr-028 et « un prochain pas » : le premier est le prochain pas.
  - Raison : ftr-028#d3 (accueil du premier usage selon src-013 § 8.4.1, avant le guide de ftr-004), ftr-028#d4 (product owner seul, mots simples), prd#d54 (explications lues dans la méthode installée) ; req-103, req-104, req-106 ; revue du premier usage (src-014).
  - Décidé par : UX Designer, sur prd#d54

## Questions ouvertes
