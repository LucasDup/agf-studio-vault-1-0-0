---
id: adr-031
type: adr
title: "Le back end accepte la méthode d'un vault d'après la forme de ses sorties à partir de la 0.13.0, valide les clés contre ses motifs et garde ce registre par vault"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-11-11
decided_by: "Product owner d'agf-studio pour la version cible, les versions prises en charge ensuite, les valeurs provisoires, ce qui remplace la liste de versions, les listes du contrat et le lieu du registre (décisions du 2026-11-11) ; texte rédigé par exécution headless, à accepter après revue indépendante."
review_before: null
---

# adr-031 · Le back end accepte la méthode d'un vault d'après la forme de ses sorties à partir de la 0.13.0, valide les clés contre ses motifs et garde ce registre par vault

## Porte sur

agf-studio-back, `contracts/openapi.yaml` et les fichiers de contrat de conversation, cap-consultation, cap-navigation, cap-historique, req-082

## Empêche

Une version de la méthode qui oblige à modifier le back end à chaque publication, alors que le back end ne lit que des sorties de la méthode (prd#d54). Une liste de types, de préfixes et de motifs écrite en Java ou dans le contrat, qui diverge de la méthode installée dans le vault : `kpi` est devenu `outcome` à la 0.13.0 et le back end refuse encore la 0.13.0 et la 0.14.0. Un vault plus ancien que la ligne prise en charge, servi comme s'il était lisible. Un registre relu par deux processus à chaque requête des routes d'artefact, qui se heurte au plafond de quatre processus (`adr-015`), ou, à l'inverse, un cache qui garderait du contenu du vault.

## Règle

**Cinq décisions du product owner d'agf-studio, prises en session le 2026-11-11, chacune après une question assortie d'une recommandation qu'il a acceptée (« go »), et rien d'autre dans cette liste.** [déclaré]

- **Version cible** : « `v0.14.0` » (ni la branche `main` de la méthode, ni l'attente de la 1.0.0). Les sorties enregistrées qui servent aux tests du back end sont celles de la 0.14.0.
- **Versions prises en charge ensuite** : « Seule la cible » : un vault plus ancien est migré par la méthode avant que studio ne l'ouvre.
- **Ce qui remplace la liste de versions** : « Accepter à partir de la 0.13.0 d'après la forme, pour qu'une publication de la méthode n'exige plus de changement de studio ».
- **Les listes propres au contrat** : « Des chaînes ouvertes, validées contre la méthode » (`knowledgeType`, le motif de clé).
- **Où le registre est gardé entre deux requêtes** : « Gardé par vault et rafraîchi quand il change, dit dans le nouvel ADR comme ne couvrant que les définitions de la méthode, jamais le contenu du vault ».

La décision sur les valeurs que la méthode ne sort pas encore (« Les garder marquées provisoires », `[déclaré]` aussi) est appliquée plus bas, sous « Provisoire ».

**Règle d'acceptation.** La méthode d'un vault est acceptée quand les trois conditions tiennent :

1. la version que la méthode lancée annonce se lit `X.Y.Z` et vaut 0.13.0 ou plus, et celle de `agf-method/manifest.toml` du vault aussi ; chaque cause de refus (paquet trop ancien, vault non migré) est nommée à part. [hypothèse] La seconde moitié est la lecture que la coordination fait de la décision « Seule la cible » (« un vault plus ancien est migré avant que studio ne l'ouvre »), que le product owner peut corriger ;
2. `agf-method ids patterns` répond `version` 1, `types` est un objet, chaque type a un `id_rule` qui est une chaîne et un `pattern` qui se compile (seule la valeur `living` de `id_rule` est interprétée : une valeur nouvelle d'une version future n'est pas un refus) ;
3. les types qui portent des questions et ceux qui portent des décisions, que la méthode nomme, sont des listes de noms qui sont tous des clés de `types`.

Aucun type, préfixe ni motif n'est comparé à une liste écrite dans le back end ; la règle ne compare qu'un plancher de version (0.13.0) et ne vérifie que la forme, dont la forme lexicale d'une clé. Une méthode qui ne passe pas ces trois conditions, ou un vault en dessous de la 0.13.0, rend indisponible toute lecture qui a besoin du registre ; la réponse garde l'indisponibilité qui existe déjà, sans nouveau code (un code serait un changement de contrat), et la ligne du journal nomme la cause : paquet trop ancien, vault non migré ou forme refusée ; aucun repli permissif. La liste des artefacts n'a pas besoin du registre et répond toujours.

**Le registre.** Le registre est : la version de la méthode, les types et leur `id_rule` et `pattern`, les deux ensembles de noms de types. Il est gardé par vault, entre deux requêtes, et relu quand changent les fichiers de la méthode installée dans ce vault que couvre l'empreinte de l'aide de la méthode, ou la commande lancée : la clé de rafraîchissement porte aussi l'identité du fichier de lancement (chemin, taille et date de modification). Limite : la version et les deux ensembles de noms viennent du paquet de la commande lancée, hors du vault ; un paquet remplacé sur place sans que le fichier de lancement change n'est vu qu'au démarrage suivant. Il ne couvre que les définitions de la méthode, jamais le contenu du vault : un artefact, une entrée, un lien ou un statut ne s'y trouvent pas, et leur lecture reste fraîche. Le registre passe par le limiteur unique d'`adr-015` comme tout lancement de la commande.

**Les clés.** Une clé est valide quand elle correspond, sur toute la chaîne, au `pattern` d'un type du registre de la méthode installée. Un contrôle lexical court passe avant tout processus : `[a-z][a-z0-9-]{0,127}`. Le contrat n'énumère plus les types ni les préfixes : `knowledgeType` et le type de ligne de progression sont des chaînes ouvertes, validées par le back end contre le registre. Une valeur déjà enregistrée dans une conversation reste lisible.

**Provisoire.** Les deux ensembles de noms (types qui portent des questions, types qui portent des décisions) ne sortent d'aucune commande de la méthode : le back end les lit encore par le paquet Python de la méthode, à titre provisoire au sens d'`adr-015` (« la lacune est un feedback pour agf-method »). L'écart est déposé auprès d'agf-method (umbrella `delivery/inbox/feedback.md`, entrée du 2026-11-11). Aucun code de la méthode n'est modifié ici.

**Ce que cet adr change dans `adr-015` et `adr-016`, qui restent `accepted` pour le reste.** Un adr accepté n'est jamais réécrit ; les phrases ci-dessous sont remplacées par la règle de cet adr, et rien d'autre de ces deux adrs ne change.

- `adr-015`, « Arguments validés », phrase sur le validateur unique : « Un seul validateur sert la liste, le détail, les liens, l'historique et les lectures de questions, et leurs schémas de clé OpenAPI l'adoptent ensemble. » Un seul validateur, celui du registre, sert toujours les lectures ; les schémas de clé OpenAPI n'adoptent plus ce validateur : ils ne portent que le contrôle lexical ou aucun motif, et le back end valide la clé contre la méthode (« Les clés », ci-dessus). La première phrase du même paragraphe (« chaque clé contre les motifs complets par type que donne `agf-method ids patterns` de la méthode installée ») est conservée : elle décrit ce que cet adr rend vrai dans le code.
- `adr-015`, « Mutualisation », dernière phrase de la ligne sur la fin d'une agrégation : « La fin d'une agrégation retire son entrée ; aucun cache entre agrégations. » Elle ne s'applique pas au registre de la méthode : celui-ci est gardé par vault (« Le registre »). Elle continue de valoir pour tout résultat de lecture du vault.
- `adr-016`, « Questions de la reprise », première phrase : « Le back end connaît les types qui portent des questions (treize), ceux qui portent seulement des décisions (requirement, product-glossary) et ceux qui ne portent aucune entrée (adr, source). » Le back end ne connaît plus aucun de ces ensembles : il les lit chez la méthode installée.
- `adr-016`, « Questions de la reprise », deuxième phrase : « Avant de servir la reprise d'un vault, il lit `QUESTION_TYPES` et `DECISION_TYPES` du package de la méthode réellement invoqué et la version de la méthode, et les compare à ces ensembles : une version que le back end ne prend pas en charge, un type inconnu ou personnalisé, une définition absente ou une différence entre les ensembles rend la reprise indisponible jusqu'à adaptation explicite du back end. » Le back end lit toujours les deux ensembles et la version, mais ne les compare à aucun ensemble écrit chez lui : la règle d'acceptation décide, et un type inconnu mais bien formé est un type de la méthode.
- `adr-015`, « Arguments validés » : « Les paramètres sont validés avant tout processus ». Désormais le contrôle lexical court passe avant tout processus ; le contrôle contre les motifs du registre peut demander de lire d'abord le registre, qui est un lancement de la méthode (par le limiteur, une fois par vault tant que rien ne change).
- `adr-016`, « Questions de la reprise » : « Une clé valide existante d'un type sans questions donne `question-not-found`, sans appel à la méthode ». La réponse ne change pas et la lecture des questions n'appelle pas la méthode ; mais savoir que la clé est valide peut demander de lire d'abord le registre.
- `adr-016`, « Types, statuts, liens » : « Les cinq documents vivants ont pour clé leur nom de type (prd, architecture, design, experience, product-glossary). » Vraie avec la 0.14.0 ; le back end ne la porte plus comme une liste : les documents vivants sont les types dont `id_rule` vaut `living` dans le registre.

## Pourquoi

[déclaré] Les décisions du product owner ci-dessus. Elles prolongent prd#d54 : studio est un viewer qui n'ajoute aucune logique propre, donc une liste de versions, de types ou de motifs qu'il écrit lui-même est une logique de plus qui diverge dès que la méthode change.

[observé] Aujourd'hui `SupportedMethodVersions` vaut `Set.of("0.11.0","0.12.0")` et `MethodQuestionReader.validateRegistry` compare la version, les treize types de questions, les types de décisions et la liste complète des motifs de `ids patterns` à des ensembles écrits en Java (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/method/SupportedMethodVersions.java`, `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/MethodQuestionReader.java`) ; `ArtifactKey` porte une expression avec chaque préfixe, copiée six fois dans `contracts/openapi.yaml`. Une méthode 0.13.0 ou 0.14.0 est donc refusée, et `kpi` y est encore un type. La 0.13.0 est la rupture : `kpi` devient `outcome` et un vault 0.11 ou 0.12 demande une migration par la méthode ; c'est la borne basse de « Seule la cible ». [document] La 0.14.0 ne change aucun contrat d'artefact et aucune migration (CHANGELOG d'agf-method 0.14.0).

Alternatives écartées : mettre `0.13.0` et `0.14.0` dans la liste (chaque publication de la méthode exigerait une livraison de studio) ; attendre la 1.0.0 (version cible) ; accepter une version inconnue sans contrôle de forme (adr-015 refuse tout repli permissif) ; relire le registre à chaque requête (deux processus par lecture sur les cinq routes d'artefact, contre quatre places de processus) ; un cache de lecture du vault (hors de la décision : seules les définitions de la méthode sont gardées). Les empreintes des fichiers de la méthode servent déjà à rafraîchir l'aide de la méthode (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/method/MethodHelpSnapshots.java`).

Coût accepté : une sortie de la méthode dont la forme reste valide mais dont le sens change passe la règle d'acceptation. La promesse écrite de la méthode ne couvre que les réponses en lecture seule de `links` et de `entries` : elles commencent par `"version": 1` et une version ultérieure ajoute des clés sans en renommer ni retirer [document] (`knowledge/scripts.md` d'agf-method, ligne 27 à la v0.14.0) ; elle a été rompue une fois, dans `links interfaces` à la 0.13.0, que studio ne lit pas [observé]. `ids patterns` et les deux ensembles Python n'ont aucune promesse écrite : le contrôle de forme de la règle d'acceptation est leur seule protection. Les tests du back end gardent la forme des sorties enregistrées de la 0.14.0.

Reste hors de cet adr : la forme exacte du contrat (motif lexical ou aucun motif dans les schémas de clé, valeurs de `knowledgeType` des conversations) et ce que « fait » veut dire pour une ligne de progression, qui sont des lots suivants ; les écarts du code relativement à cet adr sont portés par les stories de la vague d'amélioration, pas écrits ici.
