---
id: adr-033
type: adr
title: "Exception pour le POC sur EKS : sans NetworkPolicy ni Policy Kyverno d'agf-studio, l'agent est confiné dans le pod par Landlock et seccomp derrière un proxy du pod, et le back end garde lui-même les Jobs qu'il crée"
status: proposed
template_version: 1
kind: exception
supersedes: null
---

# adr-033 · Exception pour le POC sur EKS : sans NetworkPolicy ni Policy Kyverno d'agf-studio, l'agent est confiné dans le pod par Landlock et seccomp derrière un proxy du pod, et le back end garde lui-même les Jobs qu'il crée

## Porte sur

agf-studio-back (adaptateur Kubernetes à écrire, compte de service du back end, gabarits des Jobs et des secrets, `agf-studio-back:container/continuity/supervisor.py`, `agf-studio-back:container/auxiliary/runtime_image.py`, point d'entrée `egress` à écrire), agf-iac-flux-apps (droits du back end, ConfigMap de sortie) ; profil partagé sur EKS, namespace `agf` ; cap-super-agent, req-031 ; adr-032, adr-028, adr-030 ; ftr-015

## Empêche

Un pod de session suspendu à des NetworkPolicy ou à une Policy Kyverno que personne ne peut poser dans `agf`. Un agent, ou un processus qu'il lance, qui joint Temporal, MongoDB, le service de métadonnées du nœud, l'API de Kubernetes, un service du namespace, un port d'un autre conteneur du pod ou un nom hors de la liste de sortie. Un contrôle qui joint le réseau. Un Job ou un secret du back end qui choisit son compte de service, son jeton, ses volumes, ses secrets ou sa commande, faute de garde à l'admission. Un lien vers le pod de session qu'un autre pod du namespace ouvre sans preuve. Un pod de session qui démarre sans confinement.

## Règle

### Aucune politique propre

agf-studio ne pose dans `agf` ni NetworkPolicy ni Policy Kyverno. Les seules politiques en vigueur sont celles de la plateforme : les NetworkPolicy du namespace (`auto-ns-networkpolicy-*`) et l'admission Kyverno du cluster. Les gabarits du back end fixent eux-mêmes chaque point que cette admission tient, sans compter sur elle.

### Le confinement de l'agent, dans le pod

- **Trois conteneurs.** Le pod de session a, sur EKS, le conteneur du CLI, l'auxiliaire et un **conteneur de sortie** : l'image de l'auxiliaire lancée sur son point d'entrée `egress`, sous un utilisateur non root propre, sans secret ni volume du vault, qui n'écoute que sur la boucle locale du pod.
- **Le CLI et tout ce qu'il lance.** Le superviseur du conteneur du CLI pose, sur le processus qui exécute ensuite le CLI, avant de l'exécuter :
  - une règle Landlock (ABI 4 ou plus) qui ne permet en TCP que de lier le port local du CLI et de se connecter au port du proxy de sortie et aux ports locaux des tunnels de la configuration de sortie, et qui interdit les signaux vers les processus hors de son domaine (`LANDLOCK_SCOPE_SIGNAL`) et les sockets Unix abstraites hors de lui ;
  - un filtre seccomp qui refuse toute socket `AF_INET` ou `AF_INET6` d'un autre type que `SOCK_STREAM` (UDP, ICMP compris : aucune résolution DNS par l'agent) et `io_uring_setup`.

  Le CLI, le shell de l'agent et chacun de leurs descendants en héritent sans pouvoir les lever. Le superviseur met `HTTPS_PROXY` vers le proxy de sortie dans l'environnement qu'il fixe au CLI. Le relais TLS du CLI et le contrôle du superviseur restent hors de ce domaine.
