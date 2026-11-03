---
id: ftr-014
type: feature
title: Faire évoluer son produit sur la plateforme partagée
status: draft
template_version: 7
slice: null
kpis: [kpi-001]
depends_on: [ftr-001, ftr-015]
---

# ftr-014 · Faire évoluer son produit sur la plateforme partagée

## Pourquoi

ftr-002 livre la conversation avec le super agent sur le poste (tranche locale, `prd#d32`). Ce qui requiert des utilisateurs, une persistance et un serveur partagé est séparé d'elle : la liste et la reprise des conversations avec leur rétention, la mesure de `kpi-001` et le parcours de plateforme d'`adr-024` [document].
La conservation des journaux de la méthode est exclue depuis le retrait de req-055 et l'abandon de sty-030.

## Résultat attendu

Les membres d'une équipe retrouvent leurs conversations sur le serveur partagé, reprennent celles dont l'exécution est suspendue et distinguent un abandon définitif ou une perte de travail ; l'équipe mesure `kpi-001` à partir de ces conversations.

| KPI | Valeur de départ | Cible | Date cible | Garde-fou |
|---|---|---|---|---|
| kpi-001 | référence de kpi-001 (0 par semaine) | chaque membre de l'équipe d'agf-studio actif avec le super agent chaque semaine, pendant quatre semaines consécutives `[déclaré]` (`kpi-001#d1`) | les quatre semaines consécutives comptées à partir de la première semaine entière qui suit le passage de ftr-014 à `done` | repris de ftr-002 (`kpi-001#d1`) |

## Périmètre

**Dans le périmètre**

- La liste des conversations avec leur état, la reprise après suspension et l'abandon explicite définitif (`req-053`). La rétention du pod ne clôt pas la conversation.
- La mesure de `kpi-001` sur les conversations avec un pseudonyme stable, compté une seule fois entre espaces (`req-054`, `req-057`, `cap-mesure-usage#d2`).
- Le parcours de plateforme de la fin de workflow : pod par conversation pour toute sa vie, branche poussée après chaque commit approuvé, rebase et avance rapide seule, résolution de conflit par le super agent, contrôle de tout le vault (`adr-024`) `[hypothèse]`, à découper à l'acceptation.

**Hors périmètre**

- La conversation locale et sa fin de workflow sur le poste : ftr-002.
- Inviter un membre dans une conversation : ftr-017 ; la connexion et l'habilitation : ftr-001 ; les rôles et le changement entre plusieurs espaces : ftr-026.
- Copier ou conserver les journaux d'agf-method : req-055 est retired et sty-030 dropped.

**Contraintes**

- Son activation s'appuie sur le runtime isolé et durable de ftr-015 ; sa préparation peut avancer avant sa livraison.
- Les accords de l'entreprise sur EKS, MongoDB et la sécurité sont attendus (`architecture#q27` à `architecture#q31`).

## Évolutions d'interface

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| `conversations` | `ftr-015:conversations-v2.json` | compatible | — |

Réutiliser la famille durable de ftr-015 ; l'habilitation et le déploiement partagés sont à vérifier avant acceptation, sans reprendre les sémantiques v1 éphémères.

## Terminé quand

