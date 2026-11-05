# Contrats de réalisation du runtime isolé et durable

État : proposition de réalisation pour ftr-015, depuis adr-018, adr-019, adr-024 et adr-025 acceptées [document] ; les formes de données et noms de ports ci-dessous sont des hypothèses de conception à relire, pas de nouvelles décisions acceptées.

## Frontières et invariants

Le service de conversation est l'unique écrivain de l'agrégat conversation et de `space-locks`. Il dépend de ports, jamais du système de fichiers d'une session. Le service espace et son CAS restent ceux de sty-089 ; les deux agrégats ne se réécrivent pas l'un l'autre. Le contrat partagé de chiffrement et d'espace est `product-knowledge/architecture/documents/persistence-espaces-et-secrets.md` : un seul SecretCipherPort et une seule forme de chiffré, consommés par les deux services.

Le runtime existant reste explicitement éphémère tant que toute la matrice d'activation ci-dessous n'est pas satisfaite. Aucun enabler n'active seul le profil complet, ne modifie le workflow local existant, ni ne fait passer une simulation pour la preuve de la nouvelle architecture. Le backend actuel monte un worktree et pilote git lui-même [observé] (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/agent/DockerContainerEngine.java`, `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/local/LocalEvolutionWorkflow.java`).

## Protocole de l'auxiliaire

La nouvelle interface `git-auxiliary` est décrite dans `product-delivery/features/ftr-015-executer-les-conversations-dans-un-runtime-isole-et/contracts/git-auxiliary.yaml`. Elle fixe les octets signés, l'identité du pod, les deux compteurs, la corrélation des réponses et la clôture. Ce sont les mêmes octets sous Docker et EKS ; seule l'allocation du runtime change.

sty-090 réalise l'enveloppe, son authentification et sa barrière de clôture ; sty-091 réalise le chiffrement partagé et sty-089 le stockage de l'espace [observé]. Ces fondations sont livrées, pas leurs consommateurs runtime. La version 1.1 proposée de `git-auxiliary.yaml` fixe maintenant les payloads fermés et résultats métier dans `x-operation-contracts`. Un handler absent refuse, il ne renvoie pas de succès vide. `status` rend l'état d'une intention par son identifiant, sans réexécuter sa mutation.

Les exemples et tests utilisent des clés fictives. Aucun corps brut, signature, token ou contexte chiffré n'est loggé. Les limites de taille et délais sont configurables et bornés ; des valeurs de fixture ne deviennent pas silencieusement des engagements produit.

## Persistance de la conversation et des verrous

Le stockage atomique accepte `createIfAbsent(id, initial)` et `compareAndSet(id, expectedRevision, replacement)` ; un conflit retourne le document courant ou un conflit typé, jamais une écriture de remplacement aveugle. Le service de conversation réserve une génération ou un numéro de commande par CAS durable avant de joindre l'auxiliaire. Une réponse MongoDB incertaine impose une relecture de l'intention avant toute émission ; une indisponibilité n'autorise aucun repli en mémoire dans le profil complet.

Un document conversation porte au minimum :

| Groupe | Données persistées et contraintes |
|---|---|
| Identité | identifiant immuable, trigramme, utilisateur pseudonymisé, branche calculée une fois, révision CAS ; aucun artefact du vault |
| Runtime | références de ressources appartenant à l'instance, génération, plus haut numéro émis, secret du pod chiffré, empreintes HMAC des jetons remis, état de reprise |
| Messages | identifiant stable, contenu masqué puis chiffré, séquence d'événement, résultat terminal ; ni token GitHub ni token GitLab en clair |
| Approbations | requestId, empreinte du contenu de la requête, reviewId, parent/arbre/SHA exacts, état approved/pending-push/pushed/perdue, dernier push prouvé |
| Fusion | requestId, empreinte, têtes attendues, phase, SHA résultants, table ancien SHA vers nouveau SHA, main vu lors d'une attente utilisateur, cause masquée |
| Verrou de conversation | propriétaire, échéance, jeton de clôture croissant ; une expiration seule n'autorise jamais la reprise |

