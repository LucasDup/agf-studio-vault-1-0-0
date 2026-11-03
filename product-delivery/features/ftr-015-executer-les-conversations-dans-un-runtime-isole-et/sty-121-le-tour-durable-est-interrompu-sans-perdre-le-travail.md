---
id: sty-121
type: story
title: "Le tour durable est interrompu sans perdre le travail écrit"
status: in-progress
template_version: 4
requirements: [req-051, req-089]
depends_on: [sty-099, sty-100, sty-101, sty-107]
role: builder
repositories: [agf-studio-back]
---

# sty-121 · Le tour durable est interrompu sans perdre le travail écrit

## Description

L'utilisateur interrompt le tour en cours d'une conversation durable : le back end arrête les écritures du tour, garde ses messages partiels et ses fichiers, laisse la conversation ouverte et inscriptible, et rend l'issue explicite par une Operation.

## Critères d'acceptation

- `req-051#ac3` « Interrompre arrête l'agent sans fusion » — la part du back end : l'agent s'arrête, le journal le dit et rien n'est fusionné ni publié ; le bouton et le texte de la conversation sont ceux du client (sty-105#c1).
- `req-089#ac3` « Une ancienne session ne reprend pas les écritures » — la part d'une interruption demandée avant une reprise : elle ne touche pas le CLI de la génération courante (sty-121#c3).

1. **Les écritures s'arrêtent avant le terminal et le verrou** (`sty-121#c1`)
   **Étant donné** un tour en cours dont le CLI écrit des fichiers dans la copie de travail de la conversation
   **Quand** l'utilisateur interrompt ce tour avec la révision qu'il vient de lire
   **Alors** la route répond 202 en moins d'une seconde avec une Operation de kind interrupt
   **Et** le CLI et ses processus descendants sont prouvés arrêtés avant que le terminal interrupted soit écrit, et plus aucun fichier ne change ensuite
   **Et** le terminal interrupted est écrit dans le journal avec la libération du verrou de la conversation, jamais après
   **Et** l'Operation n'est completed qu'une fois le terminal durable, le verrou libéré et l'Operation du tour réglée

2. **Le travail écrit est conservé et la conversation reste inscriptible** (`sty-121#c2`)
   **Étant donné** un tour interrompu après un texte partiel de l'agent et des fichiers modifiés non approuvés
   **Quand** l'Operation d'interruption est completed
   **Alors** le texte partiel, masqué comme tout message, est dans le journal avec le terminal interrupted, et les fichiers modifiés sont intacts dans la copie de travail
   **Et** aucun commit, push ni fusion n'a lieu, et la tête, la branche et les approbations sont inchangées
   **Et** la conversation n'est ni fermée ni nettoyée, et un nouveau message est admis sans revue, sans approbation ni reprise
   **Et** ce message poursuit le contexte du fournisseur par la reprise native de sty-107, ou est refusé explicitement, jamais servi avec un contexte vide

3. **Chaque refus est sans effet** (`sty-121#c3`)
   **Étant donné** une conversation sans tour en cours, une conversation fusionnée, abandonnée ou perdue, un tour en cours dont la révision a changé depuis la lecture du client (y compris par une reprise après panne), et un requestId déjà utilisé avec une autre révision
   **Quand** l'utilisateur demande l'interruption dans chacune de ces situations
   **Alors** les réponses sont 409 turn-not-active, 409 conversation-closed, 409 revision-outdated et 409 request-conflict
   **Et** aucune Operation n'est créée, aucun signal n'atteint le CLI, et le tour en cours, le journal, les revues, les approbations et les reçus sont inchangés

4. **Une réponse perdue se résout par le même requestId** (`sty-121#c4`)
   **Étant donné** une interruption admise dont la réponse 202 est perdue
   **Quand** le client renvoie le même corps, avant puis après la fin de l'interruption
   **Alors** il retrouve chaque fois la même Operation, dans son état courant, sans second arrêt ni second terminal
   **Et** une demande sous un autre requestId, faite avant que la première soit réglée, est refusée 409 turn-not-active sans effet

5. **Une approbation ou une fin en cours ne sont pas annulées** (`sty-121#c5`)
   **Étant donné** une approbation en pending-push, puis une fin de conversation en cours, sans tour actif dans les deux cas
   **Quand** l'utilisateur demande l'interruption
   **Alors** la route répond 409 turn-not-active
   **Et** l'approbation, son push, la fin et ses contrôles continuent sans être annulés, retardés ni modifiés

6. **Un arrêt non prouvé n'est jamais présenté comme réussi** (`sty-121#c6`)
   **Étant donné** un tour en cours dont l'arrêt des écritures ne peut pas être prouvé, ou dont le terminal ne peut pas être écrit
   **Quand** l'utilisateur l'interrompt
   **Alors** l'Operation devient unknown, de cause runtime-unavailable ou store-unavailable, et le verrou de la conversation est conservé
   **Et** aucun terminal interrupted n'est annoncé et aucune autre mutation n'est admise tant que l'Operation est unknown

7. **Un tour déjà terminé n'est pas interrompu a posteriori** (`sty-121#c7`)
   **Étant donné** une interruption admise pendant que le tour se termine de lui-même
   **Quand** le tour écrit son propre terminal avant que l'arrêt soit appliqué
   **Alors** ce terminal reste le seul du tour et l'Operation d'interruption est completed
   **Et** le dernier message du tour ne porte pas interrupted

8. **Une seconde approbation d'une revue déjà approuvée est refusée** (`sty-121#c8`)
   **Étant donné** une revue qui porte déjà une approbation, dans n'importe quel état, y compris LOST
   **Quand** une seconde approbation de cette revue est demandée
   **Alors** la route admet la demande avec 202 et une Operation, qui devient blocked de cause review-outdated
   **Et** aucun commit ni aucun push n'est créé, et l'approbation existante, la revue et la conversation sont inchangées

## Limites

- c8 est la garde de l'approbation durable (ftr-015#q3) : elle ne change ni la route ni le schéma, et sty-100, qui possède l'approbation, n'est pas remaniée.
- À ne pas modifier : l'interruption éphémère de la famille v1 et ses consommateurs.
- À ne pas modifier : l'état, la revue et les preuves d'un reçu ouvert dont l'agent a un tour interrompu ; une interruption n'annule jamais une approbation, une publication ni une fin de conversation.
- Cette story ne livre ni le bouton, ni le suivi de l'Operation, ni le texte affiché : ils sont ceux de sty-105.

## Références

- interface conversations (`conversations-v2.json`) — `conversations-v2#interruptDurableTurn`, route sans handler dans le back end
- interface conversations (`conversations-v2-resolution-v1.json`) — règles `x-contract-rules.interruption` : refus, idempotence, issues et garanties
- ftr-015#d37 — la garde de la seconde approbation (c8)
- ftr-015#d30 — l'erratum de l'interruption, avec ses hypothèses
- adr-024 — fin de tour, verrou de conversation, une interruption conserve messages partiels et fichiers
- adr-027 — arrêt des écrivains avec preuve
- sc-010#st1, sc-010#st3 — le bouton « Interrompre » et le tour interrompu par la fermeture de la session
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeV2Controller.java — routes v2, aucune route d'interruption
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeConversations.java — envoi, tour, arrêt du CLI d'une revue, reprise et ses refus
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/runtime/journal/RuntimeJournalService.java — le terminal d'un tour et la libération du verrou dans la même écriture
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/DockerConversationPods.java — arrêt des écrivains du pod
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeAgentFactory.java — la session du harnais n'a pas d'arrêt de tour

## Décisions

- **d1** · 2026-11-03 · [déclaré] sty-121 est la story du back end de l'interruption d'un tour durable (interruptDurableTurn), dans le repository agf-studio-back seul, et elle reste draft jusqu'à une revue indépendante. Titre : le tour durable est interrompu sans perdre le travail écrit. Elle cite req-051#ac3 et req-089#ac3 et porte sept vérifications propres, c1 à c7, qui reprennent les refus, l'idempotence, les issues et les garanties de l'erratum ftr-015#d30. Prérequis : sty-099, sty-100, sty-101 et sty-107. Vérification demandée de sty-100 [observé] : sty-100 n'est pas la story du tour durable, elle ajoute la revue et l'approbation d'un commit exact au-dessus d'un tour terminé (sty-100#c1 à c4) et dépend elle-même de sty-099 ; le tour durable (POST messages, tour du harnais dans le pod, événements et terminal durable) vient de sty-099#c1, et sa persistance du terminal avant la libération du verrou de sty-098#c4. Les quatre prérequis sont réels : sty-099 pour le tour, sty-100 pour l'approbation en pending-push de c5, sty-101 pour la fin de conversation de c5 (sty-101 dépend de sty-100), sty-107 pour la reprise native du contexte du fournisseur de c2. sty-098 est réglée par sty-099 et n'est pas répétée. sty-103 n'est pas un prérequis : c1 à c7 ne demandent aucune reprise après panne, et la seule mention d'une panne (c3, révision changée par une reprise) se prouve avec un double. sty-099, sty-100 et sty-101 sont done, sty-107 est in-progress. Le prérequis sty-121 de sty-105 est enregistré en sty-105#d7 ; sty-106 n'est pas modifiée, car elle dépend de sty-105 et atteint sty-121 par elle, ce qui suffit au sens de la règle des prérequis (seuls les prérequis réels, déjà ordonnés par sty-105). [hypothèse] Deux lectures de l'erratum sont reprises dans les critères et restent à confirmer par le reviewer : perdue répond 409 conversation-closed faute de 410 sur la route (c3), et la conservation du message partiel demande un changement de l'interface Session du harnais, qui n'a ni arrêt de tour ni texte partiel (ftr-015#d30, knownLimits) ; c2 le prouve avec le harnais réel ou un double qui restitue le texte reçu. [hypothèse] Aucune exigence ne dit que les messages partiels et les fichiers sont conservés : req-051#ac3 dit seulement que l'agent s'arrête sans rien fusionner, et la conservation vient d'adr-024 et du contrat gelé ; c2 en est la vérification propre à la story.
  - Raison : [déclaré] Instruction explicite de l'orchestrateur, sur la délégation du product owner du 2026-11-02 : créer cette story dans ftr-015 après l'erratum ftr-015#d30, parce qu'aucune story de ftr-015 ne porte le handler de la route et que sty-105 (client, in-progress, critère c1 « interrompt ») en a besoin ; cette décision est prise par l'exécution autonome, aucun humain ni rôle n'y a participé. [observé] agf-studio-back@77669c4 : aucun handler de POST interruptions dans RuntimeV2Controller ni RuntimeConversations. [document] sty-099#c1, sty-098#c4, sty-100#c1 à c4, sty-107#c1 à c4 et ftr-015#d30. Aucune preuve d'implémentation, aucun statut ni verdict de revue.
  - Décidé par : exécution headless
- **d2** · 2026-11-03 · [déclaré] Les deux hypothèses de sty-121#d1 sont acceptées comme écrites : (1) une conversation perdue répond 409 conversation-closed faute de 410 sur la route (c3) ; (2) la conservation du message partiel demande un changement de l'interface Session du harnais, qui n'a ni arrêt de tour ni texte partiel, et c2 le prouve avec le harnais réel ou un double qui restitue le texte reçu. Les hypothèses de ftr-015#d30 reprises dans la story ne sont pas changées. Aucune revue indépendante n'est tenue pour faite : la story reste draft.
  - Raison : [déclaré] Direction donnée par l'orchestrateur, sur la délégation du product owner du 2026-11-03, exécutée sans humain dans la boucle : le reviewer, l'architecte et le product owner n'ont pas confirmé ces lectures et aucun rôle n'a participé à cette décision. [document] sty-121#d1 ; ftr-015#d31 (conversation perdue : 409 conversation-closed sur closures et interruptions) ; ftr-015#d30, limites connues 2 et 4.
  - Décidé par : exécution headless
- **d3** · 2026-11-03 · [déclaré] Le critère propre sty-121#c8 est ajouté : une seconde approbation d'une revue qui porte déjà une approbation, dans n'importe quel état y compris LOST, est refusée 409 review-outdated, sans effet. Il répond à ftr-015#q3 (ftr-015#d33). Le contrat n'est pas changé. La story reste draft et attend une revue indépendante qui couvre c8.
  - Raison : [déclaré] Direction donnée par l'orchestrateur, sur la délégation du product owner du 2026-11-03, exécutée sans humain dans la boucle : aucun rôle n'a participé à cette décision. [document] ftr-015#q3, ftr-015#d33 ; x-contract-rules.errors du supplément (review-outdated, 409). [hypothèse] La garde est portée par sty-121, story du back end qui ne touche pas à sty-100 ; elle n'est pas dans le thème de l'interruption mais la story est la seule encore draft du back end à pouvoir la recevoir avant sty-106.
  - Décidé par : exécution headless
- **d5** · 2026-11-03 · Verdict global : à corriger — revue indépendante, la story reste draft : (1) c8 exige un 409 synchrone sans Operation alors que la route des approbations traite une approbation périmée par une Operation blocked review-outdated, et ftr-015#d33 laisse au constructeur de trancher ; (2) le contrat n'a pas le cas (c) de writerAdmission que c2 suppose ; (3) la taille est limite.
  - Raison : Revue indépendante, rôle reviewer nommé par la requête, exécution headless ; je n'ai pas écrit cette story. Relu : sty-121 en entier, ftr-015#d30, d33, d2 de la story, conversations-v2-resolution-v1.json (interruption, writerAdmission, revisionComparison, errors) et agf-studio-back@77669c4 (RuntimeV2Controller : aucune route interruptions ; RuntimeConversations : approve, writerAdmissible, send, resume). Ce qui tient : c1 à c7 reprennent l'erratum d30 avec des observables (202, Operation kind interrupt, terminal avant verrou, refus sans effet, requestId rejoué, unknown avec ses deux causes) ; les refus suivent l'ordre et les noms de resume ; c3 se prouve avec un double pour la reprise ; les prérequis sont réels. Constats. (1) élevée : c8 dit que la route répond 409 review-outdated et qu'aucune Operation n'est créée. Dans le code, POST approvals admet la demande (202, Operation) puis refuse une approbation périmée dans approve(...) par une Operation blocked, cause review-outdated (RuntimeConversations.approve), et le contrat dit la même chose pour les revues et approbations (revisionComparison). ftr-015#d33 le signale et laisse le choix au constructeur, qui le dira dans une décision : un critère dont l'observable (409 sans Operation, ou 202 puis blocked) dépend de celui qui construit ne se vérifie pas par un autre. Réécrire c8 sur un seul observable et le dire dans d33 ; l'Operation blocked review-outdated, sans commit ni push, suit la route existante sans changer le contrat ; un 409 synchrone demanderait un erratum. (2) élevée : c2 exige qu'un message soit admis après l'interruption sans revue ni reprise. writerAdmissible refuse un message quand le CLI est arrêté sauf deux cas ; l'erratum d30 (garanties, point 5) dit que writerAdmission gagne un cas (c), mais le texte de x-contract-rules.writerAdmission ne dit toujours que (a) et (b) (« l'un de ces deux cas »). Le contrat se contredit : un constructeur qui lit writerAdmission refuserait le message. Ajouter le cas (c) à writerAdmission par un erratum. (3) moyenne : la story réunit une nouvelle route, un changement de l'interface Session du harnais (arrêt de tour et texte partiel, qui n'existent pas) et la garde c8, étrangère à l'interruption ; une session suffit probablement pour c1 à c7, et c8 est la part qu'on détache le plus facilement (sty-100 est done, une story propre serait possible). Statut non changé : transition set sty-121 ready n'a pas été exécuté.
  - Remplace : sty-121#d4
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._

- **d6** · 2026-11-03 · [déclaré] Corrections après la revue sty-121#d5 : c8 est réécrit sur un seul observable, celui de la route existante et sans changement de contrat : la route approvals admet la demande (202) et une seconde approbation d'une revue déjà approuvée, dans n'importe quel état y compris LOST, finit en Operation blocked de cause review-outdated, sans effet ni commit (ftr-015#d37). Le cas (c) de writerAdmission que c2 suppose est écrit au contrat par l'erratum ftr-015#d36. La taille est laissée telle quelle : c8, la part la plus facile à détacher, sort de la story dans une story propre si le constructeur ne peut pas finir c1 à c8 en une session. La story reste draft.
  - Raison : [déclaré] Instruction de l'orchestrateur, sur la délégation du product owner du 2026-11-03, après sty-121#d5 (constats 1 à 3) ; aucun rôle n'a participé. [document] sty-121#d5 ; ftr-015#d36, d37 ; conversations-v2-resolution-v1.json, revisionComparison.
  - Décidé par : exécution headless
- **d7** · 2026-11-03 · Verdict global : bon — revue indépendante après corrections : c8 a un seul observable (202 puis Operation blocked de cause review-outdated, sans commit), le cas (c) de writerAdmission est au contrat (ftr-015#d36) et c1 à c8 se vérifient sans lire le code ; la taille reste le risque, avec la coupe de c8 prévue par sty-121#d6.
  - Raison : Revue indépendante, rôle reviewer nommé par la requête, exécution headless ; je n'ai pas écrit cette story. Relu : sty-121 (c2, c8, d5, d6), ftr-015#d36 et d37, x-contract-rules.writerAdmission (cas (a), (b), (c) présents, (c) = Operation interrupt la plus récente completed et aucune revue depuis, reprise native de sty-107 ou refus explicite) et agf-studio-back@77669c4 (RuntimeConversations.approve : une approbation périmée est refusée dans le travail asynchrone, par failed(operation, ..., approval-failed), cause review-outdated ; writerAdmissible : le cas (c) reste à écrire, ce que c2 teste). Constat 1 (c8 ambigu) levé ; constat 2 (writerAdmission sans (c)) levé ; constat 3 (taille) accepté avec un plan de coupe, ce que je tiens pour suffisant puisque c8 se détache sans toucher c1 à c7. Rien de nouveau introduit : c8 reste cohérent avec revisionComparison et errors, et son 202 est celui de la route. Faible : c8 devrait nommer la révision envoyée (la courante) pour que seule la garde d'existence, non la comparaison de révision, puisse produire le refus ; sans effet bloquant. Les références du ticket citent adr-024, désormais superseded par adr-028 : sans effet sur son sens.
  - Décidé par : reviewer
- **d8** · 2026-11-03 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d9** · 2026-11-03 · Verdict global : bon. Revue indépendante de la livraison de sty-121 dans agf-studio-back, branche sty-121 (db5ea81 miroir du contrat, 3cb2438 writerAdmissible de sty-102#c5, 68be04d l'interruption, 5b122f4 les corrections de revue) ; je n'ai écrit aucun de ces commits et je n'ai lancé aucun tour fournisseur. Critères c1 à c8 : prouvés par le code et les tests. Premier passage, sur 68be04d : à corriger, trois constats moyens et deux faibles. (1) La reprise du CLI par le fil du tour (resumeCurrent) pouvait relancer le CLI après la preuve d'arrêt d'une interruption tombée dans cette fenêtre ; (2) le texte partiel d'un tour interrompu avant le début du fournisseur pouvait être la réponse complète du tour précédent (flight jamais effacé) ; (3) une interruption restait unknown sans verrou à expirer quand le tour avait écrit son propre terminal avant un arrêt non prouvé, ou quand l'Operation du tour ne se réglait pas après le terminal durable ; (4) faible : priorité d'opérateurs de unsettledContinuation ; (5) faible : une suspension bloquée sur le moniteur de session. Second passage, sur 5b122f4 : les trois constats moyens sont levés. L'interruption attend que le tour ait commencé auprès du fournisseur avant de demander l'arrêt (TurnControl.begin et awaitBegun, 120 s puis blocked sans effet) ; l'abort et le texte partiel sont indexés par l'identifiant du tour (un abort demandé avant le début du tour l'arrête avant tout envoi, un autre tour n'est jamais atteint, flight est effacé en fin de tour) ; une interruption unknown est réglée completed quand le terminal du tour est durable (interruptUnknown), l'Operation du tour est réessayée trois fois après un terminal durable, et un échec avant toute demande au CLI est blocked et non unknown. Les parenthèses de unsettledContinuation sont ajoutées. Constats restants, faibles et non bloquants : (a) la garde c8 pour une approbation LOST est déjà tenue par une protection existante, et le test sty121c8 pour LOST le documente sans prouver la garde ; la garde de c8 est prouvée par c8_aSecondApproval… dans RuntimeInterruptionTest ; (b) une interruption admise pendant un tour qui ne commence jamais auprès du fournisseur attend 120 s avant d'être blocked, sans effet ; (c) un arrêt non prouvé avec le verrou conservé reste unknown jusqu'à la reprise de sty-103 après l'expiration du bail de 5 minutes, ce que c6 prévoit.
  - Raison : Revue indépendante, rôle reviewer nommé par la requête, exécution headless. [mesure] Tests rejoués sur une copie git archive de agf-studio-back à 5b122f4 avec un conteneur Mongo jetable, retiré ensuite : RuntimeInterruptionTest 18, RuntimeCopilotSessionAbortTest 2, RuntimeResolutionTest 15, RuntimeContinuationTest 20, RuntimeApprovalTest 17, RuntimeLostApprovalContinuationTest 6, RuntimeRecoveryTest 19, tous verts ; au premier passage sur 68be04d, avec RuntimeV2ControllerTest, RuntimeV2ContractTest et les trois RuntimeRecovery*KillTest en plus, tous verts ; suite complète non lancée. Mutations : retirer l'attente du début du tour fait échouer c1_anInterruptionLandingWhileTheCliIsBeingResumed ; retirer le réessai de l'Operation du tour fait échouer c6_aTurnOperationThatCannotBeSettled ; régler toujours unknown un arrêt non prouvé fait échouer c6_anUnprovenStopAfterTheTurnWroteItsOwnTerminal ; remplacer l'indexation par tour du texte partiel et de l'abort fait échouer RuntimeCopilotSessionAbortTest ; retirer la garde c8 fait échouer c8_aSecondApproval… ; retirer finished = true de TurnControl.arrive fait échouer c7_aTurnAlreadyEnded… Deux mutations n'échouent aucun test et sont équivalentes : la condition finished && proven de verdict, et la branche finished de l'arrêt non prouvé, redondante avec interruptUnknown. [observé] Le contrat de refus suit l'ordre de x-contract-rules.interruption (même requestId, request-conflict, conversation-closed, turn-not-active, revision-outdated), 202 et rejeu par requestId ; le texte partiel est masqué comme tout message et borné par le tampon de 60000 caractères ; une interruption n'est jamais completed après un arrêt non prouvé, donc le cas (c) de writerAdmission ne l'admet pas.
  - Décidé par : reviewer
