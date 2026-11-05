---
id: adr-030
type: adr
title: "Le pod de session est jetable : sa perte coûte au plus le tour en cours et se répare sans attendre l'échéance d'un bail, et le back end se remplace sans toucher aux pods"
status: proposed
template_version: 1
kind: decision
supersedes: null
---

# adr-030 · Le pod de session est jetable : sa perte coûte au plus le tour en cours et se répare sans attendre l'échéance d'un bail, et le back end se remplace sans toucher aux pods

## Porte sur

cap-super-agent, req-088, req-089, ftr-011, ftr-015, agf-studio-back, agf-studio-front ; profil partagé (EKS). Le profil local garde adr-025 tant qu'une story ne porte pas une règle sur Docker ; le point de reprise à chaque tour, le réconciliateur et les sorties de panne y valent dès leur livraison.

## Empêche

Un utilisateur qui attend cinq minutes l'échéance d'un bail alors que le propriétaire est mort ; un travail non approuvé que seul un pod détient depuis plusieurs tours ; une approbation perdue parce que son commit n'existait que dans le pod ; une conversation dite `running` alors que son pod a disparu ; un état non terminal sans sortie ; un verrou d'espace qui attend un utilisateur absent ; deux unités qui comprennent différemment « le pod est mort » ; une génération nouvelle bloquée par le nom d'un pod que Kubernetes ne sait pas supprimer ; un déploiement qui coupe tous les agents ; une bascule MongoDB traitée comme la perte d'un pod.

## Règle

**Statut.** Tant que cet adr est proposé, adr-024, adr-025 et adr-027 restent la règle. Les valeurs chiffrées sont des cibles `[hypothèse]`, à confirmer par le banc de panne (dernière section) sur un vrai cluster ; aucune n'est promise avant ce banc.

### Objectif de service

| Événement | Ce que voit l'utilisateur | Conversation de nouveau utilisable | Perdu au plus |
|---|---|---|---|
| Perte du pod (éviction, nœud, OOM, mise à niveau) | Un état honnête dans les 2 s suivant la détection, elle-même d'au plus 10 s | p95 ≤ 30 s après la détection, nœuds disposant de capacité et images présentes | Le tour en cours ; jamais un commit approuvé |
| Remplacement du back end | Une reconnexion du flux depuis `Last-Event-ID` | Sans action de l'utilisateur | Un tour en cours au-delà de la grâce d'arrêt, marqué interrompu |
| Bascule MongoDB | Une attente, sans erreur tant qu'elle dure moins de 30 s | Sans action de l'utilisateur | Rien ; aucun pod n'est touché |

Un tour coupé est marqué échoué, ses fichiers restent ceux du dernier point de reprise, et l'utilisateur le relance en un geste ; aucun tour n'est relancé sans lui.

### Ce qui survit

La ref `agf-studio/conv-{id}/approved` (GitLab) porte l'approuvé, la ref `agf-studio/conv-{id}/draft` (GitLab) le non approuvé, l'agrégat conversation (MongoDB) le reste. Il n'y a pas de quatrième lieu : ni volume durable de session, ni stockage objet, ni état fournisseur hors du pod (adr-027). Les deux refs d'une conversation sont `agf-studio/conv-{id}/approved` (les commits approuvés, rebasés et avancés dans `main` sur « OK ») et `agf-studio/conv-{id}/draft` (le travail non approuvé, poussé à chaque fin de tour, jamais fusionné), calculés une fois par le back end ; ils remplacent sur ce point les noms `agf-studio/conv-{id}-{slug}` et `agf-studio/wip/conv-{id}` d'adr-024 et d'adr-028 ; la règle de protection `agf-studio/*` et la suppression des deux refs à la clôture (adr-028) sont inchangées, la suppression portant sur `refs/heads/agf-studio/conv-{id}/*`.

### Le point de reprise

