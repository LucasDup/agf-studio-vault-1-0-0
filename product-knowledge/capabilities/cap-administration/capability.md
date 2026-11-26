---
id: cap-administration
type: capability
title: Administration des espaces
status: active
template_version: 4
without_journey: null
---

# cap-administration · Administration des espaces

## Finalité

**Intention :** L'utilisateur de l'espace d'un trigramme ouvre l'espace de son trigramme, y relie son vault et les repositories de code qu'il choisit, en fournissant les jetons GitLab de l'espace, et les membres de l'espace font évoluer la configuration d'agf-method de cet espace.

**Réussite :** Un espace ouvert par un utilisateur de l'espace montre son vault et les seuls repositories qu'il a choisis, avec le rôle de chacun, et les agents de l'espace appliquent la configuration d'agf-method de cet espace et aucune autre.

## Utilisateurs servis

- **Utilisateur de l'espace** : ouvre l'espace d'un trigramme, choisit les repositories à lier, saisit et renouvelle les jetons GitLab `[déclaré]` (product owner d'agf-studio, 2026-10-20 et 2026-11-01 ; `prd#d25`, `prd#d51`).
- **Product owner** et **business analyst** : voient les repositories liés et font évoluer la configuration d'agf-method de l'espace par les agents ; l'utilisateur de l'espace administre l'espace, le viewer lit seulement (`prd#d51`).

## Frontière

**Inclut :**

- L'ouverture et la fermeture de l'espace d'un trigramme, avec son vault (`prd#d25`) ; dans la tranche locale, l'espace est déclaré dans la configuration du poste, sans jeton GitLab ni connexion (`prd#d32`, `req-028`).
- Un setup de l'espace guidé pas à pas, comme un tutoriel, qui explique chaque point au moment de le faire (« ajoute les repositories », « voici ton inbox »…), pour une prise en main sans effort : l'utilisateur de l'espace fait les connexions (jetons GitLab, repositories liés), puis le reste du setup, que l'utilisateur de l'espace fait dans l'ordre qu'il veut `[déclaré]` (product owner d'agf-studio, 2026-10-20).
- La progression de l'espace, visible de ses membres : la liste des types de la connaissance produit dans l'ordre conseillé par la méthode, chacun fait ou à faire, qui affiche « Documentation complète » quand chaque type a au moins un artefact `[déclaré]` (product owner d'agf-studio, 2026-10-20 ; `jrn-012#d1`) ; elle guide et ne bloque rien : ni une conversation, ni une feature (`cap-administration#d6`, `jrn-014`).
- Le choix, par l'utilisateur de l'espace, des repositories de code liés à l'espace, parmi ceux que l'architecture du vault décrit : pas forcément tous `[déclaré]` (product owner d'agf-studio, 2026-10-20).
- La saisie, le renouvellement avant expiration et la suppression des deux jetons GitLab de l'espace, dans un écran d'administration et jamais dans une discussion (`prd#d25`, `prd#d30`).
- L'affichage des repositories liés, avec le rôle de chacun.
- Une configuration d'agf-method par espace (agents, skills, personnalisation), modifiable au départ par l'utilisateur de l'espace, et modifiée par les agents et leurs skills, pas par un écran dédié `[déclaré]` (product owner d'agf-studio, 2026-10-20).

**N'inclut pas :**

- La connexion et l'accès à un espace (voir `cap-acces`).
- Un rôle d'administration distinct de l'utilisateur de l'espace : il n'y en a pas, les deux rôles sont utilisateur et viewer (`prd#d51`).
- Écrire dans les repositories de code : l'espace n'a qu'un accès en lecture sur eux (`prd#d30`).
- La lecture d'un artefact (voir `cap-consultation`).

## Contraintes

- Le rôle de chaque repository se lit dans la section `## Repositories` de l'architecture du vault : pour que l'utilisateur de l'espace choisisse en connaissance de cause, cette section doit décrire chaque repository (source : product owner d'agf-studio, 2026-10-20 ; `agf-method/help/artefacts.md`).

## Provenance

- Cadrage d'agf-studio, product owner d'agf-studio, 2026-10-20 (`src-001`, transcription : « Autre point très important : on a la possibilité de lier des repositories ») `[déclaré]`
- PRD d'agf-studio, décisions `prd#d25`, `prd#d29` et `prd#d30` `[déclaré]`
- `uv run agf-method/scripts/resolve.py --config` : les repositories que le vault déclare, sous la clé `repositories[]` avec `name`, `remote` et `branch` `[observé]`

## Décisions

- **d1** · 2026-10-20 · La capability est réécrite pour agf-studio le 2026-10-20 : elle décrit la configuration des vaults ouverts et l'affichage des repositories liés, lus dans agf-method/config.toml, à la place de l'administration de l'ancienne direction.
  - Raison : Cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, src-001), réorientation prd#d2. Ce qu'on abandonne : le raccordement d'un dépôt Git par un Admin, le mapping des groupes, le journal système et les webhooks.
  - Décidé par : exécution headless
