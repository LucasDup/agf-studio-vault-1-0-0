---
id: adr-033
type: adr
title: "Exception pour le POC sur EKS : ni NetworkPolicy ni Policy Kyverno d'agf-studio, la sortie suit le filtre de l'entreprise et le back end garde lui-même les Jobs qu'il crée"
status: proposed
template_version: 1
kind: exception
supersedes: null
---

# adr-033 · Exception pour le POC sur EKS : ni NetworkPolicy ni Policy Kyverno d'agf-studio, la sortie suit le filtre de l'entreprise et le back end garde lui-même les Jobs qu'il crée

## Porte sur

agf-studio-back (adaptateur Kubernetes à écrire, compte de service du back end, gabarits des Jobs et des secrets, `agf-studio-back:container/continuity/supervisor.py`, `agf-studio-back:container/auxiliary/runtime_image.py`), agf-iac-flux-apps ; profil partagé sur EKS, namespace `agf` ; cap-super-agent ; adr-032, adr-028, adr-030 ; ftr-015

## Empêche

Un pod de session suspendu à des NetworkPolicy ou à une Policy Kyverno que personne ne peut poser dans `agf`. Un proxy de sortie que tout processus contourne. Un Job ou un secret du back end qui choisit son compte de service, son jeton, ses volumes, ses secrets ou sa commande, faute de garde à l'admission. Un lien vers le pod de session qu'un autre pod du namespace ouvre sans preuve. Un pod de session déployé sans que la sonde ne montre que le nœud et l'API de Kubernetes ne lui donnent aucun droit.

## Règle

### Aucune politique propre

agf-studio ne pose dans `agf` ni NetworkPolicy, ni Policy Kyverno, ni proxy de sortie. Les seules politiques en vigueur sont celles de la plateforme : NetworkPolicy du namespace (`auto-ns-networkpolicy-*`, l'entrée depuis l'extérieur du namespace refusée par défaut) et admission Kyverno du cluster, qui refuse `hostPath`, les espaces de noms de l'hôte, le privilège et l'escalade, `runAsUser: 0`, un conteneur sans `drop: ALL` ni seccomp, un conteneur sans requêtes ni limites, un pod sans contrôleur, sans `application_code` ou d'une image non signée.

### Les liens se gardent eux-mêmes

Tout pod de `agf` peut joindre les ports d'un pod de session et du service des arbres. Chaque port exige donc sa preuve, sans exception : le port du CLI son jeton de connexion, sous TLS ; le contrôle du superviseur la clé de contrôle, sous TLS ; le port des ordres de l'auxiliaire TLS et l'ordre signé ; le service des arbres TLS et un ticket valide non consommé (adr-032). Un port d'un pod de session qui accepte une connexion sans l'une de ces preuves est un défaut, quel que soit le réseau. Un pod de session et un pod de contrôle ne montent ni ne projettent aucun jeton de compte de service (`automountServiceAccountToken: false`), et leurs comptes de service n'ont aucun droit.

### La sortie

Les pods sortent en direct, sans proxy, sous le filtre de l'entreprise en amont du cluster. Le back end, le CLI et l'auxiliaire ne reçoivent aucune variable de proxy. Le Job de contrôle a la même sortie que tout pod du namespace ; il n'a ni secret, ni jeton, ni droit, et ne lance que le point d'entrée `check` de l'image.

### La garde des Jobs est dans le code du back end

