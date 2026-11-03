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

## Questions ouvertes
