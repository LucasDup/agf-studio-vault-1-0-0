---
id: kpi-001
type: kpi
title: "Product owners et business analysts actifs avec un agent chaque semaine"
status: draft
template_version: 2
scope: product
contributes_to: null
---

# kpi-001 · Product owners et business analysts actifs avec un agent chaque semaine

## Résultat attendu

Les product owners et les business analysts travaillent leur produit avec la méthode dans agf-studio plutôt que dans VS Code, où chacun gère sa propre configuration `[déclaré]` (product owner d'agf-studio, 2026-10-20).
Ce KPI est le north star : il dit si le travail avec les agents a vraiment quitté VS Code, et il guide le choix des prochaines features.

## Formule

- **Calcul :** nombre d'utilisateurs distincts, product owners ou business analysts, qui ont eu au moins une conversation avec un agent de la méthode dans agf-studio pendant la semaine ; une semaine sans donnée de mesure n'est pas comptée à zéro mais signalée comme manquante.
- **Population :** les product owners et les business analysts qui ont accès à au moins un espace ; les comptes de test sont exclus ; l'équipe d'agf-studio est comptée, son espace étant le premier ouvert (prd#d16) ; un utilisateur présent dans plusieurs espaces compte une fois.
- **Période :** semaine calendaire, du lundi au dimanche, fuseau Europe/Paris `[hypothèse]`.
- **Unité :** nombre d'utilisateurs, entier.
- **Sens favorable :** hausse
- **Source :** les conversations enregistrées par agf-studio, chacune avec le pseudonyme et le rôle de son utilisateur (`req-054`, `cap-mesure-usage#d2`) ; la mesure n'existe pas encore.
- **Responsable des données :** product owner d'agf-studio `[hypothèse]`

## Cible

- **Référence :** 0 utilisateur par semaine, agf-studio n'ayant pas encore de discussion avec les agents `[observé]` (PRD, « Ce que le produit fait aujourd'hui »).
- **Cible :** tranche locale : toute l'équipe d'agf-studio active chaque semaine ; tranche partagée : un premier trigramme pilote actif chaque semaine `[hypothèse]` (`prd#q23`)
- **Date cible :** à préciser (`prd#q23`)
- **Justification :** tant que ce nombre ne monte pas, la configuration de la méthode reste éparpillée sur les postes. Le taux de bonnes réponses des agents et la rétention à 4 semaines ne doivent pas baisser : des conversations nombreuses mais inutiles ne comptent pas.
