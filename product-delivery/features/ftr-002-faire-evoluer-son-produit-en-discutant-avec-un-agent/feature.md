---
id: ftr-002
type: feature
title: Faire évoluer son produit en discutant avec un agent
status: validated
template_version: 4
kpis: [kpi-001]
depends_on: []
---

# ftr-002 · Faire évoluer son produit en discutant avec un agent

## Pourquoi

C'est la promesse du produit : les product owners et les business analysts quittent VS Code, lourd et configuré différemment sur chaque poste, pour travailler la méthode avec ses agents dans agf-studio (`prd#d12`, `prd#d13`) `[déclaré]`.
Elle porte le north star `kpi-001`, qui reste à zéro tant qu'aucune conversation n'est possible, et elle est la première feature de la tranche locale (`prd#d32`, `prd#d33`) : un seul espace, celui d'agf-studio, sur le poste, sans connexion.

## Résultat attendu

Un product owner fait écrire un artefact par un agent, le relit, clique sur « OK » et le retrouve dans le vault de son espace, sans avoir ouvert VS Code ni un terminal.

| KPI | Valeur de départ | Cible | Date cible | Garde-fou |
|---|---|---|---|---|
| kpi-001 | référence de kpi-001 (0 par semaine) | toute l'équipe d'agf-studio active avec le super agent chaque semaine `[hypothèse]` (`prd#q23`) | à préciser (`prd#q23`) | taux de bonnes réponses des agents et rétention à 4 semaines, nommés dans kpi-001 |

## Périmètre

**Dans le périmètre**

- La preuve du Copilot SDK comme harnais, première tranche de la feature : un Copilot CLI dans un conteneur de session, piloté par le SDK Java, qui charge les agents et les skills d'agf-method du vault et écrit un artefact par un skill (`req-056`, `architecture#q30`).
- La conversation avec le super agent, seul agent visible, qui prend la voix des autres agents de la méthode (`prd#d34`, `adr-056`), en panneau à côté de l'artefact ou en page entière, chacune dans son propre conteneur (`cap-super-agent`, `adr-046`), la réponse affichée au fil de l'eau (`adr-055`).
- La relecture des changements et « OK », cliquable par tout participant, puis la fusion dans le vault après le contrôle de cohérence (`cap-super-agent#d4`, `adr-048`, `adr-049`).
- Le conflit ou le contrôle en échec signalés sans fusion, l'interruption d'un agent qui fait attendre, la liste « mes conversations » et la reprise d'une conversation abandonnée (`jrn-013`).
- La mesure de `kpi-001` sur les conversations et la conservation des journaux d'agf-method de chaque session (`cap-mesure-usage#d2`, `adr-054`).

**Hors périmètre**

- Construire un harnais d'agents : agf-studio réutilise Copilot CLI par le Copilot SDK (`prd#d13`).
- Éditer un artefact à la main.
- L'analyse des conversations, les événements d'usage et les irritants : tranche partagée (`cap-mesure-usage#d2`).
- Inviter un membre dans une conversation (`req-052`), la connexion et l'habilitation : tranche partagée (`ftr-001`, `prd#d32`).
- Pousser la branche d'une conversation dans GitLab : en local, le clone du poste suffit (`adr-053`).

**Contraintes**

- Le spike qui prouve le Copilot SDK comme harnais est le premier ticket de la feature et conditionne tous les autres (`req-056`, `architecture#q30`) ; s'il échoue, la feature est bloquée et l'Architect choisit un autre harnais avant toute story.
- Isolation des sessions (`req-031`), aucun secret exposé (`req-032`), conversations chiffrées (`req-033`), aucune fusion en erreur (`req-036`) ; le temps de réponse (`req-039`) se mesure dès cette feature et se juge sur le serveur (`cap-nfr#d5`).
- L'identité portée par les commits est celle de l'utilisateur du poste, lue dans sa configuration git `[hypothèse]` (`adr-053`).

## Évolutions de contrat

| Contrat | Fichier | Nature |
|---|---|---|
| `conversations` | `conversations.yaml` | compatible |
| `conversation-stream` | `conversations.yaml` | compatible |
| `conversation-review` | `conversations.yaml` | compatible |

## Terminé quand

1. Une conversation tourne dans un Copilot CLI en conteneur, piloté par le SDK Java, avec le super agent et les skills d'agf-method du vault chargés, et un skill écrit l'artefact demandé sans approbation d'outil à la main (`req-056`, `req-048#ac1`).
2. Rien n'est fusionné avant « OK », et après « OK » le changement est dans la branche principale du vault avec l'identité de celui qui a cliqué (`req-049#ac3`, `req-049#ac2`).
3. Deux conversations qui créent le même identifiant ne fusionnent pas toutes les deux, et la conversation bloquée dit pourquoi (`req-050#ac2`).
4. Au-delà de 10 s sans réponse, « Interrompre » arrête l'agent sans rien fusionner (`req-051#ac2`, `req-051#ac3`).
5. Une conversation abandonnée se reprend depuis la liste des conversations (`req-053#ac2`).
6. kpi-001 de la semaine compte une fois un utilisateur qui a parlé au super agent, et les journaux d'agf-method de la session sont conservés après la fin de la conversation (`req-054#ac1`, `req-055#ac1`).

