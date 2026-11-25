---
id: adr-034
type: adr
title: "Exception pour api.github.com : admis pour le CLI, restreint à quatre GET sans corps par un proxy du pod qui le déchiffre"
status: accepted
template_version: 1
kind: exception
supersedes: null
accepted_on: 2026-11-25
decided_by: Product owner d'agf-studio
review_before: 2027-02-24
---

# adr-034 · Exception pour api.github.com : admis pour le CLI, restreint à quatre GET sans corps par un proxy du pod qui le déchiffre

## Porte sur

agf-studio-back (point d'entrée `egress` à écrire, ConfigMap de sortie, `SessionConfigFactory`, image de session et sa variable `SSL_CERT_FILE`) ; profil partagé sur EKS, namespace `agf` ; cap-super-agent, req-031 ; adr-033, adr-028, adr-032 ; SP-1

## Empêche

Un pod de session qui ne démarre pas parce que le CLI ne valide pas son jeton sans `api.github.com`. Deux unités qui ouvrent `api.github.com` l'une en tunnel opaque, l'autre avec des chemins différents : un agent qui lit ou écrit sur github.com avec le jeton de l'utilisateur. Une autorité de déchiffrement dont la clé sort du conteneur de sortie ou que l'agent peut utiliser. Un serveur MCP intégré du CLI qui ouvre à l'agent la lecture de GitHub par le nom de Copilot, hors de tout filtre.

## Règle

**Nom admis.** `api.github.com` s'ajoute à la liste du CLI du proxy de sortie du pod, pour ce seul nom ; aucun autre nom de GitHub (`github.com`, `gist.github.com`, `raw.githubusercontent.com`) n'est admis, et `copilot-proxy.githubusercontent.com` et `telemetry.business.githubcopilot.com` n'y sont pas requis (sonde SP-1 du 2026-11-25, passes D et F).

**Contrat du proxy.** La ConfigMap de sortie (adr-033) déclare ce nom comme entrée à inspecter, `inspect: {host, calls: [{method, path, query_keys}]}`, dans une version de schéma nouvelle ; les appels admis sont lus de cette entrée, jamais codés en dur dans `egress`. Une entrée `inspect` interdit tout tunnel `CONNECT` opaque vers ce nom. L'inspection ne vaut que pour le port du CLI ; le proxy de l'auxiliaire ne reçoit pas ce nom. La liste du CLI est écrite nom par nom ; `copilot-proxy.githubusercontent.com` et `telemetry.business.githubcopilot.com` n'y sont pas requis (sonde, passes D et F) et sont retirés, sauf décision contraire.

**Déchiffrement, pour ce seul nom.** Le proxy déchiffre le TLS de `api.github.com` et ne fait que cela : tout autre nom reste un tunnel `CONNECT` sans déchiffrement (adr-033). L'autorité est créée dans le pod à chaque création, avec une contrainte de nom limitée à `DNS:api.github.com`, une durée courte et un seul certificat feuille ; sa clé et celle de la feuille ne sont que dans le conteneur de sortie, jamais dans un volume, un secret, un autre conteneur ni un journal. Le CLI lui fait confiance par `SSL_CERT_FILE`, variable fixe des gabarits, qui désigne un fichier de confiance = racines de l'image de session + certificat de l'autorité (jamais l'autorité seule, qui couperait les tunnels opaques vers Copilot). Le certificat (sans clé) est déposé par le conteneur de sortie dans un `emptyDir` en lecture seule pour le domaine de l'agent, avant le démarrage du CLI. Ni l'auxiliaire ni le contrôle ne le reçoivent ; les processus que lance le CLI en héritent la confiance, sans effet tant que la clé reste dans le conteneur de sortie. Le proxy renvoie chaque requête admise en TLS vérifié vers GitHub.

**Appels admis.** Seuls ces quatre `GET`, sans corps, sont transmis ; tout autre chemin, méthode ou corps est refusé (403) et journalisé :

