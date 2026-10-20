---
id: cap-historique
type: capability
title: Historique et journal des décisions
status: active
template_version: 3
---

# cap-historique · Historique et journal des décisions

## Finalité

**Intention :** Un product owner ou un business analyst peut voir comment un artefact a changé au fil du temps, avec qui l'a modifié et quand, lire ses changements en diff en ligne, et relire le journal des décisions du produit, pour comprendre pourquoi un artefact dit ce qu'il dit.

**Réussite :** Pour un artefact modifié plusieurs fois, la page liste ses modifications avec leur date et leur auteur, et montre le diff en ligne entre deux de ses versions.

## Utilisateurs servis

- **Product owner** et **business analyst** : relisent les changements d'un artefact et les décisions d'un produit `[déclaré]` (cadrage d'agf-studio, 2026-10-20, décision 3).

## Frontière

**Inclut :**

- L'historique d'un artefact, tiré de l'historique git du vault, avec la date et l'auteur de chaque modification.
- Le diff en ligne entre deux versions d'un artefact.
- Le journal des décisions : les décisions et les questions d'un artefact et celles de `product-delivery/history/`, avec leur date et leur rôle.

**N'inclut pas :**

- La chaîne de preuve de BMAD-IHM : journal chaîné et archivé, export forensique, validation à quatre yeux, demandes de modification `[déclaré]` (cadrage d'agf-studio, décision 3).
- Restaurer une version à la main : ce sont les agents qui écrivent les artefacts (voir `cap-super-agent`, `prd#d12`).
- Le rendu de la version courante d'un artefact (voir `cap-consultation`).

## Contraintes

- Si la façon dont la méthode construit son historique se prête mal à cet affichage, un gap est ouvert dans l'inbox de l'umbrella, sans contournement dans le produit (source : cadrage d'agf-studio, décision 3).

## Provenance

- Cadrage d'agf-studio, product owner d'agf-studio, 2026-10-20 (`inbox/cadrage-agf-studio-2026-10-20.md`, transcription : « voir l'historique d'un artefact au fil du temps en utilisant l'historique git […] une sorte de diff en ligne » ; décision 3) `[déclaré]`
- `agf-method/conventions.md`, section « The shared history » : l'historique partagé est `product-delivery/history/<nom>.md`, écrit par les scripts `[document]`

## Questions ouvertes

- **q1** · 2026-10-20 · open · Quel script d'agf-method donne l'historique git d'un artefact et le diff entre deux versions ? `vault_git.py --help` ne liste que status, save et init [observé] : aucune commande ne lit l'historique d'un fichier. Selon la décision 6 du cadrage [déclaré], la lacune est remontée comme feedback à agf-method et comme gap dans l'inbox de l'umbrella, pas comblée dans agf-studio.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
- **q2** · 2026-10-20 · open · Comment l'application désigne-t-elle qui a modifié un artefact : l'auteur du commit tel que git l'enregistre, ou un rôle ? Les artefacts de la méthode désignent les personnes par leur rôle, jamais par leur nom [document] (agf-method/conventions.md), alors que git enregistre le nom de l'auteur [hypothèse] ; le cadrage demande « qui a modifié » [déclaré].
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : non

## Décisions

- **d1** · 2026-10-20 · Passage au statut active confirmé : la capability passe de `draft` à `active` une fois que l'analyste a approuvé le squelette de capability ; `agf-onboarding` crée la capability directement `active`, après l'approbation de toute la liste par l'analyste (D71). ; L'identifiant est `cap-<nom-descriptif>` (ASCII en minuscules, mot français), unique et identique au nom du dossier ; `cap-nfr` est réservé aux non-functional requirements du produit entier. ; Le squelette de capability énonce une intention et au moins une ligne d'inclusion ou d'exclusion ; le signal de succès et les utilisateurs servis sont facultatifs.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
