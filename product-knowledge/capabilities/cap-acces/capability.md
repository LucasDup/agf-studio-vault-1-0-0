---
id: cap-acces
type: capability
title: Connexion et accès aux espaces
status: active
template_version: 4
without_journey: null
---

# cap-acces · Connexion et accès aux espaces

## Finalité

**Intention :** Un product owner ou un business analyst se connecte à agf-studio avec son compte GitHub d'entreprise, par le SSO de l'entreprise, et entre dans les espaces des trigrammes pour lesquels il a l'habilitation agf-studio.

**Réussite :** Une personne habilitée pour un trigramme entre dans l'espace de ce trigramme et dans aucun autre ; une personne sans habilitation, ou dont le compte GitHub n'appartient pas à l'organisation de l'entreprise, n'entre dans aucun espace.

## Utilisateurs servis

- **Product owner** et **business analyst** : se connectent une fois, puis passent d'un espace à l'autre parmi ceux de leurs trigrammes `[déclaré]` (product owner d'agf-studio, 2026-10-20).

## Frontière

**Inclut :**

- La connexion avec le compte GitHub d'entreprise, qui porte aussi la licence Copilot de l'utilisateur pour faire tourner les agents (`prd#d30`) ; tranche partagée : la tranche locale n'a pas de connexion (`prd#d32`).
- L'accès à l'espace d'un trigramme selon l'habilitation agf-studio de ce trigramme (`prd#d28`).
- Le choix de l'espace où entrer, parmi ceux auxquels l'utilisateur a accès.

**N'inclut pas :**

- L'ouverture, la configuration et la fermeture d'un espace (voir `cap-administration`).
- Une liste d'utilisateurs tenue dans agf-studio : l'accès suit l'annuaire de l'entreprise (`prd#d28`).
- Plus de deux rôles dans un espace : deux rôles, utilisateur et viewer (`prd#d51`) ; le périmètre du viewer reste à décider (`prd#q25`).

## Provenance

- PRD d'agf-studio, décisions `prd#d28`, `prd#d29` et `prd#d30` (product owner d'agf-studio, 2026-10-20) `[déclaré]`

## Décisions

- **d1** · 2026-10-20 · La capability est réécrite pour agf-studio le 2026-10-20 : elle décrit l'ouverture de l'application et l'arrivée sur un vault, à la place de l'authentification par l'annuaire de l'entreprise et des rôles de l'ancienne direction.
  - Raison : Cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, src-001), réorientation prd#d2. Ce qu'on abandonne : le SSO, le mapping rôle/groupe et la séparation des tâches ; l'existence d'une connexion reste une question pour l'Architect.
  - Décidé par : exécution headless
- **d2** · 2026-10-20 · Le squelette réécrit le 2026-10-20 est approuvé au titre de l'analyste par le coordinateur, faute d'analyste dans la boucle ; le product owner relit.
  - Raison : Revue 06r, constat 3 : une capability `active` suppose un squelette approuvé.
  - Décidé par : coordinateur
- **d3** · 2026-10-20 · La capability devient « Connexion et accès aux espaces » : connexion par le compte GitHub d'entreprise et le SSO, accès à l'espace d'un trigramme selon son habilitation agf-studio ; d1 reste l'historique de la réécriture précédente.
  - Raison : Réorientation d'agf-studio en plateforme (prd#d12) et décisions du product owner sur l'identité et l'accès (prd#d28, prd#d29, prd#d30) [déclaré] ; carte des capabilities approuvée par le product owner le 2026-10-20.
  - Décidé par : product owner d'agf-studio
- **d5** · 2026-10-22 · La connexion et l'accès à l'espace se livrent dans les deux tranches (prd#d41) : dans la tranche locale, connexion allumée, l'utilisateur se connecte en collant un jeton GitHub fine-grained de son compte et entre dans l'espace du trigramme démo si son login est sur la liste de la configuration du poste (req-058, req-042, adr-005, adr-025) ; dans la tranche partagée, il se connecte par le SSO de l'entreprise et l'habilitation suit l'annuaire (req-041, req-042, prd#d28, adr-003). Connexion éteinte, le réglage par défaut du poste, il n'y a aucune connexion et l'utilisateur est celui du poste (adr-025). La ligne de la frontière « tranche partagée : la tranche locale n'a pas de connexion (prd#d32) » ne vaut plus ; la capability étant active, son texte reste tel quel et cette décision porte le changement.
  - Raison : Décision du product owner d'agf-studio du 2026-10-22 (prd#d41) [déclaré] ; adr-005 et adr-025 acceptées.
  - Remplace : cap-acces#d4
  - Décidé par : business analyst (agf-capability, séance du product owner d'agf-studio)
_1 décision remplacée, voir l'historique._

## Questions ouvertes
