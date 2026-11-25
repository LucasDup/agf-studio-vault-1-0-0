---
id: adr-035
type: adr
title: "Exception pour le profil local : un cluster kind qui reproduit EKS remplace Docker piloté par la socket"
status: proposed
template_version: 1
kind: exception
supersedes: null
---

# adr-035 · Exception pour le profil local : un cluster kind qui reproduit EKS remplace Docker piloté par la socket

## Porte sur

agf-studio-back (adaptateur Kubernetes du runtime de session, gabarits du Job de session, commande de démarrage du poste, `infrastructure/runtime/DockerConversationPods.java`) ; profil local sur le poste ; cap-super-agent, cap-acces ; adr-025, adr-024, adr-033, adr-034

## Empêche

Deux adaptateurs de pod de session qui divergent, l'un Docker pour le poste, l'autre Kubernetes pour EKS, avec deux confinements et deux preuves. Une unité qui monte la socket du moteur Docker dans le conteneur du back end alors que les postes de la banque la refusent. Un profil local qui n'éprouve pas le Job de session, le confinement Landlock et le proxy de sortie qui tourneront sur EKS.

## Règle

**Un seul adaptateur de pod.** Sur le poste, le runtime de session est un cluster **kind** local qui reproduit EKS : le back end y crée, par son adaptateur Kubernetes, le même **Job de session à trois conteneurs** que sur EKS (CLI, auxiliaire git, conteneur de sortie), avec les mêmes gabarits, le même confinement (Landlock et seccomp) et le même proxy de sortie, avec adr-034 (`api.github.com` filtré, serveurs MCP intégrés désactivés). Seuls changent les valeurs de configuration du lieu (images chargées dans le cluster, volumes, adresse de l'API du cluster) ; aucun gabarit n'est propre au poste.

**La socket du moteur n'est jamais montée.** Aucun conteneur d'agf-studio ne monte la socket de Docker, ni n'atteint le moteur : le back end ne joint que l'API du cluster kind, avec les droits de son compte de service (création de Jobs et de secrets du namespace de sessions seulement). Le moteur ne sert qu'à faire tourner kind, lancé par la commande de démarrage du poste.

**Ce que cette exception remplace dans adr-025**, pour le profil local seul : « Le pod de session sur Docker » (deux conteneurs Docker, un réseau par conversation, volumes nommés, conteneur de contrôle éphémère, secrets par `attach`, « Le moteur Docker », redémarrages par conteneurs) et la mention de la socket dans « Pourquoi ». Le profil local de la sortie du pod est alors celui d'adr-033 et d'adr-034, non la sortie ouverte d'adr-025 ; le jeton de lancement, le dossier des données, les jetons, les clones, les espaces, l'identité et « OK » d'adr-025 restent en vigueur.

**Entrée en vigueur.** À la livraison de l'adaptateur Kubernetes ; jusqu'alors, le poste suit adr-025 tel qu'écrit, sans changement.

**Mode de remise des secrets, du contrôle avant fusion et des volumes dans kind**, ainsi que la façon dont le back end atteint l'API du cluster depuis son conteneur, ne sont pas décidés ici : ils sont l'objet de `architecture#q53`.

## Pourquoi

[observé] Essais du 2026-11-25 sur un poste de la banque, Docker Desktop sous Enhanced Container Isolation (ECI) : kind v1.37.0 démarre ; Landlock répond l'ABI 8 dans un pod du cluster ; le montage de la socket du moteur dans un conteneur est refusé. La socket étant refusée, le pilotage de Docker par l'API du moteur d'adr-025 n'est pas praticable sur ces postes, alors que c'était le choix du product owner pour le poste [déclaré] (`architecture#d59`).

Reproduire EKS en local met un seul code de pod à construire et à prouver, et rend l'essai du Job de session, du confinement et du proxy possible sur le poste. Alternatives écartées : Docker sans socket (par un autre moyen de piloter le moteur ou Docker-in-Docker : privilèges refusés par ECI) ; deux adaptateurs de pod ; un seul conteneur de session sans pod, qui perd l'espace réseau partagé et le confinement.

Conséquences : le poste doit faire tourner un cluster (mémoire et temps de démarrage de plus) ; les images, dont le CLI épinglé, doivent y être chargées ; les écarts de comportement entre kind et EKS (noyau, Landlock ABI 8 contre 7 sur EKS, CNI) sont à surveiller, kind n'étant pas une preuve d'EKS.

## Depuis

2026-11-25

## Décidé par

Product owner d'agf-studio (choix du 2026-11-25) ; texte rédigé par l'Architect.

## Portée de l'exception

Écart à adr-025, section « Le pod de session sur Docker » et toute règle du profil local qui suppose les conteneurs Docker ou la socket du moteur (listées dans « Règle »), pour le profil local seulement ; le profil partagé sur EKS et le reste d'adr-025 ne changent pas. Précise adr-025 sans le remplacer : adr-025 reste `accepted` et son pod Docker est un écart d'implémentation (`## Écarts`) tant que l'adaptateur Kubernetes n'est pas livré.

## Risque et parades

- **kind n'est pas EKS.** Un confinement ou un proxy qui passe sur kind peut échouer sur EKS (noyau, CNI, Landlock ABI) ; parade : l'essai SP-1 sur EKS reste la preuve du profil partagé, kind ne la remplace pas.
- **Accès du back end à l'API du cluster.** Un back end compromis crée des Jobs sur le cluster local ; parades : compte de service limité à un namespace, gabarits gardés par le code du back end (adr-033), cluster local au poste.
- **Cluster non disponible sur un poste.** kind sous ECI est établi sur un poste ; les autres sont à essayer avant de supprimer le pod Docker.

## À revoir avant le

2027-02-24