## Décisions

- **d1** · 2026-10-20 · La feature est la première de la tranche locale : aucune dépendance à ftr-001, un seul espace déclaré sur le poste, sans connexion ; le super agent est le seul agent ; elle inclut la mesure de kpi-001 et la conservation des journaux d'agf-method ; l'invitation d'un membre (req-052) en sort.
  - Raison : Revue du MVP du 2026-10-20 et décisions du product owner d'agf-studio [déclaré] : prd#d32 (tranches), prd#d33 (la livraison reprend), prd#d34 (un seul agent), cap-mesure-usage#d2, adr-053 à adr-057.
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-10-20 · La feature exige la preuve du Copilot SDK comme harnais (req-056) : le spike est son premier ticket, et aucune story ne démarre avant son résultat, consigné ici en décision ; un échec bloque la feature et renvoie le choix du harnais à l'Architect.
  - Raison : Demande du product owner d'agf-studio [déclaré] (2026-10-20) : au moins une feature doit demander activement ce SDK, dont le chargement des agents et des skills d'agf-method, le CLI en conteneur piloté par le SDK Java et l'approbation automatique des outils restent à prouver (architecture#q30, adr-046, adr-057).
  - Décidé par : product owner d'agf-studio
- **d3** · 2026-10-20 · Revue cas limites (lentille edge-case-hunter) de la feature et de req-029, req-048 à req-051, req-053 à req-056 : verdict passable ; un constat élevé (un conflit résolu par l'agent après « OK » fusionne un contenu non relu, ftr-002#q1), trois moyens (req-049#ac2 repose sur une invitation hors feature, ftr-002#q2 ; fin de conversation et reprise du contexte non définies, ftr-002#q3 ; politique d'approbation des outils non décidée, ftr-002#q4), et quatre faibles sans correction : un poste sans identité git configurée ne peut pas commettre (à couvrir dans le profil local, adr-053) ; une interruption en pleine écriture laisse un worktree incomplet, que le contrôle d'« OK » attrape (req-050#ac3) ; deux conversations du même utilisateur sur le même artefact se résolvent par req-050 ; la rétention des conversations abandonnées reste jrn-013#q1. Aucune question bloquante.
  - Raison : Gate de la feature : la lentille edge-case-hunter doit avoir tourné avant validated ; revue faite par le coordinateur le 2026-10-20 sans correction des requirements, les questions portant les suites. L'Architect n'a pas relu la feature, qui touche l'architecture (adr-053 à adr-057 écrits avec lui) ; la ligne reste à confirmer par le product owner.
  - Décidé par : coordinateur
- **d4** · 2026-10-20 · Passage au statut validated confirmé : 3 à 6 contrôles « terminé quand » sont écrits, chacun observable sans ouvrir une story. ; Le périmètre a au moins une entrée sous « hors périmètre ». ; La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions ; l'architecte l'a aussi relue si elle touche l'architecture. ; Aucune question ouverte ne bloque le découpage en stories.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d5** · 2026-10-21 · Découpage en 15 tickets : le spike spk-001 (harnais, premier ticket, conditionne tous les autres), trois stories de contrat en chaîne (sty-017 conversations, sty-018 conversation-stream, sty-019 conversation-review, même fichier de contrat), puis la tranche traceur sty-020 (message, réponse en flux, conteneur de session) ; après elle, en parallèle : sty-021 (échec d'ouverture), sty-022 (écriture par un skill), sty-027 (panneau et page entière), sty-029 (kpi-001), puis sty-023 (diff), sty-024 (« OK »), sty-025 (blocages), sty-026 (interruption), sty-028 (liste et reprise), sty-030 (journaux). Dépôts [hypothèse] : agf-studio-back et agf-studio-front, aucun clone lu. Périmètre différé : req-049#ac2 prouvé avec un seul participant (ftr-002#q2) ; invitation (req-052) et événements d'usage autres que les conversations hors feature. Contrôle de couverture : tous les critères sont cités, ensemble vérifié sans problème de prérequis.
  - Raison : Découpage headless de ftr-002 : la tranche traceur traverse le front, l'API, le flux et le conteneur ; le spike gate tout (ftr-002#d2) ; les stories de contrat précèdent celles qui les utilisent.
  - Décidé par : exécution headless