1. **À la fin de chaque tour**, après l'arrêt des écritures du tour, le back end ordonne `SAVE_WIP` avec le parent de la dernière tête prouvée, et plus seulement à la rétention. La ref `approved` existe sur le remote dès `open`, pour qu'un premier tour ait un parent. Un point de reprise reste un commit de travail : jamais fusionné, jamais une approbation.
2. Un point de reprise qui échoue ne fait pas échouer le tour : la conversation dit que son travail n'est pas protégé, et le tour suivant réessaie. Un refus `secret-detected` le dit de la même façon.
3. **Aucune approbation n'est admise sans la preuve que l'arbre relu est celui de la ref `agf-studio/conv-{id}/draft` distante.** GitLab injoignable refuse donc l'approbation, ce qui ne coûte rien : son push aurait échoué.
4. Après la perte du pod, une approbation `pending-push` se rejoue sur le pod neuf : l'ordre APPROVE de charge utile identique sur la branche de travail restaurée, dont le SHA doit égaler celui de l'agrégat, puis le push gardé. L'approbation n'est `perdue` que si la branche de travail manque ou si ce SHA diffère.

### La détection et la clôture

- **Présumé perdu** a une seule définition : un de ces trois signaux, vu par le back end. La veille Kubernetes sur les pods de session (conteneur terminé, `deletionTimestamp`, pod absent) ; une sonde signée de l'auxiliaire, d'au plus 3 s d'intervalle, deux réponses manquées, hors journal ; une erreur de transport vers l'auxiliaire ou le CLI.
- Tout chemin qui rencontre un de ces signaux, tour, relecture, approbation ou « OK », inscrit `runtimeUnavailable` dans l'agrégat. La conversation n'est jamais projetée `running` sur un pod présumé perdu.
- Le pod porte sa génération dans son nom (`conv-{id}-g{n}`) : un pod sur un nœud injoignable reste en `Terminating` sans bloquer la génération suivante.
- **Au plus un pod autorisé**, et non un seul pod vivant. Le back end n'adresse d'ordre qu'à la génération de l'agrégat ; l'auxiliaire n'agit que sur ordre signé et ne réessaie rien de lui-même. La sûreté contre un ancien pod encore vivant derrière une partition repose sur les gardes SHA de tout push, pas sur une preuve de sa mort.
- **L'échéance d'un bail ne s'attend que pour un propriétaire vivant.** Le bail nomme son exemplaire de back end ; chaque exemplaire publie un battement dans MongoDB. Quand l'exemplaire propriétaire est mort ou que son opération est finie, et que l'auxiliaire est clos par `fence` ou que le pod est présumé perdu et sa suppression demandée, la reprise démarre aussitôt. L'expiration seule n'autorise toujours rien.
- Une fusion dont le pod est perdu se règle par `main` distant : la tête y est contenue, la fusion s'achève ; elle n'y est pas, l'opération passe `bloquee` et l'espace est libéré ; le remote est illisible, elle reste `unknown` et le réconciliateur réessaie.

### Le réconciliateur

Une boucle du back end, tenue par un seul exemplaire, parcourt les agrégats ouverts dans MongoDB, jamais une liste en mémoire ni une session.

- **Sans utilisateur**, elle règle ce qui n'exige aucun jeton personnel : présumer perdu, régler une fusion par `main`, libérer un verrou d'espace, sortir un `ALLOCATING`, supprimer les refs d'une conversation close, ramasser par labels les pods et secrets qu'aucun agrégat ne nomme.
- **Avec une session active de l'utilisateur**, elle lance la reprise, car le CLI exige son jeton GitHub. Elle crée le pod et le CLI, sans aucun tour. Le geste « Reprendre » reste la sortie quand elle échoue.
- **Chaque état non terminal a une sortie nommée**, prouvée par un test d'injection de panne. Un refus durable du remote sur un push devient `perdue` sur décision de l'utilisateur.

### La reprise du contexte

Un CLI neuf reçoit, à son premier tour, un extrait borné des messages visibles de l'agrégat (masqués, adr-019), marqué comme historique et non comme instruction, avec le contexte versionné d'adr-021. L'utilisateur est prévenu que l'agent repart de l'historique de la conversation, sans le détail de son travail. Ce n'est pas une reprise native ; `resumeSession` reste réservé au même conteneur (adr-027).

### Le démarrage