- **Le proxy de sortie** n'accepte que des tunnels `CONNECT` sur 443, sans déchiffrer le TLS, vers les noms de sa liste, et refuse tout autre nom et toute adresse IP littérale ; il porte aussi les **tunnels fixes** de sa configuration, chacun « port local → hôte:port », qui ne mènent qu'à leur destination. Les deux listes forment une ConfigMap d'agf-iac-flux-apps, posée par Flux, lue par le conteneur de sortie et par le superviseur ; toute entrée nouvelle passe par une merge request de ce repository. Au départ : les noms dont le CLI a besoin selon la référence de GitHub pour Copilot (authentification, API, service de suggestions sous `githubcopilot.com` restreint au plan de l'entreprise, `githubusercontent.com`) et Neurones ; aucun tunnel. MongoDB d'agf-studio n'y entre jamais (req-031).
- **Le conteneur de contrôle du Job** : son point d'entrée pose, avant de lancer `agf-method check`, un filtre seccomp qui refuse toute socket `AF_INET` et `AF_INET6` et `io_uring_setup` : ni réseau ni DNS. Son conteneur d'initialisation, sans ce filtre, ne joint que le service des arbres.
- **Refus de démarrer.** Le superviseur et le point d'entrée du contrôle refusent de démarrer (`confinement-unavailable`) quand Landlock répond une ABI inférieure à 4, ou quand la règle ou le filtre ne s'installe pas.
- L'auxiliaire, le conteneur de sortie et le back end ne sont pas confinés : ils n'exécutent que le code d'agf-studio, et l'auxiliaire et le back end sortent en direct vers GitLab, GitHub et Neurones, sans proxy.

### Les liens se gardent eux-mêmes

Tout pod de `agf` peut joindre les ports d'un pod de session. Chaque port exige donc sa preuve, sans exception : le port du CLI son jeton de connexion, sous TLS ; le contrôle du superviseur la clé de contrôle, sous TLS ; le port des ordres de l'auxiliaire TLS et l'ordre signé ; le service des arbres TLS et un ticket valide non consommé (adr-032). Un port qui accepte une connexion sans l'une de ces preuves est un défaut, quel que soit le réseau. Le back end n'expose hors de son processus que son API, qui exige une session, et ses sondes de santé, sans donnée. Un pod de session et un pod de contrôle ne montent ni ne projettent aucun jeton de compte de service, et leurs comptes de service n'ont aucun droit.

### La garde des Jobs est dans le code du back end

- **Un seul écrivain.** Seul l'adaptateur Kubernetes du back end appelle l'API de Kubernetes en écriture, et il ne construit les Jobs et les secrets qu'à partir de deux gabarits fixes, session et contrôle ; un test d'architecture refuse tout autre appel en écriture.
- **Ce que les gabarits fixent**, vérifié par un test par propriétés sur chaque motif d'entrée : le couple compte de service, valeur d'`agf.io/role`, images et préfixe des secrets (compte de session, `session`, images de session et d'auxiliaire, `conv-*` ; compte du contrôle, `check`, image de l'auxiliaire, `check-*`) ; `automountServiceAccountToken: false` ; `application_code: agf` ; des images par digest du seul registre du namespace ; `runAsNonRoot`, capacités `ALL` retirées, `allowPrivilegeEscalation: false`, racine en lecture seule, seccomp `RuntimeDefault` ; ni `hostNetwork`, ni `hostPID`, ni `hostIPC`, ni `hostPort`, ni `hostPath` ; des volumes `emptyDir`, le seul secret du Job et la ConfigMap de sortie ; des variables d'environnement d'une liste fixe ; la commande de l'image, et des arguments conformes, par rôle et par conteneur, aux motifs d'adr-032.
- **Ce qui entre dans un gabarit**, chacun validé par son motif avant d'entrer : l'identifiant de la conversation (UUID), la génération (entier), le `checkId` (UUID), des SHA (hexadécimal de 40 caractères), les origines des repositories de l'espace (chacune une URL HTTPS du GitLab de l'entreprise), la version de la méthode lue dans le vault (adr-028), admise seulement si `SupportedMethodVersions` la contient et traduite en digest par une table fixe de la configuration du back end, et les valeurs des secrets. Aucun autre texte venu d'un utilisateur, de l'agent ou du vault n'entre dans un nom, une étiquette, une image, un argument ou une variable.
- **Les secrets créés** : nom `conv-*` ou `check-*`, type `Opaque` seul, aucune annotation `kubernetes.io/service-account.*`, une `ownerReference` vers le Job de même préfixe, créés après lui.
- **Le compte de service du back end**, dans `agf` seulement : `create`, `get`, `list`, `watch`, `delete` sur les Jobs ; `create` sur les secrets ; `get`, `list`, `watch` sur les pods ; `get` sur `pods/log`. Ni `pods/exec`, ni `pods/attach`, ni droit sur les rôles. Son compte, son Role et son RoleBinding sont posés par Flux depuis agf-iac-flux-apps.

