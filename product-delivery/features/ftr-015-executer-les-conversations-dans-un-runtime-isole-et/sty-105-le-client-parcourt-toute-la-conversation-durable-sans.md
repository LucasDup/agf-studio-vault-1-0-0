---
id: sty-105
type: story
title: "Le client parcourt toute la conversation durable sans utiliser les actions éphémères"
status: in-progress
template_version: 4
requirements: [req-089]
depends_on: [sty-099, sty-100, sty-101, sty-102, sty-103, sty-104, sty-121]
role: builder
repositories: [agf-studio-front]
---

# sty-105 · Le client parcourt toute la conversation durable sans utiliser les actions éphémères

## Description

Le navigateur choisit explicitement la famille durable et conserve tous ses parcours, brouillons et états de publication sans repli vers la marche éphémère.

## Critères d'acceptation

- `req-089#ac2` « Une publication impossible est visible » — restitution cliente de tous les états durables.

1. **Tous les parcours migrés** (`sty-105#c1`)
   **Étant donné** le profil complet annoncé prêt
   **Quand** l'utilisateur liste, reprend, change de contexte, écrit, interrompt, relit, approuve, confirme et ferme
   **Alors** tous les appels de cette conversation utilisent v2, les états durables et leurs liens autorisés

2. **Brouillons et reconnexion** (`sty-105#c2`)
   **Étant donné** des brouillons distincts par espace, artefact et type
   **Quand** le contexte change puis revient et le flux se reconnecte
   **Alors** le texte exact est restauré sans envoi automatique, le snapshot/cursor évite perte et doublons, et un refus conserve le brouillon courant

3. **Absence de repli** (`sty-105#c3`)
   **Étant donné** une panne ou un refus v2
   **Quand** le navigateur récupère l'état
   **Alors** il ne crée ni conversation ni commit via v1 ; pending-push, unknown, perte et nettoyage en attente restent distincts

4. **Profils et petits écrans** (`sty-105#c4`)
   **Étant donné** les modes lecture, éphémère et complet
   **Quand** les parcours sont vérifiés en vues étroite et large
   **Alors** la découverte ne les mélange pas, les contrôles d'accès restent efficaces et le mode éphémère conserve ses comportements livrés