`space-locks` porte un document par trigramme : propriétaire de l'opération, échéance, jeton de clôture, révision CAS. Le verrou couvre seulement les étapes machine. Une attente utilisateur le libère ; une fusion `unknown` garde l'espace indisponible aux autres fusions jusqu'à la preuve du remote. L'échéance et le battement ne remplacent jamais la clôture de l'ancien propriétaire. Les intentions et résultats sont durables avant la réponse au navigateur.

Le chiffrement lie chaque message à son identifiant de conversation et son identifiant de message ; le secret du pod à la conversation et son usage. Les AAD exactes suivent le document partagé, sans variante propre au runtime. Un échange de chiffrés entre messages, espaces ou usages échoue sans sortie en clair ni remplacement par une valeur vide. La génération peut changer sans changement de l'identifiant de conversation : elle n'est pas ajoutée implicitement à l'AAD.

## Cycle Docker et reprise

1. Réserver dans MongoDB la génération et l'intention d'allocation. Créer uniquement des ressources portant l'instance, la conversation et la génération de création. Limiter le nombre de pods. Le backend est le seul détenteur de la socket Docker.
2. Créer le réseau privé à la conversation et les volumes nommés `vault`, `code`, `git`, `check`. L'auxiliaire reçoit les quatre, le CLI seulement `vault` en écriture et `code` en lecture. Le backend ne monte aucun de ces volumes.
3. Lancer l'auxiliaire, puis le CLI dans son espace réseau. Secrets par un unique attach initial sans TTY ; aucun secret dans configuration, labels, arguments, volume ou image. Aucun port de session publié, aucun redémarrage automatique, aucune socket ou privilège dans une session.
4. L'auxiliaire clone avec les seuls tokens dédiés. Le CLI ne voit ni `.git` effectif ni token GitLab. Le backend attend la preuve d'ouverture avant de servir le workflow. Une allocation partielle est nettoyée seulement pour les ressources possédées ; elle ne crée aucune conversation annoncée prête.
5. Au redémarrage du backend, arrêter chaque CLI possédé avant tout nouvel ordre. Clôturer les auxiliaires vivants à une génération persistée supérieure. Si l'auxiliaire doit redémarrer, garder ses volumes, démarrer en mode reprise puis clôturer avant tout autre ordre.
6. Pousser d'abord les approbations en attente avec garde du dernier SHA prouvé ; puis le travail non approuvé sur la ref `agf-studio/conv-{id}/draft`, de parent la tête prouvée. Prouver les résultats sur le remote avant destruction. Une impossibilité est annoncée `perdue` ou `unknown` selon la preuve disponible ; elle n'est pas convertie en succès.
7. Supprimer le pod, ses volumes et son réseau après sauvegarde prouvée ; reprendre ensuite par un nouveau pod et `resume`. Un jeton GitLab changé suit la même séquence ; le CLI ne reste jamais attaché à l'ancien espace réseau d'un auxiliaire relancé.

Si aucune approbation n'a encore créé la branche distante, la première suspension réserve un `push` de la tête initiale existante avec `expectedRemote: null`. Il ne crée aucun commit et ne prend aucun changement non approuvé. Sa preuve distante précède `save-wip`, dont le parent est cette tête ; une branche inattendue ou un push inconnu impose réconciliation avant toute destruction. sty-104 vérifie ce parcours puis sa reprise, sans attribuer une approbation à la publication de la seule tête initiale.

