---
id: ftr-014
type: feature
title: Faire évoluer son produit sur la plateforme partagée
status: draft
template_version: 8
slice: null
budget_days: null
opportunity: null
outcomes: [out-001]
depends_on: [ftr-001, ftr-015]
---

# ftr-014 · Faire évoluer son produit sur la plateforme partagée

## Pourquoi

ftr-002 livre la conversation avec le super agent sur le poste (tranche locale, `prd#d32`). Ce qui requiert des utilisateurs, une persistance et un serveur partagé est séparé d'elle : la liste et la reprise des conversations avec leur rétention, la mesure de `out-001` et le parcours de plateforme d'`adr-028` [document].
La conservation des journaux de la méthode est exclue depuis le retrait de req-055 et l'abandon de sty-030.

## Résultat attendu

Les membres d'une équipe retrouvent leurs conversations sur le serveur partagé, reprennent celles dont l'exécution est suspendue et distinguent un abandon définitif ou une perte de travail ; l'équipe mesure `out-001` à partir de ces conversations.

| KPI | Valeur de départ | Cible | Date cible | Garde-fou |
|---|---|---|---|---|
| out-001 | référence de out-001 (0 par semaine) | chaque membre de l'équipe d'agf-studio actif avec le super agent chaque semaine, pendant quatre semaines consécutives `[déclaré]` (`out-001#d1`) | les quatre semaines consécutives comptées à partir de la première semaine entière qui suit le passage de ftr-014 à `done` | repris de ftr-002 (`out-001#d1`) |

## Solution

**Dans le périmètre**

- La liste des conversations avec leur état, la reprise après suspension et l'abandon explicite définitif (`req-053`). La rétention du pod ne clôt pas la conversation.
- La mesure de `out-001` sur les conversations avec un pseudonyme stable, compté une seule fois entre espaces (`req-054`, `req-057`, `cap-mesure-usage#d2`).
- Le parcours de plateforme de la fin de workflow : pod par conversation pour toute sa vie, branche poussée après chaque commit approuvé, rebase et avance rapide seule, résolution de conflit par le super agent, contrôle de tout le vault (`adr-028`) `[hypothèse]`, à découper à l'acceptation.

**Exclu**

- La conversation locale et sa fin de workflow sur le poste : ftr-002.
- Inviter un membre dans une conversation : ftr-017 ; la connexion et l'habilitation : ftr-001 ; les rôles et le changement entre plusieurs espaces : ftr-026.
- Copier ou conserver les journaux d'agf-method : req-055 est retired et sty-030 dropped.

**Contraintes et pièges**

- Son activation s'appuie sur le runtime isolé et durable de ftr-015 ; sa préparation peut avancer avant sa livraison.
- Les accords de l'entreprise sur GitLab (`architecture#q27`), MongoDB (`architecture#q29`) et GitHub OAuth (`architecture#q31`) sont donnés (2026-11-03) ; les pratiques EKS, Kubernetes et CloudFront (`architecture#q28`) restent attendues avant les stories de déploiement partagé, pas pour accepter le périmètre.

## Évolutions d'interface

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| `conversations` | `ftr-015:conversations-v2.json` | compatible | — |

Réutiliser la famille durable de ftr-015 ; l'habilitation et le déploiement partagés sont à vérifier avant acceptation, sans reprendre les sémantiques v1 éphémères.

## Terminé quand

