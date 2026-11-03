---
id: sty-119
type: story
title: "Une session neuve retrouve dans la liste des conversations durables celles de son utilisateur"
status: in-progress
template_version: 4
requirements: [req-053]
depends_on: [sty-103]
role: builder
repositories: [agf-studio-back]
---

# sty-119 · Une session neuve retrouve dans la liste des conversations durables celles de son utilisateur

## Description

Après un redémarrage du back end, une session neuve retrouve dans la liste les conversations de son utilisateur dans l'espace, sans en lier ni en reprendre aucune.

## Critères d'acceptation

- `req-053#ac1` « La liste montre l'état de chaque conversation » — la découverte par une session neuve, sans exposer ni un autre utilisateur ni un espace non autorisé.
- `req-053#ac2` « Reprendre une conversation suspendue » — la liste permet à une session neuve de retrouver la conversation à reprendre ; la reprise elle-même est celle de sty-103.

1. **Découverte par une session neuve** (`sty-119#c1`)
   **Étant donné** un back end redémarré et une session neuve d'un utilisateur qui a, dans l'espace, des conversations de tous états liées à la session morte
   **Quand** elle liste les conversations de l'espace
   **Alors** la liste rend toutes les conversations de cet utilisateur dans cet espace avec leur état, y compris celles liées à la session morte
   **Et** la lecture ne lie, ne reprend ni ne modifie aucune conversation

2. **Frontières de la liste** (`sty-119#c2`)
   **Étant donné** une conversation d'un autre utilisateur du même espace et une conversation du même utilisateur dans un autre espace
   **Quand** une session neuve de l'utilisateur liste l'espace
   **Alors** aucune de ces deux conversations n'y paraît
   **Et** un droit sur l'espace retiré refuse la demande sans rendre de liste

3. **Runtime tenu par une autre session** (`sty-119#c3`)
   **Étant donné** une conversation de l'utilisateur dont le runtime est vivant sous une autre de ses sessions, une autre dont l'ouverture est encore en cours dans ce back end, une troisième dont la reprise est en cours sous une autre session, et d'autres conversations de l'utilisateur
   **Quand** une seconde session de l'utilisateur liste l'espace
   **Alors** ces trois conversations sont omises de la page, sans la faire échouer, la reprise en cours étant omise comme l'ouverture en cours, sauf pour la session qui exécute elle-même cette reprise, qui voit toujours sa conversation comme elle voit sa propre ouverture
   **Et** les autres conversations de l'utilisateur y paraissent

4. **Refus qui font échouer la page** (`sty-119#c4`)
   **Étant donné** une session révoquée ou un droit sur l'espace retiré pendant la lecture d'une page, ou une lecture de conversation dont le résultat est incertain
   **Quand** la liste est lue
   **Alors** toute la page échoue avec le refus d'origine
   **Et** aucune ligne n'est omise à la place de ce refus

## Limites

- La route, le schéma et les champs de la liste ne changent pas ; le contrat dit déjà « conversations autorisées de l'espace ».
- La reprise, sa règle de lecture et le rattachement d'une session neuve restent ceux de sty-103 (ftr-015#d27).
- La liste d'une conversation fusionnée, abandonnée ou perdue ne change pas non plus : elle paraît avec son état.

## Références

- interface conversations (`conversations-v2.json`) — liste des conversations, `conversations-v2#listDurableConversations`
- ftr-015#d27 et ftr-015#d29 (limite connue 1) — rattachement d'une session neuve et découverte à livrer
- adr-024, adr-025
- sc-016
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeRecords.java — la liste est filtrée par la session liée
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeConversations.java — liste, règle de lecture d'une session neuve et ouverture (le journal existe avant le runtime vivant)

## Décisions

