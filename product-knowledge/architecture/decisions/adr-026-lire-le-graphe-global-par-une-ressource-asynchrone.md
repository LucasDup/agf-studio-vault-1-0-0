---
id: adr-026
type: adr
title: "Lire le graphe global par une ressource asynchrone autorisée et temporaire"
status: proposed
template_version: 1
kind: exception
supersedes: null
---

# adr-026 · Lire le graphe global par une ressource asynchrone autorisée et temporaire

## Porte sur

cap-navigation, ftr-016, req-023, vault-graph ; agf-studio-back:contracts/openapi.yaml et agf-studio-front:src/app/.

## Empêche

Un front qui attend le graphe pendant dix secondes sur une route synchrone quand le serveur répond seulement par un suivi, ou une lecture de suivi qui contourne l'autorisation du vault. Deux instances ne peuvent pas interpréter différemment le propriétaire, la révision ou l'expiration d'un résultat.

## Règle

**Transport.** [déclaré] La préparation de la tranche partagée suit les règles REST existantes, sans étendre adr-008 : réponses HTTP en moins d'une seconde, identifiants techniques UUID dans les URI et travail long asynchrone (`ck:2-architecture#2-3-conception-d-api-rest@a02aa42` [document]). POST `/api/v1/vault-graphs` reçoit le nom connu du vault et un `requestId` UUID aléatoire dans le corps, valide son autorisation et retourne 202 avec Location vers `/api/v1/vault-graphs/{requestId}`. Le suivi retourne 200 pendant le calcul et 303 avec Location vers `/api/v1/vault-graph-results/{requestId}` quand le résultat est prêt. Le navigateur emploie `Prefer: return=representation` : suivi 200 avec `state: completed` et `resultLocation`, puis GET explicite du résultat, comme le contrat de sty-099 ; aucune dépendance à la lecture d'un 303 opaque par Fetch. Le résultat retourne 200 et la projection complète. Aucun nom d'espace ni ID d'artefact n'est interpolé dans ces URI. Les réponses sont `Cache-Control: no-store`.

**Rejeu.** Le navigateur conserve le même `requestId` pour une intention tant que sa demande vit : une réponse de création perdue se retrouve par GET ou par répétition du même POST. L'admission partagée réserve atomiquement l'UUID et le corps normalisé avant de démarrer ; même propriétaire, UUID et corps retrouvent le même handle, sans nouveau job, budget ni expiration, autre corps répond 409. Un UUID d'un autre demandeur répond 404. La garantie de rejeu dure cinq minutes à compter de la première admission [hypothèse] ; au-delà, le client cesse toute répétition automatique et une nouvelle tentative explicite utilise un nouvel UUID. Une demande encore enregistrée mais expirée répond 404 et n'est jamais réactivée ; après purge l'identifiant n'est plus une clé de déduplication. Le contrat ne promet pas de déduplication éternelle.

**Autorisation.** [ADOPTÉ] Chaque opération, suivi, résultat et abandon compris, contrôle l'identité et le droit actuel de lire le vault avant toute donnée, comme `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/login/LoginAuthorization.java`. Le contrôle d'une route sans variable `{vault}` est explicite ; le simple intercepteur actuel ne suffit pas. Le handle appartient à son demandeur et ne lui donne aucun droit sur le vault. Un UUID inconnu ou détenu par un autre demandeur retourne 404 sans métadonnée. Une habilitation retirée refuse la lecture même si le résultat a déjà été produit ; un fournisseur de droits indisponible ferme l'accès (503). Les dépendances partagées ftr-001 (req-042) et ftr-003 doivent être prouvées ; l'adapter demo local n'est pas une habilitation partagée.

**Lecture.** [ADOPTÉ] Le traitement réutilise adr-015 : commandes `links artefacts` et `links graph`, limiteur commun, échéance de dix secondes et nettoyage inclus, mutualisation des lecteurs simultanés d'un vault, jamais de graphe local par nœud. Le verrou de clone d'adr-023 et une empreinte avant/après rattachent les deux sorties à une révision unique ; seuls les liens `kind: frontmatter` sont retenus selon cap-navigation#d1 et adr-016. Les primitives d'AgfMethodProgressReader sont réutilisables, pas son filtrage métier ni son appel `overview`. Les liens sont orientés, fusionnés par source/cible ; deux liens réciproques restent distincts, les auto-liens sont omis, comme req-022#ac8 et req-022#ac9 et GetArtifactGraphService [observé]. Aucun résultat partiel ou tronqué ne devient prêt. Le résultat porte cette révision opaque. La fin de calcul retire l'agrégation des candidats à la mutualisation ; une nouvelle intention ne réutilise pas un ancien résultat.

**Projection temporaire.** [déclaré] Le service de lecture du graphe est le seul écrivain du suivi et de sa projection dans MongoDB existant, séparés des conversations, du journal du runtime et des agrégats espace. C'est une copie dérivée temporaire de données du vault, exceptionnellement admise sous la portée ci-dessous, et non une absence de copie. La liste blanche est le DTO du contrat : révision opaque ; nœuds `key`, `type`, `title`, `status`, `missing` ; arêtes `source`, `target`, `fields`. Les métadonnées strictement nécessaires sont UUID de demande et de job, pseudonyme du propriétaire, identité interne du vault autorisé, empreinte du corps pour le rejeu, état, échéance et expiration. Aucun Markdown, frontmatter brut, chemin, jeton ou journal de méthode ; aucune API de modification de la projection. La projection est liée au vault, à la révision et au job ; seul un handle autorisé de ce job la lit. Aucune réutilisation entre vaults ou pour une nouvelle agrégation. Une autre instance retrouve l'état et le résultat sans affinité de session.

