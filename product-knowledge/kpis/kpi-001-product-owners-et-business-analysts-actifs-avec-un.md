---
id: kpi-001
type: kpi
title: "Product owners et business analysts actifs avec un agent chaque semaine"
status: active
template_version: 3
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
- **Période :** semaine calendaire, du lundi au dimanche, fuseau Europe/Paris `[déclaré]` (product owner d'agf-studio, 2026-10-21).
- **Unité :** nombre d'utilisateurs, entier.
- **Sens favorable :** hausse
- **Source :** les conversations enregistrées par agf-studio, chacune avec le pseudonyme et le rôle de son utilisateur (`req-054`, `cap-mesure-usage#d2`) ; la mesure n'existe pas encore.
- **Responsable des données :** product owner d'agf-studio `[déclaré]` (product owner d'agf-studio, 2026-10-21)

## Cible

- **Référence :** 0 utilisateur par semaine, agf-studio n'ayant pas encore de discussion avec les agents `[observé]` (PRD, « Ce que le produit fait aujourd'hui »).
- **Cible :** tranche locale : chaque membre de l'équipe d'agf-studio actif avec le super agent chaque semaine, pendant quatre semaines consécutives ; tranche partagée : un trigramme pilote actif chaque semaine `[déclaré]` (product owner d'agf-studio, 2026-10-21 ; `prd#q23`)
- **Date cible :** tranche locale : quatre semaines consécutives comptées à partir de la première semaine entière qui suit le passage de ftr-002 à `done` ; tranche partagée : la date est fixée au démarrage de la tranche partagée `[déclaré]` (même source)
- **Justification :** tant que ce nombre ne monte pas, la configuration de la méthode reste éparpillée sur les postes. Le taux de bonnes réponses des agents et la rétention à 4 semaines ne doivent pas baisser : des conversations nombreuses mais inutiles ne comptent pas.

## Décisions

- **d1** · 2026-10-21 · La cible de kpi-001 est fixée : tranche locale, chaque membre de l'équipe d'agf-studio actif avec le super agent chaque semaine pendant quatre semaines consécutives, comptées à partir de la première semaine entière qui suit le passage de ftr-002 à done ; tranche partagée, un trigramme pilote actif chaque semaine, sa date fixée au démarrage de la tranche partagée. La période est confirmée : semaine calendaire, du lundi au dimanche, fuseau Europe/Paris. Le responsable des données est confirmé : le product owner d'agf-studio. [déclaré] (product owner d'agf-studio, 2026-10-21)
  - Raison : Réponse du product owner à prd#q23 : sans cible ni date, rien ne dit quand le MVP a réussi. La référence reste 0 utilisateur par semaine. Les deux étiquettes d'hypothèse de la période et du responsable des données sont retirées.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d2** · 2026-10-21 · Passage au statut active confirmé : Le résultat, le périmètre et chaque ligne de formule (calcul, population, période, unité, sens d'amélioration, source des données, responsable des données) sont renseignés et sans ambiguïté. ; La valeur de départ, la cible et la date cible sont fixées, et la valeur de départ indique son origine. ; La source des données est accessible et le responsable des données est nommé par son rôle.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