Les images de session et d'auxiliaire, par digest, sont présentes sur les nœuds de session avant la demande. Le vault reste cloné en entier, car le rebase demande l'histoire ; les repositories de code restent superficiels [ADOPTÉ] (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/auxiliary/runtime/AuxiliaryRepository.java`). Un pool de pods en attente n'est décidé que si le banc mesure un p95 au-dessus de la cible une fois les images présentes.

### Les gardes Kubernetes

- Les pods de session tournent sur des nœuds dédiés et non préemptibles, répartis sur plusieurs zones, à part du back end, avec une `priorityClass` propre, QoS Guaranteed.
- Ils n'ont pas de `PodDisruptionBudget` : un drain les supprime, et le remplacement coûte moins qu'un drain bloqué. Le back end en a un.
- Sur `deletionTimestamp`, le back end ordonne le point de reprise pendant `terminationGracePeriodSeconds`. Le `preStop` de l'auxiliaire ne fait qu'attendre : aucun effet sans ordre signé.

### Le back end

- **Il se remplace sans toucher aux pods.** À l'arrêt, il cesse d'admettre, laisse finir ses opérations dans la grâce, libère ses baux et n'arrête aucun conteneur ; au démarrage, il clôt chaque auxiliaire vivant par `fence` (adr-024), garde le CLI et s'y rattache par `resumeSession`.
- Cela exige que la **session de connexion** et la **clé de contrôle du superviseur** survivent à l'exemplaire : dans MongoDB, chiffrées par adr-019, supprimées avec la session ou le pod.
- `live`, les verrous en mémoire et le clone de lecture sont des caches qu'un exemplaire reconstruit, jamais une source de vérité. Le clone de lecture n'exige plus de volume durable.
- Deux exemplaires ne s'activent qu'après la preuve du banc. Un exemplaire qui s'arrête garde alors ses tours en cours jusqu'à leur fin, dans la grâce, et le nouveau prend les admissions.
- **Une panne du journal n'est pas la perte d'un pod.** Une écriture terminale réessaie au moins 30 s, sans arrêter d'écrivain ni retirer `live`.

### Le banc de panne

Un test d'injection tue le pod pendant un tour, pendant `pending-push`, à chaque étape machine de « OK » ; tue le back end ; bascule MongoDB ; perd un nœud. Il rapporte le temps jusqu'à la conversation utilisable et ce qui est perdu. Il tourne sur un vrai cluster avant toute annonce du profil partagé ; d'ici là, le MVP est Docker sur un hôte.

### Ce que cet adr modifie, à son acceptation

- **adr-024** : le pod nommé par la seule conversation ; « un pod disparu laisse ses approbations `pending-push` `perdue` » ; « l'auxiliaire réessaie à intervalle » ; le commit de travail réservé à la rétention ; le compte de service, qui gagne `watch` sur les pods de session, jamais `pods/exec` ni `pods/attach` ; le fait d'attendre l'échéance d'un verrou (section « Les opérations durables »). adr-028 reste valable pour l'ordre de l'étape 5 et hérite de ces changements.
- **adr-025** : « Redémarrages » pour le profil partagé ; le volume EBS des clones de lecture ; « un seul exemplaire du back end au MVP » devient une étape.
- **adr-027** : la clé technique, qui n'est plus seulement en mémoire. Le transport de cette clé sur Kubernetes, qu'adr-027 exclut, reste à décider sur preuve du spike EKS.
- **adr-005** : le jeton GitHub, qui quitte la seule mémoire du back end, chiffré, le temps de la session.

## Pourquoi

Le product owner refuse qu'un utilisateur attende cinq minutes après la perte d'un pod et vise une haute qualité de service sur EKS [déclaré] (product owner d'agf-studio, 2026-11-05). Sur le code de `main`, le chemin « pod absent » ne garde que l'approuvé : la branche `agf-studio/wip/conv-{id}` (le nom actuel du code, que cet adr remplace par `agf-studio/conv-{id}/draft`) n'est écrite qu'à la rétention (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeRecovery.java`, `saveUnapproved`), la reprise attend l'échéance d'un bail de 5 minutes (`leaseWait`, `LEASE`), et rien ne surveille un pod [observé]. Un `emptyDir` disparaît avec le pod [document] (kubernetes.io, « Volumes ») : le chemin Docker sur volumes retenus n'existe pas sur EKS.

