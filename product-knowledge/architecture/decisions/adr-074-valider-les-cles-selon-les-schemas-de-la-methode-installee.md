---
id: adr-074
type: adr
title: Valider les clés selon les schémas de la méthode installée
status: proposed
template_version: 1
kind: decision
supersedes: adr-043
---

# adr-074 · Valider les clés selon les schémas de la méthode installée

## Porte sur

all

## Empêche

Une clé retournée par la liste mais refusée par le détail, les liens ou l’historique à cause d’un motif limité aux trigrammes ; une correction qui accepterait à l’inverse n’importe quel segment d’URL.

## Règle

Chaque vault est validé contre la configuration, chaque clé contre les motifs complets par type fournis par `agf-method ids patterns` de la méthode installée. La correspondance porte sur toute la chaîne et distingue types numérotés, nommés et documents vivants. `cap-administration`, `sc-002`, `req-082` et `architecture` sont des formes valides ; un préfixe inconnu, une traversée de chemin ou une option ne le sont pas. Une forme valide ne prouve pas l’existence : un artefact absent reste introuvable. Les paramètres d’entrée sont validés avant tout processus ; aucun texte utilisateur ne devient une option de commande. La liste, le détail, les liens, l’historique et les nouvelles lectures de questions partagent cette règle, ainsi que leur contrat OpenAPI ; une méthode non lisible ne déclenche pas un repli permissif.

Les autres choix d’adr-043 sont conservés : une seule image du back end en local et sur EKS, même configuration aux valeurs d’environnement près ; front en fichiers statiques derrière CloudFront ; clones sur volume persistant du pod ; écoute limitée à 127.0.0.1 en local. Chaque appel de script garde son délai maximal de 10 secondes et le pool de processus reste borné. Cette décision ne modifie ni hébergement, ni authentification, ni droits d’accès.

## Pourquoi

[observé] `agf-method ids patterns`, version de sortie 1, distingue notamment `^sc-\d{3,}$`, `^cap-[a-z][a-z0-9]*(?:-[a-z0-9]+)*$` et les noms exacts des documents vivants. [déclaré] Le coordinateur a vérifié 31 clés rejetées parmi 342 (14 capabilities et 17 écrans) ; back12 corrige le code et son contrat. adr-043 héritait de la formulation « trigramme » d’adr-033. Une expression régulière générale plus permissive masquerait le défaut sans respecter les types installés ; la source de vérité reste le schéma de la méthode. Aucun nouveau choix de version technologique n’est introduit.

## Depuis

2026-10-29

## Décidé par

Architecte, proposition sur délégation du product owner ; acceptation après revue indépendante.