**Chiffrement et accès.** Le DTO est chiffré côté application avant stockage, en AES-256-GCM avec nonce unique et version de clé ; l'identité du vault, la révision et le job sont liés par les données authentifiées du chiffré. Les métadonnées nécessaires à l'autorisation, l'admission et l'expiration restent minimales ; aucun titre ni relation n'est indexé ou journalisé. Le compte MongoDB applicatif n'a pas de droit d'administration ; sessions d'agent et navigateur n'y accèdent jamais directement (req-031, req-032). Connexions navigateur/back end/MongoDB en TLS avec vérification du certificat (req-035). Les pins déjà hérités dans l'architecture s'appliquent : `ck:7-securite#7-3-chiffrement-des-donnees-en-base/approche-recommandee-chiffrement-cote-client-cse@3ef49c0`, `ck:7-securite#7-2-cryptographie/chiffrement-symetrique-aes-gcm-256-obligatoire@1fa9067`, `ck:7-securite#7-1-architecture-reseau/chiffrement-en-transit-obligatoire@0d3448b` [document]. L'inspection de la base et des journaux doit prouver l'absence des titres/relations en clair et des secrets ; la rotation conserve la capacité de lire les cinq minutes encore vivantes.

**Bornes et purge.** Le contrat propose cinq minutes depuis la première admission, jamais renouvelées par rejeu, polling ou lecture ; un demandeur rejoint un job avec au plus son expiration initiale. Chaque opération vérifie l'expiration avec l'heure serveur avant lecture du chiffré et émission. La durée de calcul reste dix secondes ; la mort du worker ou une écriture tardive ne produit jamais `completed` et ne relance pas le calcul. DELETE invalide immédiatement le handle et efface son résultat au dernier demandeur ; un conflit avec la fin ne le ressuscite pas. L'index TTL supprime physiquement les documents expirés, sans garantir une suppression instantanée ; un nettoyeur borné reprend les orphelins. Les documents non encore supprimés restent inaccessibles et comptent dans le budget stocké ; une panne de purge conduit au refus d'admission, pas à une croissance sans borne. Le contrat borne octets stockés, sorties CLI, mémoire de calcul/transfert, jobs et handles ; aucun plafond de nœuds ni résultat tronqué. Les limites proposées sont à vérifier sous charge avant gel, y compris transfert en moins d'une seconde. Les sauvegardes doivent exclure cette projection temporaire ; à défaut l'expiration de l'application ne constitue pas une preuve de suppression des copies de sauvegarde et la livraison reste bloquée.

## Pourquoi

Le coordinateur a retenu une interface partagée conforme et MongoDB existant [déclaré] (ftr-016#d2, ftr-016#d3). La mémoire d'une seule instance imposerait une affinité et perdrait le résultat ; un nouveau stockage ajouterait une dépendance. Le DTO chiffré et borné permet le transfert multi-instance sans créer de second référentiel éditable. MongoDB 8.0.12 est épinglé dans agf-studio-back:ci/mongo et agf-studio-back:ci/runtime-mongo, Spring Boot 3.5.3 dans agf-studio-back:pom.xml [observé] ; le déploiement Atlas cible reste soumis à architecture#q29 et architecture#q32, sans nouvelle promesse de version. Le lecteur existant borne déjà les sorties et la révision, mais la proposition exige aussi le comptage en flux avant accumulation et les réservations partagées.

## Depuis

2026-11-02

## Décidé par

exécution headless, proposition sur instruction explicite du coordinateur ; acceptation réservée à la revue indépendante.

## Portée de l'exception

Uniquement ftr-016 et vault-graph : exception à la phrase « Aucun artefact du vault n'est copié en base » d'adr-018, pour la projection dérivée de transfert définie ci-dessus et durant sa rétention bornée. adr-018 reste accepté et n'est pas remplacé ; tous ses autres invariants restent applicables. La lecture respecte adr-015, adr-016 et adr-023 ; l'examen des dépendances gouvernantes a identifié ftr-003 et ftr-006 (lecture et graphe local), sans changer leurs comportements. Aucun journal, stockage analytique, recherche sur la projection ou copie de Markdown n'entre dans cette exception. Les corps d'artefacts demeurent uniquement dans le vault.

## Risque et parades

Fuite de titres et de relations : chiffrement applicatif, droit actuel contrôlé sur chaque accès, propriétaire du handle et absence de cache/log de contenu. Divergence ou copie durable : aucune édition, aucune réutilisation après le job, révision immuable, expiration applicative et TTL, exclusion des sauvegardes à prouver. Épuisement de ressources : budgets réservés atomiquement avant admission, streaming borné et refus complet ; la perte d'une instance laisse un résultat indisponible, jamais reconstruit implicitement. Les budgets et les cinq minutes sont des propositions [hypothèse], non une preuve de capacité ni une acceptation de l'exception.

## À revoir avant le

2026-11-16
