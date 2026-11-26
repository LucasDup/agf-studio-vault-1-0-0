---
id: sty-141
type: story
title: "Finitions du back après la vague maquette"
status: done
template_version: 1
requirements: [req-023]
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-141 · Finitions du back après la vague maquette

## Description

Le back end reprend les écarts restés après la lecture du graphe global (journal du refus, test de la file pleine, rapports de gate ignorés) et se lance en local sans Docker en une commande (req-023).

## Critères d'acceptation

- `req-023#ac1` « Un point par artefact, un trait par lien » — la lecture du graphe global, dont les refus et la file pleine

1. **Refus journalisé avec mesure** (`sty-141#c1`)
   **Étant donné** le limiteur qui refuse la lecture du graphe global
   **Alors** le refus est journalisé au plus une fois par fenêtre, comme pour le graphe local, et jamais à chaque appel
2. **File pleine testée** (`sty-141#c2`)
   **Étant donné** la file du limiteur pleine
   **Alors** un test prouve que la lecture du graphe global répond 503 `vault-graph-unavailable` avec `Retry-After`
3. **Rapports de gate ignorés** (`sty-141#c3`)
   **Étant donné** un passage des gates `ci/*` dans le clone
   **Alors** le dossier des rapports qu'ils écrivent est ignoré par git, comme dans le front
4. **Lancement local sans Docker en une commande** (`sty-141#c4`)
   **Étant donné** un poste avec Java 21, agf-method et un vault
   **Quand** le développeur lance `ci/local-dev --vault <chemin> --space <trigramme>`
   **Alors** le back end démarre sur 127.0.0.1:8080 sur le profil local, sans Docker ni MongoDB, lit ce vault, et la commande dit comment lancer le front (`npm start`) ; le README le documente

## À préserver

- À ne pas modifier : le contrat `getVaultGraph` ; le limiteur lui-même.

## Références

- adr-015, sty-135#d3

## Décisions

- **d1** · 2026-11-06 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst, sous délégation du product owner, 2026-11-06
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06
- **d2** · 2026-11-06 · Preuve de sty-141 : fusion back `9cb5211` (--no-ff), porte : `Tests run: 1937, Failures: 1` = le bug-007 connu, build 0. `reports/` est ignoré ; `ci/local-dev --vault <chemin> --space <trigramme> [--port] [--build]` démarre le back sur le profil local sans Docker ni MongoDB et imprime la commande du front ; section « Lancement local sans Docker » du README ; refus du graphe du vault via le `RefusalLog` limité en débit ; test de file pleine avec `Retry-After`. Revue R6 : fusion, avec son propre démarrage de `ci/local-dev` (health 200, vaults 200, overview 200, arrêt propre). [hypothèse] Suites : le README dit `mvn` là où le script lance `./mvnw` ; pas de test sur la formulation du délai dépassé ; le test c2 est au niveau du handler ; un port autre que 8080 demande de changer le proxy du front.
  - Raison : Les critères sont vérifiés par la porte de la fusion et la revue R6.
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d3** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