1. Une conversation suspendue se reprend depuis la liste avec son travail conservé (`req-053#ac2`).
2. La liste, l'abandon définitif, la perte explicite et la suspension satisfont req-053#ac1, req-053#ac3, req-053#ac4 et req-053#ac5.
3. `out-001` distingue l'activité avec un agent d'une simple ouverture de l'application (req-054#ac1, req-054#ac2, req-054#ac3).
4. Un membre actif dans plusieurs espaces compte une seule fois dans la semaine, deux personnes distinctes restent distinctes (req-057#ac1, req-057#ac2).
5. Le déploiement partagé démontre les garanties de reprise, d'isolation et de cohérence de ftr-015 sur ses pods ; une preuve locale seule ne valide pas la plateforme partagée.

## Hypothèses

- Le contenu précis de la tranche plateforme (hors sty-028, sty-029, sty-030) se fixe à l'acceptation de la feature, quand l'auxiliaire git d'`adr-025` existera [hypothèse].

## Décisions

- **d1** · 2026-11-01 · ftr-014 est créée à partir de la tranche plateforme de ftr-002 (décision ftr-002 du 2026-11-01) : elle reçoit sty-028, sty-029, sty-030 et out-001. Elle reste en brouillon : son périmètre se fixe quand l'auxiliaire git et le pod Docker d'adr-025 existeront et que l'entreprise aura répondu sur EKS, MongoDB et la sécurité (architecture#q27 à q31).
  - Raison : Consigner l'origine de la feature et ce qu'elle attend avant son acceptation.
  - Décidé par : PM
- **d2** · 2026-11-01 · Le périmètre cible suit req-053#d3 et les décisions acceptées adr-024/025 : une suspension se reprend, l’abandon utilisateur confirmé clôt définitivement. La famille publique v2 de ftr-015 remplace comme référence cible les anciens contrats v1 ; ftr-014 reste draft, son acceptation exige les preuves partagées. sty-028 est revenue draft et son prérequis inter-feature obsolète sty-023 est retiré ; la livraison partagée reste dépendante de ftr-015.
  - Raison : Correction autorisée par l’orchestrateur du conflit entre les choix du 2026-10-21 et les décisions acceptées du 2026-11-01 ; aucune suppression d’un comportement livré en v1 ni preuve partagée inventée.
  - Décidé par : reviewer
- **d3** · 2026-11-03 · [déclaré] ftr-014 n'est pas acceptée maintenant, et sty-029#q1 reste ouverte et bloquante. L'acceptation attend quatre réponses : (a) la source du KPI, à choisir entre le UsageEventPort d'adr-018 (événements d'usage écrits, avec pseudonyme et rôle) et la limite « conversations seulement » de cap-mesure-usage#d2 ; (b) une source du rôle product owner / business analyst, les espaces ne connaissant que les rôles user et viewer ; (c) une route de lecture ou un contrat pour out-001, qui n'en a aucun ; (d) les points devops ftr-014#q1 et ftr-014#q2 (horloge du back end, second poste, noms de propriétés à confirmer). Ensuite, sty-029 est réécrite sur le journal durable de ftr-015 (le journal garde data comme une chaîne JSON opaque, voir sty-029#d9), puis relue par une nouvelle revue indépendante avant tout ready. Cette décision ne tranche aucun des quatre points et ne change aucun statut.
  - Raison : [déclaré] Direction donnée par l'orchestrateur, sur la délégation du product owner du 2026-11-03, exécutée sans humain dans la boucle : le product manager n'a pas accepté ni refusé la feature, et aucun rôle n'a participé à cette décision. [document] sty-029#d9 (cinq conflits relevés par le constructeur : points a à e, dont (b) adr-018 contre cap-mesure-usage#d2, (c) le rôle sans source et (d) l'absence de route), sty-029#q1, ftr-014#d1 et ftr-014#d2 (l'acceptation exige les preuves partagées). [hypothèse] Le point (e) de sty-029#d9 (propriétés agf-studio.local-user.* et /internal/clock) est repris par les points devops (d), non séparément.
  - Décidé par : exécution headless
