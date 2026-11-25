---
id: adr-037
type: adr
title: "Le back end joint l'API de Kubernetes par le client HTTP du JDK, sans bibliothèque cliente, par son seul adaptateur Kubernetes"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-11-25
decided_by: Product owner d'agf-studio
---

# adr-037 · Le back end joint l'API de Kubernetes par le client HTTP du JDK, sans bibliothèque cliente, par son seul adaptateur Kubernetes

## Porte sur

agf-studio-back (adaptateur Kubernetes du runtime de session, gabarits et garde d'adr-033) ; cap-super-agent ; adr-028, adr-030, adr-032, adr-033, adr-036 ; architecture#d119

## Empêche

Deux unités qui joignent l'API de Kubernetes par deux moyens, une bibliothèque cliente ici et un appel HTTP là, dont l'un échappe à la garde d'adr-033. Une bibliothèque cliente ajoutée par un builder pour un seul appel. Deux façons de suivre les pods de session, un watch d'un côté et un appel par conversation de l'autre, qui chargent l'API ou manquent la détection en 10 s d'adr-030. Deux réponses à une création qui existe déjà, l'une qui reprend l'objet, l'autre qui le recrée. Un adaptateur qui lit les secrets pour décider, ou qui journalise une réponse de l'API qui les contient.

## Règle

**Client.** L'adaptateur appelle l'API de Kubernetes avec `java.net.http.HttpClient` du JDK et le Jackson 2 de Spring Boot, déjà dans le back end. Aucune bibliothèque cliente de Kubernetes (ni fabric8, ni client-java) et aucune autre bibliothèque HTTP pour cet usage : en ajouter une est un nouvel adr.

**Un seul point de passage.** adr-033 fait de l'adaptateur Kubernetes le seul écrivain ; il est aussi le seul lecteur. Son client est une classe privée à son paquet, jamais exposée comme bean Spring ; un test d'architecture refuse toute dépendance à cette classe hors du paquet, et une recherche dans les sources hors du paquet refuse `KUBERNETES_SERVICE_`, `kubernetes.default` et `/var/run/secrets/kubernetes.io`. L'envoi d'un Job ou d'un secret n'accepte que le type que rend la garde d'adr-033, jamais un document Jackson libre. Ce type est immuable (copie profonde ou octets sérialisés), sa représentation textuelle masque les valeurs du secret, et sa seule transformation ajoute `metadata.ownerReferences[0].uid` au secret, pris dans la réponse de création de son Job, puisque ce `uid` n'existe qu'à ce moment ; rien d'autre n'est modifié entre la garde et l'envoi.

**Identité et adresse.** Dans le cluster seulement, sur kind (adr-036) comme sur EKS : l'adresse vient de `KUBERNETES_SERVICE_HOST` (entre crochets si c'est une adresse IPv6) et `KUBERNETES_SERVICE_PORT_HTTPS`, l'autorité du fichier `ca.crt` et le jeton du fichier `token` du compte de service monté par Kubernetes. Le jeton est relu à chaque appel, puisque Kubernetes le renouvelle, et `ca.crt` à chaque échec TLS. Ni kubeconfig, ni jeton dans la configuration, l'environnement ou un journal. Le TLS est vérifié contre ce seul `ca.crt`, nom d'hôte compris (`jdk.internal.httpclient.disableHostnameVerification` interdit). Le client est construit avec `HttpClient.Builder.NO_PROXY`, que ne contourne aucune propriété `https.proxyHost`, `http.proxyHost` ou `java.net.useSystemProxies`.

**Suivi des pods.** Par interrogation périodique, sans watch ; elle tient lieu de la veille de Kubernetes d'adr-030. Un seul appel de liste par sélecteur d'étiquettes couvre tous les pods de session du back end, jamais un appel par pod ni par conversation ; tant qu'un pod démarre, la même liste passe à une cadence plus serrée. Une liste est une lecture cohérente, sans `resourceVersion` ni pagination : seule une réponse `200` complète est une liste réussie, et seule une liste réussie peut présumer un pod perdu (adr-030) ; une liste en échec ne présume rien, la sonde de l'auxiliaire et le transport décident alors. Cadence plus délai de réponse d'une liste valent au plus 10 s, contrôlé au démarrage du back end, qui refuse de démarrer sinon ; la borne de détection d'adr-030 vaut pour des listes réussies, et une génération en `ALLOCATING` reste couverte par l'échéance d'allocation (adr-032). Une liste n'est pas réessayée dans un cycle, sauf une fois après un `401` (ci-dessous) : le cycle suivant en tient lieu. Les cadences sont des réglages de la configuration du back end.

**Création et génération.** Les noms du Job et de son secret viennent de l'identifiant de la conversation et de la génération (entrées d'adr-033), dans l'ordre d'adr-033 : le Job, puis le secret. L'adaptateur ne calcule jamais une génération : il crée celle que lui donne le service de conversation, seul écrivain de l'agrégat (adr-028). Un `409` ne se reprend jamais : l'adaptateur le rend au service comme un conflit, et l'écriture conditionnelle de l'agrégat décide. Si le service fait passer la génération de n à n+1 (condition : génération = n), il fait clore par `fence` l'auxiliaire du Job n quand il vit (adr-030), fait supprimer le Job n, puis créer le Job n+1 ; si l'écriture échoue, un autre écrivain a avancé : le service relit l'agrégat et ne fait rien supprimer. Au-delà d'un nombre borné de `409` successifs pour une conversation, sa génération sort d'`ALLOCATING` en le disant (adr-032). Une création réessayée après un délai dépassé peut tomber sur son propre Job : elle coûte alors une génération et un pod, prix accepté de cette règle.

