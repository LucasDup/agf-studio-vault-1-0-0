---
id: adr-035
type: adr
title: "Exception pour le profil local : un cluster kind qui reproduit EKS remplace Docker piloté par la socket"
status: superseded
template_version: 1
kind: exception
supersedes: null
accepted_on: 2026-11-25
decided_by: Product owner d'agf-studio
review_before: 2027-02-24
---

# adr-035 · Exception pour le profil local : un cluster kind qui reproduit EKS remplace Docker piloté par la socket

## Porte sur

agf-studio-back (adaptateur Kubernetes du runtime de session, gabarits du Job de session, commande de démarrage du poste, `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/DockerConversationPods.java`) ; profil local sur le poste ; cap-super-agent, cap-acces ; adr-025, adr-024, adr-033, adr-034

## Empêche

Deux adaptateurs de pod de session qui divergent, l'un Docker pour le poste, l'autre Kubernetes pour EKS, avec deux confinements et deux preuves. Une unité qui monte la socket du moteur Docker dans le conteneur du back end alors que les postes de la banque la refusent. Un profil local qui n'éprouve pas le Job de session, le confinement Landlock et le proxy de sortie qui tourneront sur EKS.

## Règle

**Un seul adaptateur de pod.** Sur le poste, le runtime de session est un cluster **kind** local qui reproduit EKS : le back end y crée, par son adaptateur Kubernetes, le même **Job de session à trois conteneurs** que sur EKS (CLI, auxiliaire git, conteneur de sortie), avec les gabarits d'adr-033 (secrets Kubernetes, Job de contrôle avant fusion, volumes du Job), le même confinement (Landlock et seccomp) et le même proxy de sortie, avec adr-034 (`api.github.com` filtré, serveurs MCP intégrés désactivés). Seules changent des valeurs de configuration du lieu, listées dans le gabarit et jamais des gabarits propres au poste : la source des images (référencées par digest comme sur EKS, la garde du code du back end étant leur seule admission sur kind), les tailles de volumes, l'adresse de l'API du cluster.

**La socket du moteur n'est jamais montée.** Aucun conteneur d'agf-studio ne monte la socket de Docker, ni n'atteint le moteur. Le moteur ne sert qu'à faire tourner kind, lancé par la commande de démarrage du poste. Le back end ne joint que l'API du cluster, avec un jeton lié à un compte de service limité au namespace des sessions (jamais le kubeconfig cluster-admin que génère kind), monté en lecture seule dans le seul conteneur du back end, jamais dans une session ; aucun droit `pods/exec` ni `pods/attach` ; aucun nœud kind ni l'API du cluster n'est joignable depuis un pod de session, ce que l'auto-test d'adr-033 vérifie.

**Ce que cette exception remplace dans adr-025**, pour le profil local seul : la puce « Sans privilège » dans ce qu'elle dit du moteur ; « Le pod de session sur Docker » en entier (deux conteneurs, un réseau par conversation, quatre volumes nommés, conteneur de contrôle éphémère, secrets par `attach`, « Le moteur Docker », « Redémarrages » par conteneurs, borne des pods par les plages d'adresses de Docker) ; la commande de démarrage qui « refuse un moteur Docker joint en TCP sans TLS » ; le titre et la mention de la socket dans « Pourquoi » ; la sortie ouverte de l'agent. Leurs équivalents : les gabarits et le confinement d'adr-033, la sortie d'adr-033 et d'adr-034, la reprise et le bail d'adr-030 (adr-030 prévaut sur « Redémarrages »), le nettoyage par étiquettes et `ownerReference`, une borne de Jobs par `ResourceQuota`. Le jeton de lancement reste en vigueur (il ferme l'API locale au navigateur et aux services du poste), de même que le dossier des données, les jetons, les clones, les espaces, l'identité et « OK ». adr-024 et adr-032 se lisent avec cette exception : « le pod sur Docker » y désigne, pour le poste, le Job sur kind.

**Entrée en vigueur.** À la livraison de l'adaptateur Kubernetes ; jusqu'alors, le poste suit adr-025 tel qu'écrit, et l'écart est une ligne de `## Écarts`.

