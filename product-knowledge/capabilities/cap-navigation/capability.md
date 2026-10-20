---
id: cap-navigation
type: capability
title: Navigation entre les artefacts
status: draft
template_version: 3
---

# cap-navigation · Navigation entre les artefacts

## Finalité

**Intention :** Un product owner ou un business analyst qui lit un artefact peut voir les artefacts qui lui sont reliés, dans les deux sens, dans un graphe local à côté de lui, parcourir tous les artefacts du vault dans un graphe global, et voir ce qui existe, ce qui est en cours et ce qui est prévu.

**Réussite :** Pour un artefact qui a des liens, la page montre chacun de ses liens sortants et entrants, et le graphe local le relie à chacun d'eux.

## Utilisateurs servis

- **Product owner** et **business analyst** : suivent les liens d'un artefact sans chercher ses ID à la main `[déclaré]` (cadrage d'agf-studio, 2026-10-20).

## Frontière

**Inclut :**

- Les liens sortants d'un artefact, lus dans ses champs de lien.
- Les liens entrants, calculés à la lecture.
- Le graphe local, à côté de l'artefact lu.
- Le graphe global de tous les artefacts du vault.
- Un aperçu de ce qui existe, de ce qui est en cours et de ce qui est prévu, par type et par statut.

**N'inclut pas :**

- Le rendu du contenu d'un artefact et de son frontmatter (voir `cap-consultation`).
- L'historique d'un artefact et le journal des décisions (voir `cap-historique`).
- Créer, modifier ou supprimer un lien : agf-studio est une vue en lecture `[document]` (`inbox/prd-suggestion.md`, Non-goals).

## Contraintes

- Les liens se lisent par ID, ne sont écrits que du côté qui dépend, et les liens inverses se calculent (source : `agf-method/help/artefacts.md`, section Les liens).

## Provenance

- Cadrage d'agf-studio, product owner d'agf-studio, 2026-10-20 (`inbox/cadrage-agf-studio-2026-10-20.md`, transcription : « voir tous les artefacts reliés, avec un petit graphe sur le côté » et « le graphe global de tous les artefacts », ce dernier « plus pour le plaisir qu'autre chose ») `[déclaré]`
- `agf-method/help/artefacts.md`, section Les liens `[document]`

## Questions ouvertes

- **q1** · 2026-10-20 · open · Les mentions d'un ID dans le texte d'un artefact comptent-elles comme des liens dans les graphes, ou seuls les champs de lien du frontmatter ? Le cadrage dit « tous les artefacts reliés » [déclaré] sans préciser ; les liens de la méthode sont les champs de lien, écrits du côté qui dépend [document] (agf-method/help/artefacts.md).
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : non