- **Un seul écrivain.** Seul l'adaptateur Kubernetes du back end appelle l'API de Kubernetes en écriture, et il ne construit les Jobs et les secrets qu'à partir de deux gabarits fixes, session et contrôle ; un test d'architecture refuse tout autre appel en écriture.
- **Ce que les gabarits fixent**, et qu'un test de l'adaptateur vérifie sur chaque spécification produite, pour chaque entrée possible : le couple compte de service, valeur d'`agf.io/role`, images et préfixe des secrets (compte de session, `session`, images de session et d'auxiliaire, `conv-*` ; compte du contrôle, `check`, image de l'auxiliaire, `check-*`) ; `automountServiceAccountToken: false` ; `application_code: agf` ; des images par digest du seul registre du namespace ; `runAsNonRoot`, capacités `ALL` retirées, `allowPrivilegeEscalation: false`, racine en lecture seule, seccomp `RuntimeDefault` ; des volumes `emptyDir` et le seul secret du Job ; des variables d'environnement d'une liste fixe ; la commande de l'image, et des arguments conformes, par rôle et par conteneur, aux motifs d'adr-032.
- **Ce qui entre dans un gabarit** : seuls l'identifiant de la conversation (UUID), la génération (entier), le `checkId` (UUID), des SHA (hexadécimal de 40 caractères), les origines de la liste bornée et les valeurs des secrets, chacun validé par son motif avant d'entrer ; aucun texte venu d'un utilisateur, de l'agent ou du vault n'entre dans un nom, une étiquette, un argument ou une variable.
- **Les secrets créés** : nom `conv-*` ou `check-*`, type `Opaque` seul, aucune annotation `kubernetes.io/service-account.*`, une `ownerReference` vers le Job de même préfixe, créés après lui.
- **Le compte de service du back end** crée, lit, liste et supprime les Jobs, crée les secrets sans autre droit sur eux, lit les pods et leur journal (`pods/log`) dans `agf` ; ni `pods/exec`, ni `pods/attach`, ni droit sur les rôles. Ses droits sont posés par Flux depuis agf-iac-flux-apps.

### Préalable au premier pod de session sur EKS

Le premier pod de session n'est créé dans `agf` qu'après deux preuves : la garde et ses tests sont dans le `main` d'agf-studio-back ; la sonde réseau du 2026-11-24, rejouée depuis un pod de session de l'essai SP-1, montre que le service de métadonnées du nœud ne délivre aucun jeton et que l'API de Kubernetes refuse un appel sans jeton. Si l'une ne tient pas, aucun pod de session ne tourne sur EKS et la question revient au product owner.

### Ce que cet adr change dans `adr-032` et `adr-028`, qui restent `accepted` pour le reste

Un adr accepté n'est jamais réécrit ; les phrases ci-dessous sont remplacées par la règle de cet adr, selon la convention d'`architecture#d122`, et rien d'autre de ces adrs ne change.