- **d2** · 2026-10-20 · Le squelette réécrit le 2026-10-20 est approuvé au titre de l'analyste par le coordinateur, faute d'analyste dans la boucle ; le product owner relit.
  - Raison : Revue 06r, constat 3 : une capability `active` suppose un squelette approuvé.
  - Décidé par : coordinateur
- **d3** · 2026-10-20 · La capability devient « Administration des espaces » : ouverture de l'espace d'un trigramme par son tech lead, choix des repositories de code liés (pas forcément tous), jetons GitLab de l'espace, et une configuration d'agf-method par espace, modifiable au départ par tout membre et modifiée par les agents et leurs skills.
  - Raison : Réorientation d'agf-studio en plateforme (prd#d12), décisions prd#d25, prd#d29 et prd#d30, et précisions du product owner d'agf-studio [déclaré] (2026-10-20) sur le choix des repositories et la configuration par espace.
  - Alternatives écartées : Lier d'office tous les repositories que le vault déclare : écarté. Un écran dédié à la configuration d'agf-method : écarté, la configuration passe par les agents et leurs skills.
  - Décidé par : product owner d'agf-studio
- **d4** · 2026-10-20 · Le setup de l'espace est guidé pas à pas, comme un tutoriel qui explique chaque point au moment de le faire (« ajoute les repositories », « voici ton inbox »…), et il entre dans cette capability.
  - Raison : Demande du product owner d'agf-studio [déclaré] (2026-10-20) : une prise en main ultra facile de l'espace. Piste [hypothèse] : le tutoriel peut s'appuyer sur les skills de setup et de démarrage d'un produit qu'agf-method fournit déjà, menés par le super agent.
  - Alternatives écartées : Une capability à part pour la prise en main : non retenue tant que le guide ne couvre que le setup de l'espace.
  - Décidé par : product owner d'agf-studio
- **d7** · 2026-10-22 · La progression de l'espace guide et ne bloque rien, ni une conversation ni une feature ; elle montre, pour chaque type de la connaissance produit dans l'ordre de la méthode, « complet » ou « à faire » pour un document vivant, et « faits/total » pour un type compté, lus sur les statuts à chaque lecture, puis « Documentation complète » quand chaque ligne est au vert (ftr-004#d18, ftr-004#d19, req-047). Dans la tranche locale, l'espace démo est déclaré dans la configuration du poste ; connexion allumée, ses membres y saisissent les deux jetons GitLab, chiffrés et suivis jusqu'à leur expiration, avec un avertissement 14 jours avant l'échéance, et le vault est poussé au « OK » (prd#d41, adr-025, req-043, req-045) ; connexion éteinte, le réglage par défaut, il n'y a ni connexion ni jeton GitLab. Les lignes de la frontière qui disent la tranche locale « sans jeton GitLab ni connexion » et un type fait dès qu'il a un artefact ne valent plus ; la capability étant active, son texte reste tel quel et cette décision porte le changement.
  - Raison : Décisions du product owner d'agf-studio du 2026-10-22 [déclaré] : prd#d41 (tranches), ftr-004#d14 à ftr-004#d19 (progression), délai d'avertissement de 14 jours (hypothèse de ftr-007 acceptée) ; adr-025 acceptée.
  - Remplace : cap-administration#d6
  - Décidé par : business analyst (agf-capability, séance du product owner d'agf-studio)
_3 décisions remplacées, voir l'historique._

- **d9** · 2026-11-01 · L'utilisateur de l'espace choisit les repositories de code liés et saisit, renouvelle ou supprime les jetons GitLab de l'espace ; il y a deux rôles, utilisateur et viewer, et seul l'utilisateur lie (prd#d51). Le setup guidé reste un guide de premier usage propre à chaque utilisateur, qui en fait les étapes dans l'ordre qu'il veut, connexions comprises (ftr-004, req-046). Il n'y a plus de tech lead dans le produit ; la capability étant active, son texte reste tel quel et cette décision porte le changement.
  - Raison : Décision du product owner d'agf-studio [déclaré] (2026-11-01) : « Pour l'instant nous utiliserons 2 rôles : utilisateur de l'espace et viewer de l'espace. » Remplace cap-administration#d8, qui disait « tout membre » avec un seul droit au MVP (prd#d29, remplacé par prd#d51).
  - Remplace : cap-administration#d8
  - Décidé par : product owner d'agf-studio

## Questions ouvertes

- **q5** · 2026-10-21 · open · À propos de opp-021 : « ce qu'est l'outil de documentation rétro et où il se trouve ». Est-ce un produit de l'entreprise, un fichier ou un service, où se trouve-t-il, et qui l'utilise ?
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q6** · 2026-10-21 · open · À propos de opp-021 : « où le statut s'affiche dans agf-studio ». Le statut de synchronisation se montre-t-il sur l'écran des repositories liés, sur l'aperçu de l'espace ou sur la page de l'artefact ?
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
- **q7** · 2026-10-21 · open · À propos de opp-021 : « ce que couvre la « synchronisation » : dans quel sens, et pour quels artefacts ». Dans quel sens va-t-elle (du vault vers l'outil, de l'outil vers le vault, ou les deux), pour quels artefacts, et qu'est-ce qui compte comme « synchronisé » ?
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
