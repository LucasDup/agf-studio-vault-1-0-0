---
id: cap-administration
type: capability
title: Administration des espaces
status: active
template_version: 3
---

# cap-administration · Administration des espaces

## Finalité

**Intention :** Le tech lead d'un trigramme ouvre l'espace de son trigramme, y relie son vault et les repositories de code qu'il choisit, en fournissant les jetons GitLab de l'espace, et les membres de l'espace font évoluer la configuration d'agf-method de cet espace.

**Réussite :** Un espace ouvert par son tech lead montre son vault et les seuls repositories qu'il a choisis, avec le rôle de chacun, et les agents de l'espace appliquent la configuration d'agf-method de cet espace et aucune autre.

## Utilisateurs servis

- **Tech lead d'un trigramme** : ouvre l'espace, choisit les repositories à lier, saisit et renouvelle les jetons GitLab `[déclaré]` (product owner d'agf-studio, 2026-10-20 ; `prd#d25`).
- **Product owner** et **business analyst** : voient les repositories liés et font évoluer la configuration d'agf-method de l'espace par les agents ; pour le MVP, tout membre habilité peut aussi administrer l'espace (`prd#d29`).

## Frontière

**Inclut :**

- L'ouverture et la fermeture de l'espace d'un trigramme, avec son vault (`prd#d25`) ; dans la tranche locale, l'espace est déclaré dans la configuration du poste, sans jeton GitLab ni connexion (`prd#d32`, `req-028`).
- Un setup de l'espace guidé pas à pas, comme un tutoriel, qui explique chaque point au moment de le faire (« ajoute les repositories », « voici ton inbox »…), pour une prise en main sans effort : le tech lead fait les connexions (jetons GitLab, repositories liés), puis le reste du setup est un travail collectif des membres de l'espace `[déclaré]` (product owner d'agf-studio, 2026-10-20).
- La progression de l'espace, visible de ses membres : la liste des types de la connaissance produit dans l'ordre conseillé par la méthode, chacun fait ou à faire, qui affiche « Documentation complète » quand chaque type a au moins un artefact `[déclaré]` (product owner d'agf-studio, 2026-10-20 ; `jrn-012#d1`) ; elle guide et ne bloque rien : ni une conversation, ni une feature (`cap-administration#d6`, `jrn-014`).
- Le choix, par le tech lead, des repositories de code liés à l'espace, parmi ceux que l'architecture du vault décrit : pas forcément tous `[déclaré]` (product owner d'agf-studio, 2026-10-20).
- La saisie, le renouvellement avant expiration et la suppression des deux jetons GitLab de l'espace, dans un écran d'administration et jamais dans une discussion (`prd#d25`, `prd#d30`).
- L'affichage des repositories liés, avec le rôle de chacun.
- Une configuration d'agf-method par espace (agents, skills, personnalisation), modifiable au départ par tout membre de l'espace, et modifiée par les agents et leurs skills, pas par un écran dédié `[déclaré]` (product owner d'agf-studio, 2026-10-20).

**N'inclut pas :**

- La connexion et l'accès à un espace (voir `cap-acces`).
- Un droit d'administration distinct du droit d'accès : pas pour le MVP (`prd#d29`).
- Écrire dans les repositories de code : l'espace n'a qu'un accès en lecture sur eux (`prd#d30`).
- La lecture d'un artefact (voir `cap-consultation`).

## Contraintes

- Le rôle de chaque repository se lit dans la section `## Repositories` de l'architecture du vault : pour que le tech lead choisisse en connaissance de cause, cette section doit décrire chaque repository (source : product owner d'agf-studio, 2026-10-20 ; `agf-method/help/artefacts.md`).

## Provenance

- Cadrage d'agf-studio, product owner d'agf-studio, 2026-10-20 (`inbox/cadrage-agf-studio-2026-10-20.md`, transcription : « Autre point très important : on a la possibilité de lier des repositories ») `[déclaré]`
- PRD d'agf-studio, décisions `prd#d25`, `prd#d29` et `prd#d30` `[déclaré]`
- `uv run agf-method/scripts/resolve.py --config` : les repositories que le vault déclare, sous la clé `repositories[]` avec `name`, `remote` et `branch` `[observé]`

## Décisions

- **d1** · 2026-10-20 · La capability est réécrite pour agf-studio le 2026-10-20 : elle décrit la configuration des vaults ouverts et l'affichage des repositories liés, lus dans agf-method/config.toml, à la place de l'administration de l'ancienne direction.
  - Raison : Cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, inbox/cadrage-agf-studio-2026-10-20.md), réorientation prd#d2. Ce qu'on abandonne : le raccordement d'un dépôt Git par un Admin, le mapping des groupes, le journal système et les webhooks.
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
- **d5** · 2026-10-20 · Le setup guidé de l'espace se fait en deux temps : le tech lead fait les connexions (jetons GitLab, repositories liés), puis le reste du setup est un travail collectif des membres de l'espace.
  - Raison : Précision du product owner d'agf-studio [déclaré] (2026-10-20) : « ce n'est pas qu'au TL de le faire, le TL doit setup les connexions puis c'est un travail collectif ». Complète cap-administration#d4 sans la remplacer.
  - Décidé par : product owner d'agf-studio
- **d6** · 2026-10-20 · La progression de l'espace est simplifiée : la liste des types de la connaissance produit dans l'ordre de la méthode, fait ou à faire, qui affiche « Documentation complète » quand chaque type a un artefact ; elle guide et ne bloque rien, ni une conversation ni une feature ; l'état « en attente de nouvelles opportunités » et la question automatique du super agent sont retirés. Dans la tranche locale, l'espace est déclaré dans la configuration du poste, sans jeton ni connexion.
  - Raison : Revue du MVP par le coordinateur : la méthode dit de ne pas tout documenter avant de commencer et laisse une capability longtemps sans requirement (agf-method/help/progressive-documentation.md) ; le product owner d'agf-studio garde la progression parce que ses utilisateurs ont besoin d'être guidés, et accepte de la simplifier [déclaré] (2026-10-20) ; tranches : prd#d32.
  - Alternatives écartées : Retirer la progression : écarté par le product owner. Garder la question automatique à la fin : écartée, elle fait de la progression une porte.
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