- **d1** · 2026-11-03 · [déclaré] sty-119 est coupée de sty-105 et porte seule la pièce du back end de la découverte par une session neuve : la liste des conversations durables (listDurableConversations) rend celles de l'utilisateur dans l'espace sans exiger la session liée, et tout refus d'autorisation fait échouer la page, la seule omission par ligne étant celle d'une conversation au runtime tenu par une autre session (vivant, ou en cours d'ouverture dans ce back end). Elle cite req-053#ac1 et req-053#ac2. [hypothèse] Double propriété avec sty-028 (ftr-014, draft, req-053#ac1 à ac5) levée ainsi : sty-119 possède le comportement du back end de la liste sur le runtime de ftr-015, pour les parties de req-053#ac1 (une session neuve voit ses conversations et seulement les siennes) et de req-053#ac2 (elle les retrouve pour les reprendre) ; sty-028 garde l'état affiché de chaque conversation, la rétention configurable, l'abandon et la perte (ac3 à ac5) et consomme cette liste sans la réimplémenter. Le vault ne change pas sty-028 ici, de la feature ftr-014 non acceptée : si elle livre sa propre liste, elle dépend de sty-119.
  - Raison : [déclaré] Instruction explicite de l'orchestrateur, sur la délégation du product owner du 2026-11-02, après la revue indépendante sty-105#d4 (constat 1, coupe proposée ; constat 2, fermeture de c8 ; constat 5, double propriété). Cette décision est prise par l'exécution autonome, aucun humain ni rôle n'y a participé. [observé] agf-studio-back@77669c4 : RuntimeRecords.conversations filtre sur sessionHash et RuntimeConversations.list appelle authorize, qui exige la session liée ; la page refuse tout (RuntimeConversationListTest) ; readable relance le refus d'origine (404 ou 401) pour un runtime vivant lié à une autre session, donc un traitement ligne par ligne de ce statut avalerait aussi une session révoquée en cours de page ou un droit retiré ; dans open, le journal est créé avant la mise en live du runtime, donc une ouverture en cours se lirait comme non vivante. [document] ftr-015#d29, limite connue 1 : la découverte d'une session neuve est un écart de listDurableConversations à livrer. req-053#ac1 et ac2 ; sty-028, Références : le contrat conversations est réutilisé depuis ftr-015. [hypothèse] L'omission d'une ouverture en cours est la lecture la plus prudente : la conversation appartient encore à la session qui l'ouvre ; elle devient lisible dès que l'ouverture s'achève ou que le back end redémarre. Index de la requête (kind, pseudonyme, espace, date) moins sélectif sans le filtre de session : à mesurer par le constructeur, sans changer la page.
  - Décidé par : exécution headless
- **d2** · 2026-11-03 · Verdict global : bon — la liste fermée est conforme au code relu ; deux remarques faibles pour le constructeur.
  - Raison : Revue indépendante, rôle reviewer nommé par la requête, exécution headless ; je n'ai pas écrit cette story. Relu : sty-119 en entier, d1, req-053#ac1 et ac2, ftr-015#d27 et d29, conversations-v2.json (listDurableConversations) et agf-studio-back@77669c4 (RuntimeRecords.conversations, RuntimeConversations.list, authorize, readable, ownerOfUnboundConversation, open, RuntimeConversationListTest). Fermeture [observé] : aujourd'hui la liste exige requireUnrevokedSession avant et après, access.authorize avant et après, et fait échouer la page sur tout refus de ligne et sur toute lecture de journal sauf NOT_FOUND ; c4 reprend ces échecs (session révoquée, droit retiré, lecture incertaine). readable ne relance un refus que pour un runtime vivant tenu par une autre session ; c3 limite l'omission à ce cas et à l'ouverture en cours, qui se lit dans l'enregistrement d'ouverture, le journal étant créé avant la mise en live. Pas de fuite : la requête garde pseudonyme et espace, c2 le teste, le curseur reste lié à la session. Les quatre critères sont observables sans le code (deux sessions, un redémarrage simulé, doubles du journal et des enregistrements), la tranche tient dans un dépôt et une session. Remarques faibles. (a) « dans ce back end » doit se lire dans la mémoire du processus : une ouverture restée running dans l'enregistrement après la mort du back end ne doit pas être cachée à jamais ; c3 ne dit pas non plus que la session qui ouvre voit sa propre ouverture comme aujourd'hui. (b) req-053 liste ftr-002 et ftr-014 dans features, pas ftr-015 ; sty-028 (ftr-014) garde req-053#ac1 et ac2 dans sa propre liste sans mention de sty-119 ; la double propriété n'est levée que par sty-119#d1 et l'architecture de ftr-014 non acceptée. Le nombre de comportements de ftr-015 dépasse déjà la borne de la checklist (huit) avant cette coupe : à porter à l'acceptation de la feature. Aucune preuve d'implémentation lue.
  - Décidé par : reviewer
- **d3** · 2026-11-03 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d4** · 2026-11-03 · [déclaré] sty-119#c3 gagne un cas : une conversation de l'utilisateur dont la reprise est en cours sous une autre session est omise de la page, sans la faire échouer, de la même façon qu'une ouverture en cours. Le critère liste désormais trois conversations omises (runtime vivant sous une autre session, ouverture en cours, reprise en cours) et les autres conversations de l'utilisateur y paraissent toujours.
  - Raison : [déclaré] Direction donnée par l'orchestrateur, sur la délégation du product owner du 2026-11-03, exécutée sans humain dans la boucle : aucun rôle n'a participé à cette décision. [document] ftr-015#d27 (une conversation n'a qu'une session liée, la reprise par une seconde session lui prend la liaison) et sty-119#c3. [hypothèse] Le critère étend celui qui a reçu un verdict bon (sty-119#d2) et un passage ready (sty-119#d3) : la story est in-progress, le ready ne se rejoue pas et le constructeur lit le cas ajouté.
  - Décidé par : exécution headless
- **d5** · 2026-11-03 · Verdict global : bon — le cas ajouté à c3 (une reprise en cours sous une autre session est omise comme une ouverture en cours) est observable et cohérent avec ftr-015#d27.
  - Raison : Revue indépendante du critère amendé, rôle reviewer nommé par la requête, exécution headless ; je n'ai pas écrit cette story. Relu : sty-119 c3 et d4, ftr-015#d27 (une conversation n'a qu'une session liée, la reprise par une seconde session prend la liaison), recovery.authorization et agf-studio-back@77669c4 (RuntimeRecords.conversations, RuntimeConversations.resume). Ce qui tient : la liste de la session neuve montre toujours les autres conversations de l'utilisateur, et les trois cas omis se préparent avec des doubles ; la page ne doit pas échouer, ce qui se vérifie. Une session suffit : un filtre et ses tests. Constats faibles. (1) c3 ne dit pas le cas d'une reprise en cours sous la session qui liste elle-même ; la lecture naturelle (elle la voit, comme sa propre conversation) est à écrire en [hypothèse] par l'analyste. (2) « reprise en cours » se lit par une Operation kind=resume non réglée ; le critère pourrait le dire. Pas de statut changé : sty-119 reste in-progress, le ready ne se rejoue pas.
  - Décidé par : reviewer
- **d6** · 2026-11-03 · [déclaré] sty-119#c3 précise que la session qui exécute elle-même une reprise voit toujours la conversation concernée dans sa liste, comme elle voit sa propre ouverture en cours ; seules les autres sessions l'omettent.
  - Raison : [déclaré] Instruction de l'orchestrateur, sur la délégation du product owner du 2026-11-03, après la revue indépendante de sty-119 ; aucun rôle n'a participé. [document] sty-119#c3 et sty-119#d4.
  - Décidé par : exécution headless
- **d7** · 2026-11-03 · Verdict global : bon. Revue indépendante de la livraison de sty-119 dans agf-studio-back (branche sty-119, commits 6ba6b0d, 9eeab31 et e602347 sur main 77669c4) ; je n'ai écrit aucun de ces éléments. Critères c1 à c4 : la liste ne filtre plus sur la session liée (pseudonyme et espace seuls), toute exception autre que 404 ou 401 fait échouer la page, ownerOf refait droit d'espace, propriétaire et session non révoquée, la page refait droit et révocation après la boucle, et seule l'omission par ligne est celle d'un runtime vivant actif, d'une ouverture ou d'une reprise tenus par heldIds. La session qui ouvre ou reprend voit sa propre ligne (liaison faite avant la soumission, d6). La lecture n'écrit ni liaison, ni reprise, ni journal. Le curseur reste lié à session, espace et pseudonyme. Constats de la première revue, tous corrigés : la reprise en cours sous une autre session n'était pas tenue (9eeab31 : heldIds, relâchée sur rejet de soumission, échec de liaison et fin de recover, attente du bail comprise ; une seconde reprise d'une autre session est refusée 409 runtime-running) ; l'index (kind, pseudonyme, espace, date) manquait (ajouté) ; l'opération illisible après l'attente du bail gardait la tenue pour toujours (e602347, relâchée si recover n'est pas entré, et deferred protège le finally). Reste faible, accepté : une reprise rejouée avec le même identifiant pendant que la première est en vol reçoit 409 au lieu de l'opération ; une page peut être plus courte que la limite avec un curseur.
  - Raison : Revue indépendante, rôle reviewer nommé par la requête, exécution headless. [mesure] Sur des copies git archive avec un conteneur Mongo 8.0.12 propre : à 6ba6b0d, RuntimeConversationDiscoveryTest 4, RuntimeConversationListTest 11, RuntimeRecordsTest 6, RuntimeRecoveryTest 20, puis 601 tests sans échec (3 ignorés) ; à 9eeab31 et e602347, RuntimeRecoveryTest 23 puis 24 et RuntimeConversation*Test sans échec. Le test a_resumption_whose_operation_cannot_be_read_after_the_lease_wait_releases_its_hold échoue quand seule la lambda de admitWhenFree est rétablie (build propre) et passe avec le correctif. La suite complète sur 9eeab31 (2190 tests) est le résultat du constructeur, non rejoué par moi.
  - Décidé par : reviewer
