---
id: sty-105
type: story
title: "Le client parcourt toute la conversation durable sans utiliser les actions éphémères"
status: ready
template_version: 4
requirements: [req-089]
depends_on: [sty-099, sty-100, sty-101, sty-102, sty-103, sty-104]
role: builder
repositories: [agf-studio-back, agf-studio-front]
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

5. **Reprise suivie jusqu'au bout** (`sty-105#c5`)
   **Étant donné** une conversation non close dont le runtime est suspendu, indisponible ou inconnu
   **Quand** l'utilisateur demande la reprise
   **Alors** le client relit la révision, envoie la reprise avec un requestId neuf à chaque tentative et suit l'Operation jusqu'à un état terminal
   **Et** la phase awaiting-lease-expiry est montrée comme une attente, sans erreur ni seconde reprise, et un état unknown ou blocked n'est jamais présenté comme une reprise réussie

6. **Refus et pertes distincts** (`sty-105#c6`)
   **Étant donné** une reprise refusée ou une Operation lost de cause work-lost
   **Quand** le client rend le résultat
   **Alors** conversation-closed, revision-outdated (relire puis redemander), runtime-running (relire), work-lost en 410, la perte partielle (la conversation continue, l'approbation perdue est dite) et la perte de la conversation sont dits séparément
   **Et** aucun clone vide ni appel v1 ne remplace le travail perdu

7. **Contexte du fournisseur perdu** (`sty-105#c7`)
   **Étant donné** une reprise terminée completed, ou lost de cause work-lost, en phase resumed, pour une conversation qui continue
   **Quand** l'utilisateur peut de nouveau écrire
   **Alors** le client lui dit, avant qu'il n'écrive, que le Super agent repart sans le contexte du fournisseur et que l'historique visible est conservé
   **Et** l'avis reste affiché jusqu'à l'envoi de son premier message, y compris après un rechargement de la page dans le même navigateur, et n'apparaît ni pour une reprise qui ne relance aucun CLI ni pour une continuation après revue

8. **Découverte par une session neuve** (`sty-105#c8`)
   **Étant donné** un back end redémarré et une session neuve d'un utilisateur qui a des conversations non closes dans l'espace
   **Quand** le client liste les conversations
   **Alors** la liste rend celles de cet utilisateur, y compris celles liées à la session morte, sans en lier ni en reprendre aucune
   **Et** la conversation d'un autre utilisateur et celle dont le runtime vivant est lié à une autre session n'y paraissent pas

## Limites

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.
- Le back end ne change que la liste des conversations durables (`conversations-v2#listDurableConversations`) : aucune route, aucun schéma ni aucun champ n'est ajouté ou changé.

## Références

- interface conversations (`conversations-v2.json`) — famille complète et découverte
- ftr-015#d1
- ftr-015#d27, ftr-015#d28, ftr-015#d29 — reprise après panne ; interface conversations (`conversations-v2-resolution-v1.json`) — x-contract-rules.recovery
- adr-025, sty-107#c6
- req-080 — conservation des brouillons par contexte
- sc-010, sc-016
- agf-studio-front:src/app/conversation/side-chat.component.ts — parcours existants à préserver
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeRecords.java — la liste est filtrée par la session liée

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Migration de tous les parcours v2, absence de repli v1, restauration exacte des brouillons y compris type et reconnexion ; régression profils et petits écrans.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-03 · [déclaré] sty-105 ne reste pas côté client seul : agf-studio-back est ajouté à ses repositories, pour une seule pièce du back end, la liste GET /api/v2/spaces/{trigramme}/conversations (listDurableConversations). Elle doit rendre les conversations de l'utilisateur dans l'espace à une session neuve, au lieu de ne rendre que celles liées à la session courante : le filtre sur la session liée de RuntimeRecords.conversations est retiré au profit du même utilisateur et du même espace, et RuntimeConversations.list applique la règle de lecture de readable (droit courant sur l'espace, même pseudonyme, session non révoquée, runtime non vivant sous une autre session) sans rien lier ni reprendre ; une conversation à runtime vivant lié à une autre session est omise de la page, sans la faire échouer. Aucune route, aucun schéma ni aucun champ du contrat ne change : la description du contrat dit déjà « conversations autorisées de l'espace ». Quatre critères sont ajoutés : sty-105#c5 (reprise suivie jusqu'à un état terminal, requestId neuf, awaiting-lease-expiry comme attente), sty-105#c6 (refus et pertes distincts), sty-105#c7 (avis de contexte du fournisseur perdu avant d'écrire, qui reste jusqu'au premier message envoyé) et sty-105#c8 (découverte par une session neuve). Le texte et l'écran de l'avis restent au propriétaire UX (ftr-015#d28). Aucun autre changement du back end n'est demandé : les codes de refus, l'Operation lost de cause work-lost et la phase awaiting-lease-expiry sont déjà rendus par POST resumptions et GET operation.
  - Raison : [déclaré] Instruction explicite de l'orchestrateur, sur la délégation du product owner du 2026-11-02 : trancher si sty-105 reste côté client seul et, sinon, dire exactement la pièce du back end. Cette décision est prise par l'exécution autonome, aucun humain ni rôle n'y a participé. [observé] agf-studio-back@77669c4 : RuntimeRecords.conversations filtre sur sessionHash, RuntimeConversations.list appelle authorize qui exige la session liée ; ownerOfUnboundConversation et readable portent déjà la règle de lecture d'une session neuve pour GET conversation et GET operation ; GET conversation rend activeOperation et la liste des messages, jamais une Operation de reprise terminée. [document] ftr-015#d29, limite connue 1 : la découverte par une session neuve est un écart de listDurableConversations non ratifié comme cible, à livrer, sty-105 étant la story cliente ; ftr-015#d27 pour la règle de lecture. [hypothèse] Une seule story pour les deux dépôts, comme sty-103 et sty-104, plutôt qu'une story back end qui précède : la pièce du back end tient en un critère, et une story séparée resterait draft jusqu'à une revue qui ne se joue pas ici ; si le product owner préfère la couper, c8 et la ligne de Limites en sont les seuls éléments. [hypothèse] L'avis de c7 se rétablit après un rechargement dans le même navigateur parce que le client garde, par conversation, le fait de la reprise terminée jusqu'au premier message envoyé : aucun champ de l'API ne le porte (ftr-015#d28) et le flux d'événements ne rend pas les Operations ; sur un autre navigateur ou appareil, le fait est perdu, ce que la question posée à l'architecte sur ftr-015 reprend.
  - Décidé par : exécution headless
- **d4** · 2026-11-03 · Verdict global : à corriger — la tranche est trop grosse pour une session et c5 à c8 demandent des précisions : (1) découpage, (2) c8 doit rester fermé en cas de doute, (3) c7, (4) c5, (5) traçabilité, (6) méthode.
  - Raison : Revue indépendante de la branche vault/start-sty-104-sty-029 (agf-review, lentilles critique et cas limites), rôle reviewer nommé par la requête, exécution headless ; l'auteur de c5 à c8 n'a rien écrit ici. Lu : sty-105 c1 à c8, d3, ftr-015#d27 à d29, conversations-v2-resolution-v1.json (x-contract-rules.recovery : authorization, refusals, outcomes, phases, nativeContext, knownLimits), req-089, sty-028, sty-107#c6 et agf-studio-back@77669c4 (RuntimeRecords.conversations, RuntimeConversations.list, authorize, readable, ownerOfUnboundConversation, RuntimeConversationCursor). Autorisation de c8 [observé] : la fuite d'une conversation d'un autre membre n'existe pas dans la conception décrite, car la requête garde data.pseudonym et data.space, readable et ownerOfUnboundConversation revérifient le droit courant, le pseudonyme et la session non révoquée, et le curseur reste lié à la session par CipherContext.conversationList(espace, pseudonyme, session). Seul s'élargit le champ d'un même utilisateur entre ses sessions, ce que d27 ratifie déjà pour GET conversation. Constats. (1) élevée : sty-105 n'est plus une tranche d'une session. Elle porte c1 (tous les parcours en v2), c2, c3, c4, puis c5 à c7 (états de reprise, refus, avis de contexte perdu) côté client, et c8 côté back end (requête Mongo, service, tests), dans deux dépôts, alors qu'aucun écran ne décrit les états de reprise ni l'avis (ftr-015#d28 renvoie texte et écran au propriétaire UX, et le vault n'a pas d'écran pour eux). L'argument de d3 contre la coupe (« une story séparée resterait draft jusqu'à une revue ») ne tient pas : la présente revue est cette revue. Coupe proposée : (a) une story back end seule pour c8, dépôt agf-studio-back, prérequis sty-103, sans dépendre de sty-104 ; (b) sty-105 garde c1 à c4 côté client ; (c) une story cliente de reprise après panne pour c5, c6 et c7, prérequis sty-103, la story (a) et l'écran UX de l'avis ; sty-106 dépend de (a), (b) et (c). (2) moyenne : c8 ne dit pas ce qui reste fermé. Aujourd'hui tout refus d'autorisation fait échouer la page (RuntimeConversationListTest : requireSession en 404 donne not-found). readable relance le refus d'origine (404 ou 401) pour un runtime vivant lié à une autre session ; un constructeur qui attrape ce statut ligne par ligne avalerait aussi une session révoquée en cours de page (401) ou un droit retiré. Écrire que seule la conversation à runtime vivant lié à une autre session est omise, et que session révoquée, droit retiré ou lecture de journal incertaine font échouer toute la page, avec les contrôles de page avant et après conservés. Écrire aussi les cas négatifs absents : autre espace, autre utilisateur, ouverture en cours (le journal existe entre RuntimeConversations.java:152 et la mise en live à :184, sans runtime vivant, donc listée à une seconde session). Faible : l'index (kind, pseudonyme, sessionHash, espace, date) perd en sélectivité sans le filtre ; une page peut être vide avec un curseur, ce que la liste fait déjà. (3) moyenne : c7 branche sur « en phase resumed » alors que le contrat dit que Operation.phase est un texte libre sur lequel le client ne branche pas (x-contract-rules.recovery.phases : seulement kind, state et cause). Le discriminant doit être Conversation.state (une conversation qui continue, ni fusionnée ni perdue) avec kind, state et cause. Et « y compris après un rechargement dans le même navigateur » est incomplet : GET conversation ne rend que activeOperation, donc un utilisateur qui ferme l'onglet pendant awaiting-lease-expiry (jusqu'à cinq minutes) perd l'avis si le fait n'est pas gardé à la demande de reprise et non à l'observation de l'état terminal. L'autre navigateur ou appareil (ftr-015#q5) retire l'avis, ce qui défait l'intention de d28 ; l'écrire dans Limites, pas seulement dans la raison de d3. (4) moyenne : c5 dit « jusqu'à un état terminal » sans borne, alors que le contrat note que la minuterie d'awaiting-lease-expiry vit en mémoire et que l'Operation peut rester running si le back end meurt de nouveau ; il faut le chemin prévu (au-delà de cinq minutes, relire puis retenter avec un requestId neuf). Préciser aussi « requestId neuf » : une nouvelle demande de l'utilisateur prend un requestId neuf, la répétition d'un POST sans réponse peut garder le sien (même Operation). (5) moyenne : c5 à c8 ne citent aucun critère de requirement ; req-089 ne couvre que la publication, sa visibilité et l'ancienne génération, et sty-105 ne cite que req-089#ac2. La liste d'une session neuve et la reprise relèvent de req-053#ac1 et ac2, portés par sty-028 (ftr-014, draft) : double propriété à lever. L'avis de c7 est un comportement visible sans requirement ; ftr-015 est acceptée depuis le 2026-11-02, avant c5 à c8. (6) méthode, moyenne : sty-105 reste ready alors que c5 à c8 et un dépôt s'ajoutent après la confirmation d2 ; les lignes review n'ont pas été rejouées. d3 est étiquetée [déclaré] alors que la règle de lecture, l'omission et les quatre critères sont la conception de l'exécution ; seule la direction était donnée. d1 reste le dernier verdict que transition reconnaît, « à corriger » n'étant pas un grade. (7) faible : knownLimits(1) du contrat dit que sty-105 est « la story cliente » de la découverte, ce qui n'est plus exact. Positif : c5 et c6 couvrent bien l'ordre des refus de d29 et la distinction des deux lost ; c8 est vérifiable sans le code (deux sessions, redémarrage). Aucune correction n'est faite par la revue.
  - Décidé par : reviewer

## Questions ouvertes
