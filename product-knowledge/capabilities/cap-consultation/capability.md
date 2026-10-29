---
id: cap-consultation
type: capability
title: Consultation des artefacts
status: active
template_version: 4
without_journey: null
---

# cap-consultation · Consultation des artefacts

## Finalité

**Intention :** Un product owner ou un business analyst peut comprendre la méthode et l'état de son produit, retrouver un point à poursuivre et lire l'artefact concerné sans éditeur markdown ni terminal.

**Réussite :** Pour un vault ouvert, l'aperçu montre le nombre d'artefacts par type et par statut ; pour un artefact donné, la page montre son type, son titre, sa pastille de statut, ses tags, son corps rendu et le chemin de son fichier source.

## Utilisateurs servis

- **Product owner** et **business analyst** : retrouvent un artefact dans la liste du vault et le lisent `[déclaré]` (cadrage d'agf-studio, 2026-10-20).

## Frontière

**Inclut :**

- La reprise du travail depuis l'aperçu vers l'artefact concerné et sa lecture en onglets.
- Les explications des rôles des agents, des artefacts et de leurs cycles de vie, et de la personnalisation de la méthode.
- Un aperçu de ce qui existe, de ce qui est en cours et de ce qui est prévu, par type et par statut, avec la liste des artefacts d'un statut.
- La liste des artefacts d'un vault, avec le type, le titre et le statut de chacun.
- La page d'un artefact : son frontmatter en tags et en pastilles de statut à code couleur, son corps rendu.
- Pour chaque élément affiché, le chemin de son fichier source et son type.

**N'inclut pas :**

- Les liens entre artefacts et les graphes (voir `cap-navigation`).
- L'arbre, la recherche et le masquage des panneaux (voir `cap-navigation`).
- L'historique git d'un artefact et le journal des décisions (voir `cap-historique`).
- L'ouverture d'un espace et l'affichage des repositories liés (voir `cap-administration`).
- La connexion et l'accès aux espaces (voir `cap-acces`).
- Éditer le markdown à la main : ce sont les agents qui écrivent les artefacts (voir `cap-super-agent`, `prd#d12`).
- La discussion avec les agents (voir `cap-super-agent`).

## Contraintes

- Le frontmatter n'est analysé que pour le rendu ; le reste d'un vault se lit par les scripts d'agf-method (source : `prd#d5`).

## Provenance

- Cadrage d'agf-studio, product owner d'agf-studio, 2026-10-20 (`src-001`, transcription : « le frontmatter doit être rendu avec des petits tags, des pastilles […] avec un code couleur ») `[déclaré]`
- PRD d'agf-studio, section Périmètre (`product-knowledge/PRD.md`) `[document]`

## Décisions

- **d1** · 2026-10-20 · La capability est réécrite pour agf-studio le 2026-10-20 : elle décrit la lecture d'un artefact d'un vault agf-method (frontmatter en tags et en pastilles de statut, corps rendu, fichier source), à la place de la consultation de l'ancienne direction.
  - Raison : Cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, src-001), réorientation prd#d2. Ce qu'on abandonne : les rôles Lecteur, Validateur et Auditeur, l'historique d'approbations et les tableaux de bord par rôle.
  - Décidé par : exécution headless
- **d2** · 2026-10-20 · Le squelette réécrit le 2026-10-20 est approuvé au titre de l'analyste par le coordinateur, faute d'analyste dans la boucle ; le product owner relit.
  - Raison : Revue 06r, constat 3 : une capability `active` suppose un squelette approuvé.
  - Décidé par : coordinateur
- **d3** · 2026-10-21 · [déclaré] (product owner d'agf-studio, 2026-10-21) Le code couleur des pastilles de statut est celui que DESIGN.md donne, par ses familles de badges (composant cp2) ; ce n'est plus une question de cette capability.
  - Raison : Le code couleur relève du design d'agf-studio avec le design system « Agentic Factory » (prd#d6) ; req-017#ac3 et req-017#ac4 fixent seulement que la couleur est la même pour tous les types et qu'elle diffère selon le statut. Répond à cap-consultation#q3.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d4** · 2026-10-21 · [déclaré] (product owner d'agf-studio, 2026-10-21) Les champs du frontmatter montrés en tags sont ceux que req-017 liste (le type, avec le statut en pastille) ; les champs de lien sont montrés en listes de liens (req-020, req-021), pas en tags.
  - Raison : req-017#ac1 pose le type en tag et le statut en pastille, et req-017#ac2 exclut les champs de lien des tags au profit des liens sortants (req-020) et entrants (req-021). Répond à cap-consultation#q4.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d5** · 2026-10-29 · La frontière inclut la reprise depuis l'aperçu, la lecture en onglets et les explications de la méthode. L'arbre, la recherche et le masquage relèvent de cap-navigation ; la conversation reste dans cap-super-agent.
  - Raison : Répartition du besoin autorisé par experience#d19, experience#d20 et experience#d21 pour spécifier ftr-011 ; les requirements nouveaux restent proposed et aucun comportement existant n'est retiré.
  - Décidé par : business analyst
- **d6** · 2026-10-29 · Revue adversarial de l'extension de frontière : verdict global excellent ; frontière et cohérence avec experience#d19, experience#d20 et experience#d21 solides, aucun constat.
  - Raison : Revue indépendante des modifications du squelette seulement ; ne vaut ni activation des nouveaux requirements ni preuve de réalisation.
  - Décidé par : business analyst

## Questions ouvertes
