---
id: adr-015
type: adr
title: "Le back end lit le vault par la commande agf-method, en processus bornés par un limiteur unique pour tous les vaults, avec des arguments validés contre les motifs de la méthode installée"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-11-01
decided_by: "Architect, sur délégation du product owner d'agf-studio ; acceptation après revue indépendante."
review_before: null
---

# adr-015 · Le back end lit le vault par la commande agf-method, en processus bornés par un limiteur unique pour tous les vaults, avec des arguments validés contre les motifs de la méthode installée

## Porte sur

all

## Empêche

Deux lectures du format du vault, l'une dans la méthode et l'autre dans le back end, qui divergent quand la méthode change ; une clé que la liste retourne et que le détail refuse, ou à l'inverse n'importe quel segment d'URL transmis à un processus ; des processus de la méthode lancés hors d'un plafond commun, ou par un coordinateur qui garde une place pendant qu'il attend ses enfants ; une opération agrégée partielle présentée comme complète.

## Règle

**Lecture par la méthode.** Le back end lit le vault en lançant la commande `agf-method` comme processus et en lisant son JSON. Il n'analyse le frontmatter et le corps markdown que pour le rendu. Là où la méthode n'offre aucune commande, il lit les fichiers ou git lui-même À TITRE PROVISOIRE : chaque lecture de ce genre est nommée ainsi dans le code, et la lacune est un feedback pour agf-method, jamais un correctif de la méthode.

**Arguments validés.** Chaque vault est validé contre la configuration, chaque clé contre les motifs complets par type que donne `agf-method ids patterns` de la méthode installée ; la correspondance porte sur toute la chaîne et distingue types numérotés, nommés et documents vivants. `cap-administration`, `sc-002`, `req-082` et `architecture` sont des formes valides ; un préfixe inconnu, une traversée de chemin, une option ou `zzz-001` ne le sont pas. Une forme valide ne prouve pas l'existence : un artefact absent reste introuvable. Une forme ancienne n'est valide que si un motif de la méthode installée la couvre ; une compatibilité de plus exige un type ou un alias documenté, un exemple réel et une décision explicite, jamais une branche générique de trois lettres. Les paramètres sont validés avant tout processus ; le texte d'un artefact ou de l'utilisateur n'entre jamais dans la ligne de commande, seuls des ID validés et des options fixes y passent, en arguments distincts, sans shell. Un seul validateur sert la liste, le détail, les liens, l'historique et les lectures de questions, et leurs schémas de clé OpenAPI l'adoptent ensemble. Une méthode non lisible ne déclenche aucun repli permissif.

**Limiteur unique.** Chaque lancement de la commande depuis le processus du back end (lectures, liens entrants, repositories, résolutions, appels directs ou d'historique) passe par `AgfMethodProcessLimiter`, une instance par processus serveur, commune à tous les vaults : quatre places de processus actifs et une file FIFO de seize demandes de lancement au plus, toutes routes confondues ; file pleine, la demande est refusée aussitôt par l'erreur d'indisponibilité de l'opération. Les lancements faits dans un autre conteneur (contrôle avant fusion, auxiliaire git) n'y passent pas. Les opérations de fichiers ou de git sans processus de la méthode ne le consomment pas. Les exécuteurs de planification (liste, aperçu, historique, liens, journal) ne sont pas ce limiteur, et aucun pool de plus ne contourne sa limite. Un coordinateur ne détient jamais de place de processus ni de worker d'exécution pendant qu'il attend ses enfants : seules les tâches feuilles, qui lancent et récoltent un enfant, les occupent. Une agrégation soumet au plus quatre lectures non terminées à la fois.

**Mutualisation.** Les agrégations sont admises par une table hors du pool feuille, au plus huit agrégations de vaults distincts, sans file de coordinateurs. Les requêtes d'un même vault pour une même opération agrégée rejoignent l'agrégation admise, au plus seize clients par agrégation, requête initiale comprise ; l'excédent reçoit l'erreur d'indisponibilité. Elles partagent le résultat et l'échéance initiale, jamais une nouvelle fenêtre. La fin d'une agrégation retire son entrée ; aucun cache entre agrégations. Une résolution au clic reste fraîche et passe par le même limiteur.

**Échéance.** Une opération agrégée reçoit à son arrivée HTTP une échéance monotone absolue de dix secondes, admission, attente, inventaire, lectures et nettoyage compris. Aucun délai de sous-appel ne la remet à zéro ; chaque appel de la commande garde en plus son délai maximal propre de dix secondes. Au plus 500 ms avant l'échéance, ce qui réserve ce temps à la terminaison forcée et à la récolte, ou dès une erreur ou une annulation, les demandes non lancées sont retirées et les enfants concernés terminés. Le dernier client qui se déconnecte annule l'agrégat ; un client seul qui part ne l'annule pas pour les autres. Une place n'est libérée qu'après terminaison et récolte confirmées. Si la récolte est impossible avant l'échéance, l'opération répond indisponible, la place reste en quarantaine jusqu'à la récolte, et aucun lancement ne dépasse le plafond ; un enfant encore vivant n'est jamais déclaré nettoyé. Ces cas sont observables dans les vérifications de saturation, sans trace de contenu sensible. Seule `adr-011` y déroge : elle porte l'échéance à vingt secondes pour `getVaultResumption` et `getArtifactQuestion` en profil local ; `adr-008`, qui limite à ces deux lectures locales l'exception aux règles REST d'identifiants et de réponse synchrone, reste valide. Toute autre opération garde dix secondes, et le contrôle de démarrage de la méthode garde sa propre échéance de dix secondes (`architecture#d63`).

**Complet ou indisponible.** Une opération agrégée, qui rassemble plusieurs appels de la commande (aujourd'hui la reprise), est complète ou indisponible, jamais partielle : un échec de commande, une entrée malformée ou une donnée invalide n'est jamais transformé en exclusion silencieuse, ni en suggestion périmée. Les liens, qui disent l'indisponibilité par sens dans une réponse `200` (`req-028#ac5`), ne relèvent pas de cette règle.

## Pourquoi

[déclaré] Décision 6 du cadrage, PRD d5 : le format du vault appartient à la méthode. Écarté : réimplémenter ses règles en Java, car deux lectures divergeraient. Le coût est un démarrage de processus par appel, de l'ordre de 0,1 à 0,2 s selon la version de la méthode [mesuré], d'où un plafond commun : des pools par route s'additionneraient, et un coordinateur qui garde une place pendant qu'il attend ses enfants bloque les feuilles qu'il attend (`architecture#d20`). [observé] `agf-method ids patterns` distingue notamment `^sc-\d{3,}$`, `^cap-[a-z][a-z0-9]*(?:-[a-z0-9]+)*$` et les noms exacts des documents vivants ; une validation limitée aux trigrammes refusait des clés valides, et une expression générale `[a-z]{3}` accepterait n'importe quel segment. Complet ou indisponible évite les suggestions trompeuses sur un vault trop gros ou trop lent.
