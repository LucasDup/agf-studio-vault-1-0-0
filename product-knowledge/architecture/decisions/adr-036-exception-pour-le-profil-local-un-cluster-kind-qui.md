---
id: adr-036
type: adr
title: "Exception pour le profil local : un cluster kind qui reproduit EKS, où le back end tourne comme un Deployment du cluster, remplace Docker piloté par la socket"
status: accepted
template_version: 1
kind: exception
supersedes: adr-035
decided_by: Product owner d'agf-studio
review_before: 2027-02-24
accepted_on: 2026-11-25
---

# adr-036 · Exception pour le profil local : un cluster kind qui reproduit EKS, où le back end tourne comme un Deployment du cluster, remplace Docker piloté par la socket

## Porte sur

agf-studio-back (adaptateur Kubernetes du runtime de session, gabarits du Job de session et du Deployment du back end, commande de démarrage du poste, `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/DockerConversationPods.java`) ; profil local sur le poste ; cap-super-agent, cap-acces ; adr-025, adr-024, adr-033, adr-034

## Empêche

Deux adaptateurs de pod de session qui divergent, l'un Docker pour le poste, l'autre Kubernetes pour EKS, avec deux confinements et deux preuves. Une unité qui monte la socket du moteur Docker dans le conteneur du back end alors que les postes de la banque la refusent. Un profil local qui n'éprouve pas le Job de session, le confinement Landlock et le proxy de sortie qui tourneront sur EKS. Deux unités qui font joindre les pods de session au back end par deux mécanismes propres au poste (route statique et privilège réseau pour l'une, kubeconfig fabriqué pour l'autre) au lieu de ceux d'EKS.

## Règle

**Un seul adaptateur de pod.** Sur le poste, le runtime de session est un cluster **kind** local qui reproduit EKS : le back end y crée, par son adaptateur Kubernetes, le même **Job de session à trois conteneurs** que sur EKS (CLI, auxiliaire git, conteneur de sortie), avec les gabarits d'adr-033 (secrets Kubernetes, Job de contrôle avant fusion, volumes du Job), le même confinement (Landlock et seccomp) et le même proxy de sortie, avec adr-034 (`api.github.com` filtré, serveurs MCP intégrés désactivés). Seules changent des valeurs de configuration du lieu, listées dans le gabarit et jamais des gabarits propres au poste : la source des images (référencées par digest comme sur EKS, la garde du code du back end étant leur seule admission sur kind), les tailles de volumes, l'accès du navigateur.

**Le back end est un Deployment du cluster.** Le même back end, la même image qu'adr-025, tourne comme un Deployment du cluster kind, comme un pod sur EKS. Il joint l'API du cluster et les IP des pods de session par le réseau du cluster, avec le jeton que Kubernetes monte pour son compte de service : aucun kubeconfig fabriqué, aucune route statique, aucune capacité réseau de plus (`NET_ADMIN` n'est donné à aucun conteneur d'agf-studio). Ses droits sont ceux d'adr-033 pour son compte de service, limités au namespace des sessions, sans `pods/exec`, `pods/attach` ni `pods/portforward`. Aucun pod de session ne monte de jeton de compte de service. Le Deployment du back end a `replicas: 1` et la stratégie `Recreate` : jamais deux back ends à la fois (clones, bail d'adr-030, jeton de lancement) ; le nettoyage des Jobs au démarrage suit le bail d'adr-030. Son Service est de type `ClusterIP`. Les jetons et les clés qu'adr-025 passe par l'environnement (clé d'adr-019, clé du pseudonyme d'adr-018) arrivent par un Secret Kubernetes créé par la commande de démarrage, jamais monté dans une session ; le refus de démarrer sans ces clés et les contrôles du système de fichiers d'adr-025 restent en vigueur, la commande de démarrage en étant le garant. Le front (nginx) tourne aussi comme Deployment du cluster, derrière le même accès du navigateur.

**La socket du moteur n'est jamais montée.** Aucun conteneur d'agf-studio ne monte la socket de Docker ni n'atteint le moteur. Le moteur ne sert qu'à faire tourner kind, lancé par la commande de démarrage du poste, qui construit ou charge les images, applique les manifestes du back end et de MongoDB, et ouvre l'accès du navigateur.