Le contrôle avant fusion utilise deux arbres extraits de `git`, pas de `vault`. Sur Docker, le backend lance le conteneur de contrôle éphémère de l'image auxiliaire, sous un autre uid non root, sans réseau, secret ni stdin et avec le seul volume `check` en lecture seule. Les résultats portent les SHA et la version de méthode ; une version différente, un délai dépassé ou un résultat non authentifiable ne vaut pas contrôle réussi. La comparaison est req-101 et adr-024. La solution du contrôle sur EKS reste architecture#q43 et appartient à la mise en service partagée, pas à une fausse preuve locale.

## Exécution des opérations métier

La table `x-operation-contracts` est normative pour le routage des payloads et résultats ; la validation générique de l'enveloppe ne suffit pas. Les détails ci-dessous sont des hypothèses de réalisation à confirmer par la revue indépendante [hypothèse], dans les frontières déjà acceptées d'adr-024/025.

| Intention | Séquence et preuve qui autorisent la suite |
|---|---|
| Ouvrir | Le service réserve ID, branche, génération, secret chiffré et allocation avant tout conteneur. `open` clone dans les seuls volumes du pod, crée la branche locale depuis main et refuse si la branche distante existe ; les clones de code sont superficiels et figés. Le résultat donne les vrais SHA et versions ; le CLI ne démarre qu'ensuite. |
| Reprendre | Le service arrête/clôt l'ancien runtime et réserve le nouveau. `resume` exige la branche distante et sa tête attendue ; la ref `draft` n'est restaurée en modifications non approuvées que si son parent égale cette tête. Une branche absente est une perte explicite, pas une nouvelle conversation vide. |
| Appliquer du travail | Aucun ordre arbitraire `apply` ni commande shell n'est exposé. Le CLI écrit uniquement sa copie de travail par le harnais existant. À la fin d'un tour, ses écritures sont arrêtées et le résultat terminal chiffré est persisté avant libération du verrou. |
| Lire et revoir | `read` lit le contenu suivi au HEAD demandé, sans accès au répertoire git réel ni traversée de symlink. `review` construit le diff entier et un manifeste après détection des secrets. Le backend conserve l'identité de revue liée à HEAD, arbre, empreinte de copie, main et génération. Les réponses trop grandes ou secrètes sont refusées, jamais tronquées puis présentées comme approuvables. |
| Approuver | Sous verrou de conversation et CLI arrêté, le service persiste identité/date/message immuables et l'intention. `approve` revalide l'ensemble puis crée exactement le parent et l'arbre relus. Une mutation depuis la revue refuse sans commit. Le backend écrit `pending-push`, ordonne immédiatement `push`, puis ne passe `pushed` qu'après preuve distante égale au commit. |
| Préparer OK | L'intention publique conserve les têtes initialement acceptées. Le service prend le verrou d'espace seulement pour la machine, exige copie propre et aucun pending-push, puis fetch/rebase sur main. Si main a changé avant l'appel, la réponse `remote-advanced` ne lance pas un rebase sur une tête implicite : nouvelle tentative persistée avec la tête observée. Trois tentatives au plus, puis blocage explicite. |
| Résoudre | Un rebase interrompu reste en place. Le service relâche le verrou d'espace, l'agent propose et l'utilisateur voit les versions et la résolution complète. `review(kind=resolution)` puis `resolve` revalident l'arbre exact avant `rebase --continue`. Chaque nouvel arrêt demande une nouvelle revue. Après tête rebasée obtenue, `push` avec garde du dernier SHA prouvé précède la suite. |
| Confirmer | Si main a avancé depuis la base approuvée, `review(kind=integration)` rend la somme exacte contre ce main. Le service persiste l'accord de l'utilisateur et son identité sur cette revue, verrou d'espace relâché. À la réponse, il reprend le verrou et recompare main ; un changement invalide cet accord et repart de la première étape. Une revue integration ne crée jamais un commit. |
| Contrôler | `check(action=prepare)` extrait les objets immuables dans `check/<checkId>/{candidate,main}` et retourne les deux SHA/version/exclusions liés à checkId. Le backend, seul détenteur du moteur, lance le helper de contrôle avec ce seul volume en lecture seule, UID distinct, réseau coupé, sans secret ni stdin. Il collecte les sorties complètes et bornées des deux contrôles, puis signe `check(action=complete)` avec les résultats. L'auxiliaire les lie à prepare et produit le certificat ; aucune route inverse de l'auxiliaire vers le backend, aucun socket Docker dans l'auxiliaire. |
| Publier | `merge` exige tête de branche poussée, contrôle non bloquant sur les mêmes arbres, version et exclusions, et accord integration quand nécessaire. Il vérifie l'ascendance avant avance rapide et pousse main avec garde explicite. Le remote lu égal au résultat, ou une tête dont le résultat est un ancêtre prouvé, atteste la publication. Le service avance ensuite son clone de lecture jusqu'à une tête contenant ce résultat, puis seulement persiste/annonce fusionnee. |
| Récupérer | Les étapes sont `fence`, `status`, lecture des refs distantes, puis uniquement la phase manquante. Un résultat inconnu interdit les autres fusions de l'espace. Aucun retry de transport ne relance une mutation. Après arrêt de l'auxiliaire, ses volumes sont repris sans clone ; les pending-push partent d'abord, puis `save-wip`, puis destruction et futur resume. |
| Rafraîchir | Ce n'est pas une commande de session. sty-094 réalise la relecture du clone backend par SpaceRepositoryGitPort, sous son verrou local propre, en périodique et après publication. Elle ne monte aucun volume de session. |
| Clore | Après publication prouvée et clone de lecture avancé, ou abandon explicitement confirmé sur la révision courante, le backend persiste une intention puis commande `close`. L'auxiliaire supprime seulement les deux refs de cette conversation, sous gardes SHA et avec journal de chaque effet. `unknown` interdit destruction prétendument achevée ; une ref recréée ou avancée n'est jamais supprimée au retry. Une publication prouvée reste publiée avec nettoyage en attente. Inactivité et rétention de pod ne sont pas un abandon. |