## Limites

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- interface conversations (`conversations-v2.json`) — famille complète et découverte
- ftr-015#d1
- req-080 — conservation des brouillons par contexte
- sc-010, sc-016
- agf-studio-front:src/app/conversation/side-chat.component.ts — parcours existants à préserver

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Migration de tous les parcours v2, absence de repli v1, restauration exacte des brouillons y compris type et reconnexion ; régression profils et petits écrans.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d4** · 2026-11-03 · Verdict global : à corriger — la tranche est trop grosse pour une session et c5 à c8 demandent des précisions : (1) découpage, (2) c8 doit rester fermé en cas de doute, (3) c7, (4) c5, (5) traçabilité, (6) méthode.
  - Raison : Revue indépendante de la branche vault/start-sty-104-sty-029 (agf-review, lentilles critique et cas limites), rôle reviewer nommé par la requête, exécution headless ; l'auteur de c5 à c8 n'a rien écrit ici. Lu : sty-105 c1 à c8, d3, ftr-015#d27 à d29, conversations-v2-resolution-v1.json (x-contract-rules.recovery : authorization, refusals, outcomes, phases, nativeContext, knownLimits), req-089, sty-028, sty-107#c6 et agf-studio-back@77669c4 (RuntimeRecords.conversations, RuntimeConversations.list, authorize, readable, ownerOfUnboundConversation, RuntimeConversationCursor). Autorisation de c8 [observé] : la fuite d'une conversation d'un autre membre n'existe pas dans la conception décrite, car la requête garde data.pseudonym et data.space, readable et ownerOfUnboundConversation revérifient le droit courant, le pseudonyme et la session non révoquée, et le curseur reste lié à la session par CipherContext.conversationList(espace, pseudonyme, session). Seul s'élargit le champ d'un même utilisateur entre ses sessions, ce que d27 ratifie déjà pour GET conversation. Constats. (1) élevée : sty-105 n'est plus une tranche d'une session. Elle porte c1 (tous les parcours en v2), c2, c3, c4, puis c5 à c7 (états de reprise, refus, avis de contexte perdu) côté client, et c8 côté back end (requête Mongo, service, tests), dans deux dépôts, alors qu'aucun écran ne décrit les états de reprise ni l'avis (ftr-015#d28 renvoie texte et écran au propriétaire UX, et le vault n'a pas d'écran pour eux). L'argument de d3 contre la coupe (« une story séparée resterait draft jusqu'à une revue ») ne tient pas : la présente revue est cette revue. Coupe proposée : (a) une story back end seule pour c8, dépôt agf-studio-back, prérequis sty-103, sans dépendre de sty-104 ; (b) sty-105 garde c1 à c4 côté client ; (c) une story cliente de reprise après panne pour c5, c6 et c7, prérequis sty-103, la story (a) et l'écran UX de l'avis ; sty-106 dépend de (a), (b) et (c). (2) moyenne : c8 ne dit pas ce qui reste fermé. Aujourd'hui tout refus d'autorisation fait échouer la page (RuntimeConversationListTest : requireSession en 404 donne not-found). readable relance le refus d'origine (404 ou 401) pour un runtime vivant lié à une autre session ; un constructeur qui attrape ce statut ligne par ligne avalerait aussi une session révoquée en cours de page (401) ou un droit retiré. Écrire que seule la conversation à runtime vivant lié à une autre session est omise, et que session révoquée, droit retiré ou lecture de journal incertaine font échouer toute la page, avec les contrôles de page avant et après conservés. Écrire aussi les cas négatifs absents : autre espace, autre utilisateur, ouverture en cours (le journal existe entre RuntimeConversations.java:152 et la mise en live à :184, sans runtime vivant, donc listée à une seconde session). Faible : l'index (kind, pseudonyme, sessionHash, espace, date) perd en sélectivité sans le filtre ; une page peut être vide avec un curseur, ce que la liste fait déjà. (3) moyenne : c7 branche sur « en phase resumed » alors que le contrat dit que Operation.phase est un texte libre sur lequel le client ne branche pas (x-contract-rules.recovery.phases : seulement kind, state et cause). Le discriminant doit être Conversation.state (une conversation qui continue, ni fusionnée ni perdue) avec kind, state et cause. Et « y compris après un rechargement dans le même navigateur » est incomplet : GET conversation ne rend que activeOperation, donc un utilisateur qui ferme l'onglet pendant awaiting-lease-expiry (jusqu'à cinq minutes) perd l'avis si le fait n'est pas gardé à la demande de reprise et non à l'observation de l'état terminal. L'autre navigateur ou appareil (ftr-015#q5) retire l'avis, ce qui défait l'intention de d28 ; l'écrire dans Limites, pas seulement dans la raison de d3. (4) moyenne : c5 dit « jusqu'à un état terminal » sans borne, alors que le contrat note que la minuterie d'awaiting-lease-expiry vit en mémoire et que l'Operation peut rester running si le back end meurt de nouveau ; il faut le chemin prévu (au-delà de cinq minutes, relire puis retenter avec un requestId neuf). Préciser aussi « requestId neuf » : une nouvelle demande de l'utilisateur prend un requestId neuf, la répétition d'un POST sans réponse peut garder le sien (même Operation). (5) moyenne : c5 à c8 ne citent aucun critère de requirement ; req-089 ne couvre que la publication, sa visibilité et l'ancienne génération, et sty-105 ne cite que req-089#ac2. La liste d'une session neuve et la reprise relèvent de req-053#ac1 et ac2, portés par sty-028 (ftr-014, draft) : double propriété à lever. L'avis de c7 est un comportement visible sans requirement ; ftr-015 est acceptée depuis le 2026-11-02, avant c5 à c8. (6) méthode, moyenne : sty-105 reste ready alors que c5 à c8 et un dépôt s'ajoutent après la confirmation d2 ; les lignes review n'ont pas été rejouées. d3 est étiquetée [déclaré] alors que la règle de lecture, l'omission et les quatre critères sont la conception de l'exécution ; seule la direction était donnée. d1 reste le dernier verdict que transition reconnaît, « à corriger » n'étant pas un grade. (7) faible : knownLimits(1) du contrat dit que sty-105 est « la story cliente » de la découverte, ce qui n'est plus exact. Positif : c5 et c6 couvrent bien l'ordre des refus de d29 et la distinction des deux lost ; c8 est vérifiable sans le code (deux sessions, redémarrage). Aucune correction n'est faite par la revue.
  - Décidé par : reviewer
- **d5** · 2026-11-03 · [déclaré] sty-105 est coupée en trois et revient à c1 à c4, côté client seul (agf-studio-front). La pièce du back end de la découverte par une session neuve (la liste des conversations durables) devient sty-119, repository agf-studio-back, prérequis sty-103 ; le client de la reprise après panne (suivi de l'Operation, refus et pertes distincts, avis du contexte du fournisseur perdu) devient sty-120, repository agf-studio-front, prérequis sty-103 et sty-119. sty-105 ne dépend d'aucune des deux. sty-106 dépend de sty-105, sty-119 et sty-120. Les stories sty-119 et sty-120 restent draft jusqu'à une revue indépendante. Cette décision remplace sty-105#d3, qui ajoutait agf-studio-back et les critères c5 à c8 à sty-105 ; la réponse à sty-105#q1 est celle-ci.
  - Raison : [déclaré] Instruction explicite de l'orchestrateur, sur la délégation du product owner du 2026-11-02, après la revue indépendante sty-105#d4 (constat 1 : la tranche n'est plus une session ; constat 6 : c5 à c8 et un dépôt ajoutés après la confirmation d2 de ready, dont les lignes review ne sont pas rejouées). Cette décision est prise par l'exécution autonome, aucun humain ni rôle n'y a participé. [observé] Les critères c1 à c4 et le champ repositories de sty-105 sont ceux de la revue d1 et de la confirmation d2, inchangés : le statut ready de sty-105 n'est pas touché. [document] ftr-015#d27 à d29 pour la reprise, la découverte et l'avis ; sty-119#d1 pour la levée de la double propriété avec sty-028 ; sty-120#d1 pour le client.
  - Remplace : sty-105#d3
  - Décidé par : exécution headless
