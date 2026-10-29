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
Dans ftr-012, l'arbre de sc-017 remplace la liste exhaustive systématique ; les comptes et le filtre de req-030 restent sur l'aperçu et ouvrent la liste filtrée de sc-003 au centre. ftr-013 ajoute les invitations ; demande libre et raccourcis conversationnels restent la cible de ftr-011. Aucun faux état « aucune question » dans la tranche navigation.

## Composition de l’accueil

La photo IMG_4850 du 2026-10-29 inspire l’espace de respiration, une invitation claire et des actions courtes [document]. Son nom personnel, sa marque, ses dépenses et courbes ne sont pas des données du produit.

1. Nom du produit lu dans le PRD ; à défaut, nom de l’espace configuré. Titre « Reprendre le travail sur votre produit ». L’espace reste identifié.
2. Bloc unique « Questions à poursuivre » : première invitation avec l’action principale « Ouvrir la question », puis au plus deux invitations secondaires avec lien « Ouvrir ». Titre d’artefact, clé, texte de question, date et mention « Bloquante » si vraie ; le texte revient à la ligne. Pas de file dupliquée « Attend votre réponse » : aucune attribution personnelle ni attente d’agent n’est déduite des questions documentaires.
3. Cible ftr-011 : accès « Que souhaitez-vous faire ? », puis « Cadrer un besoin », « Préciser une question », « Comprendre la méthode ». Ils ouvrent la conversation à droite et préparent un brouillon visible et éditable, jamais envoyé implicitement. La demande libre appartient à son compositeur ; aucune seconde conversation n’est créée au centre. Dans ftr-013, simple mention « La conversation sera disponible dans une prochaine étape », sans champ factice ni bouton d’envoi.
4. « Artefacts du produit » : groupes et comptes par type/statut de design#cp15. Les pastilles de statut gardent leur filtre vers sc-003 ; les groupes sont informatifs. Ce sont des volumes, pas un pourcentage de réalisation. Ni courbes, ni consommation, ni score sans source et période réelles.

Sur petite largeur, les blocs s’empilent dans cet ordre sans défilement horizontal. Une seule action visuellement principale ; filtres utilisables au clavier, focus visible et retours asynchrones annoncés sans voler le focus.

## Accès depuis

L'espace ouvert par sc-001 ; la navigation commune de sc-017 (`experience#d20`).

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Chargement | Message d'état « Chargement… » à la place de l'aperçu `[hypothèse]` |
| st2 | Vault sans artefact | Message d'état « Ce vault ne contient aucun artefact. » ; aucun compte, et la liste n'a rien à montrer (`req-015#ac3`, `req-030#ac3`) (vaut aussi pour la liste de sc-003) |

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

Les raccourcis futurs suivent req-080 : contexte visible, confirmation avant changement avec brouillon ; Annuler conserve contexte et brouillon précédents. Une invitation seule ne déplace jamais le contexte de conversation.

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
- **d4** · 2026-10-29 · [déclaré] Mission 11 : la référence photographique conduit à l’identité du produit, une invitation principale et au plus deux autres dans « Questions à poursuivre », puis les volumes et filtres existants. ftr-013 livre la reprise sans conversation ; ftr-011 garde la demande libre et les raccourcis qui préparent un brouillon à droite. La résolution au clic montre aussi les questions archivées.
  - Raison : Le produit invite à une action réelle sans inventer attribution personnelle, avancement, consommation ni conversation disponible. Les décisions antérieures restent conservées ; la livraison de req-082 est désormais portée par ftr-013.
  - Décidé par : UX designer, délégation du product owner

## Questions ouvertes