### Identité des intentions et fenêtre de panne

Une requête publique porte un `requestId` et une empreinte de contenu immuables dans MongoDB. Une fusion traverse plusieurs commandes : chaque phase/tentative a son UUID enfant distinct, réservé et persisté avant envoi avec son payload immuable. Le `requestId` de l'enveloppe auxiliaire est cet UUID enfant, pas l'identifiant public réutilisé avec des payloads différents. Même UUID enfant et même contenu rendent le même résultat ; tout autre contenu/opération est `request-conflict`. La séquence HMAC est toujours nouvelle et persistée avant chaque nouvel envoi, même pour interroger ou répéter une intention déjà connue.

Les textes nécessaires à reconstruire le payload (message de commit ou texte utilisateur) restent des données de conversation chiffrées : l'intention pointe leur identifiant stable et ne recopie pas leur clair dans un champ technique. Un enregistrement privé de message de l'intention a un messageId distinct des messages affichés et utilise la forme de contexte message de sty-091 ; il n'est pas émis comme un faux message de conversation. L'identité et la date exactes de commit sont réservées une fois avec l'intention, sans relecture changeante d'une configuration lors d'un rejeu.

L'auxiliaire conserve dans son répertoire git privé un journal atomique d'intentions/résultats : UUID, empreinte, phase et SHA, sans token, texte de message ni diff. Ce journal est une preuve locale de l'effet, pas un second écrivain de l'agrégat conversation. Une intention est synchronisée sur disque avant son effet et le résultat après. Les commits de reprise utilisent les mêmes identité, date UTC à la seconde, parent, arbre et message persistés par le service : l'arrêt après commit mais avant réponse ne peut produire un nouveau commit au rejeu. Le journal s'il manque après une panne ne prouve jamais qu'un push n'a pas eu lieu ; les refs distantes et leur ascendance doivent être interrogées avant mutation. Si preuve impossible, l'état reste unknown ou perdue selon la présence des données, jamais réussi.

