---
id: adr-034
type: adr
title: "Exception pour api.github.com : admis pour le CLI, restreint à quatre GET sans corps par un proxy du pod qui le déchiffre"
status: proposed
template_version: 1
kind: exception
supersedes: null
---

# adr-034 · Exception pour api.github.com : admis pour le CLI, restreint à quatre GET sans corps par un proxy du pod qui le déchiffre

## Porte sur

agf-studio-back (point d'entrée `egress` à écrire, ConfigMap de sortie, `SessionConfigFactory`, image de session et sa variable `SSL_CERT_FILE`) ; profil partagé sur EKS, namespace `agf` ; cap-super-agent, req-031 ; adr-033, adr-028, adr-032 ; SP-1

## Empêche

Un pod de session qui ne démarre pas parce que le CLI ne valide pas son jeton sans `api.github.com`. Deux unités qui ouvrent `api.github.com` l'une en tunnel opaque, l'autre avec des chemins différents : un agent qui lit ou écrit sur github.com avec le jeton de l'utilisateur. Une autorité de déchiffrement dont la clé sort du conteneur de sortie ou que l'agent peut utiliser. Un serveur MCP intégré du CLI qui ouvre à l'agent la lecture de GitHub par le nom de Copilot, hors de tout filtre.

## Règle

**Nom admis.** `api.github.com` s'ajoute à la liste du CLI du proxy de sortie du pod, pour ce seul nom ; aucun autre nom de GitHub (`github.com`, `gist.github.com`, `raw.githubusercontent.com`) n'est admis, et `copilot-proxy.githubusercontent.com` et `telemetry.business.githubcopilot.com` n'y sont pas requis (sonde SP-1 du 2026-11-25, passes D et F).

**Déchiffrement, pour ce seul nom.** Le proxy déchiffre le TLS de `api.github.com` et ne fait que cela : tout autre nom reste un tunnel `CONNECT` sans déchiffrement (adr-033). L'autorité est créée dans le pod à chaque création ; sa clé et celles des certificats qu'elle signe ne sont que dans le conteneur de sortie, jamais dans un volume, un secret, un autre conteneur ni un journal. Le CLI lui fait confiance par `SSL_CERT_FILE`, donné au seul conteneur du CLI ; ni l'auxiliaire ni le contrôle ne la reçoivent. Le proxy renvoie chaque requête admise en TLS vérifié vers GitHub.

**Appels admis.** Seuls ces quatre `GET`, sans corps, sont transmis ; tout autre chemin, méthode ou corps est refusé (403) et journalisé :

- `/copilot_internal/user`, sans clé de requête ;
- `/copilot_internal/managed_settings`, seul chemin admis avec une requête (`client_id`, `client_version`, `copilot_runtime_version`) ;
- `/copilot_internal/team_customizations`, sans clé de requête ;
- `/copilot/mcp_registry`, sans clé de requête.

Chaque décision du proxy est journalisée (méthode, chemin, noms des clés de requête, taille du corps, verdict), jamais une valeur de requête ni un en-tête d'autorisation.

**Serveurs MCP intégrés.** `SessionConfigFactory` désactive les serveurs MCP intégrés du CLI dans la configuration de session (option `--disable-builtin-mcps` ou son équivalent du SDK) ; sans cela, le serveur GitHub intégré offre 18 outils de lecture par le tunnel de Copilot, que ni la liste de noms ni ce filtre ne bornent (sonde, S3).

**Revue à chaque version du CLI.** La liste des appels est revue à chaque changement de version épinglée du CLI : la sonde est rejouée (passes D et G) avant l'épinglage, et un appel nouveau est une nouvelle décision, jamais un ajout silencieux. Version sondée : 1.0.102.

**Essai SP-1.** L'essai SP-1 sur EKS se fait avec le jeton du product owner, à grain fin, avec la seule permission Copilot Requests, révoqué à la fin de l'essai.

## Pourquoi

[observé] Le CLI valide son jeton par `GET https://api.github.com/copilot_internal/user` avant tout tour et refuse de démarrer sans ce nom (passe A, 47 demandes refusées) ; c'est la condition d'arrêt d'adr-033. Avec `api.github.com` déchiffré et limité à quatre `GET`, un tour réel du super agent aboutit (passe G : lecture, commande `agf-method`, écriture). Seul `user` est nécessaire au tour ; `managed_settings`, `team_customizations` et `mcp_registry` sont admis (choix du product owner du 2026-11-25 [déclaré]) pour que les réglages et personnalisations de l'organisation s'appliquent, leur sens étant déduit de leur nom `[hypothèse]`. L'appel de recherche de mise à jour (`/repos/github/copilot-cli/releases`) reste refusé sans effet.

Alternatives écartées : un tunnel opaque vers `api.github.com` (ouvre toute l'API de GitHub avec le jeton de l'utilisateur) ; renoncer au profil partagé ; une autorité d'entreprise ou donnée par le cluster (la clé sortirait du pod).

Conséquences : le conteneur de sortie voit en clair les requêtes du CLI à `api.github.com`, dont le jeton GitHub de l'utilisateur ; il est déjà le plus surveillé du pod et ne parle qu'à GitHub, et c'est le prix du filtre par appel. Le client HTTP du CLI n'accepte que `http/1.1` en ALPN. Sur le poste, Netskope déchiffre déjà le TLS : propre à la sonde, sans effet sur EKS, où les certificats publics de GitHub sont vus sans intermédiaire (adr-032).

## Depuis

2026-11-25

## Décidé par

Product owner d'agf-studio (choix du 2026-11-25) ; texte rédigé par l'Architect.

## Portée de l'exception

Écart à adr-033, « Le proxy de sortie n'accepte que des tunnels `CONNECT` sur 443, sans déchiffrer le TLS », et à sa liste du CLI (« aucun autre nom de GitHub, ni `github.com`, ni `api.github.com` ») : pour le seul nom `api.github.com`, le proxy déchiffre et filtre par appel ; adr-033 s'applique inchangé pour tout autre nom. Écart aussi à sa condition d'arrêt (« si le CLI exige `api.github.com`, de même ») et à « sans jeton d'un utilisateur » pour le seul essai SP-1, qui se fait avec le jeton du product owner (à grain fin, Copilot Requests seul, révoqué après). Lu avec adr-028, adr-032 et req-031. Seul le profil partagé sur EKS pour le POC est concerné.

## Risque et parades

- **Proxy de sortie compromis par l'agent.** Il voit en clair le jeton GitHub de l'utilisateur sur `api.github.com`, que le CLI tient déjà (`architecture#d40`). Parades : le conteneur de sortie est confiné (Landlock, seccomp) et ne joint que 443, 53 et les tunnels ; la clé de l'autorité n'y est lisible que de lui.
- **Autorité du pod utilisée par l'agent.** Il ne lit pas sa clé ; il ne tient que le certificat racine par `SSL_CERT_FILE`, qui ne vaut que pour le CLI du pod et ne signe rien.
- **Appel nouveau du CLI à une montée de version.** Refusé et journalisé, sans effet sur le tour tant qu'il n'est pas nécessaire ; la sonde est rejouée avant l'épinglage.
- **Lecture de GitHub par un outil intégré.** Close par la désactivation des serveurs MCP intégrés ; à vérifier à l'essai SP-1 par la liste d'outils offerte à l'agent.
- **Jeton d'essai du product owner.** Un jeton de personne dans un pod d'essai : à grain fin, Copilot Requests seul, révoqué après.

## À revoir avant le

2027-02-24