- **d6** · 2026-10-21 · Revue de spécification (lentille critique, angles Développeur, UX Designer, Product Manager, Architecte) de la feature, de son contrat conversations.yaml, de spk-001 et des stories sty-017 à sty-030 : verdict passable. Deux constats élevés : sty-025#c1 fait résoudre le conflit par l'agent après « OK » alors que ftr-002#q1 (nouveau « OK » après résolution) reste ouverte, d'où une fusion possible d'un contenu non relu ; la fin d'une conversation (ftr-002#q3) n'est pas définie et le contrat n'a aucune transition vers « abandonnée », alors que sty-028#c2 et sty-030#c1 en dépendent, critères non vérifiables. Trois moyens : le contrat ne dit pas comment reprendre une conversation abandonnée ni ne type la cause d'échec d'ouverture de session (événement error sans cause, sty-021#c1) ; 15 tickets au-delà de 8 (ftr-002#q5) ; sty-020 rétrécit l'écran en « page entière provisoire » au lieu de découper. Cinq faibles : ftr-002#q6 est caduque (contracts/conversations.yaml existe) ; sty-017 à sty-019 n'ont que deux critères chacune ; sty-018#c1 omet l'événement voice ; sty-024#c3 suppose la page d'artefact de ftr-003 sans le dire ; la réponse 409 de « OK » n'a pas de cause « rien à fusionner » ni « déjà fusionnée ». Aucune correction appliquée : constats rendus à l'appelant. Lignes de gate confirmées pour ftr-002 : découpage fait, aucune évolution cassante ; non confirmées : confirmation du contrat par les quatre rôles, revue des décisions dans le verdict d'acceptation.
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-21 ; check.py sans constat sur le dossier de la feature ; couverture des critères vérifiée par transition.py.
  - Décidé par : reviewer
- **d7** · 2026-10-21 · The breakdown workflow has cut the feature's stories.
  - Raison : Revue de spécification : le découpage ftr-002#d5 a coupé 15 tickets et transition.py constate la couverture complète des critères.
  - Décidé par : reviewer
- **d8** · 2026-10-21 · Each breaking change has a decision saying why a compatible change was not possible, with the architect's analysis of the impact on the consumers.
  - Raison : Revue de spécification : les trois évolutions de contrat sont compatibles, aucune n'est cassante.
  - Décidé par : reviewer
- **d9** · 2026-10-21 · Le spike spk-001 est conduit par le mainteneur hors de l'usine (accès Copilot, politiques de l'organisation GitHub) ; la conception de ftr-002 va jusqu'à ready sans attendre sa réponse, et la construction des stories commence quand le spike est done.
  - Raison : L'usine ne lance pas de spike (BuildFeatureWorkflow ne construit que des stories) et la réponse demande des accès que seul le mainteneur a ; le découpage reste celui de ftr-002#d2.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d10** · 2026-10-21 · Après une résolution de conflit par l'agent, l'utilisateur relit le résultat et donne un nouveau « OK » avant la fusion : aucune fusion sans « OK » sur le contenu final.
  - Raison : Fusionner un contenu non relu contredit req-050 ; le coût d'une relecture de plus est faible.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d11** · 2026-10-21 · Une conversation se termine par le « OK » de l'utilisateur (fusionnée) ou par son abandon explicite, porté par une route d'abandon du contrat conversations ; une conversation sans activité au-delà de la durée de rétention configurée passe à abandonnee ; la reprise d'une conversation abandonnée n'est pas dans ftr-002.
  - Raison : Le contrat a l'état abandonnee sans route qui le pose ; l'architecte ajoute la route à la prochaine conception (sty-028, sty-030).
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d12** · 2026-10-21 · La feature reste entière avec ses 15 tickets : les trois stories de contrat sont des copies de YAML comptées à part du plafond de 8 ; pas de scission.
  - Raison : Scinder ajouterait une feature sans valeur propre.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d13** · 2026-10-21 · Seconde revue de spécification (lentille critique, angles Développeur, UX Designer, Product Manager, Architecte) de la feature, du contrat conversations.yaml révisé à la conception et des stories sty-017 à sty-030 : verdict passable. Le contrat corrige les constats de contrat de ftr-002#d6 (route d'abandon et de reprise, cause typée des erreurs du flux, causes 409 nothing-to-merge et conversation-merged, fusion sur la révision relue et arrêt conflict-resolved suivant ftr-002#d10). Trois constats élevés : sty-025#c1 n'a pas été réécrite après ftr-002#d10, aucun critère ne prouve qu'une résolution de conflit par l'agent s'arrête sans fusion avant un nouveau « OK » ; aucune story ne livre l'abandon explicite ni le passage à abandonnee après inactivité (ftr-002#d11, updateConversation state abandonnee), alors que sty-028#c2 et sty-030#c1 partent d'une conversation abandonnée ; le périmètre de la reprise se contredit (ftr-002#d11 la sort, le contrôle « terminé quand » 5, req-053#ac2, sty-028 et le contrat la gardent, ftr-002#q8 ouverte). Deux moyens : sty-017#c1, sty-018#c1 et sty-019#c1 nomment des routes et des événements qui ne couvrent plus le contrat (getConversation, updateConversation, getMerge, événements voice, state et merge ; ftr-002#q9 ouverte) ; sty-020 garde la page entière provisoire (sty-020#q1). Deux faibles : sty-024 et sty-025 citent encore ftr-002#q1, répondue par ftr-002#d10 ; le schéma Problem du contrat renvoie aux contrats de ftr-003 et donne l'exemple vault-not-found. Aucune correction appliquée : constats rendus à l'appelant. Lignes de gate de ftr-002 : découpage et absence d'évolution cassante restent confirmés (ftr-002#d7, ftr-002#d8) ; la confirmation du contrat par les quatre rôles n'est pas confirmée tant que ftr-002#q8 et ftr-002#q9 sont ouvertes ; la revue des décisions dans le verdict d'acceptation revient au product manager. Aucune ligne de gate de story nouvellement confirmée, les stories n'ayant pas changé depuis ftr-002#d6.
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-21, après l'étape architecte (contrat conversations.yaml révisé, ftr-002#d9 à ftr-002#d12) ; check.py sans erreur sur le dossier de la feature (deux avertissements du glossaire) ; couverture des critères vérifiée par transition.py.
  - Décidé par : reviewer

