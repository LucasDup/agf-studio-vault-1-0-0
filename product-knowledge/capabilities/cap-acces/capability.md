---
id: cap-acces
type: capability
title: Accès à l'application et au vault
status: active
template_version: 3
---

# cap-acces · Accès à l'application et au vault

## Finalité

**Intention :** Un product owner ou un business analyst peut ouvrir l'application, qui l'amène aux vaults agf-method (voir `cap-administration`), pour voir la connaissance du produit, ce qui est en cours et ce qui est prévu.

## Utilisateurs servis

- **Product owner** et **business analyst** : ouvrent l'application, « s'y connectent » pour lire un vault `[déclaré]` (cadrage d'agf-studio, 2026-10-20).

## Frontière

**Inclut :**

- L'ouverture de l'application.
- Le moyen par lequel l'application sait qui l'utilise, si le produit en impose un (voir la question q4).

**N'inclut pas :**

- Le choix des vaults que l'application ouvre et l'arrivée sur un vault (voir `cap-administration`).
- La lecture d'un artefact (voir `cap-consultation`).
- Les quatre rôles applicatifs de l'ancienne direction (lecture, validation, audit, administration) et la séparation des tâches qui en découlait : ils ne font plus partie du produit (voir `prd#d2`).

## Provenance

- Cadrage d'agf-studio, product owner d'agf-studio, 2026-10-20 (`inbox/cadrage-agf-studio-2026-10-20.md`, transcription : « qu'ils s'y connectent pour voir la connaissance du produit ») `[déclaré]`
- PRD d'agf-studio, section Finalité : le code de départ exige une connexion et quatre rôles (`product-knowledge/PRD.md`) `[document]`

## Décisions

- **d1** · 2026-10-20 · La capability est réécrite pour agf-studio le 2026-10-20 : elle décrit l'ouverture de l'application et l'arrivée sur un vault, à la place de l'authentification par l'annuaire de l'entreprise et des rôles de l'ancienne direction.
  - Raison : Cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, inbox/cadrage-agf-studio-2026-10-20.md), réorientation prd#d2. Ce qu'on abandonne : le SSO, le mapping rôle/groupe et la séparation des tâches ; l'existence d'une connexion reste une question pour l'Architect.
  - Décidé par : exécution headless
- **d2** · 2026-10-20 · Le squelette réécrit le 2026-10-20 est approuvé au titre de l'analyste par le coordinateur, faute d'analyste dans la boucle ; le product owner relit.
  - Raison : Revue 06r, constat 3 : une capability `active` suppose un squelette approuvé.
  - Décidé par : coordinateur

## Questions ouvertes

- **q4** · 2026-10-20 · open · agf-studio exige-t-il une connexion de l'utilisateur, et par quel moyen (annuaire de l'entreprise ou autre), ou s'ouvre-t-il sans connexion ? Le cadrage dit « qu'ils s'y connectent » [déclaré] sans nommer de moyen ; le code de départ exige une connexion et quatre rôles [document] (PRD, Finalité) ; l'hébergement dans le réseau de l'entreprise (prd#q11) pèse sur la réponse.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