- `adr-032`, titre : « la sortie passe par un proxy du namespace sous des NetworkPolicy posées par Flux » La sortie est directe, sous le filtre de l'entreprise, sans politique propre (« La sortie »).
- `adr-032`, « Empêche » : « Une sortie « GitHub seulement » écrite en plages d'adresses ; une adresse de proxy que les processus ne reçoivent jamais. » Sans objet : il n'y a ni liste d'adresses ni proxy.
- `adr-032`, « Empêche » : « Des NetworkPolicy que le back end créerait lui-même. » Inchangée sur le fond : le compte de service du back end n'a aucun droit sur les NetworkPolicy, et agf-studio n'en pose aucune.
- `adr-032`, « Empêche » : « Un contrôle qui tient un jeton GitLab, joint l'extérieur, prend ses arbres ailleurs que dans `git/`, ou reçoit des arbres que l'agent a pu fabriquer. » Le contrôle peut joindre ce que joint tout pod du namespace ; il ne tient toujours aucun jeton et ne prend ses arbres que de l'auxiliaire.
- `adr-032`, « L'admission sur EKS » : « Une Policy Kyverno du namespace, posée par Flux, n'admet donc un Job créé par le compte de service du back end que si : » Cette phrase et les cinq points qui la suivent sont remplacés par « La garde des Jobs est dans le code du back end » ; les points que l'admission de la plateforme tient déjà y restent fixés par les gabarits.
- `adr-032`, « L'admission sur EKS » : « Le droit de poser cette Policy est un préalable comme les NetworkPolicy (`architecture#q52`) ; sa preuve comprend un Job conforme admis, et refusés un Job d'un autre compte de service, un Job privilégié, un Job mal étiqueté et un secret de type `kubernetes.io/service-account-token`. » La preuve est le test de l'adaptateur (« La garde des Jobs est dans le code du back end ») et le préalable ci-dessus.
- `adr-032`, « La sortie et l'entrée des pods sur EKS » : chacun de ses huit points, de « Des **NetworkPolicy fixes**, qui choisissent les pods par l'étiquette `agf.io/role` » à « **Préalable.** Aucun pod de session n'est créé sur EKS tant que le droit du compte `admin` de Flux de poser ces NetworkPolicy, leur application par le CNI du cluster (`architecture#q51`) et la garde Kyverno des Jobs (`architecture#q52`) ne sont pas établis. », est remplacé par « Aucune politique propre », « Les liens se gardent eux-mêmes », « La sortie » et le préalable ci-dessus.
- `adr-032`, « Risque accepté pour le POC » : « Le namespace `agf` est partagé avec d'autres applications, et les personnes d'AGF y ont `pods/exec` : une personne peut entrer dans un pod de session et lire ses secrets, et un pod sans étiquette n'est pas confiné. » Aucun pod d'agf-studio n'est confiné par le réseau dans le namespace ; le reste vaut.
- `adr-032`, « Risque accepté pour le POC » : « Le compte de service du back end, que Kubernetes ne peut borner par étiquette, crée et supprime des Jobs, crée des secrets et lit les pods et leurs journaux dans tout le namespace : la garde Kyverno borne ce qu'il crée, pas ce qu'il lit ni les Jobs qu'il supprime. » La garde est dans le code du back end : elle ne borne pas un back end compromis, qui peut lancer un Job sous n'importe quel compte de service du namespace (« Risque et parades »).
- `adr-032`, « Ce que cet adr change… », pour `adr-028` « Le pod de session » : « Le back end crée le Job ; son compte de service crée, lit et supprime les Jobs, crée les secrets sans aucun autre droit sur eux (chaque secret est créé après son Job, qui le possède, et part avec lui), lit les pods et le journal des pods (`pods/log`), dans le même namespace, sous la garde Kyverno ci-dessus ; toujours sans `pods/exec` ni `pods/attach`, et sans droit sur les NetworkPolicy ni les Policy Kyverno. » Mêmes droits, sous la garde du code du back end au lieu de la garde Kyverno.
- `adr-032`, « Ce que cet adr change… », pour `adr-028` « Le réseau du pod » : « Les NetworkPolicy fixes ci-dessus, par étiquette ; l'entrée admet aussi les pods `check` sur le port du service des arbres ; la sortie passe par le proxy du namespace. » Pas de NetworkPolicy propre : l'entrée est celle de tout pod du namespace, gardée par les preuves de chaque port ; la sortie est directe.
- `adr-028`, « Le réseau du pod » : « Ni MongoDB, ni l'API de Kubernetes, ni le service de métadonnées du nœud (bloqué par la politique de sortie et `hop limit` à 1), ni un autre pod de session. » Le pod de session peut ouvrir une connexion vers chacun ; il n'y obtient rien : MongoDB exige les identifiants que seul le back end tient, l'API de Kubernetes refuse un appel sans jeton, le service de métadonnées ne délivre aucun jeton (préalable ci-dessus), et un autre pod de session exige ses preuves.

## Pourquoi

[déclaré] Le product owner d'agf-studio, le 2026-11-24 : l'équipe n'aura pas plus de droits dans `agf` qu'aujourd'hui, et la plateforme ne posera pas les politiques d'agf-studio ; il a retenu cette exception, la garde dans le code et un lanceur séparé reporté.

[observé] Le 2026-11-24, sur `eks-nprd-dev` : toutes les Kustomizations de `agf` tournent sous le compte de service `admin`, lié au Role `admin` que génère et protège une ClusterPolicy de la plateforme (`auto-ns-rolebinding-admin`) ; `kubectl auth can-i --as=system:serviceaccount:agf:admin` répond non pour les NetworkPolicy (`networking.k8s.io`, Calico, `ApplicationNetworkPolicy` d'AWS) et pour toute Policy Kyverno, y compris `NamespacedValidatingPolicy` et `PolicyException`. Kubernetes interdit d'accorder un droit qu'on n'a pas : l'équipe ne peut se le donner. [document] La plateforme pose elle-même les NetworkPolicy du namespace (README d'agf-iac-flux-cluster, `auto-ns-networkpolicy-*`).

[observé] Par essai à blanc côté serveur dans `agf` : l'admission refuse `hostPath`, `hostNetwork`, le privilège, `runAsUser: 0`, l'absence de `drop: ALL` ou de seccomp, l'absence de ressources ; elle admet un Job sous le compte `admin` avec son jeton monté, un Job sous `temporal-workers`, et un secret `kubernetes.io/service-account-token` annoté pour `admin`. Ce reste, que Kubernetes ne sait pas borner par les droits, est ce que la garde du code tient.

