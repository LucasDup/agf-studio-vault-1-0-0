---
id: cap-administration
type: capability
title: Administration et configuration
status: active
template_version: 3
---

# cap-administration · Administration et configuration

## Finalité

**Intention :** Un Admin peut raccorder un dépôt Git à la plateforme, configurer le mapping entre rôles et groupes d'annuaire, exploiter et surveiller le produit, sans jamais lire le contenu des artefacts.

**Réussite :** Le dépôt est indexé et accessible, les rôles et groupes sont correctement appliqués, les alertes système remontent au Système ou à des outils externes, et aucune tentative de contourner la séparation Admin/contenu n'est possible.

## Utilisateurs servis

- **Admin** : configure les connexions Git, gère les accès par rôle et groupe, surveille l'état du système et le journal technique.

## Frontière

**Inclut :**

- Configuration de la connexion au dépôt Git (URL, authentification en lecture seule, secret webhook).
- Configuration du mapping utilisateur : groupes de l'annuaire vers rôles du produit.
- Création de projets (raccordement d'un dépôt).
- Surveillance du statut de synchronisation et d'indexation.
- Interface de lecture du journal système (alertes, changements, erreurs, tentatives refusées).
- Gestion de la rétention du journal système.
- Webhooks avec authentification HMAC-SHA256, relayés vers Webhook Git ou polling.

**N'inclut pas :**

- Lecture du contenu des artefacts, même pour dépannage.
- Modification d'un artefact ou création de branche.
- Édition directe du journal : immutable.
- Gestion des rôles utilisateurs individuels (c'est l'annuaire qui les attribue).

## Provenance

- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/admin/ProjectOnboardingController.java` `[observé]`
- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/admin/SystemLogController.java` `[observé]`
- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/webhook/GitWebhookController.java` `[observé]`
- Code : `bmad-ihm:db/migration/V000000000001__create_system_log.sql` `[observé]`
- Planification : BMAD PRD, FR13, FR41, FR44 (2026-10-14) `[document]`

## Questions ouvertes

- **q1** · 2026-10-20 · open · À propos de req-009 : comment le profil actif est-il choisi ? Le code ne définit aucun profil Spring ni activation de profil (recherche sans résultat dans bmad-ihm:backend/src et bmad-ihm:docker-compose.yml) [observé] : « dev » et « test » sont les noms imposés par la demande, mais aucun déploiement ne les pose aujourd'hui. Le job e2e:playwright de la CI lance le back end sans profil et sans EVENT_LOG_WRITER_DB_PASSWORD (bmad-ihm:.gitlab-ci.yml) [observé] : il échouerait au démarrage avec ce requirement tant qu'il ne pose pas le profil « test ».
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
- **q2** · 2026-10-20 · open · À propos de req-009 : d'autres valeurs de développement par défaut doivent-elles aussi bloquer le démarrage ? Le mot de passe de la base principale a une valeur par défaut dans la configuration (bmad-ihm:backend/src/main/resources/application.yml, spring.datasource.password) [observé] ; seul le rôle d'écriture du journal est visé par la demande (opp-004).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
- **q3** · 2026-10-20 · open · À propos de req-010 : quelles lectures de contenu Git sont visées et avec quelles valeurs par défaut ? Le fetch JGit de la capture de snapshot n'a aucun délai d'attente explicite (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/git/GitContentFetcherAdapter.java) [observé] ; seul le client des API Git a un délai de 2 s en connexion et 5 s en lecture (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/git/GitClientConfig.java) [observé] ; le clone d'indexation n'a pas été lu et reste à confirmer. Le coupe-circuit existant (3 appels, 50 % d'échecs, 60 s d'ouverture) ne protège que les appels à l'annuaire (bmad-ihm:backend/src/main/resources/application.yml) [observé]. [hypothèse] ces valeurs servent de référence ; elles ne sont fixées par aucune source. L'architecture ne tranche pas la résilience des appels sortants hors annuaire : seule architecture#q10 touche l'exploitation.
  - Posée par : exécution headless
  - Responsable : architecte
  - Bloquante : non