**Suppression.** Toute suppression d'un Job envoie `propagationPolicy: Foreground` (adr-032), sans quoi Kubernetes garde par défaut le pod et le secret d'un Job `batch/v1` ; le pod et le secret partent avec lui, le secret par son `ownerReference`. Un `404` sur une suppression vaut succès.

**Erreurs.** Un `401` relit le jeton et réessaie une fois, une liste comprise. L'échec d'une conversation (`400`, `409` au-delà de la borne, `422`, ou une création en `429`, `5xx` ou délai dépassé après un nombre borné d'essais, `Retry-After` honoré) n'est pas une cause du runtime : il va dans l'agrégat de cette conversation, qui sort d'`ALLOCATING` ou devient `runtimeUnavailable` (adr-030, adr-032). Un `404` sur la suppression d'un Job vaut succès ; sur la lecture d'un Job ou d'un journal, il vaut absence, comme dans une liste réussie. Seul un état du runtime entier devient une cause de la découverte (architecture#d119) : l'API injoignable ou en `5xx` pendant tout un délai de détection, un `401` qui survit à la relecture du jeton, un `403` du compte du back end ; ils émettent `dependency-unavailable`, déjà déclarée au contrat et désormais émise par cette observation, jamais le texte de l'API. Chaque appel a un délai de connexion et de réponse.

**Journaux.** Ni le corps d'une requête ou d'une réponse de l'API (la création d'un secret le renvoie avec ses valeurs), ni un en-tête, ni le type rendu par la garde ne sont journalisés. Le back end refuse de démarrer si `jdk.httpclient.HttpClient.log` ou `jdk.internal.httpclient.debug` est posée, d'où qu'elle vienne (`JAVA_TOOL_OPTIONS` compris), et un test le vérifie. Un autre test injecte une valeur sentinelle dans un secret et vérifie qu'elle n'apparaît dans aucun journal, comme pour adr-034.

**Preuve.** Les tests de l'adaptateur jouent contre un faux serveur d'API en TLS (le `HttpsServer` du JDK et une autorité de test, sans mode en clair dans le code) qui vérifie la méthode, le chemin, la `propagationPolicy` de chaque suppression et que le corps est celui de la garde, au seul `uid` près ; il rejoue `401`, `403`, `404`, `409`, `422`, `5xx`, un jeton renouvelé et un faux proxy posé par `https.proxyHost`, qui ne doit recevoir aucune connexion. Le chemin réel est éprouvé sur kind (adr-036) avant EKS, dont la disparition du pod et du secret après la suppression d'un Job.

## Pourquoi

L'adaptateur fait six appels (créer un Job, créer un secret, lire un Job, lister les pods par étiquette, lire un journal, supprimer un Job), sans `exec`, `attach` ni `port-forward` (adr-033). Les gabarits rendent déjà des documents Jackson [observé] (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/kubernetes/JobDocuments.java`, branche `build/kind-m2-templates`) : le client du JDK les envoie tels quels, et la garde voit ce qui part. Le prix est le code qu'une bibliothèque fournirait, quelques centaines de lignes à tenir : jeton relu, erreurs, interrogation.

Alternatives écartées [mesure] (Maven Central et POM publiés, 2026-11-25) : fabric8 `8.0.0`, qui apporte watch, informers et serveur fictif, mais repose sur Jackson 3 (`tools.jackson` 3.2.3) quand le back end est en Jackson 2.21.4 : les documents de la garde ne passent pas tels quels ; client-java `28.0.0`, qui ajoute OkHttp 5.5.0, Gson 2.14.0, BouncyCastle, protobuf, google-auth et AWS STS, et des versions majeures au rythme de Kubernetes. Le watch est écarté tant que 10 s suffisent : reconnexion, reprise au `resourceVersion` et `410 Gone` sont le code qu'apporte une bibliothèque ; les droits `watch` d'adr-033 restent inemployés. La reprise d'un objet existant sur `409` est écartée : pour le secret, décider s'il appartient à ce lancement demanderait de le lire, droit que le compte du back end n'a pas (adr-033) ; pour le Job, que le compte peut lire, la reprise ferait deux chemins de création là où une génération de plus, rare, en fait un seul.

[mesure] Revue de vérification du 2026-11-25 sur OpenJDK 21 : un client construit sans `proxy()` passe quand même par `https.proxyHost`, et `NO_PROXY` l'en empêche ; un `ca.crt` PEM se charge dans un `SSLContext`. [document] La suppression d'un Job `batch/v1` garde par défaut ses dépendants (`OrphanDependents`, `kubernetes:pkg/registry/batch/job/strategy.go`) ; l'API refuse une `ownerReference` sans `uid` (`apimachinery:pkg/api/validation/objectmeta.go`) ; la création d'un secret renvoie l'objet entier, valeurs comprises.

[observé] Lecture seule d'`eks-nprd-dev`, namespace `agf`, le 2026-11-25 : Kubernetes `v1.37.1-eks` ; aucune variable de proxy dans les Deployments ni dans un pod en marche ; les pods qui appellent l'API le font avec le jeton projeté du compte de service, sans IRSA ; le Role `workers-gestion-jobs` donne à un worker du namespace la gestion de Jobs d'agents, précédent de celui d'adr-033. Contraintes d'entreprise cherchées le 2026-11-25 (« Kubernetes », « librairie », « stack technique backend java ») : rien sur un client de Kubernetes ni sur les bibliothèques du back end, non documenté.

## Depuis

2026-11-25

## Décidé par

Product owner d'agf-studio, sur proposition de l'Architect