Le `preStop` et `terminationGracePeriodSeconds` ne couvrent pas tout : l'éviction par seuil dur a une grâce de 0 s et ignore les `PodDisruptionBudget`, qui ne bornent que les interruptions volontaires passant par l'API d'éviction [document] (kubernetes.io, « Node-pressure Eviction », « Disruptions », lus le 2026-11-05). Seul un point de reprise pris avant la panne vaut pour un OOM ou une perte de nœud. Un pod sur un nœud injoignable n'est pas supprimé automatiquement, reste en `Terminating` ou `Unknown`, et un `force delete` rompt la garantie d'un seul exemplaire [document] (kubernetes.io, « Force Delete StatefulSet Pods », lu le 2026-11-05) : la veille Kubernetes seule ne suffit pas à détecter, et une preuve de mort n'est pas toujours disponible, d'où la sonde et les gardes SHA. Un push déjà reçu par le serveur peut encore aboutir après la lecture de `main` : la fusion reste `bloquee`, `main` n'y perd rien, et l'« OK » suivant se rebase sur ce résultat `[hypothèse]`, à prouver au banc.

Les commits sont adressés par leur contenu et APPROVE est rejouable à charge utile identique [observé] (`agf-studio-back:docs/runtime-recovery.md`, 9 fenêtres de mort de l'auxiliaire), d'où un rejeu sur la branche de travail plutôt qu'un stockage de plus. Le clone n'est pas le goulot : 2,9 s pour un clone superficiel du vault depuis GitHub, et le clone superficiel ne gagne que 19 % sur le clone complet [mesure] (`git clone`, 2026-11-05, 928 fichiers suivis). La mesure est à refaire si le vault grossit.

La session persistée du SDK contient l'historique, les résultats d'outils et le plan, sans garantie documentée de masque [document] (docs.github.com, « Session persistence », lu le 2026-11-05) ; la copier demanderait une sortie réseau et des droits nouveaux depuis le conteneur que l'agent contrôle, et restaurerait un état qu'il a pu écrire. Le journal porte déjà les messages visibles (adr-021). Une bascule MongoDB dure de l'ordre de 10 à 20 s `[hypothèse]` (sources secondaires, à mesurer), pour un délai de 800 ms par appel de stockage [observé] (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeSliceConfiguration.java`). Coût accepté : un push par tour vers GitLab et une proposition sur adr-005, adr-024, adr-025 et adr-027. Les contraintes d'entreprise ne documentent ni EKS ni la reprise (`agf-method company-knowledge search`, aucun résultat, 2026-11-05 ; `architecture#q28`).

Écartés : attendre l'expiration d'un bail d'un propriétaire mort ; détecter par la seule veille Kubernetes ; un volume EBS ou EFS par conversation, attaché à une zone et lent à rattacher après une perte de nœud `[hypothèse]`, qui ferait vivre un état de conversation hors de GitLab et MongoDB ; copier le répertoire natif du fournisseur vers un stockage objet, sauf spike et nouvel adr ; un `PodDisruptionBudget` de `minAvailable: 1` sur un pod seul, qui bloque le drain ; un `preStop` qui pousse lui-même ; un commit par tour sur la ref `approved`, qui contredirait adr-024 ; un clone superficiel ou partiel du vault ; un `--reference` servi par le back end ; relancer un tour coupé sans l'utilisateur ; un résumé produit par un appel fournisseur du back end, qui n'a pas de crédit propre ; `agf-studio/wip/conv-{id}` et `agf-studio/conv/{id}` (des dossiers de type), parce que les deux refs d'une conversation partagent un seul préfixe (liste, protection et nettoyage par un seul joker), qu'aucun slug n'entre dans un nom de ref (un nom calculé une fois, jamais renommé, sans ambiguïté), que les mots disent ce que chaque ref porte et que « wip » a été jugé trop vague (product owner d'agf-studio, 2026-11-05) ; `agf-studio/conv-{id}` seul est impossible, car une ref ne peut pas être à la fois une branche et un dossier.

## Depuis

2026-11-05

## Décidé par

Proposition de l'Architect, sur demande du coordinateur, en attente de la décision du product owner
