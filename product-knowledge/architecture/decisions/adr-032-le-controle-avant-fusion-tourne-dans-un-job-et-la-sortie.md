---
id: adr-032
type: adr
title: "Le contrôle avant fusion tourne dans un Job, et la sortie des pods de session passe par un proxy de sortie sous des NetworkPolicy posées par Flux"
status: proposed
template_version: 1
kind: decision
supersedes: null
---

# adr-032 · Le contrôle avant fusion tourne dans un Job, et la sortie des pods de session passe par un proxy de sortie sous des NetworkPolicy posées par Flux

## Porte sur

agf-studio-back (adaptateur Kubernetes, `container/auxiliary/runtime_image.py`, `container/continuity/supervisor.py`, client du SDK), le dépôt Flux du namespace `agf` (`agf-iac-flux-apps`), profil partagé ; cap-super-agent, req-036, req-101, req-062, req-063

## Empêche

Un conteneur de contrôle logé dans chaque pod de session, qui réserve en permanence son CPU sous la QoS Guaranteed d'adr-030 et fait plafonner le nombre de conversations par le quota de CPU du namespace bien avant celui des pods. Un contrôle qui ne reçoit ses arbres que par un volume que Kubernetes ne partage pas entre pods. Une sortie « GitHub seulement » écrite en plages d'adresses, qui laisse passer tout ce qui est hébergé dans ces plages et casse le CLI sans bruit quand elles changent. Des NetworkPolicy que le back end créerait lui-même, alors que ni lui ni les personnes d'AGF n'ont ce droit dans `agf`. Un port du CLI qui accepte tout client qui le joint, et des liens du back end vers le pod en clair, contre le standard de l'entreprise.

## Règle

### Le contrôle avant fusion : un Job par contrôle