- **d4** · 2026-11-03 · [déclaré] (product owner d'agf-studio, 2026-11-03) Réponse à ftr-014#d3, points (a) à (c). (a) Source de out-001 : option 1, les événements d'usage sont écrits, avec le pseudonyme stable de l'utilisateur, par le UsageEventPort d'adr-018 ; cela remplace la limite « conversations seulement » de cap-mesure-usage#d2 (cap-mesure-usage#d3). (b) out-001 abandonne le rôle : le décompte hebdomadaire se fait par pseudonyme seul, sans distinction entre product owner et business analyst (out-001#d3, req-054#d4, req-057#d3, sty-029#d11). (c) Lecture de out-001 : il n'y a ni route de lecture ni contrat ; out-001 se construit à partir des journaux, c'est-à-dire des événements d'usage écrits, et il n'y a aucune API à ajouter.
  - Raison : Décision prise en personne par le product owner le 2026-11-03, dans la conversation avec l'analyste ; ce n'est pas une décision headless. Elle tranche les points (a), (b) et (c) de ftr-014#d3 ; sty-029#d9 (points b, c, d) les avait relevés. Les scénarios d'acceptation qui emploient un rôle business analyst (TC-sty-029-06 et TC-sty-029-07 du dépôt de tests) n'en ont plus besoin ; ils ne sont pas modifiés ici, les tests vivant hors du vault.
  - Décidé par : product owner d'agf-studio
- **d5** · 2026-11-03 · [déclaré] (product owner d'agf-studio, 2026-11-03) Réponse à ftr-014#d3, point (d), et aux questions ftr-014#q1 et ftr-014#q2 : les propositions devops sont acceptées telles quelles. ftr-014#q1 : l'horloge de test du back end, POST et DELETE sur /internal/clock, active quand AGFSTUDIO_CLOCK_CONTROLENABLED vaut true. ftr-014#q2 : le second poste, service agf-studio-back-second, avec les noms de propriétés AGFSTUDIO_LOCALUSER_* proposés. La variable de rôle du second poste (AGF_SECOND_USER_ROLE, et la propriété AGFSTUDIO_LOCALUSER_ROLE de ce poste) devient inutile, out-001 ne distinguant plus de rôle (ftr-014#d4).
  - Raison : Décision prise en personne par le product owner le 2026-11-03. Le devops qui avait posé ces questions les avait formulées comme des hypothèses à confirmer ; la confirmation vient du product owner. Le constat est celui de l'analyste, exécution headless : seule la variable de rôle du second poste est dite inutile par le product owner ; le rôle du premier poste (AGF_USER_ROLE) n'est pas tranché ici.
  - Décidé par : product owner d'agf-studio
- **d7** · 2026-11-03 · [document] ftr-014#d3 est résolue sur ses points (a) à (d) par les décisions du product owner du 2026-11-03 (ftr-014#d4, ftr-014#d5) ; ftr-014 reste draft et n'est pas acceptée. Débloqué : la source et la forme de out-001 (événements d'usage par UsageEventPort, pseudonyme seul, sans rôle, sans route ni contrat), les requirements req-054 et req-057 réécrits sans rôle, le câblage devops de l'horloge et du second poste (ftr-014#q1 et ftr-014#q2 closes), et trois accords de l'entreprise (architecture#q27, q29 et q31 répondues). Reste avant `validated` : (1) les listes de contrôle de la feature et des requirements ; (2) la revue edge-case-hunter ; (3) la revue de l'architecte ; (4) les features prérequises ftr-001 (draft) et ftr-015 (in-progress) ; (5) architecture#q28 (EKS, Kubernetes, CloudFront), non nécessaire pour accepter le périmètre de ftr-014 mais à répondre avant de construire les stories de déploiement partagé (« Terminé quand » n° 5), le product owner la donnera plus tard. sty-029 reste blocked : sty-029#q1 demande l'acceptation de ftr-014, qui n'a pas eu lieu. Aucun statut n'est changé.
  - Raison : Synthèse de l'analyste, exécution headless, sur instruction du product owner du 2026-11-03 ; les réponses résumées sont les siennes. [hypothèse] Les listes de contrôle ne sont pas relancées ici. adr-018 écrit encore que l'événement d'usage porte « le pseudonyme et le rôle » : l'architecte doit l'aligner (out-001#d3), ce que cette exécution n'a pas fait, un adr accepté n'étant pas à modifier par l'analyste. Le titre et le nom de fichier de out-001 gardent « product owners et business analysts ». Remplace ftr-014#d6, dont l'attribution au product owner en tête de texte était fautive.
  - Remplace : ftr-014#d6
  - Décidé par : exécution headless
_1 décision remplacée, voir l'historique._

- **d8** · 2026-11-05 · adr-028 remplace adr-024 (acceptée le 2026-11-05) ; les règles citées sont inchangées, seul l'ordre de la clôture change.
  - Raison : Mise à jour de la citation dans la description de la feature.
  - Décidé par : PM

## Questions ouvertes
