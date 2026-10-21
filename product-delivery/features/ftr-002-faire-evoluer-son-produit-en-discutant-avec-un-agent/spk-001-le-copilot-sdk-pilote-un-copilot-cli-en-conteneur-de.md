---
id: spk-001
type: spike
title: "Le Copilot SDK pilote un Copilot CLI en conteneur de session avec les agents et les skills d'agf-method"
status: draft
template_version: 2
requirements: [req-056]
depends_on: []
---

# spk-001 · Le Copilot SDK pilote un Copilot CLI en conteneur de session avec les agents et les skills d'agf-method

## Description

Le Copilot SDK Java peut-il piloter un Copilot CLI lancé dans un conteneur de session, qui charge le super agent et les skills d'agf-method du vault et écrit un artefact sans approbation d'outil à la main ?
Toutes les stories de la feature attendent la réponse : sans harnais prouvé, la feature est bloquée et l'Architect en choisit un autre avant toute story (`ftr-002#d2`).
La réponse nourrit une décision de la feature et, si elle change l'architecture, un adr.

## Approche

Durée maximale : 3 jours `[hypothèse]`, que l'Architect confirme ou change avant le départ. À la fin, la meilleure réponse disponible est consignée, pas une réponse parfaite.

1. Recherche : lire ce que `architecture#q30` laisse à prouver (agents d'agf-method chargés par le CLI, politiques de l'organisation GitHub, conditions d'utilisation).
2. Prototype : lancer un Copilot CLI dans un conteneur, le piloter depuis le SDK Java du back end, charger le super agent du vault, demander une opportunity et relever le fichier écrit dans le worktree.
3. Prototype : mesurer ce qui est refusé ou demandé en approbation, selon la politique d'approbation des outils retenue (`ftr-002#q4`).
4. Validation : l'Architect accepte la réponse ; le résultat est consigné en décision de la feature.

Réponse suffisante : on peut affirmer, pour chacun des points (1) à (4) du seuil de `req-056`, qu'il est tenu ou qu'il échoue, avec la cause.

## Critères d'acceptation

1. **Un Copilot CLI en conteneur est piloté par le SDK Java et charge le super agent du vault**
   Vérification : rapport du prototype joint au spike, avec le processus du CLI dans le conteneur et l'agent chargé.
2. **Une demande d'écriture exécute le skill d'agf-method correspondant, sans approbation à la main, et le fichier est écrit dans le worktree**
   Vérification : le fichier `opp-<nnn>` écrit par `agf-opportunity` dans le worktree de test, cité dans le rapport.
3. **Les points de `architecture#q30` sont réglés ou leurs échecs nommés**
   Vérification : la section du rapport sur les politiques de l'organisation GitHub, les modèles et les conditions d'utilisation.
4. **La réponse est consignée en décision de la feature, avec ses conséquences, et l'Architect l'a acceptée**
   Vérification : décision de `ftr-002` qui cite ce spike.

## Références

- ftr-002 — la feature qui contient le spike
- req-056 — le harnais et son seuil en quatre points
- adr-046 — un conteneur par session d'agent
- adr-042 — le code d'agf-studio n'écrit aucun artefact
- architecture#q30 — ce qui reste à prouver du Copilot SDK
- ftr-002#q4 — politique d'approbation des outils

## Décisions

- **d1** · 2026-10-21 · Réponse du spike, 2026-10-21 : le Copilot SDK Java pilote un Copilot CLI qui charge le super agent et les skills d'agf-method du vault et écrit un artefact sans approbation à la main, avec la liste d'autorisations read, write et shell(uv:*) ; un CLI tourne en conteneur non root avec le seul jeton de l'utilisateur ; la jonction SDK → CLI serveur dans un autre conteneur (setCliUrl) reste à exercer par sty-020. Réponse acceptée par l'Architect ; consignée dans ftr-002 (décision citant ce spike) ; rapport, code et journaux dans inbox/spike-spk-001/.
  - Raison : Critères 1 à 4 du spike : prototype (étapes A, B, C) et rapport joints, points de architecture#q30 réglés ou nommés, décision de la feature écrite. Le statut reste draft : la méthode refuse draft → done et ready attend la feature ready.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