### Préalable au premier pod de session créé par le back end

Le back end ne crée de pod de session dans `agf` qu'après trois preuves :

1. la garde des gabarits et ses tests sont dans le `main` d'agf-studio-back ;
2. les preuves de chaque port sont dans le `main` d'agf-studio-back, et une sonde lancée d'un autre pod de `agf` voit refuser une connexion sans TLS, le port du CLI sans jeton, le contrôle sans clé, les ordres sans signature, le service des arbres sans ticket et avec un ticket consommé ;
3. le confinement est dans le `main` d'agf-studio-back, et l'essai SP-1 montre, depuis le Copilot CLI réel d'un pod de session sur EKS : un tour d'agent abouti par le proxy du pod ; refusées, depuis le shell de l'agent, une connexion à `temporal-frontend:7233`, au service de métadonnées, à l'API de Kubernetes, à un service du namespace, à un nom hors de la liste et à un port local du pod hors du proxy, et une résolution DNS.

Le pod de l'essai SP-1, créé par une personne à partir des manifestes fixes du kit, avec un compte GitHub d'essai et sans jeton d'un utilisateur, n'est pas soumis à ce préalable : il sert à le prouver, son port du CLI sans jeton ni TLS le temps de l'essai, et son Job est supprimé aussitôt après. Si une preuve ne tient pas, aucun pod de session ne tourne sur EKS et la question revient au product owner.

### Ce que cet adr change dans `adr-032` et `adr-028`, qui restent `accepted` pour le reste

Un adr accepté n'est jamais réécrit ; les phrases ci-dessous sont remplacées par la règle de cet adr, selon la convention d'`architecture#d122`, et rien d'autre de ces adrs ne change.