_1 décision remplacée, voir l'historique._

- **d6** · 2026-11-03 · Verdict global : bon — seconde revue indépendante après la coupe : sty-105 redevient la story cliente c1 à c4 relue par d1 et confirmée par d2, sans changement de critère.
  - Raison : Revue indépendante, rôle reviewer nommé par la requête, exécution headless. Relu : sty-105 en entier, d5 (qui remplace d3), l'historique, sty-106 d3, sty-119 et sty-120, et le diff 010c0b7..HEAD. Les constats de sty-105#d4 sont levés : (1) la tranche est coupée en sty-119 (back end), sty-120 (client de la reprise) et sty-105 (c1 à c4) ; (2) la fermeture de la liste est reprise par sty-119 c3 et c4 ; (3) à (5) c7, c5 et la traçabilité sont repris par sty-120 et sty-119 ; (6) d3 est remplacée par d5, dont le contenu coupé est conforme à ma proposition. Le champ repositories est revenu à [agf-studio-front], identique à la version relue en d1 et confirmée en d2 : modification à la main d'un champ que ni transition ni entries n'écrivent, non interdite par la méthode ; le statut ready n'est pas touché et se justifie, les critères n'ayant pas changé. Remarques faibles. (a) c1 cite encore « reprend » alors que le détail de la reprise passe dans sty-120 : à lire comme l'appel v2 de la reprise, sans l'attente ni les pertes. (b) sty-105 ne dépend ni de sty-119 ni de sty-120, ce qui est cohérent, mais une liste utile après redémarrage n'existe qu'avec sty-119 ; sty-106 les attend tous. Aucune preuve d'implémentation lue.
  - Décidé par : reviewer
- **d7** · 2026-11-03 · [déclaré] sty-105 dépend désormais de sty-121 : le champ depends_on du frontmatter passe de [sty-099, sty-100, sty-101, sty-102, sty-103, sty-104] à [sty-099, sty-100, sty-101, sty-102, sty-103, sty-104, sty-121]. Aucun critère, requirement, repository ni statut de sty-105 ne change : c1 à c4 restent ceux de la revue d1, confirmés en d2 et relus en d6, et sty-105 reste in-progress. Raison du prérequis : le critère c1 liste « interrompt », et la route interruptDurableTurn n'a aucun handler dans agf-studio-back ; sty-121 le livre. Le client de c1 est écrit contre le contrat et l'erratum ftr-015#d30 : il envoie la révision de sa dernière lecture et un requestId neuf à chaque demande, suit l'Operation jusqu'à un état terminal et n'affiche « tour interrompu » que si le dernier message du tour porte le terminal interrupted ; il classe les 409 par code (turn-not-active, revision-outdated, conversation-closed, request-conflict) au lieu de tous les tenir pour une intention non confirmée, ce qui corrige « Demande non confirmée » jusqu'au rechargement quand le tour a déjà pris fin ; un 409 d'un autre code reste une intention non confirmée. Ses fixtures de phases (admitted, stopping-writes, interrupted, turn-not-stopped) restent compatibles, les phases étant du texte libre. [hypothèse] Un prérequis draft sur une story déjà in-progress est le choix demandé ; sty-105 ne peut pas passer done tant que sty-121 ne l'est pas, et l'intégration contre un vrai back end attend sty-121. sty-106 n'est pas modifiée : elle dépend de sty-105 et atteint sty-121 par elle.
  - Raison : [déclaré] Instruction explicite de l'orchestrateur, sur la délégation du product owner du 2026-11-02 : faire dépendre sty-105 de la nouvelle story du back end de l'interruption ; cette décision est prise par l'exécution autonome, aucun humain ni rôle n'y a participé. [observé] sty-105#c1 liste « interrompt » ; agf-studio-front, branche sty-105-front : runtime-interruption.ts et ses fixtures traitent tout 409 comme une intention non confirmée ; agf-studio-back@77669c4 n'a aucun handler. [document] ftr-015#d30 (erratum) et sty-121.
  - Décidé par : exécution headless

## Questions ouvertes