**Chemin du back end vers le cluster** (`architecture#q53`). Le conteneur du back end est rattaché au réseau Docker de kind : il joint l'API du cluster par un kubeconfig `--internal` (adresse du nœud de contrôle sur ce réseau), et les IP des pods de session directement, comme sur EKS. Ni `port-forward`, ni NodePort, ni port de session publié sur l'hôte. Les droits du compte de service sont ceux d'adr-033, sans `pods/portforward`. Le rattachement est fait par la commande de démarrage du poste, qui n'en donne l'accès à aucun autre conteneur. Kind n'applique aucune NetworkPolicy (adr-033 n'en pose pas) : un pod de session ne joint ni l'API du cluster (6443) ni un nœud kind parce que le confinement du pod les coupe, ce que l'auto-test d'adr-033 vérifie sur kind, étendu à ces deux cibles ; sans cette preuve, aucun pod de session ne démarre sur le poste. La version de kind et celle de l'image de nœud Kubernetes sont épinglées dans la configuration de la commande de démarrage, vérifiées à la première story de l'adaptateur `[hypothèse]`.

## Pourquoi

[déclaré] Essais du product owner du 2026-11-25 sur un poste de la banque (aucune trace dans le vault), Docker Desktop sous Enhanced Container Isolation (ECI) : kind démarre (version annoncée « v1.37.0 », qui n'est pas une version de kind, dont les releases sont en 0.x : sans doute l'image de nœud Kubernetes `[hypothèse]`, à épingler avec la version de kind avant l'essai) ; Landlock répond l'ABI 8 dans un pod du cluster (l'ABI 7 de l'EKS d'adr-033 vient de la sonde du 2026-11-24) ; le montage de la socket du moteur dans un conteneur est refusé. La socket étant refusée, le pilotage de Docker par l'API du moteur d'adr-025 n'est pas praticable sur ces postes, alors que c'était le choix du product owner pour le poste [déclaré] (`architecture#d59`).

Reproduire EKS en local met un seul code de pod à construire et à prouver, et rend l'essai du Job de session, du confinement et du proxy possible sur le poste. Alternatives écartées : Docker sans socket (par un autre moyen de piloter le moteur ou Docker-in-Docker : privilèges refusés par ECI) ; deux adaptateurs de pod ; un seul conteneur de session sans pod, qui perd l'espace réseau partagé et le confinement.

Conséquences : le poste doit faire tourner un cluster (mémoire et temps de démarrage de plus) ; les images, dont le CLI épinglé, doivent y être chargées ; les écarts de comportement entre kind et EKS (noyau, Landlock ABI 8 contre 7 sur EKS, CNI) sont à surveiller, kind n'étant pas une preuve d'EKS.

## Depuis

2026-11-25

## Décidé par

Product owner d'agf-studio (choix du 2026-11-25) ; texte rédigé par l'Architect.

## Portée de l'exception

Écart à adr-025, section « Le pod de session sur Docker » et toute règle du profil local qui suppose les conteneurs Docker ou la socket du moteur (listées dans « Règle »), pour le profil local seulement ; le profil partagé sur EKS et le reste d'adr-025 ne changent pas. Déroge à adr-025, qui reste `accepted` pour le profil partagé et le reste du profil local ; son pod Docker est un écart (`## Écarts`) tant que l'adaptateur Kubernetes n'est pas livré. La revue tranche entre garder cette exception et un adr qui remplace adr-025.

## Risque et parades

- **kind n'est pas EKS.** Un confinement ou un proxy qui passe sur kind peut échouer sur EKS (noyau, CNI, Landlock ABI) ; parade : l'essai SP-1 sur EKS reste la preuve du profil partagé, kind ne la remplace pas.
- **Accès du back end à l'API du cluster.** Un back end compromis crée des Jobs sur le cluster local ; parades : compte de service limité à un namespace, gabarits gardés par le code du back end (adr-033), cluster local au poste.
- **Cluster non disponible sur un poste.** kind sous ECI est établi sur un poste ; les autres sont à essayer avant de supprimer le pod Docker.

## À revoir avant le

2027-02-24