- À l'étape 3 de « OK », le **back end** crée un **Job** par contrôle dans le namespace des sessions, avec l'image de l'auxiliaire à l'étiquette du pod de la conversation (la version d'agf-method épinglée, adr-020), `backoffLimit: 0`, sans compte de service monté, étiqueté `agf.io/role=check`. Il le supprime dès son résultat lu, ou à l'échéance du délai.
- Un **conteneur d'initialisation**, sous l'utilisateur de l'auxiliaire, récupère depuis GitLab les deux arbres aux SHA exacts que l'ordre nomme : la tête rebasée, poussée à l'étape 1, et la tête de `main` attendue. Il vérifie chaque SHA, retire `.git` et rend les arbres lisibles par l'utilisateur du contrôle. Il reçoit le seul jeton du vault, par la seule clé de ce jeton du secret du pod de la conversation montée dans ce seul conteneur ; il le passe à git selon la règle d'adr-028 « Aucun jeton n'est écrit sur un volume ni dans la configuration du dépôt ».
- Le **conteneur de contrôle**, sous un autre utilisateur non root, sans secret, sans jeton et sans compte de service, monte les arbres en lecture seule et lance `agf-method check --vault <arbre>` depuis la racine de chaque arbre (`architecture#d127`). Il écrit le résultat JSON sur sa sortie standard, que le back end lit par le journal du pod et valide comme le fait `runtime_image.py` (forme des constatations, `checkId`, taille bornée) ; un résultat absent, tronqué ou mal formé ne vaut pas contrôle et arrête la fusion en le disant.
- Le résultat de l'arbre de `main` reste gardé en cache par SHA de `main` ; le blocage et ses exclusions sont inchangés (adr-028, « Bloquent la fusion… »).
- Le délai par arbre, le CPU et la mémoire du Job sont des valeurs de « Structure et déploiement » ; le pod du Job compte dans le quota du namespace le temps du contrôle.
- Sur le poste, le contrôle reste le conteneur éphémère d'adr-025, que le back end crée aussi, avec les arbres extraits par l'auxiliaire depuis `git/` : sur les deux profils, le back end lance le contrôle et le contrôle porte sur les deux mêmes SHA.

### La sortie des pods de session et de contrôle

- Des **NetworkPolicy fixes**, qui choisissent les pods par l'étiquette `agf.io/role` (`session`, `check`, `egress-proxy`), sont écrites dans le dépôt Flux du namespace et posées par Flux. Ni le back end ni une personne ne crée, ne modifie ni ne supprime une NetworkPolicy ; le compte de service du back end n'a aucun droit sur elles.
- Les pods `session` et `check` refusent tout en entrée et en sortie, sauf en entrée ce que dit adr-028 pour le pod de session (les pods du back end, sur le port du CLI et celui de l'auxiliaire ; rien pour le pod de contrôle) et, en sortie, le DNS du cluster et le **proxy de sortie** sur son seul port.
- Les pods reçoivent l'adresse du proxy par `HTTPS_PROXY` ; tout appel sortant, vers GitHub, GitLab ou Neurones, passe par lui. Le proxy n'accepte que des tunnels HTTPS (`CONNECT` sur 443) vers une liste de **noms de domaine** de GitHub, de GitLab et de Neurones, tenue dans le même dépôt Flux, et refuse tout autre nom et toute adresse IP littérale.
- Le proxy est celui de l'entreprise s'il permet de réserver cette liste aux pods de session et de contrôle ; sinon, un proxy du namespace, étiqueté `agf.io/role=egress-proxy`, qui n'accepte en entrée que les pods `session` et `check`. Lequel des deux est un fait à établir avec l'équipe de la plateforme avant l'essai sur EKS `[hypothèse]`, sans changer cette règle.
- Le service de métadonnées du nœud, l'API de Kubernetes, MongoDB et les autres pods de session restent injoignables (adr-028).

### Les liens du back end vers le pod de session

Sur les deux profils :

- **Le port du CLI exige un jeton de connexion.** Le back end tire une valeur aléatoire à chaque création du pod, la remet au CLI par la même voie que son jeton GitHub, jamais dans la spécification du pod ni sur un volume, et la présente à chaque connexion par le SDK. Le CLI refuse de démarrer sans elle. La valeur est lisible du shell de l'agent, qui tourne déjà derrière ce port : elle ne protège que contre un autre client.
- **Les liens du back end vers le port du CLI et vers l'API de l'auxiliaire sont chiffrés par TLS, certificat vérifié** (`ck:7-securite#7-1-architecture-reseau/chiffrement-en-transit-obligatoire@0d3448b`). Le CLI n'écoute que sur la boucle locale du pod : le chiffrement se termine dans le pod, au relais qui expose déjà son port, et dans l'auxiliaire. Le certificat est propre au pod et ne porte aucun jeton GitLab ; la façon de l'émettre, de le remettre et d'ouvrir le TLS du côté du back end, que le SDK ne fait pas, relève d'agf-studio-back.
- Les ordres et les réponses de l'auxiliaire restent signés (adr-028) : TLS ne remplace pas la signature.

### Ce que cet adr change dans `adr-028`, qui reste `accepted` pour le reste

Un adr accepté n'est jamais réécrit ; les phrases ci-dessous sont remplacées par la règle de cet adr, selon la convention d'`architecture#d122`, et rien d'autre d'adr-028 ne change.

- « Le pod de session » : « Le back end le crée à l'ouverture (`open`) ou à la reprise (`resume`), par l'API de Kubernetes, avec un compte de service limité à ces opérations sur les pods de session et leurs secrets dans son espace de noms, sans `pods/exec` ni `pods/attach` (`ck:7-securite#7-1-architecture-reseau/principe-du-moindre-privilege@49c6674`). » Le compte de service du back end gagne la création, la lecture et la suppression des Jobs de contrôle et la lecture du journal de leurs pods (`pods/log`), dans le même namespace ; toujours sans `pods/exec` ni `pods/attach`, et sans droit sur les NetworkPolicy.
- « Le pod de session » : « **Le conteneur git auxiliaire** porte seul les jetons GitLab de l'espace (lecture sur les repositories de code, écriture sur le seul repository du vault, prd#d30) et le **secret du pod**, valeur aléatoire générée par le back end à la création du pod. » Le conteneur d'initialisation du Job de contrôle reçoit aussi le jeton du vault, et lui seul, le temps de récupérer les deux arbres ; le jeton de lecture du code et le secret du pod restent au seul auxiliaire.
- « Le réseau du pod » : « en sortie, le DNS du cluster et, par un proxy de sortie ou une politique par nom de domaine, GitHub, GitLab et Neurones seulement. » La sortie passe par un proxy de sortie (ci-dessus) ; la politique par nom de domaine portée par le réseau n'est pas retenue.
- « Le réseau du pod » : « Le port du CLI est authentifié quand le SDK le permet. » Le SDK le permet : le port du CLI exige un jeton de connexion, sur les deux profils (ci-dessus).
- « OK », étape 3 : « L'auxiliaire exécute le contrôle de cohérence ci-dessous ; une erreur bloquante arrête ici. » Le back end lance le Job de contrôle ; une erreur bloquante arrête ici.
- « Le contrôle de cohérence avant la fusion » : « Sur ordre `check` du back end, l'auxiliaire exécute `agf-method check` sur **le vault entier de l'arbre rebasé** et sur **le vault entier de l'arbre d'`origin/main`** (résultat gardé en cache par SHA de `main`), chacun dans un processus sans aucun jeton ni accès aux secrets, avec un délai propre à chaque arbre, à la version d'agf-method épinglée dans son image (adr-020). » Le contrôle porte sur les mêmes arbres, au même cache, sans jeton, avec un délai par arbre et à la même version épinglée ; il tourne dans le conteneur de contrôle du Job, que crée le back end, et non dans un processus de l'auxiliaire.

## Pourquoi

[déclaré] Le product owner d'agf-studio a choisi le Job contre le conteneur latéral, et le proxy de sortie contre une liste de plages d'adresses, le 2026-11-18, chaque fois après des options assorties d'une recommandation ; il a demandé le même jour d'y ajouter le jeton du port du CLI et TLS vers le pod.

*Le Job.* [observé] Les deux formes tournent sous Pod Security `restricted`, sous l'uid 10003, sans secret ni jeton (rapport SP-1 du 2026-11-17, point 3). Un conteneur latéral recevrait les arbres par un volume du pod, comme sur le poste, sans droit nouveau ni copie de jeton ; mais adr-030 exige la QoS Guaranteed, donc des demandes égales aux limites, et le contrôle demande 1 CPU (`architecture#d127`) : chaque pod de session réserverait ce CPU en permanence, sous un quota de 15 CPU pour 20 pods [observé] (rapport SP-1, § 7). Il partagerait aussi l'espace réseau du pod et demanderait un protocole de demande et de résultat entre l'auxiliaire et lui, `pods/exec` étant refusé. Le Job ne consomme qu'au moment du contrôle et a son propre espace réseau ; son coût : deux droits de plus pour le back end, un démarrage de pod par contrôle, et le jeton du vault dans un second conteneur, quelques secondes, sans le secret du pod. Le contrôle n'a pas besoin de la copie de travail : la tête rebasée est sur GitLab depuis l'étape 1 (adr-028). [observé] Sur le poste, le back end crée déjà le conteneur de contrôle (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/DockerConversationPods.java`, `check`).

*Le proxy.* [observé] Ni le back end ni les personnes d'AGF ne peuvent créer de NetworkPolicy dans `agf` ; les Kustomizations de `agf-iac-flux-apps` tournent avec le compte de service `admin` du namespace (rapport SP-1, § 7). [document] Une NetworkPolicy standard ne filtre que des adresses, et le CNI d'EKS n'a pas de règle par nom de domaine (`agf-studio-back:spike/eks-fit/manifests/20-networkpolicy.yaml`). [observé] Avec Calico sur kind, les politiques bloquent `example.org` et laissent `github.com` (rapport SP-1, point 4, 6 sur 6). Un proxy seul n'isole rien : un pod sans politique le contourne ; d'où les politiques fixes plus le proxy.

*Les liens vers le pod.* [observé] Copilot CLI 1.0.102 lancé en `--server` sans `COPILOT_CONNECTION_TOKEN` avertit qu'il accepte toute connexion, et n'écoute que sur 127.0.0.1 ; le pod relaie son port par `socat` en clair (`agf-studio-back:container/continuity/supervisor.py`, port 4322). [observé] Le SDK Java 1.0.25 porte un jeton de connexion (`CopilotClientOptions.setTcpConnectionToken`) et se connecte par une `java.net.Socket` en clair, sans option TLS (classes du jar `com.github:copilot-sdk-java:1.0.25`). [document] Le standard de l'entreprise demande TLS sur toutes les connexions applicatives, flux internes compris. La NetworkPolicy borne déjà qui joint le pod ; le jeton et TLS ne reposent pas sur elle seule, dont l'application par le CNI d'EKS n'est pas vérifiée.

Alternatives écartées : le conteneur latéral ; un conteneur éphémère ajouté au pod de session (il ne se retire pas et demande un droit de plus sur le pod) ; une liste de plages d'adresses de GitHub dans les politiques ; des politiques créées par le back end ; demander à l'équipe de la plateforme d'écrire nos politiques.

Reste à vérifier sur EKS, sans changer cette règle : le droit du compte `admin` de poser une NetworkPolicy, leur application par le CNI d'EKS (`enableNetworkPolicy`), et le proxy retenu. Le pod du Job et, le cas échéant, celui du proxy comptent dans le quota de pods et de CPU.

## Depuis

2026-11-18

## Décidé par

Product owner d'agf-studio pour le Job, le proxy de sortie, le jeton du port du CLI et TLS vers le pod (décisions du 2026-11-18) ; texte rédigé par l'Architect, à accepter après revue indépendante.
