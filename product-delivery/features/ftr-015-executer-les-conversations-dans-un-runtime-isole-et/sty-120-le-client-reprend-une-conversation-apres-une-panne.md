---
id: sty-120
type: story
title: "Le client reprend une conversation après une panne et dit ce que la reprise a perdu"
status: done
template_version: 4
requirements: [req-053, req-089]
depends_on: [sty-103, sty-119]
role: builder
repositories: [agf-studio-front]
---

# sty-120 · Le client reprend une conversation après une panne et dit ce que la reprise a perdu

## Description

Le navigateur reprend une conversation après une panne du back end, distingue chaque refus et chaque perte, et dit à l'utilisateur, avant qu'il n'écrive, que le Super agent repart sans le contexte du fournisseur.

## Critères d'acceptation

- `req-053#ac2` « Reprendre une conversation suspendue » — la demande de reprise, son suivi et son attente.
- `req-053#ac3` « Travail nécessaire à la reprise perdu » — la perte de la conversation, dite sans clone vide.
- `req-089#ac2` « Une publication impossible est visible » — la perte partielle, où l'approbation perdue est dite.

Le critère `sty-120#c4` ne cite aucun requirement : l'avis du contexte perdu vient de ftr-015#d28, qu'aucun requirement ne porte encore.

1. **Reprise suivie jusqu'au bout** (`sty-120#c1`)
   **Étant donné** une conversation non close dont le runtime est suspendu, indisponible ou inconnu
   **Quand** l'utilisateur demande la reprise
   **Alors** le client relit la révision, envoie la reprise et suit l'Operation jusqu'à un état terminal
   **Et** une Operation kind=resume à l'état running est montrée comme une attente, sans erreur ni seconde reprise ; la phase awaiting-lease-expiry n'en est qu'un exemple documenté, le client ne branche jamais dessus
   **Et** quand l'Operation est encore running cinq minutes après l'acceptation de la demande (réponse 202), mesurées par le client, il relit la conversation puis retente la reprise avec un requestId neuf
   **Et** un état unknown ou blocked n'est jamais présenté comme une reprise réussie

2. **Demande neuve ou renvoi** (`sty-120#c2`)
   **Étant donné** une demande de reprise partie sans qu'aucune réponse soit reçue, puis une demande faite après un refus, un état unknown ou un état blocked
   **Quand** le client envoie chacune
   **Alors** le renvoi de la demande sans réponse garde son requestId et rend la même Operation
   **Et** la nouvelle demande de l'utilisateur prend un requestId neuf

