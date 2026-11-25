---
id: cap-navigation
type: capability
title: Navigation entre les artefacts
status: active
template_version: 4
without_journey: null
---

# cap-navigation · Navigation entre les artefacts

## Finalité

**Intention :** Un product owner ou un business analyst peut retrouver un artefact, parcourir ses liens et organiser son espace de consultation sans perdre le travail en cours.

**Réussite :** Pour un artefact qui a des liens, la page montre chacun de ses liens sortants et entrants, et le graphe local le relie à chacun d'eux.

## Utilisateurs servis

- **Product owner** et **business analyst** : suivent les liens d'un artefact sans chercher ses ID à la main `[déclaré]` (cadrage d'agf-studio, 2026-10-20).

## Frontière

**Inclut :**

- Le repérage dans l'arbre Méthode et dossiers du vault, écrits tels que la méthode les renvoie, et la recherche par titre ou ID.
- Le masquage et la restauration des panneaux avec conservation de leur état de travail.
- Les liens sortants d'un artefact, lus dans ses champs de lien.
- Les liens entrants, calculés à la lecture.
- Le graphe local, à côté de l'artefact lu.
- Le graphe global de tous les artefacts du vault.

**N'inclut pas :**

- L'aperçu de ce qui existe, de ce qui est en cours et de ce qui est prévu, par type et par statut (voir `cap-consultation`).
- Le rendu du contenu d'un artefact et de son frontmatter (voir `cap-consultation`).
- Les explications de la méthode et la lecture en onglets (voir `cap-consultation`).
- Le sujet de travail et les messages de la conversation (voir `cap-super-agent`).
- L'historique d'un artefact et le journal des décisions (voir `cap-historique`).
- Créer, modifier ou supprimer un lien à la main : ce sont les agents qui écrivent les artefacts (voir `cap-super-agent`, `prd#d12`).

## Contraintes

- Les liens se lisent par ID, ne sont écrits que du côté qui dépend, et les liens inverses se calculent (source : `agf-method/help/artefacts.md`, section Les liens).

## Provenance

- Cadrage d'agf-studio, product owner d'agf-studio, 2026-10-20 (`src-001`, transcription : « voir tous les artefacts reliés, avec un petit graphe sur le côté » et « le graphe global de tous les artefacts », ce dernier « plus pour le plaisir qu'autre chose ») `[déclaré]`
- `agf-method/help/artefacts.md`, section Les liens `[document]`

## Décisions

- **d1** · 2026-10-20 · Une mention d'ID dans le corps d'un artefact n'est pas un lien : seuls les champs de lien du frontmatter forment les liens et les graphes.
  - Raison : La règle de la méthode : un lien est écrit une seule fois, du côté qui dépend, dans un champ de lien (agf-method/help/artefacts.md [document]) ; l'architecture l'enregistre dans adr-016, à confirmer par le product owner.
  - Décidé par : exécution headless
- **d2** · 2026-10-20 · Passage au statut active confirmé : la capability passe de `draft` à `active` une fois que l'analyste a approuvé le squelette de capability ; `agf-onboarding` crée la capability directement `active`, après l'approbation de toute la liste par l'analyste (D71). ; L'identifiant est `cap-<nom-descriptif>` (ASCII en minuscules, mot français), unique et identique au nom du dossier ; `cap-nfr` est réservé aux non-functional requirements du produit entier. ; Le squelette de capability énonce une intention et au moins une ligne d'inclusion ou d'exclusion ; le signal de succès et les utilisateurs servis sont facultatifs.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d3** · 2026-10-29 · La frontière inclut désormais le repérage par arbre et recherche, ainsi que la conservation de l'état lors du masquage des panneaux. La lecture en onglets et les explications de la méthode restent dans cap-consultation ; le sujet de travail appartient à cap-super-agent.
  - Raison : Répartition du besoin autorisé par experience#d19, experience#d20 et experience#d21 pour spécifier ftr-011 ; les requirements nouveaux restent proposed et aucun comportement existant n'est retiré.
  - Décidé par : business analyst
- **d4** · 2026-10-29 · Revue adversarial de l'extension de frontière : verdict global excellent ; frontière et cohérence avec experience#d19, experience#d20 et experience#d21 solides, aucun constat.
  - Raison : Revue indépendante des modifications du squelette seulement ; ne vaut ni activation des nouveaux requirements ni preuve de réalisation.
  - Décidé par : business analyst
- **d5** · 2026-11-11 · La ligne de frontière sur l'arbre est corrigée en place : « l'arbre Méthode et dossiers du vault, écrits tels que la méthode les renvoie » remplace « l'arbre Méthode, Product Knowledge et Product Delivery ». Le périmètre ne change pas ; le libellé suit la décision du product owner du 2026-11-11 (req-109 remplace req-076).
  - Raison : Les noms Product Knowledge et Product Delivery sont des noms d'affichage retirés jusqu'à ce que la méthode les fournisse (req-076#d4) ; la frontière nommait encore l'ancien arbre.
  - Décidé par : exécution headless

## Questions ouvertes