- `adr-032`, titre : « la sortie passe par un proxy du namespace sous des NetworkPolicy posées par Flux » La sortie de l'agent passe par un proxy du pod sous un confinement Landlock et seccomp (« Le confinement de l'agent, dans le pod »).
- `adr-032`, « L'admission sur EKS » : « Tout pod d'agf-studio dans `agf` (back end, session, contrôle, proxy) appartient à un contrôleur (`require-pod-controller`), porte `application_code: agf` (`require-labels`) et tourne d'une image signée par la chaîne de construction de l'entreprise (`check-image-keyless`), poussée dans le registre du namespace (`artifactory.laforge.cloud.bpifrance.fr/agf-docker-snapshot`). » Inchangée, sauf « proxy » : le proxy est un conteneur du pod de session, non un pod.
- `adr-032`, « L'admission sur EKS » : « Une Policy Kyverno du namespace, posée par Flux, n'admet donc un Job créé par le compte de service du back end que si : » Cette phrase et les cinq points qui la suivent sont remplacés par « La garde des Jobs est dans le code du back end ».
- `adr-032`, « L'admission sur EKS » : « Le droit de poser cette Policy est un préalable comme les NetworkPolicy (`architecture#q52`) ; sa preuve comprend un Job conforme admis, et refusés un Job d'un autre compte de service, un Job privilégié, un Job mal étiqueté et un secret de type `kubernetes.io/service-account-token`. » La preuve est le test des gabarits et le préalable ci-dessus ; `architecture#q52` est répondue (`architecture#d131`).
- `adr-032`, « La sortie et l'entrée des pods sur EKS » : chacun de ses huit points, de « Des **NetworkPolicy fixes**, qui choisissent les pods par l'étiquette `agf.io/role` » à « **Préalable.** Aucun pod de session n'est créé sur EKS tant que le droit du compte `admin` de Flux de poser ces NetworkPolicy, leur application par le CNI du cluster (`architecture#q51`) et la garde Kyverno des Jobs (`architecture#q52`) ne sont pas établis. », est remplacé par « Aucune politique propre », « Le confinement de l'agent, dans le pod », « Les liens se gardent eux-mêmes » et le préalable ci-dessus.
- `adr-032`, « Risque accepté pour le POC » : « Le namespace `agf` est partagé avec d'autres applications, et les personnes d'AGF y ont `pods/exec` : une personne peut entrer dans un pod de session et lire ses secrets, et un pod sans étiquette n'est pas confiné. » Aucun pod d'agf-studio n'est confiné par le réseau du namespace : l'agent l'est dans son pod ; le reste vaut.
- `adr-032`, « Risque accepté pour le POC » : « Le compte de service du back end, que Kubernetes ne peut borner par étiquette, crée et supprime des Jobs, crée des secrets et lit les pods et leurs journaux dans tout le namespace : la garde Kyverno borne ce qu'il crée, pas ce qu'il lit ni les Jobs qu'il supprime. » Le compte de service du back end crée et supprime des Jobs, crée des secrets et lit les pods et leurs journaux dans tout le namespace ; la garde, dans son code, ne borne pas un back end compromis (« Risque et parades »).
- `adr-032`, « Ce que cet adr change… », pour `adr-028` « Le pod de session » : « Le back end crée le Job ; son compte de service crée, lit et supprime les Jobs, crée les secrets sans aucun autre droit sur eux (chaque secret est créé après son Job, qui le possède, et part avec lui), lit les pods et le journal des pods (`pods/log`), dans le même namespace, sous la garde Kyverno ci-dessus ; toujours sans `pods/exec` ni `pods/attach`, et sans droit sur les NetworkPolicy ni les Policy Kyverno. » Les droits sont ceux de « La garde des Jobs est dans le code du back end », sous cette garde au lieu de la garde Kyverno.
- `adr-032`, « Ce que cet adr change… », pour `adr-028` « Le réseau du pod » : « Les NetworkPolicy fixes ci-dessus, par étiquette ; l'entrée admet aussi les pods `check` sur le port du service des arbres ; la sortie passe par le proxy du namespace. » L'entrée est celle de tout pod du namespace, gardée par les preuves de chaque port ; la sortie de l'agent passe par le proxy du pod sous son confinement.
- `adr-032`, « Pourquoi » : « Risques résiduels : la clé TLS du relais et le jeton de connexion du CLI sont lisibles par l'agent, qui tourne déjà derrière ce port ; le DNS du cluster reste un canal de sortie étroit pour un pod de session ; un pod de contrôle compromis peut ouvrir des connexions vers le service des arbres de n'importe quel pod de session, que l'auxiliaire coupe sans ticket ; un agent qui prendrait le port du service des arbres ne pourrait servir aucun arbre accepté (empreintes), seulement faire échouer le contrôle ; le saut en clair entre le SDK et le relais local du back end est à faire confirmer comme conforme au standard. » Les risques résiduels sont ceux de « Risque et parades » ci-dessous : l'agent n'a plus de DNS, et c'est tout pod du namespace, non le contrôle, qui peut ouvrir ces connexions.
- `adr-032`, « Pourquoi » : « Reste à vérifier sur EKS, sans changer cette règle : que Copilot CLI et git passent par le proxy du namespace ; l'image du proxy, construite et signée comme les autres. » Reste à vérifier, à l'essai SP-1 (préalable 3) : que Copilot CLI passe par le proxy du pod sans résolution DNS propre ; le conteneur de sortie n'ajoute pas d'image.
- `adr-032`, « Pourquoi » : « Le droit de poser les NetworkPolicy et leur application par le CNI (`architecture#q51`), et celui de poser la Policy Kyverno (`architecture#q52`), sont des préalables. » Ces préalables tombent (`architecture#d131`) ; ceux de cet adr les remplacent.
- `adr-028`, « Le pod de session » : « Le pod a deux conteneurs et trois volumes éphémères, détruits avec lui : `vault/`, la copie de travail de la conversation ; `code/`, les clones des repositories liés ; `git/`, le répertoire git du clone de la conversation. » Sur EKS, un troisième conteneur, de sortie, s'y ajoute, sans aucun de ces volumes.
- `adr-028`, « Le réseau du pod » : « Ni MongoDB, ni l'API de Kubernetes, ni le service de métadonnées du nœud (bloqué par la politique de sortie et `hop limit` à 1), ni un autre pod de session. » Tient pour l'agent et ses processus, par leur confinement Landlock et seccomp ; un autre pod de session exige en plus ses preuves.
- `adr-028`, « Le réseau du pod » : « Les deux conteneurs ne partagent ni système de fichiers d'image, ni variables d'environnement, ni espace de processus (`shareProcessNamespace` désactivé). » Les trois conteneurs, de même.