- `/copilot_internal/user`, sans clé de requête ;
- `/copilot_internal/managed_settings`, seul chemin admis avec une requête : exactement les clés `client_id`, `client_version` et `copilot_runtime_version`, chacune une fois, valeurs d'un jeu de caractères et d'une longueur bornés ;
- `/copilot_internal/team_customizations`, sans clé de requête ;
- `/copilot/mcp_registry`, sans clé de requête.

La requête est HTTP/1.1 en forme d'origine ; le proxy refuse tout `Transfer-Encoding`, tout `Content-Length` autre que 0 ou répété, tout CR ou LF isolé, et reconstruit la requête à partir d'une liste blanche d'en-têtes avec `Host` forcé à `api.github.com` (l'`Authorization` du CLI est transmis tel quel, jamais journalisé). Une requête par connexion ; une redirection n'est pas suivie.

Chaque décision du proxy est journalisée (méthode, chemin, noms des clés de requête, taille du corps, verdict), jamais une valeur de requête ni un en-tête, y compris dans les traces d'erreur.

**Serveurs MCP intégrés.** `SessionConfigFactory` désactive les serveurs MCP intégrés du CLI par l'option `--disable-builtin-mcps` du CLI (documentée : elle couvre `github-mcp-server`, mais pas les serveurs fournis par des plugins, qu'aucun plugin ne doit donc ajouter) ; sans cela, le serveur GitHub intégré offre 18 outils de lecture par le tunnel de Copilot, que ni la liste de noms ni ce filtre ne bornent (sonde, S3).

**Revue à chaque version du CLI.** La liste des appels est revue à chaque changement de version épinglée du CLI : la sonde est rejouée (passes C, D et G, dont la confiance par `SSL_CERT_FILE`) avant l'épinglage, et un appel nouveau est une nouvelle décision, jamais un ajout silencieux. Version sondée : 1.0.102, points `business`.

**Preuves de l'essai SP-1** (elles complètent le préalable 3 d'adr-033, dont « `api.github.com` refusé depuis le shell de l'agent » devient : refusé, sauf les quatre appels) : le tour du super agent aboutit ; tout autre chemin, méthode ou corps vers `api.github.com`, et un cas de requête malformée (double `Content-Length`, `Transfer-Encoding`, LF isolé), sont refusés ; la liste d'outils offerte à l'agent ne comporte aucun outil GitHub ; un jeton factice injecté est absent de tous les journaux du proxy.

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

- **Proxy de sortie compromis par l'agent.** Il voit en clair le jeton GitHub de l'utilisateur sur `api.github.com`, que le CLI tient déjà, comme l'agent sous adr-033. Parades : le conteneur de sortie est confiné (Landlock, seccomp) et ne joint que 443, 53 et les tunnels ; la clé de l'autorité n'y est lisible que de lui.
- **Autorité du pod utilisée par l'agent.** Il ne lit pas sa clé ; il ne tient que le certificat racine par `SSL_CERT_FILE`, qui ne vaut que pour le CLI du pod et ne signe rien.
- **Appel nouveau du CLI à une montée de version.** Refusé et journalisé, sans effet sur le tour tant qu'il n'est pas nécessaire ; la sonde est rejouée avant l'épinglage.
- **Lecture de GitHub par un outil intégré.** Close par la désactivation des serveurs MCP intégrés, non prouvée : les outils MCP n'ont pas été exercés par la sonde ; à prouver à l'essai SP-1 par la liste d'outils offerte à l'agent.
- **Points `enterprise`.** La sonde n'a joué que des points `business` (S5) ; un compte Enterprise peut appeler d'autres noms, ce qui rejoue la sonde et adr-033, jamais une ouverture silencieuse.
- **Jeton d'essai du product owner.** Un jeton de personne dans un pod d'essai : à grain fin, Copilot Requests seul, révoqué après.

## À revoir avant le

2027-02-24