La révision de conversation masque les détails internes et lie au minimum branche/head/main incorporé/génération. L'approbation du navigateur ne peut choisir identité, exclusion de check, remote, branche, chemin système ou génération. Les handlers publics de la cible gardent les contrats de conversation et de relecture existants ; le backend traduit leurs identifiants vers les commandes internes, sans exposer celles-ci au front. La migration des handlers locaux se fait à l'activation finale ; les routes du profil éphémère ne changent pas de sémantique entre-temps.

### Absence de preuve et décisions métier

Une revue durable conserve seulement son identifiant, kind, HEAD/main/arbre, empreintes, génération et les références privées des objets Git nécessaires ; ces objets sont retenus contre le ramasse-miettes jusqu'à expiration explicite de la revue. Le diff et le manifeste sont reconstruits de ces objets immuables et leurs empreintes revérifiées ; jamais depuis la copie de travail courante. Les snapshots de résolution retiennent aussi les trois arbres de conflit. Le journal ne recopie ni texte de diff ni contenu de message. Si un objet manque ou une empreinte diffère, la revue devient indisponible/périmée sans remplacement silencieux et aucune approbation n'est possible. Une revue ne survit à la destruction de son pod que si ses objets sont prouvés dans les refs distantes conservées ; sinon sa disparition est explicite et une nouvelle revue est exigée. L'idempotence de la mutation approuvée s'appuie sur l'intention durable et les SHA, jamais sur une reconstruction depuis une nouvelle revue.

### API publique et migration du client

L'interface publique versionnée est `contracts/conversations-v2.json` de ftr-015. La v1 reste inchangée pour le profil éphémère : création avec branche explicite, commit sans push et mémoire du processus. La v2 porte les conversations durables ; son client ne retombe jamais sur v1 après un refus ou une panne. La découverte authentifiée annonce le profil et la version, et le client utilise cette famille pour la liste, le détail, les messages/événements, le contexte, la relecture, l'approbation, la fin et la fermeture. Aucun ordre auxiliaire ni chemin de conteneur n'est exposé au navigateur.

Cette frontière de version est nécessaire : un push automatique après commit et un abandon définitif ne sont pas compatibles avec les promesses actuelles de v1. Deux versions au plus restent actives, sans dépréciation de v1 dans cette feature (`ck:2-architecture#2-3-conception-d-api-rest/versioning@524fcbd`, relu). L'activation attend la migration complète du client et ses preuves ; aucun écran ne présente un résultat v1 comme une opération durable. Les autorisations et le jeton de lancement sont vérifiés avant toute lecture, reprise SSE, cache ou commande ; connexion allumée, l'absence du fournisseur de session/espace de ftr-007 ferme l'accès. Les tests locaux peuvent injecter une identité par le port accepté, jamais l'activer en production.

La fermeture utilisateur est distincte de la suspension/reprise du pod. Abandonner détruit les branches selon adr-024 après vérification de l'intention ; la v2 ne promet pas de reprendre une conversation abandonnée. req-053 encore proposed est réconcilié avec ces décisions plus récentes dans req-053#d3 ; ftr-014 garde la preuve partagée de ces parcours. Les anciennes décisions et contrats v1 restent l'historique du comportement éphémère.

Les refus techniques du protocole sty-090 gardent leur forme vide ; les handlers ajoutent `Failure` borné avec cause typée et résultat de mutation. Un stderr, une exception brute ou un contenu du vault n'est jamais une cause publique. `completed` signifie l'effet exact demandé, pas la fusion de la conversation : un commit approuvé est encore pending-push, un check prepared n'est pas un check réussi, et une publication prouvée attend encore le clone de lecture.