## Pourquoi

[déclaré] Le product owner d'agf-studio, le 2026-11-24 : l'équipe n'aura pas plus de droits dans `agf` qu'aujourd'hui, et la plateforme ne posera pas les politiques d'agf-studio ; il a retenu le confinement dans le pod, la garde dans le code, les deux listes de sortie dans agf-iac-flux-apps sans tunnel au départ, et l'essai SP-1 avec un port du CLI sans preuve et un compte d'essai ; un lanceur séparé est reporté.

[observé] Le 2026-11-24, sur `eks-nprd-dev` (Kubernetes v1.37.1-eks) : toutes les Kustomizations de `agf` tournent sous le compte de service `admin`, lié au Role `admin` que génère une ClusterPolicy de la plateforme (`auto-ns-role-admin` ; le RoleBinding vient d'`auto-ns-rolebinding-admin`). `kubectl auth can-i --as=system:serviceaccount:agf:admin` répond non pour les NetworkPolicy (`networking.k8s.io`, Calico, `ApplicationNetworkPolicy` d'AWS), pour toute Policy Kyverno, et pour `bind` et `escalate` ; un essai à blanc d'un Role qui accorde les NetworkPolicy est refusé (« forbidden »). Il répond oui pour chaque verbe du compte du back end, et l'essai à blanc du compte, du Role et d'un RoleBinding sous `admin` est admis. [document] La plateforme pose elle-même les NetworkPolicy du namespace (README d'agf-iac-flux-cluster, `auto-ns-networkpolicy-*`).

[observé] Essais à blanc côté serveur, à l'admission du Job, le 2026-11-24 : refusés `hostPath`, `hostNetwork`, le privilège et l'escalade, `runAsUser: 0`, l'absence de `drop: ALL` ou de seccomp, l'absence de ressources ; admis un Job sous `admin` avec son jeton monté, un Job sous `temporal-workers`, un secret `kubernetes.io/service-account-token` annoté pour `admin`. Les refus au niveau du pod (contrôleur, `application_code`, signature) sont ceux du 2026-11-19 (adr-032). Le webhook s'appelle `validate.kyverno.svc-ignore` : il laisse sans doute passer quand Kyverno est indisponible `[hypothèse]` ; sa configuration n'est pas lisible.

[observé] Sonde réseau du 2026-11-24, Job de `agf` sans jeton : tout s'ouvre, le service de métadonnées, l'API de Kubernetes (401 sans jeton), les services du namespace, GitHub, `gist.github.com`, PyPI, npm, S3 ; seuls `example.org` et `pastebin.com` n'achèvent pas la poignée de main TLS, d'où un filtre de l'entreprise par nom, en amont du cluster, qui ne réserve pas la sortie `[hypothèse]`. Appelé sans identité, `temporal-frontend:7233` liste ses namespaces et les workflows de `cyber` ; `temporal-web`, le broker de jetons et fyl-backend répondent 401. Sans confinement, un agent piloterait Temporal.

[observé] Sonde de confinement du 2026-11-24, Job de `agf` sous l'uid 10001, sans capacité, `NoNewPrivs` à 1, seccomp `RuntimeDefault`, sur un nœud Bottlerocket (noyau 6.18.56, x86_64) : Landlock répond l'ABI 7 ; sous une règle Landlock qui ne permet de se connecter qu'à un port, ce port s'ouvre et Temporal, le service de métadonnées, l'API de Kubernetes, GitHub et fyl-backend répondent `EACCES`, depuis un processus petit-enfant aussi, mais la résolution DNS par UDP passe ; sous un filtre seccomp posé par le processus qui refuse les sockets IP, plus aucune connexion ni résolution. [document] Les règles réseau de Landlock couvrent TCP depuis l'ABI 4 et UDP depuis l'ABI 10 seulement ; la restriction s'hérite et ne se lève pas ; la portée des signaux vient de l'ABI 6 (docs.kernel.org, « Landlock: unprivileged access control », lu le 2026-11-24). Un processus sans privilège pose un filtre seccomp après `PR_SET_NO_NEW_PRIVS`, ses enfants en héritent, et un filtre ne lit pas les arguments pointés (docs.kernel.org, « Seccomp BPF », lu le 2026-11-24) : il peut refuser une famille ou un type de socket, pas une adresse. [document] Copilot CLI 1.0.102 lit `HTTPS_PROXY` (adr-032).

