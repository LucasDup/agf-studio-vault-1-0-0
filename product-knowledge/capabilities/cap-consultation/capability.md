---
id: cap-consultation
type: capability
title: Consultation des artefacts
status: active
template_version: 3
---

# cap-consultation · Consultation des artefacts

## Finalité

**Intention :** Un product owner ou un business analyst peut lire un artefact d'un vault agf-method, avec son frontmatter rendu en tags et en pastilles de statut et son corps rendu, sans éditeur markdown ni terminal.

**Réussite :** Pour un vault ouvert, l'aperçu montre le nombre d'artefacts par type et par statut ; pour un artefact donné, la page montre son type, son titre, sa pastille de statut, ses tags, son corps rendu et le chemin de son fichier source.

## Utilisateurs servis

- **Product owner** et **business analyst** : retrouvent un artefact dans la liste du vault et le lisent `[déclaré]` (cadrage d'agf-studio, 2026-10-20).
- **Autres rôles de la méthode** (UX Designer, Architect, PM) : lisent les mêmes artefacts `[hypothèse]` (voir `prd#q13`).

## Frontière

**Inclut :**

- Un aperçu de ce qui existe, de ce qui est en cours et de ce qui est prévu, par type et par statut, avec la liste des artefacts d'un statut.
- La liste des artefacts d'un vault, avec le type, le titre et le statut de chacun.
- La page d'un artefact : son frontmatter en tags et en pastilles de statut à code couleur, son corps rendu.
- Pour chaque élément affiché, le chemin de son fichier source et son type.

**N'inclut pas :**

- Les liens entre artefacts et les graphes (voir `cap-navigation`).
- L'historique git d'un artefact et le journal des décisions (voir `cap-historique`).
- Le choix des vaults que l'application ouvre et l'affichage des repositories liés (voir `cap-administration`).
- L'ouverture de l'application et la connexion (voir `cap-acces`).
- Éditer le markdown dans le produit : agf-studio est une vue en lecture `[document]` (`inbox/prd-suggestion.md`, Non-goals).
- La discussion avec le super agent (voir `cap-super-agent`).

## Contraintes

- Le frontmatter n'est analysé que pour le rendu ; le reste d'un vault se lit par les scripts d'agf-method (source : `prd#d5`).

## Provenance

- Cadrage d'agf-studio, product owner d'agf-studio, 2026-10-20 (`inbox/cadrage-agf-studio-2026-10-20.md`, transcription : « le frontmatter doit être rendu avec des petits tags, des pastilles […] avec un code couleur ») `[déclaré]`
- PRD d'agf-studio, section Périmètre (`product-knowledge/PRD.md`) `[document]`

## Décisions

- **d1** · 2026-10-20 · La capability est réécrite pour agf-studio le 2026-10-20 : elle décrit la lecture d'un artefact d'un vault agf-method (frontmatter en tags et en pastilles de statut, corps rendu, fichier source), à la place de la consultation de l'ancienne direction.
  - Raison : Cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, inbox/cadrage-agf-studio-2026-10-20.md), réorientation prd#d2. Ce qu'on abandonne : les rôles Lecteur, Validateur et Auditeur, l'historique d'approbations et les tableaux de bord par rôle.
  - Décidé par : exécution headless
- **d2** · 2026-10-20 · Le squelette réécrit le 2026-10-20 est approuvé au titre de l'analyste par le coordinateur, faute d'analyste dans la boucle ; le product owner relit.
  - Raison : Revue 06r, constat 3 : une capability `active` suppose un squelette approuvé.
  - Décidé par : coordinateur

## Questions ouvertes

- **q3** · 2026-10-20 · open · Quel code couleur donne-t-on aux statuts des artefacts (active, in-progress, draft, retired, dropped…), tous types confondus ? Le cadrage ne cite que « actif » et « encore en cours » [déclaré] ; les couleurs relèvent du design d'agf-studio, avec le design system « Agentic Factory » (prd#d6).
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q4** · 2026-10-20 · open · Quels champs du frontmatter s'affichent en tags, lesquels se masquent, et comment se présente un champ de lien ? Le cadrage dit « des petits tags, des pastilles » [déclaré] sans lister de champs ; req-017 pose le type et chaque ID d'un champ de lien en tags [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
