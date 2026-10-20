---
id: sty-008
type: story
title: "Le back end et le front démarrent en local sans base ni annuaire, le back end n'écoutant que 127.0.0.1"
status: draft
template_version: 3
requirements: []
depends_on: []
role: devops
repositories: [bmad-ihm]
---

# sty-008 · Le back end et le front démarrent en local sans base ni annuaire, le back end n'écoutant que 127.0.0.1

## Description

Cette story met en place le démarrage local dont toutes les autres stories ont besoin pour se vérifier : elle n'a pas de requirement, car aucun requirement ne décrit le démarrage ni l'adresse d'écoute (`ftr-005#q6`).

## Critères d'acceptation

1. **Le back end démarre sans variable d'annuaire, de base ni de stockage de secrets** (`sty-008#c1`)
   **Étant donné** un poste avec Java 21, Node 22, `uv` et Python, où aucune variable d'annuaire, de base ni de stockage de secrets n'est définie
   **Quand** on lance le back end
   **Alors** il démarre
   **Et** sa route de santé répond qu'il est prêt
2. **Le back end n'écoute que 127.0.0.1** (`sty-008#c2`)
   **Étant donné** le back end démarré
   **Quand** on appelle sa route de santé par une autre adresse de la machine que 127.0.0.1
   **Alors** la connexion est refusée
   **Et** l'appel par 127.0.0.1 répond
3. **Le front démarre sans écran de connexion et atteint le back end** (`sty-008#c3`)
   **Étant donné** le back end démarré
   **Quand** on lance le front et qu'on ouvre sa page dans un navigateur
   **Alors** la page s'affiche sans écran de connexion
   **Et** un appel à `/api` depuis cette page atteint le back end
4. **Une commande documentée lance les deux** (`sty-008#c4`)
   **Étant donné** un poste prêt, comme au premier critère
   **Quand** on lance la commande de lancement local que le repository documente
   **Alors** le back end et le front démarrent
   **Et** la documentation du repository dit les outils à avoir sur le poste
5. **Un poste sans `uv` ou sans Python est dit, et le back end ne démarre pas** (`sty-008#c5`)
   **Étant donné** un poste sans `uv`
   **Quand** on lance le back end
   **Alors** le lancement dit que `uv` manque
   **Et** le back end ne démarre pas
6. **La CI exécute les tests du back end et du front sans service de base ni d'annuaire** (`sty-008#c6`)
   **Étant donné** la CI du repository
   **Quand** le pipeline s'exécute
   **Alors** les jobs de lint, de tests du front et de tests du back end passent
   **Et** aucun job ne démarre de base, de stockage de secrets ni de faux annuaire

## Limites

- À ne pas modifier : les versions Java 21, Spring Boot 3.5.3 et Angular 20.3, gardées par l'exception `adr-032`.
- À ne pas faire : retirer plus de la chaîne de preuve de BMAD-IHM que ce qui empêche le démarrage ; le retrait complet attend une feature qui le demande (`adr-027`).

## Références

- adr-024 — aucune authentification dans la première livraison
- adr-027 — aucune base ; PostgreSQL, Flyway, les sessions en base, JPA, le stockage de secrets et l'OIDC quittent les dépendances
- adr-033 — le back end n'écoute que 127.0.0.1 ; Python et `uv` sont des dépendances d'exécution de l'hôte
- architecture, « Structure et déploiement » — exécution locale `[hypothèse]`

## Questions ouvertes

- **q1** · 2026-10-20 · open · Quelle part de la chaîne de preuve de BMAD-IHM faut-il retirer pour que le back end démarre sans base ni annuaire, et cette part tient-elle dans une session ? Le back end hérité exige des variables d'annuaire et une base au démarrage `[observé]` (rapport d'analyse 03, partie A4), et la part du code qui en dépend n'a pas été mesurée.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