Un certificat de contrôle porte les deux SHA, la version et l'empreinte des exclusions. Sa sortie est calculée sur les deux vaults entiers ; un timeout, une sortie tronquée, un arbre ou une version différents empêchent le certificat. Les erreurs se comparent par `(rule,file,message)` sans numéro de ligne. Les erreurs déjà présentes et les règles exclues restent visibles ; req-101 remplace le comportement plus strict de req-036 seulement quand sa livraison est prouvée et sa transition normale active le remplacement. Aucune ADR acceptée ni requirement actif n'est réécrit pour effacer cet écart.

## Ordre de livraison

Le découpage sty-095 à sty-106 de ftr-015 a reçu sa revue indépendante et son acceptation, consignées dans la feature ; les statuts courants restent ceux des tickets. Les fondations réutilisables sty-089/090/091 sont livrées. sty-094 conserve son propriétaire et son propre cycle de livraison.

| Tranche | Prérequis | Résultat vérifiable |
|---|---|---|
| Enabler protocole signé, sty-090 done | aucun Mongo | signatures croisées, anti-rejeu, réponses corrélées, clôture concurrente, refus du mode reprise avant fence |
| Enabler chiffrement partagé, sty-091 done | aucun Mongo | AES-256-GCM avec AAD commune, rotation explicite, erreur authentifiée sans sortie en clair |
| Enabler clone de lecture, sty-094 | indépendant des pods | vraie avance distante, verrou de lecture, cache invalidé, token dédié, aucun rewind ni montage de session |
| Persistance de conversation et verrous | sty-089, chiffrement | reprise après arrêt réel de Mongo/backend, CAS concurrent, intention avant émission, unicité requestId |
| Image auxiliaire et git protégé | protocole | versions attestées, clones séparés, hooks/filtres neutralisés, token absent du disque |
| Pod Docker et ouverture de conversation | image, persistance | deux conteneurs, réseau/volumes privés, stdin initial, un pod vivant au plus, échec partiel nettoyé |
| Approbation exacte et push durable | pod | SHA/arbre relus, secrets refusés, auteur utilisateur, pending-push explicite, idempotence après arrêt |
| OK et contrôle avant fusion | approbation | rebase, confirmation nécessaire, check isolé, avance rapide prouvée, unknown et remote avancé |
| Reprise, rétention et activation | toutes précédentes | fence, ref `draft`, rotation, perte explicite, tests d'isolation et chiffrement, absence de régression locale |

Le clone de lecture avancé après publication et relu au plus toutes les 30 secondes appartient à cette intégration runtime (adr-023) ; les lectures/progressions peuvent se construire en parallèle mais leur preuve de fraîcheur distante attend cet adapter. La création d'une image/CI et l'évolution d'interface seront isolées des stories de comportement au découpage, selon les règles de la méthode.

### Découpage formel

Les deux interfaces, l'image/CI et l'enabler de persistance sont des prérequis explicites. Les huit stories de comportement sty-099 à sty-106 gardent la cible entière. Leur acceptation autorise la construction, sans constituer une preuve de runtime livré.