3. **Refus et pertes distincts** (`sty-120#c3`)
   **Étant donné** une reprise refusée ou une Operation lost de cause work-lost
   **Quand** le client rend le résultat
   **Alors** conversation-closed, revision-outdated (relire puis redemander), runtime-running (relire), work-lost en 410, la perte partielle (la conversation continue, l'approbation perdue est dite) et la perte de la conversation sont dits séparément
   **Et** aucun clone vide ni appel v1 ne remplace le travail perdu

4. **Contexte du fournisseur perdu** (`sty-120#c4`)
   **Étant donné** une Operation de reprise terminée completed, ou lost de cause work-lost, pour une conversation dont l'état est en cours ou en attente de « OK »
   **Quand** l'utilisateur peut de nouveau écrire
   **Alors** le client lui dit, avant qu'il n'écrive, que le Super agent repart sans le contexte du fournisseur et que l'historique visible est conservé
   **Et** l'avis reste affiché jusqu'à l'envoi de son premier message, y compris après un rechargement de la page
   **Et** il n'apparaît ni pour une conversation fusionnée ou perdue par la reprise ni pour une continuation après revue

## Limites

- L'avis n'est pas rétabli après la fermeture de l'onglet, ni dans un autre navigateur ou sur un autre appareil : aucun champ de l'API ne porte le fait qu'une reprise a relancé un CLI neuf (ftr-015#q5).
- Le client ne branche que sur le kind, l'état et la cause de l'Operation et sur l'état de la conversation, jamais sur le texte de la phase.
- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- interface conversations (`conversations-v2-resolution-v1.json`) — reprise après panne, x-contract-rules.recovery
- interface conversations (`conversations-v2.json`) — reprise et opérations, `conversations-v2#resumeDurableConversation`
- ftr-015#d27, ftr-015#d28, ftr-015#d29
- adr-025, sty-107#c6
- sc-010, sc-016

## Décisions

- **d1** · 2026-11-03 · [déclaré] sty-120 est coupée de sty-105 et porte seule le client de la reprise après panne : le suivi de l'Operation de reprise avec son attente bornée, la distinction entre renvoi et nouvelle demande, les refus et pertes distincts, et l'avis du contexte du fournisseur perdu. [hypothèse] Le critère c4 discrimine l'avis sur l'état de la conversation (en cours ou en attente de « OK », ni fusionnée ni perdue) et sur le kind, l'état et la cause de l'Operation, jamais sur la phase, texte libre selon le contrat. [hypothèse] Pour que l'avis survive à une fermeture de l'onglet pendant l'attente, il faudrait garder le fait à la demande de reprise et non à l'état terminal ; ce que fait le client dans le navigateur n'étant pas un champ de l'API, c4 se limite au rechargement de la page et la suite (fermeture de l'onglet, autre navigateur ou appareil) va dans les Limites, avec ftr-015#q5. [hypothèse] Le critère c4 n'a pas de requirement, la story le dit : l'avis vient de ftr-015#d28, qu'aucun requirement ne porte ; faire porter ce comportement par un requirement relève de l'analyse des besoins (agf-capability).
  - Raison : [déclaré] Instruction explicite de l'orchestrateur, sur la délégation du product owner du 2026-11-02, après la revue indépendante sty-105#d4 (constats 1, 3, 4 et 5) : couper sty-105 selon la coupe du reviewer. Cette décision est prise par l'exécution autonome, aucun humain ni rôle n'y a participé. [document] conversations-v2-resolution-v1.json, x-contract-rules.recovery : phases (le client ne branche que sur kind, state et cause, et l'attente d'awaiting-lease-expiry est bornée par un bail de cinq minutes ; au-delà, le client peut relire la conversation et retenter par un nouveau requestId), refusals (même requestId et même révision, même Operation ; même requestId avec une autre révision, 409 request-conflict), outcomes, nativeContext et client. ftr-015#d28 pour l'avis. req-053#ac2 et ac3, req-089#ac2 pour les critères c1 à c3. [observé] sc-010 (st36 et st37) ne décrit que la conversation locale éphémère et le serveur redémarré de la phase locale ; ni sc-010 ni sc-016 n'ont d'écran pour l'attente de reprise, les refus et pertes de reprise ni l'avis : une question non bloquante est posée au propriétaire UX.
  - Décidé par : exécution headless
- **d2** · 2026-11-03 · Verdict global : à corriger — la story reste draft : (1) sty-120#q1 est ouverte et sans écran les critères ne se vérifient pas par un autre que le constructeur, (2) c1 et les Limites se contredisent sur la phase.
  - Raison : Revue indépendante, rôle reviewer nommé par la requête, exécution headless ; je n'ai pas écrit cette story. Relu : sty-120 en entier, d1, q1, conversations-v2-resolution-v1.json (x-contract-rules.recovery : phases, refusals, outcomes, nativeContext, client), sc-010, sc-016, req-053 et req-089. Ce qui tient : la coupe reprend mes constats de sty-105#d4 ; c1 est borné (cinq minutes puis relecture et nouveau requestId), c2 distingue le renvoi d'une demande sans réponse (même requestId, même Operation) d'une nouvelle demande, c3 couvre l'ordre des refus de d29 et les deux lost, c4 discrimine sur l'état de la conversation et non sur la phase, avec ses Limites écrites (onglet fermé, autre navigateur : ftr-015#q5). Constats. (1) moyenne : sty-120#q1, adressée au designer d'expérience, est ouverte, donc la porte ready échoue par script (open-question, vérifié avec transition --check-only) ; et ni sc-010 (st36 et st37, conversation locale éphémère) ni sc-016 ne décrivent l'attente, les refus, les pertes ni l'avis : sans écran ni data-testid, un testeur autre que le constructeur ne peut pas vérifier « est montrée comme une attente » ni « sont dits séparément ». Ce n'est pas un défaut de la story mais la raison de ne pas la passer ready ; une fois q1 répondue, une nouvelle revue confirmera les lignes. (2) moyenne : c1 exige de montrer la phase awaiting-lease-expiry comme une attente, alors que les Limites disent que le client ne branche jamais sur le texte de la phase. Le contrat dit lui-même « l'affiche et ne branche que sur kind, state et cause ». Écrire c1 sur l'Operation kind=resume en état running (attente), sans citer la phase, et garder la valeur awaiting-lease-expiry comme exemple documenté. (3) faible : « après cinq minutes d'attente sans fin » ne dit pas ce qui compte les cinq minutes (depuis la demande, ou depuis que l'Operation est running sans changer de phase) ; le contrat parle de cinq minutes d'attente du bail. Aucun autre constat. Statut non changé : transition set sty-120 ready n'a pas été exécuté.
  - Décidé par : reviewer
- **d3** · 2026-11-03 · [hypothèse] Le critère sty-120#c1 est réécrit sur l'Operation kind=resume à l'état running, montrée comme une attente sans erreur ni seconde reprise ; la phase awaiting-lease-expiry n'y figure plus que comme exemple documenté, jamais comme branchement. Les cinq minutes se comptent depuis l'acceptation de la demande de reprise (réponse 202), mesurées par le client ; une Operation encore running à cette échéance mène à la relecture de la conversation puis à une nouvelle demande avec un requestId neuf. La story reste draft : sty-120#q1 au UX Designer reste ouverte.
  - Raison : [déclaré] Instruction explicite de l'orchestrateur, sur la délégation du product owner du 2026-11-02, après la revue indépendante sty-120#d2 (constats 2 et 3). Cette décision est prise par l'exécution autonome, aucun humain ni rôle n'y a participé. [document] conversations-v2-resolution-v1.json, x-contract-rules.recovery.phases : Operation.phase est un texte libre, le client ne branche que sur kind, state et cause ; le bail dure cinq minutes sans renouvellement. [hypothèse] Compter depuis l'acceptation (202) est la mesure que le client possède sans lire le back end : elle est au moins aussi longue que l'attente du bail, puisque l'Operation est admise avant d'attendre ; elle peut déclencher une relecture inutile mais jamais un second effet, un nouveau requestId étant refusé tant que la conversation n'est pas récupérable (runtime-running).
  - Décidé par : exécution headless
- **d4** · 2026-11-03 · [déclaré] Réponse à sty-120#q1 : aucun écran nouveau n'est nécessaire avant la construction. Le constructeur suit les motifs existants des sections de reprise de sty-103 et de rétention de sty-104 pour l'attente de reprise, chaque refus, chaque perte et l'avis du contexte du fournisseur perdu, puis une revue de conception vérifie le résultat. Une fois q1 répondue et plus aucune question ouverte, sty-120 pourra passer ready, mais seulement après une revue indépendante : cette exécution ne la fait pas passer ready.
  - Raison : [déclaré] Direction donnée par l'orchestrateur, sur la délégation du product owner du 2026-11-03, exécutée sans humain dans la boucle : le UX Designer n'a pas répondu et aucun rôle n'a participé à cette décision. [document] sty-120#d2 (verdict à corriger : q1 ouverte, aucun écran pour l'attente, les refus, les pertes ni l'avis), sc-010 st36 et st37 et sc-016 (aucun de ces états). [hypothèse] Les motifs des sections de reprise de sty-103 et de rétention de sty-104 suffisent au constructeur à fixer la mise en page ; le risque est une mise en page à reprendre, que la revue de conception rattrape, et les data-testid des nouveaux éléments restent à lire par cette revue.
  - Décidé par : exécution headless
- **d5** · 2026-11-03 · Verdict global : bon — revue indépendante : c1 à c4 se vérifient sans lire le code, la question q1 est répondue (sty-120#d4) et la story tient dans une session du repository agf-studio-front.
  - Raison : Revue indépendante, rôle reviewer nommé par la requête, exécution headless ; je n'ai pas écrit cette story. Relu : sty-120 en entier (d1 à d4, q1 dans l'historique), conversations-v2-resolution-v1.json (recovery : refusals, outcomes, phases, nativeContext, client), ftr-015#d27 à d29 et d32, et agf-studio-front (runtime-recovery.component.html et les data-testid existants de la section de reprise de sty-103 ; runtime-retention et runtime-closure de la branche sty-104-front). Ce qui tient : c1 est borné (running vu comme une attente, cinq minutes mesurées depuis le 202 par le client, relecture puis requestId neuf) et ne branche pas sur la phase, comme les Limites ; c2 oppose le renvoi sans réponse (même requestId) à la nouvelle demande ; c3 liste chaque refus et chaque perte avec ses codes (409 conversation-closed, revision-outdated, runtime-running, 410 work-lost, perte partielle, perte de la conversation) et interdit clone vide et repli v1 ; c4 discrimine sur l'état de la conversation et l'Operation, jamais sur la phase, et ses limites (onglet fermé, autre navigateur) sont écrites (ftr-015#d32). Les écrans manquants de mon constat précédent (sty-120#d2) sont remplacés par d4 : le constructeur suit des motifs réels, avec des data-testid existants (runtime-recovery-progress, -stalled, -stale, -uncertain, -outcome), et une revue de conception vérifie ensuite ; cela suffit pour un test de composant avec un faux temps. La question q1 est répondue et plus aucune question n'est ouverte. Constats faibles. (1) recovery.nativeContext cite encore sty-105 pour l'avis du contexte perdu ; c4 de sty-120 est le propriétaire, et le contrat n'est pas une instruction de construction : la lecture de la story prime, à corriger au prochain erratum (voir la décision de revue ftr-015). (2) ftr-015#d32 et l'historique de q5 citent encore sty-105#c7, qui n'existe plus : lire sty-120#c4. (3) c4 « après un rechargement » ne dit pas le support (mémoire de session ou localStorage) : les deux passent et la Limite dit qu'au-delà du rechargement rien n'est garanti. Les dépendances sty-103 (done) et sty-119 (in-progress) ordonnent la construction.
  - Décidé par : reviewer
- **d6** · 2026-11-03 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d7** · 2026-11-03 · Verdict global : bon. Revue indépendante de la livraison front-end de sty-120 (c1 à c4) dans agf-studio-front, branche front-ftr015, ff5a000. La reprise après panne suit l'Operation jusqu'à un état terminal, distingue les pertes, garde l'avis de contexte fournisseur perdu jusqu'au premier message ; la relance automatique à cinq minutes, sous un identifiant neuf, est bornée à trois fois de suite (RESUME_AUTO_RETRIES) puis l'état bloqué offre la relance manuelle, avec test ; aucune boucle rapide. Constat faible non bloquant : l'avis de contexte perdu est gardé dans sessionStorage de l'onglet (l'autre navigateur ne le voit pas), limite déjà écrite dans la story.
  - Raison : Revue indépendante de la livraison front-end (agf-studio-front, branche front-ftr015, ff5a000) ; je n'ai écrit aucun de ces éléments. [mesure] Sur ff5a000 : tsc --noEmit (app et spec) propre ; ng build réussi ; tests unitaires 1190/1190 en profil compact et 1189/1189 en profil wide, trois exécutions wide sans échec. Relus : sty-120 c1 à c4, runtime-recovery.ts, retryStaleResumption du store, et agf-studio-back sty-103/sty-121 pour les codes de reprise. Le flaky du profil wide (fuite de sessionStorage entre specs) est corrigé par test-isolation.spec.ts. Aucune correction n'est faite par la revue.
  - Décidé par : reviewer
- **d8** · 2026-11-03 · Clôture de sty-120 sans exception bornée : chacun des critères sty-120#c1 à c4, req-053#ac2 (demande de reprise, suivi et attente), req-053#ac3 (perte, sans clone vide) et req-089#ac2 (perte partielle dite) est vérifié contre le code, les tests et les preuves fusionnés sur main d'agf-studio-front le 2026-11-03 (sandbox/agf-studio-front#3, merge 7d5786e, dont la tête ff5a000 est celle relue par le reviewer). Aucun critère n'est supprimé ni réduit. Cette clôture ne vaut ni clôture de ftr-015, ni livraison de sty-105.
  - Raison : [déclaré] Instruction de l'orchestrateur, sur la délégation du product owner du 2026-11-02 : clore sty-120 après vérification de chaque critère ; cette décision est prise par l'exécution autonome, non par un humain, et aucun rôle n'y a participé. [observé] agf-studio-front à 7d5786e : git diff ff5a000..7d5786e vide, donc le code relu par le reviewer est celui de main. Specs runtime-recovery.store.spec.ts (c1 suivi jusqu'à l'état terminal, attente running, relecture à cinq minutes et requestId neuf ; c2 renvoi sans réponse au même requestId, demande neuve au requestId neuf ; c3 refus et pertes dits séparément, sans clone vide ni appel v1 ; c4 avis du contexte du fournisseur perdu), runtime-recovery.spec.ts et runtime-recovery.component.spec.ts. Preuves ci/evidence/sty-120/2026-11-03/harness-report.json : 25 contrôles sur 25 passés, dont c4 (avis avant d'écrire, conservé après rechargement, absent après conversation fusionnée, perdue, blocked ou unknown, absent dans un nouvel onglet) en vues 800 et 1400, plus axe-findings.json et captures. Dépendances sty-103 et sty-119 done. [mesure] Rapporté par le reviewer à ff5a000 et par le coordinateur sur main : tests unitaires 1190/1190 en profil compact, 1189/1189 en profil wide trois fois, tsc et build propres ; je n'ai rejoué aucun test du front dans cette session. Verdict du reviewer : sty-120#d7 (bon, c1 à c4). [document] Limites consignées, constat faible de d7 et Limites de la story : l'avis de contexte perdu est gardé dans le sessionStorage de l'onglet, il n'est pas rétabli après la fermeture de l'onglet ni dans un autre navigateur (ftr-015#q5) ; la relance automatique à cinq minutes est bornée à trois fois puis la relance manuelle est offerte. Gate done : chaque critère vérifié ou exception acceptée ; aucune n'est nécessaire.
  - Décidé par : exécution headless
- **d9** · 2026-11-03 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Questions ouvertes