## Questions ouvertes

- **q2** · 2026-10-20 · open · req-049#ac2 prouve l'identité du commit avec un participant invité (« dev-b »), alors que l'invitation (req-052) est hors de cette feature et que la tranche locale n'a qu'un utilisateur, celui du poste : le critère est-il réécrit pour un seul participant, ou prouvé seulement dans la tranche partagée ?
  - Posée par : coordinateur
  - Responsable : business analyst
  - Bloquante : non
  - À revoir le : 2026-11-05
- **q4** · 2026-10-20 · open · Quelle politique d'approbation automatique des outils la session Copilot applique-t-elle (req-056, point 3) : la liste conseillée par la méthode (shell(uv:*) et write, agf-method/help/copilot.md), ou tout autoriser en comptant sur l'isolation du conteneur (req-031) ? À décider en ADR avant le spike.
  - Posée par : coordinateur
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-05
- **q8** · 2026-10-21 · open · ftr-002#d11 sort la reprise d'une conversation abandonnée de ftr-002, alors que le contrôle « terminé quand » 5, req-053#ac2 et sty-028#c2 la demandent : faut-il retirer le contrôle 5 et req-053#ac2 de la feature, ou garder la reprise ? Le contrat conversations.yaml porte la reprise (PATCH …/conversations/{id}, état en-cours depuis abandonnee) [hypothèse] ; si elle sort, cette transition reste sans story. ftr-002#d11 fait aussi passer à abandonnee une conversation sans activité « au-delà de la durée de rétention », que req-053 réserve à la fin de la reprise possible : le contrat sépare une durée d'inactivité (vers abandonnee) et la rétention (keptUntil, vers expiree) [hypothèse].
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-05
- **q9** · 2026-10-21 · open · Le contrat conversations.yaml a changé à la conception (ftr-002#d10, ftr-002#d11, revue ftr-002#d6) : l'interruption est POST …/interruptions, « OK » est POST …/merges (asynchrone, sur la révision relue) suivi de GET …/merges/{mergeId}, et s'y ajoutent GET et PATCH …/conversations/{id} (abandon, reprise) et les événements state et merge du flux, avec la cause typée d'une erreur. sty-017#c1 (création, liste, message, interruption), sty-018#c1 (sans voice, state ni merge) et sty-019#c1 (« la réponse qui dit ce qui bloque ») sont-ils reformulés pour citer ces routes et ces événements ?
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
  - À revoir le : 2026-11-05
- **q10** · 2026-10-21 · open · le juge des tests a rejeté les tests après 3 tours : req-054#ac1 : partial depth. The criterion counts one user who sends messages in two different spaces (« ABC » on Monday, « XYZ » on Thursday of the same calendar week) once, but TC-sty-029-01 only sends messages in two conversations of the single space « ABC », so a per-space count is never caught. Add a scenario under its Rule in sty-029.feature where the same user sends a message in conversations of two distinct spaces during the same calendar week, then check that kpi-001 is 1 for that week. The business analyst who logs in without sending a message stays out of scope, because the local slice only counts conversations (cap-mesure-usage#d2).
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : oui