1. sty-095 — Interface interne : appliquer git-auxiliary 1.1 avec validation fermée de chaque payload/résultat et nouvel ordre close, réutilisant sty-090 ; aucun handler simulé exposé en production.
2. sty-096 — Interface publique : famille v2 complète, découverte explicite du mode, autorisation et états durables ; v1 garde sa sémantique.
3. sty-097 — Image/CI : auxiliaire et contrôle isolé attestés, identités distinctes, secrets absents de l'image, preuve Docker reproductible. Dépend de sty-095.
4. sty-098 — État durable : agrégat conversation et space-locks Mongo, journal chiffré, CAS et réservation avant émission. Dépend de sty-089/091 ; vraie recréation du service et concurrence.
5. sty-099 — **Première tranche traversante** : ouvrir depuis le navigateur une conversation dans deux vrais conteneurs Docker, cloner son remote par l'auxiliaire, lire par commande signée et exécuter un tour du harnais dans le volume autorisé, avec retour SSE durable. Dépend de sty-095 à sty-098 ; prouve réseau, montages, stdin, absence de socket/secrets GitLab côté CLI et nettoyage d'allocation partielle. Une fixture d'identité/token passe par les ports acceptés, sans prétendre valider le login partagé.
6. sty-100 — Approbation exacte : revue immuable puis commit et push au remote ; crash après commit, secrets et mutation après revue couverts.
7. sty-101 — Fusion : contrôle isolé des deux arbres, push main en avance rapide et clone lu avancé par sty-094 avant succès ; perte de réponse et main concurrent couverts.
8. sty-102 — Conflit et confirmation : chaque résolution relue, rebase conservé, nouvelle confirmation quand main change, verrou libéré pendant attente.
9. sty-103 — Reprise : arrêt réel backend/auxiliaire, clôture de génération, réconciliation pending-push et unknown, impossibilité explicite, aucun effet ancien après fence. Peut avancer en parallèle de sty-102 après sty-101.
10. sty-104 — Rétention et fermeture : ref `draft` et rotation, suspension sans abandon implicite, close gardé contre recréation des refs, reprise du nettoyage partiel.
11. sty-105 — Migration cliente complète : tous les parcours v2, brouillons par contexte, reprise SSE, revue et états de perte/nettoyage, sans appel v1 en profil complet.
12. sty-106 — Activation : profil complet choisi après toutes les preuves réelles et migration cliente, contrôles du dossier/moteur et ancien profil préservé. L'hébergement partagé et ses accords restent ftr-014.

## Preuves avant activation

- Deux conversations simultanées : tentatives depuis leur shell contre secrets, volumes, autre session, MongoDB et Docker ; zéro accès interdit (req-031).
- Redémarrage injecté avant/après intention Mongo, commit, push de branche, push main et réponse : aucune mutation doublée, aucun succès sans preuve, ancien propriétaire clôturé (req-089).
- Remote avancé, push rejeté et réponse réseau perdue : requestId stable, garde de SHA, aucune autre fusion pendant unknown, clone de lecture avancé avant annonce.
- Marqueurs de secrets recherchés dans API, logs, volumes, inspect Docker, MongoDB et diff ; aucun secret retourné ni journalisé, tous les champs requis chiffrés (req-032, req-033).
- Contrôles comparés sur les deux arbres exacts : nouvelle erreur bloquée, erreur préexistante visible, timeout non réussi et aucun exécutable du vault lancé avec un secret (req-101).
- Activation explicite du profil complet après ces preuves ; l'environnement local actuel reste fonctionnel avant activation. EKS/CloudFront et leurs accords externes restent ftr-014.

## Budget couplé de fraîcheur distante

[déclaré] ftr-027#d19 fixe la configuration de sty-094 pour respecter les 60 secondes de bout en bout : cadence serveur positive au plus 15 s (15 s par défaut), rafraîchissement et admission au plus 10 s, somme au plus 25 s. Chaque espace possède sa tâche et sa capacité de planification ; la progression relit toutes les 20 s, avec un budget unique de cycle navigateur de 10 s comprenant découverte, éventuelle connexion et progression. Ces bornes laissent 5 s au dispatch, au transport et au rendu lorsque les opérations restent dans leurs budgets et que le navigateur est actif.

L'arrivée HTTP est enregistrée avant les gardes. Authentification, résolution du catalogue, attente du bail et lectures asynchrones utilisent cette même échéance ; aucun sous-appel ne la redémarre. La résolution du catalogue est une consultation de métadonnées sans attente ; l'identité et le chemin réels sont vérifiés sous le bail avant accès aux fichiers. Aucun moniteur commun à plusieurs espaces n'est conservé pendant une attente de clone. Une configuration incompatible est refusée ; panne, suspension du navigateur, surcharge ou dépassement restent une indisponibilité, jamais une preuve de fraîcheur. La mesure avec un vrai remote et un navigateur reste sty-093, y compris en phase défavorable.