1. Une conversation suspendue se reprend depuis la liste avec son travail conservé (`req-053#ac2`).
2. La liste, l'abandon définitif, la perte explicite et la suspension satisfont req-053#ac1, req-053#ac3, req-053#ac4 et req-053#ac5.
3. `kpi-001` distingue l'activité avec un agent d'une simple ouverture de l'application (req-054#ac1, req-054#ac2, req-054#ac3).
4. Un membre actif dans plusieurs espaces compte une seule fois dans la semaine, deux personnes distinctes restent distinctes (req-057#ac1, req-057#ac2).
5. Le déploiement partagé démontre les garanties de reprise, d'isolation et de cohérence de ftr-015 sur ses pods ; une preuve locale seule ne valide pas la plateforme partagée.

## Hypothèses

- Le contenu précis de la tranche plateforme (hors sty-028, sty-029, sty-030) se fixe à l'acceptation de la feature, quand l'auxiliaire git d'`adr-025` existera [hypothèse].

## Décisions

- **d1** · 2026-11-01 · ftr-014 est créée à partir de la tranche plateforme de ftr-002 (décision ftr-002 du 2026-11-01) : elle reçoit sty-028, sty-029, sty-030 et kpi-001. Elle reste en brouillon : son périmètre se fixe quand l'auxiliaire git et le pod Docker d'adr-025 existeront et que l'entreprise aura répondu sur EKS, MongoDB et la sécurité (architecture#q27 à q31).
  - Raison : Consigner l'origine de la feature et ce qu'elle attend avant son acceptation.
  - Décidé par : PM
- **d2** · 2026-11-01 · Le périmètre cible suit req-053#d3 et les décisions acceptées adr-024/025 : une suspension se reprend, l’abandon utilisateur confirmé clôt définitivement. La famille publique v2 de ftr-015 remplace comme référence cible les anciens contrats v1 ; ftr-014 reste draft, son acceptation exige les preuves partagées. sty-028 est revenue draft et son prérequis inter-feature obsolète sty-023 est retiré ; la livraison partagée reste dépendante de ftr-015.
  - Raison : Correction autorisée par l’orchestrateur du conflit entre les choix du 2026-10-21 et les décisions acceptées du 2026-11-01 ; aucune suppression d’un comportement livré en v1 ni preuve partagée inventée.
  - Décidé par : reviewer
- **d3** · 2026-11-03 · [déclaré] ftr-014 n'est pas acceptée maintenant, et sty-029#q1 reste ouverte et bloquante. L'acceptation attend quatre réponses : (a) la source du KPI, à choisir entre le UsageEventPort d'adr-018 (événements d'usage écrits, avec pseudonyme et rôle) et la limite « conversations seulement » de cap-mesure-usage#d2 ; (b) une source du rôle product owner / business analyst, les espaces ne connaissant que les rôles user et viewer ; (c) une route de lecture ou un contrat pour kpi-001, qui n'en a aucun ; (d) les points devops ftr-014#q1 et ftr-014#q2 (horloge du back end, second poste, noms de propriétés à confirmer). Ensuite, sty-029 est réécrite sur le journal durable de ftr-015 (le journal garde data comme une chaîne JSON opaque, voir sty-029#d9), puis relue par une nouvelle revue indépendante avant tout ready. Cette décision ne tranche aucun des quatre points et ne change aucun statut.
  - Raison : [déclaré] Direction donnée par l'orchestrateur, sur la délégation du product owner du 2026-11-03, exécutée sans humain dans la boucle : le product manager n'a pas accepté ni refusé la feature, et aucun rôle n'a participé à cette décision. [document] sty-029#d9 (cinq conflits relevés par le constructeur : points a à e, dont (b) adr-018 contre cap-mesure-usage#d2, (c) le rôle sans source et (d) l'absence de route), sty-029#q1, ftr-014#d1 et ftr-014#d2 (l'acceptation exige les preuves partagées). [hypothèse] Le point (e) de sty-029#d9 (propriétés agf-studio.local-user.* et /internal/clock) est repris par les points devops (d), non séparément.
  - Décidé par : exécution headless

## Questions ouvertes