[observé] Sonde réseau du 2026-11-24, Job de `agf` sans jeton : le service de métadonnées accepte TCP, ne répond pas à la demande de jeton IMDSv2 et répond 401 en IMDSv1 ; l'API de Kubernetes répond 401 sans jeton ; les services du namespace (broker de jetons, fyl-backend, Temporal) sont joignables ; `github.com`, `api.github.com`, `raw.githubusercontent.com`, `gist.github.com`, le GitLab de l'entreprise, `pypi.org`, `registry.npmjs.org`, S3 et STS d'AWS répondent ; `example.org` et `pastebin.com` n'achèvent pas la poignée de main TLS. Le filtre de l'entreprise refuse donc des noms sans réserver la sortie à GitHub, GitLab et Neurones `[hypothèse]` (filtre par nom, en amont du cluster).

Sans NetworkPolicy, un proxy ne filtre que les processus qui veulent bien l'utiliser : il ne borne pas un agent hostile, et coûte un composant, son image signée et la plomberie de `HTTPS_PROXY`. Le contrôle ne peut pas couper son propre réseau : il faudrait `CAP_SYS_ADMIN`, que l'admission refuse.

Alternatives écartées : demander des droits de plus ou que la plateforme pose nos politiques (refusés, [déclaré]) ; garder le proxy en défense de surface ; un lanceur séparé qui seul crée les Jobs, reporté avec un namespace propre aux sessions ; renoncer à EKS pour le POC.

## Depuis

2026-11-24

## Décidé par

Product owner d'agf-studio (choix du 2026-11-24) ; texte rédigé par l'Architect.

## Portée de l'exception

Écart à adr-032 (NetworkPolicy fixes, proxy de sortie, garde Kyverno des Jobs et des secrets, préalables `architecture#q51` et `architecture#q52`) et, par lui, à adr-028 (« Le réseau du pod ») ; écart au principe du moindre privilège (`ck:7-securite#7-1-architecture-reseau/principe-du-moindre-privilege@49c6674`) : les droits du compte de service du back end sont les seuls nécessaires, mais Kubernetes lui laisse lancer un Job sous un autre compte de service du namespace. Lu avec adr-025, adr-028, adr-030 et adr-032, et ftr-015 (runtime isolé et durable). Seul le profil partagé sur EKS, namespace `agf`, pour le POC, est concerné ; le profil du poste ne change pas. Rien de cet adr n'autorise d'ouvrir le profil partagé au-delà du POC.

## Risque et parades

- **Back end compromis.** Il peut lancer un Job sous `admin` ou se faire un jeton `admin`, et tenir le namespace, secrets des autres applications compris : autant qu'une personne d'AGF, qui a déjà ces droits. Parades : la garde des gabarits et ses tests, aucune entrée libre dans une spécification, le compte du back end sans droit sur les rôles ni `pods/exec`.
- **Agent hostile dans un pod de session.** Il joint les services du namespace et toute destination que le filtre de l'entreprise laisse passer, dont GitHub, `gist.github.com`, S3 et les registres de paquets. Parades : il ne tient que le jeton GitHub et le token Neurones de son utilisateur, qu'il peut déjà utiliser ; aucun jeton GitLab ni aucun jeton de compte de service ; les ports des autres pods de session exigent leurs preuves ; le service de métadonnées et l'API de Kubernetes ne lui donnent rien (préalable).
- **Contrôle compromis par le contenu du vault** (`architecture#d128`). Il a la même sortie, sans secret ni droit ; il ne joint le service des arbres d'un autre pod que sans ticket, refusé.
- **Services voisins du namespace** joignables par un pod d'agf-studio : leur propre authentification les garde, comme pour tout autre pod de `agf`.

Revue avant la date ci-dessous, trois mois après la décision `[hypothèse]` (proposée par l'Architect), ou avant toute ouverture du profil partagé au-delà du POC, ce qui vient en premier : un namespace propre aux sessions, avec ses politiques, est à demander à ce moment-là.

## À revoir avant le

2027-02-24