**Accès du navigateur et jeton de lancement.** Rien n'est ouvert vers les pods de session : seul le back end et le front sont joignables depuis le poste, sur 127.0.0.1 seulement. Le jeton de lancement d'adr-025 reste en vigueur, tiré à chaque démarrage du back end ; comme il n'est plus sur la sortie du terminal de la commande de démarrage mais dans le journal du pod du back end, c'est la commande de démarrage qui le lit dans le journal à chaque (re)démarrage du back end et l'affiche dans l'adresse de connexion, sans le copier dans un fichier ; si le pod redémarre, elle relit et réaffiche. Le mode d'accès du navigateur (`extraPortMappings` de kind avec `listenAddress: 127.0.0.1` explicite, le défaut étant `0.0.0.0`, ou `kubectl port-forward` vers le service du back end) est choisi à la première story de l'adaptateur `[hypothèse]` : le critère est que le port soit joignable de 127.0.0.1 seulement, vérifié par un test ; le NodePort qu'`extraPortMappings` suppose n'est admis que pour ce service.

**Données.** Le dossier des données d'adr-025 (clones de lecture, MongoDB) ne vit pas seulement dans le cluster, dont la suppression le perdrait : la commande de démarrage le fournit par un montage du dossier du poste dans les nœuds (`extraMounts` de kind) `[hypothèse]`, à confirmer à la première story de l'adaptateur, avec ses risques sur macOS (dossier partagé avec Docker Desktop, bind mounts sous ECI, MongoDB lent sur un montage partagé) et un repli (volume local du cluster avec sauvegarde). Ce dossier est monté par `hostPath` dans les seuls Deployments du back end et de MongoDB, jamais dans un Job de session (adr-033) ; cela amende la puce d'adr-025 selon laquelle MongoDB garde un volume hors de ce dossier. La règle du dossier hors du repository du vault d'adr-025 s'applique.

**Pas de NetworkPolicy sur kind.** Kind n'applique aucune NetworkPolicy, et adr-033 n'en pose pas : un pod de session ne joint ni l'API du cluster (6443), ni un nœud kind (kubelet 10250, NodePort), ni l'hôte (`host.docker.internal`), ni le service du back end sans son cookie de lancement et ses preuves, parce que le confinement du pod les coupe ou que chaque port exige sa preuve. L'auto-test d'adr-033 le vérifie sur kind, étendu à ces cibles ; sans cette preuve, aucun pod de session ne démarre sur le poste. La version de kind et celle de l'image de nœud Kubernetes sont épinglées dans la configuration de la commande de démarrage, vérifiées à la première story de l'adaptateur `[hypothèse]`.

**Ce que cette exception remplace dans adr-025**, pour le profil local seul : la puce « Sans privilège » dans ce qu'elle dit du moteur ; « Le pod de session sur Docker » en entier (deux conteneurs, un réseau par conversation, quatre volumes nommés, conteneur de contrôle éphémère, secrets par `attach`, « Le moteur Docker », « Redémarrages » par conteneurs, borne des pods par les plages d'adresses de Docker) ; le back end, MongoDB et le front en conteneurs Docker publiés sur 127.0.0.1 et l'affichage du jeton de lancement sur la sortie du back end (« Écoute et démarrage », « Jeton de lancement ») ; la commande de démarrage qui « refuse un moteur Docker joint en TCP sans TLS » ; le titre et la mention de la socket dans « Pourquoi » ; la sortie ouverte de l'agent. Leurs équivalents : les gabarits et le confinement d'adr-033, la sortie d'adr-033 et d'adr-034, la reprise et le bail d'adr-030 (adr-030 prévaut sur « Redémarrages »), le nettoyage par étiquettes et `ownerReference`, une borne de Jobs par `ResourceQuota`. Restent en vigueur : le jeton de lancement et ses règles de cookie, le dossier des données, les jetons, les clones, les espaces, l'identité et « OK ». adr-024 et adr-032 se lisent avec cette exception : « le pod sur Docker » y désigne, pour le poste, le Job sur kind.

**Entrée en vigueur.** À la livraison de l'adaptateur Kubernetes ; jusqu'alors, le poste suit adr-025 tel qu'écrit, et l'écart est une ligne de `## Écarts`.

## Pourquoi

