# Contrats de réalisation du runtime isolé et durable

État : proposition de réalisation pour ftr-015, depuis adr-018, adr-019, adr-024 et adr-025 acceptées [document] ; les formes de données et noms de ports ci-dessous sont des hypothèses de conception à relire, pas de nouvelles décisions acceptées.

## Frontières et invariants

Le service de conversation est l'unique écrivain de l'agrégat conversation et de `space-locks`. Il dépend de ports, jamais du système de fichiers d'une session. Le service espace et son CAS restent ceux de sty-089 ; les deux agrégats ne se réécrivent pas l'un l'autre. Le contrat partagé de chiffrement et d'espace est `product-knowledge/architecture/documents/persistence-espaces-et-secrets.md` : un seul SecretCipherPort et une seule forme de chiffré, consommés par les deux services.

Le runtime existant reste explicitement éphémère tant que toute la matrice d'activation ci-dessous n'est pas satisfaite. Aucun enabler n'active seul le profil complet, ne modifie le workflow local existant, ni ne fait passer une simulation pour la preuve de la nouvelle architecture. Le backend actuel monte un worktree et pilote git lui-même [observé] (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/agent/DockerContainerEngine.java`, `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/local/LocalEvolutionWorkflow.java`).

## Protocole de l'auxiliaire

La nouvelle interface `git-auxiliary` est décrite dans `product-delivery/features/ftr-015-executer-les-conversations-dans-un-runtime-isole-et/contracts/git-auxiliary.yaml`. Elle fixe les octets signés, l'identité du pod, les deux compteurs, la corrélation des réponses et la clôture. Ce sont les mêmes octets sous Docker et EKS ; seule l'allocation du runtime change.

Le premier enabler réalise l'enveloppe, son authentification et sa barrière de clôture, avec un exécuteur d'essai contrôlable. Il ne prétend pas implémenter git. Les payloads métier de `open`, `resume`, `read`, `review`, `approve`, `push`, `rebase`, `resolve`, `check`, `merge`, `abort` et `save-wip` seront spécifiés avant leurs stories ; un handler absent refuse, il ne renvoie pas de succès vide. Une opération `status` doit rendre l'état d'une intention par son identifiant, sans réexécuter la mutation après réponse perdue.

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
6. Pousser d'abord les approbations en attente avec garde du dernier SHA prouvé ; puis le travail non approuvé sur wip, de parent la tête prouvée. Prouver les résultats sur le remote avant destruction. Une impossibilité est annoncée `perdue` ou `unknown` selon la preuve disponible ; elle n'est pas convertie en succès.
7. Supprimer le pod, ses volumes et son réseau après sauvegarde prouvée ; reprendre ensuite par un nouveau pod et `resume`. Un jeton GitLab changé suit la même séquence ; le CLI ne reste jamais attaché à l'ancien espace réseau d'un auxiliaire relancé.

Le contrôle avant fusion utilise deux arbres extraits de `git`, pas de `vault`. Sur Docker, le backend lance le conteneur de contrôle éphémère de l'image auxiliaire, sous un autre uid non root, sans réseau, secret ni stdin et avec le seul volume `check` en lecture seule. Les résultats portent les SHA et la version de méthode ; une version différente, un délai dépassé ou un résultat non authentifiable ne vaut pas contrôle réussi. La comparaison est req-101 et adr-024. La solution du contrôle sur EKS reste architecture#q43 et appartient à la mise en service partagée, pas à une fausse preuve locale.

## Ordre de livraison proposé

Les titres ci-dessous sont un plan de découpage, pas des stories prétendument prêtes [hypothèse]. Les deux enablers réutilisables peuvent être préparés indépendamment avant le découpage de ftr-015.

| Tranche | Prérequis | Résultat vérifiable |
|---|---|---|
| Enabler protocole signé | aucun Mongo | signatures croisées, anti-rejeu, réponses corrélées, clôture concurrente, refus du mode reprise avant fence |
| Enabler chiffrement partagé | aucun Mongo | AES-256-GCM avec AAD commune, rotation explicite, erreur authentifiée sans sortie en clair |
| Persistance de conversation et verrous | sty-089, chiffrement | reprise après arrêt réel de Mongo/backend, CAS concurrent, intention avant émission, unicité requestId |
| Image auxiliaire et git protégé | protocole | versions attestées, clones séparés, hooks/filtres neutralisés, token absent du disque |
| Pod Docker et ouverture de conversation | image, persistance | deux conteneurs, réseau/volumes privés, stdin initial, un pod vivant au plus, échec partiel nettoyé |
| Approbation exacte et push durable | pod | SHA/arbre relus, secrets refusés, auteur utilisateur, pending-push explicite, idempotence après arrêt |
| OK et contrôle avant fusion | approbation | rebase, confirmation nécessaire, check isolé, avance rapide prouvée, unknown et remote avancé |
| Reprise, rétention et activation | toutes précédentes | fence, wip, rotation, perte explicite, tests d'isolation et chiffrement, absence de régression locale |

Le clone de lecture avancé après publication et relu au plus toutes les 30 secondes appartient à cette intégration runtime (adr-023) ; les lectures/progressions peuvent se construire en parallèle mais leur preuve de fraîcheur distante attend cet adapter. La création d'une image/CI et l'évolution d'interface seront isolées des stories de comportement au découpage, selon les règles de la méthode.

## Preuves avant activation

- Deux conversations simultanées : tentatives depuis leur shell contre secrets, volumes, autre session, MongoDB et Docker ; zéro accès interdit (req-031).
- Redémarrage injecté avant/après intention Mongo, commit, push de branche, push main et réponse : aucune mutation doublée, aucun succès sans preuve, ancien propriétaire clôturé (req-089).
- Remote avancé, push rejeté et réponse réseau perdue : requestId stable, garde de SHA, aucune autre fusion pendant unknown, clone de lecture avancé avant annonce.
- Marqueurs de secrets recherchés dans API, logs, volumes, inspect Docker, MongoDB et diff ; aucun secret retourné ni journalisé, tous les champs requis chiffrés (req-032, req-033).
- Contrôles comparés sur les deux arbres exacts : nouvelle erreur bloquée, erreur préexistante visible, timeout non réussi et aucun exécutable du vault lancé avec un secret (req-101).
- Activation explicite du profil complet après ces preuves ; l'environnement local actuel reste fonctionnel avant activation. EKS/CloudFront et leurs accords externes restent ftr-014.