Landlock filtre par port, pas par adresse : d'où un seul port de connexion, celui du proxy du pod, qui filtre par nom, et des tunnels fixes pour ce qui n'est pas HTTPS. `iptables` demanderait `CAP_NET_ADMIN` et un espace réseau propre `CAP_SYS_ADMIN`, que l'admission refuse.

Alternatives écartées : demander des droits de plus ou que la plateforme pose nos politiques (refusés, [déclaré]) ; un proxy du namespace sans confinement, que tout processus contourne ; ouvrir des ports à Landlock plutôt que des tunnels, qui ouvriraient ce port partout ; le proxy dans l'auxiliaire, qui tient les jetons GitLab ; laisser au shell de l'agent le réseau ouvert ; un lanceur séparé qui seul crée les Jobs, reporté avec un namespace propre aux sessions ; renoncer à EKS pour le POC.

## Depuis

2026-11-24

## Décidé par

Product owner d'agf-studio (choix du 2026-11-24) ; texte rédigé par l'Architect.

## Portée de l'exception

Écart à adr-032 sur deux points seulement : la garde des Jobs et des secrets du back end est dans son code et non dans une Policy Kyverno posée par Flux ; l'entrée des pods de session n'est bornée par aucune NetworkPolicy, seulement par les preuves de chaque port. Écart au principe du moindre privilège (`ck:7-securite#7-1-architecture-reseau/principe-du-moindre-privilege@49c6674`) : les droits du compte de service du back end sont les seuls nécessaires, mais Kubernetes lui laisse lancer un Job sous un autre compte de service du namespace. La sortie de l'agent n'est pas une exception : le confinement tient la règle d'adr-028 et req-031 par d'autres moyens. Lu avec adr-025, adr-028, adr-030 et adr-032, req-031 et ftr-015 (runtime isolé et durable). Seul le profil partagé sur EKS, namespace `agf`, pour le POC, est concerné ; le profil du poste ne change pas. Rien de cet adr n'autorise d'ouvrir le profil partagé au-delà du POC.

## Risque et parades

- **Back end compromis.** Il peut lancer un Job sous `admin` ou se faire un jeton `admin`, et tenir le namespace, secrets des autres applications compris : les droits d'une personne d'AGF, mais d'un composant exposé par l'ingress et qui lit des journaux que l'agent écrit. Parades : la garde des gabarits et ses tests, aucune entrée libre dans une spécification, le compte du back end sans droit sur les rôles ni `pods/exec`. Aucune détection n'est prévue pour le POC.
- **Agent hostile dans un pod de session.** Il ne joint que les noms de la liste de sortie, et par eux GitHub sous le jeton de son utilisateur, qu'il tient déjà : il peut y écrire ce que ce jeton permet, comme sous adr-032. Il ne joint ni le namespace, ni le nœud, ni l'API de Kubernetes, ni les autres conteneurs du pod, ni le DNS. Son port de connexion vers un autre hôte qui écouterait sur le port du proxy reste ouvert.
- **Contrôle compromis par le contenu du vault** (`architecture#d128`) : sans réseau, sans secret ni droit.
- **Pods du namespace vers un pod de session.** Ils joignent ses ports, chacun gardé par sa preuve ; ils peuvent les saturer avant toute preuve et faire présumer le pod perdu (adr-030) : un risque de disponibilité, non de données. Un ticket ne circule que dans le secret du Job de contrôle, qu'aucun pod sans droit ne lit.
- **Nœud sans Landlock ABI 4.** Le pod de session et le contrôle refusent de démarrer : un risque de disponibilité, jamais un pod non confiné.
- **Temporal sans authentification**, joignable par tout autre pod de `agf` : hors d'agf-studio, porté à la connaissance de l'équipe qui l'exploite.

Revue avant la date ci-dessous, trois mois après la décision `[hypothèse]` (proposée par l'Architect), ou avant toute ouverture du profil partagé au-delà du POC, ou avant de laisser un espace ouvrir lui-même une destination de sortie, ce qui vient en premier : un namespace propre aux sessions, avec ses politiques, et un lanceur séparé sont à demander à ce moment-là.

## À revoir avant le

2027-02-24