[déclaré] Essais du product owner du 2026-11-25 sur un poste de la banque (aucune trace dans le vault), Docker Desktop sous Enhanced Container Isolation (ECI) : kind démarre (version annoncée « v1.37.0 », qui n'est pas une version de kind, dont les releases sont en 0.x : sans doute l'image de nœud Kubernetes `[hypothèse]`, à épingler avec la version de kind avant l'essai) ; Landlock répond l'ABI 8 dans un pod du cluster (l'ABI 7 de l'EKS d'adr-033 vient de la sonde du 2026-11-24) ; le montage de la socket du moteur dans un conteneur est refusé. La socket étant refusée, le pilotage de Docker par l'API du moteur d'adr-025 n'est pas praticable sur ces postes, alors que c'était le choix du product owner pour le poste [déclaré] (`architecture#d59`).

[déclaré] Mesure du product owner, même poste, depuis un conteneur Docker rattaché au réseau de kind : l'API du cluster (:6443) est joignable ; l'IP d'un pod ne l'est pas (délai dépassé), car les IP des pods ne sont routées qu'à l'intérieur des nœuds ; avec `NET_ADMIN` et une route statique vers le nœud, elle l'est. Le back end hors du cluster (adr-035, `architecture#d148`) exigeait donc une route par nœud et un privilège de plus, un mécanisme propre au poste. Le motif qui avait écarté le back end dans le cluster, « rompt le même conteneur d'adr-025 », ne tient pas : c'est la même image. Il est aussi plus proche d'EKS, où le back end est un pod, avec le jeton de compte de service monté par Kubernetes.

Reproduire EKS en local met un seul code de pod à construire et à prouver, et rend l'essai du Job de session, du confinement et du proxy possible sur le poste. Alternatives écartées : Docker sans socket (par un autre moyen de piloter le moteur ou Docker-in-Docker : privilèges refusés par ECI) ; deux adaptateurs de pod ; un seul conteneur de session sans pod, qui perd l'espace réseau partagé et le confinement ; le back end hors du cluster, sur le réseau de kind, avec route statique et `NET_ADMIN` (adr-035).

Conséquences : le poste doit faire tourner un cluster (mémoire et temps de démarrage de plus) ; chaque changement du back end passe par la construction de l'image, son chargement dans kind et un redémarrage du Deployment (environ une minute de plus que de relancer un conteneur) ; les images, dont le CLI épinglé, doivent y être chargées ; l'URL de lancement et la persistance des données passent par la commande de démarrage ; les écarts de comportement entre kind et EKS (noyau, Landlock ABI 8 contre 7 sur EKS, CNI) sont à surveiller, kind n'étant pas une preuve d'EKS.

## Depuis

2026-11-25

## Décidé par

Product owner d'agf-studio (choix du 2026-11-25, option D) ; texte rédigé par l'Architect.

## Portée de l'exception

Écart à adr-025, section « Le pod de session sur Docker » et toute règle du profil local qui suppose le back end, MongoDB ou les sessions en conteneurs Docker ou la socket du moteur (listées dans « Règle »), pour le profil local seulement ; le profil partagé sur EKS et le reste d'adr-025 ne changent pas. Déroge à adr-025, qui reste `accepted` pour le profil partagé et le reste du profil local ; son pod Docker est un écart (`## Écarts`) tant que l'adaptateur Kubernetes n'est pas livré. Remplace adr-035 en entier : seul son paragraphe « Chemin du back end vers le cluster » change, le reste est repris.

## Risque et parades

- **kind n'est pas EKS.** Un confinement ou un proxy qui passe sur kind peut échouer sur EKS (noyau, CNI, Landlock ABI) ; parade : l'essai SP-1 sur EKS reste la preuve du profil partagé, kind ne la remplace pas.
- **Back end et pods de session sur le même réseau de cluster, sans NetworkPolicy.** Un pod de session compromis joint le service du back end, l'API du cluster et les nœuds, que seuls le confinement du pod et les preuves de chaque port gardent ; parades : l'auto-test d'adr-033 étendu à ces cibles, aucun jeton de compte de service dans un pod de session, le cookie du jeton de lancement sur toute route du back end.
- **Accès du back end à l'API du cluster.** Un back end compromis crée des Jobs sur le cluster local ; parades : compte de service limité à un namespace, gabarits gardés par le code du back end (adr-033), cluster local au poste.
- **Perte des données par la suppression du cluster.** Parade : le dossier des données est monté depuis le poste `[hypothèse]`.
- **Cluster non disponible sur un poste.** kind sous ECI est établi sur un poste ; les autres sont à essayer avant de supprimer le pod Docker.

## À revoir avant le

2027-02-24
