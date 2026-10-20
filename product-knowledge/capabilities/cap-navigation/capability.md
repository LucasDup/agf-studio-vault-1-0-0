---
id: cap-navigation
type: capability
title: Navigation entre les artefacts
status: active
template_version: 3
---

# cap-navigation · Navigation entre les artefacts

## Finalité

**Intention :** Un product owner ou un business analyst qui lit un artefact peut voir les artefacts qui lui sont reliés, dans les deux sens, dans un graphe local à côté de lui et parcourir tous les artefacts du vault dans un graphe global.

**Réussite :** Pour un artefact qui a des liens, la page montre chacun de ses liens sortants et entrants, et le graphe local le relie à chacun d'eux.

## Utilisateurs servis

- **Product owner** et **business analyst** : suivent les liens d'un artefact sans chercher ses ID à la main `[déclaré]` (cadrage d'agf-studio, 2026-10-20).

## Frontière

**Inclut :**

- Les liens sortants d'un artefact, lus dans ses champs de lien.
- Les liens entrants, calculés à la lecture.
- Le graphe local, à côté de l'artefact lu.
- Le graphe global de tous les artefacts du vault.

**N'inclut pas :**

- L'aperçu de ce qui existe, de ce qui est en cours et de ce qui est prévu, par type et par statut (voir `cap-consultation`).
- Le rendu du contenu d'un artefact et de son frontmatter (voir `cap-consultation`).
- L'historique d'un artefact et le journal des décisions (voir `cap-historique`).
- Créer, modifier ou supprimer un lien à la main : ce sont les agents qui écrivent les artefacts (voir `cap-super-agent`, `prd#d12`).

## Contraintes

- Les liens se lisent par ID, ne sont écrits que du côté qui dépend, et les liens inverses se calculent (source : `agf-method/help/artefacts.md`, section Les liens).

## Provenance

- Cadrage d'agf-studio, product owner d'agf-studio, 2026-10-20 (`inbox/cadrage-agf-studio-2026-10-20.md`, transcription : « voir tous les artefacts reliés, avec un petit graphe sur le côté » et « le graphe global de tous les artefacts », ce dernier « plus pour le plaisir qu'autre chose ») `[déclaré]`
- `agf-method/help/artefacts.md`, section Les liens `[document]`

## Questions ouvertes

## Décisions

- **d1** · 2026-10-20 · Une mention d'ID dans le corps d'un artefact n'est pas un lien : seuls les champs de lien du frontmatter forment les liens et les graphes.
  - Raison : La règle de la méthode : un lien est écrit une seule fois, du côté qui dépend, dans un champ de lien (agf-method/help/artefacts.md [document]) ; l'architecture l'enregistre dans adr-031, à confirmer par le product owner.
  - Décidé par : exécution headless
- **d2** · 2026-10-20 · Passage au statut active confirmé : la capability passe de `draft` à `active` une fois que l'analyste a approuvé le squelette de capability ; `agf-onboarding` crée la capability directement `active`, après l'approbation de toute la liste par l'analyste (D71). ; L'identifiant est `cap-<nom-descriptif>` (ASCII en minuscules, mot français), unique et identique au nom du dossier ; `cap-nfr` est réservé aux non-functional requirements du produit entier. ; Le squelette de capability énonce une intention et au moins une ligne d'inclusion ou d'exclusion ; le signal de succès et les utilisateurs servis sont facultatifs.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