- **q1** · 2026-10-23 · open · l'étape devops est partielle : J'ai câblé dans la pile les deux besoins du testeur (horloge du back end et second poste), mais le back end n'existe pas encore de ce côté. Les noms de propriétés et la route de l'horloge sont des hypothèses que le builder du back end doit implémenter. Je n'ai touché que `compose.yaml` et `ci/acceptance`, jamais les scénarios. La pile n'a pas été validée : il n'y a ni Docker ni shellcheck ici. `bash -n ci/acceptance` passe. Aucun `ports:`, `container_name:` ni `name:` n'a été ajouté. | Horloge : `ci/acceptance` exporte `AGF_CLOCK_URL=http://agf-studio-back:8080/internal/clock` (POST `{"now":...}`, DELETE). Hypothèse du testeur, reprise telle quelle : le chemin `/internal/clock` est de moi. Le back end doit l'exposer quand `AGFSTUDIO_CLOCK_CONTROLENABLED=true` (posée dans `compose.yaml`), dater les événements d'usage (`week`) et calculer kpi-001 avec cette horloge. | Horloge partagée : le premier back end et le second poste sont deux JVM. Pour que `TC-sty-029-06` compte l'ouverture du second poste dans la semaine réglée, l'état de l'horloge doit être gardé dans la MongoDB commune et relu par les deux back ends. Sinon le second poste date avec l'heure réelle et le test échoue. Je n'ai rien à changer côté scénario. | Second poste : service `agf-studio-back-second` (même image, même base MongoDB, même vault en lecture seule, sans front). `ci/acceptance` exporte `AGF_SECOND_API_URL=http://agf-studio-back-second:8080`, `AGF_SECOND_GIT_IDENTITY` (par défaut `dev-b`) et `AGF_SECOND_USER_ROLE` (par défaut `business-analyst`). `GET /api/v1/spaces` sur ce poste doit répondre 200 sans message à un agent. | Identité et rôle : le back end n'a pas encore d'`application.yml`. Hypothèse de noms : `AGFSTUDIO_LOCALUSER_GITIDENTITY` et `AGFSTUDIO_LOCALUSER_ROLE`, posées sur les deux back ends. Le premier poste prend `dev-a` / `product-owner` (`AGF_GIT_IDENTITY`, `AGF_USER_ROLE`, déjà les défauts des tests, désormais exportées aussi par `ci/acceptance`). À confirmer ou à renommer par le builder du back end. | À CONFIRMER (testeur) : la forme des appels (POST/DELETE sur l'URL de l'horloge, `GET /api/v1/spaces` comme « ouvrir l'application ») reste l'hypothèse du testeur. Je ne l'ai pas validée contre un back end existant. | Non fait : build de l'image et démarrage de la pile. Il faut lancer `docker compose config` sur l'hôte, sans `AGF_STACK_DATA_DIR`, pour vérifier que la variable obligatoire est bien refusée. ; constat du testeur : DEVOPS: la pile doit exposer l'horloge du back end pour req-054#ac1 et #ac2 (TC-sty-029-06 et -07). Variable `AGF_CLOCK_URL`. `POST` avec le corps `{"now":"<instant ISO-8601>"}` règle l'horloge, `DELETE` la remet à l'heure réelle. Le back end doit dater ses événements d'usage (champ `week`) et calculer kpi-001 avec cette horloge. [À CONFIRMER : la forme de l'appel est une hypothèse du testeur.]
  - Posée par : exécution headless
  - Responsable : devops
  - Bloquante : non
  - Venue de : ftr-002#q14
- **q2** · 2026-10-23 · open · l'étape devops est partielle : J'ai câblé dans la pile les deux besoins du testeur (horloge du back end et second poste), mais le back end n'existe pas encore de ce côté. Les noms de propriétés et la route de l'horloge sont des hypothèses que le builder du back end doit implémenter. Je n'ai touché que `compose.yaml` et `ci/acceptance`, jamais les scénarios. La pile n'a pas été validée : il n'y a ni Docker ni shellcheck ici. `bash -n ci/acceptance` passe. Aucun `ports:`, `container_name:` ni `name:` n'a été ajouté. | Horloge : `ci/acceptance` exporte `AGF_CLOCK_URL=http://agf-studio-back:8080/internal/clock` (POST `{"now":...}`, DELETE). Hypothèse du testeur, reprise telle quelle : le chemin `/internal/clock` est de moi. Le back end doit l'exposer quand `AGFSTUDIO_CLOCK_CONTROLENABLED=true` (posée dans `compose.yaml`), dater les événements d'usage (`week`) et calculer kpi-001 avec cette horloge. | Horloge partagée : le premier back end et le second poste sont deux JVM. Pour que `TC-sty-029-06` compte l'ouverture du second poste dans la semaine réglée, l'état de l'horloge doit être gardé dans la MongoDB commune et relu par les deux back ends. Sinon le second poste date avec l'heure réelle et le test échoue. Je n'ai rien à changer côté scénario. | Second poste : service `agf-studio-back-second` (même image, même base MongoDB, même vault en lecture seule, sans front). `ci/acceptance` exporte `AGF_SECOND_API_URL=http://agf-studio-back-second:8080`, `AGF_SECOND_GIT_IDENTITY` (par défaut `dev-b`) et `AGF_SECOND_USER_ROLE` (par défaut `business-analyst`). `GET /api/v1/spaces` sur ce poste doit répondre 200 sans message à un agent. | Identité et rôle : le back end n'a pas encore d'`application.yml`. Hypothèse de noms : `AGFSTUDIO_LOCALUSER_GITIDENTITY` et `AGFSTUDIO_LOCALUSER_ROLE`, posées sur les deux back ends. Le premier poste prend `dev-a` / `product-owner` (`AGF_GIT_IDENTITY`, `AGF_USER_ROLE`, déjà les défauts des tests, désormais exportées aussi par `ci/acceptance`). À confirmer ou à renommer par le builder du back end. | À CONFIRMER (testeur) : la forme des appels (POST/DELETE sur l'URL de l'horloge, `GET /api/v1/spaces` comme « ouvrir l'application ») reste l'hypothèse du testeur. Je ne l'ai pas validée contre un back end existant. | Non fait : build de l'image et démarrage de la pile. Il faut lancer `docker compose config` sur l'hôte, sans `AGF_STACK_DATA_DIR`, pour vérifier que la variable obligatoire est bien refusée. ; constat du testeur : DEVOPS: la pile doit fournir un second poste, de rôle business-analyst, pour req-054#ac1 (TC-sty-029-06). Un second back end sur la même base MongoDB, joignable par `AGF_SECOND_API_URL`, avec `AGF_SECOND_GIT_IDENTITY` (identité distincte de `AGF_GIT_IDENTITY`) et `AGF_SECOND_USER_ROLE=business-analyst`. `GET /api/v1/spaces` sur ce poste doit compter comme « ouvrir l'application » sans message à un agent. [À CONFIRMER : la forme de l'appel est une hypothèse du testeur.]
  - Posée par : exécution headless
  - Responsable : devops
  - Bloquante : non
  - Venue de : ftr-002#q15
