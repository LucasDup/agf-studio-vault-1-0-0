---
id: sty-102
type: story
title: "Une résolution et une nouvelle base sont relues avant de poursuivre la fusion"
status: in-progress
template_version: 4
requirements: [req-101]
depends_on: [sty-101, sty-107]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-102 · Une résolution et une nouvelle base sont relues avant de poursuivre la fusion

## Description

L'utilisateur arbitre chaque conflit et confirme la somme rebasée quand main a changé, sans verrou d'espace conservé pendant son attente.

## Critères d'acceptation

- `req-101` — nouvelle base après contrôle et corrections des erreurs introduites.

1. **Conflit conservé** (`sty-102#c1`)
   **Étant donné** un rebase arrêté
   **Quand** le harnais propose une résolution
   **Alors** l'utilisateur voit les textes complets et la résolution, le rebase interrompu est conservé et aucune fusion ne précède l'accord

2. **Chaque arrêt relu** (`sty-102#c2`)
   **Étant donné** une résolution approuvée suivie d'un autre conflit
   **Quand** le rebase continue
   **Alors** la nouvelle résolution exige une nouvelle revue exacte et une nouvelle approbation, sans éditeur ou hook exécutable privilégié

3. **Nouvelle base confirmée** (`sty-102#c3`)
   **Étant donné** main a avancé depuis les commits approuvés
   **Quand** la branche est rebasée et repoussée avec garde
   **Alors** la somme exacte contre ce main est montrée avant confirmation et une revue integration ne crée pas de commit

4. **Attente sans gel** (`sty-102#c4`)
   **Étant donné** une confirmation utilisateur attend
   **Quand** un autre utilisateur termine son opération
   **Alors** le verrou d'espace est libre ; au retour, une nouvelle tête main invalide l'accord et relance la phase sûre sous la même intention

5. **Écrire après un arrêt d'intégration retiré** (`sty-102#c5`)
   **Étant donné** un reçu integration dont la demande de fin est retirée, de sorte que le reçu est aborted
   **Quand** l'utilisateur envoie un message
   **Alors** le message est admis comme après le retrait d'un reçu resolution ou correction, sans revue ni approbation préalable
   **Et** le CLI, resté suspended, est repris par la reprise native de sty-107, ou le message est refusé explicitement, jamais servi avec un contexte vide

## Limites

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — rebase, review, resolve, merge
- interface conversations (`conversations-v2.json`) — confirmations et opérations
- adr-024
- ftr-015#d34 — l'écriture est de nouveau admise après un arrêt d'intégration retiré (c5)
- sc-010

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Chaque résolution relue, somme sur main confirmée sans commit supplémentaire, verrou libéré pendant attente et accord invalidé si main change.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-02 · Ajouter sty-107 aux prérequis de la continuation humaine, en conservant sty-101 : la boucle de résolution/correction exige la continuité normale du contexte fournisseur après revue. Aucun critère de résolution, nouvelle base ou attente n’est retiré ni déclaré prouvé.
  - Raison : [déclaré] Découpage complémentaire autorisé dans ftr-015. [observé] Le reviewer indépendant du ticket signale que le seul prérequis sty-101 permettait de planifier la continuation humaine sans sa continuité fournisseur. Correction du lien aval ; état ready conservé, sty-103 inchangée.
  - Décidé par : analyste
- **d5** · 2026-11-03 · [déclaré] Le critère propre sty-102#c5 est ajouté : après le retrait d'un arrêt d'intégration (reçu integration aborted), un message est admis comme après le retrait d'un reçu resolution ou correction ; le CLI reste suspended et est repris par la reprise native de sty-107 au premier message, ou le message est refusé explicitement. Il livre la règle de ftr-015#d34 (writerAdmissible n'exclut plus le kind integration pour un reçu aborted). c1 à c4 ne changent pas.
  - Raison : [déclaré] Direction donnée par l'orchestrateur, sur la délégation du product owner du 2026-11-03, exécutée sans humain dans la boucle : aucun rôle n'a participé à cette décision. [document] ftr-015#d34 ; agf-ticket autorise l'ajout d'un critère propre à une story qui n'est ni done ni dropped (sty-102 est in-progress, sty-101 et sty-107 ses prérequis). [hypothèse] sty-102 possède les reçus de continuation (ftr-015#d25) ; le constructeur peut tenir c5 dans une suite de son travail en cours, et le critère ne vaut pas livraison tant qu'une revue ne l'a pas vérifié.
  - Décidé par : exécution headless
- **d6** · 2026-11-03 · Verdict global : bon — le critère c5 (écrire après un arrêt d'intégration retiré) est observable et cohérent avec ftr-015#d34 ; c1 à c4 ne changent pas. Réserve : le texte de writerAdmission doit encore recevoir le cas d'interruption (voir sty-121#d5), sans effet sur c5.
  - Raison : Revue indépendante des critères amendés, rôle reviewer nommé par la requête, exécution headless ; je n'ai pas écrit cette story. Relu : sty-102 c5 et d5, ftr-015#d26 et d34, x-contract-rules.writerAdmission, waiting, abortVersusClose et behavioralExtension, et agf-studio-back@77669c4 (RuntimeConversations.writerAdmissible : le kind integration est bien exclu aujourd'hui, ce que c5 change). Ce qui tient : Étant donné, Quand, Alors se vérifient par une requête (POST messages après le retrait d'un reçu integration : admis, CLI repris par sty-107 ou refus explicite runtime-unavailable) ; l'édition de writerAdmission remplace la règle de d26 sans contredire waiting (« pendant un reçu integration aucun écrivain », le reçu aborted n'est plus ouvert), abortVersusClose (le CLI reste arrêté, le prochain message le reprend) ni behavioralExtension (messages non bloqués après withdraw ou aborted) ; l'ordre des deux conditions (b) est inchangé pour resolution et correction. Le texte dit lui-même que le code ne tient pas encore la règle : c5 est donc le test qui échoue d'abord, ce qui est voulu. Constats faibles. (1) d34 est écrit sans « Remplace » : la règle de d26 est remplacée seulement dans le texte, d26 couvre d'autres points qui restent en vigueur, donc c'est correct, mais un lecteur de d26 ne voit pas la nuance. (2) c5 ne dit pas l'état de Conversation.state après le retrait (en-cours), que le contrat dit ; sans effet sur la vérification. Une session suffit : un prédicat de writerAdmissible et ses tests.
  - Décidé par : reviewer
- **d7** · 2026-11-03 · Verdict global : bon. Revue indépendante de la livraison front-end de sty-102#c5 seulement, dans agf-studio-front, branche front-ftr015, ff5a000. receiptWriter admet un écrivain après le retrait (aborted) d'un reçu de tout kind, intégration comprise, tandis que les reçus d'intégration ouverts (awaiting-review, confirming, unknown) le gardent fermé : identique à RuntimeConversations.writerAdmissible (agf-studio-back, branche sty-121) et au cas (b) de x-contract-rules.writerAdmission ; le reçu le plus récent est choisi par séquence maximale. Tests ajoutés pour aborted, les trois états ouverts et les reçus resolution et correction. Aucun constat.
  - Raison : Revue indépendante de la livraison front-end (agf-studio-front, branche front-ftr015, ff5a000) ; je n'ai écrit aucun de ces éléments. [mesure] Sur ff5a000 : tsc --noEmit (app et spec) propre ; ng build réussi ; tests unitaires 1190/1190 en profil compact et 1189/1189 en profil wide, trois exécutions wide sans échec. Relus : sty-102#c5, ftr-015#d34, writerAdmission du supplément et writerAdmissible côté back end. Les autres critères de sty-102 ne sont pas couverts par cette revue. Aucune correction n'est faite par la revue.
  - Décidé par : reviewer
- **d8** · 2026-11-03 · Verdict global : bon, pour la part du back end de sty-102#c5 seule (commit 3cb2438 d'agf-studio-back, branche sty-121 : writerAdmissible). Revue indépendante ; je n'ai pas écrit ce commit et je n'ai lancé aucun tour fournisseur. Le dernier reçu de la conversation (sequence maximale) ouvre l'écriture s'il est aborted, quel que soit son kind, ou s'il est awaiting-review et n'est pas de kind integration. Un reçu integration awaiting-review, ready, confirming ou unknown ne l'ouvre jamais, et aucune Operation en vol (fin, approbation) ne passe, car unsettledOther la refuse avant. Seul withdraw écrit l'état aborted, après arrêt des écrivains avec preuve. Le comportement correspond à x-contract-rules.writerAdmission cas (b) et à ftr-015#d34. Je n'ai relu ni le client ni le reste de sty-102.
  - Raison : Revue indépendante, rôle reviewer nommé par la requête, exécution headless. [mesure] RuntimeResolutionTest (15 tests, dont c5_writingIsAdmittedAgainAfterAWithdrawnIntegrationReceiptButNotWhileItIsOpen), RuntimeContinuationTest (20) et RuntimeApprovalTest (17) verts sur une copie git archive de 5b122f4 avec un Mongo jetable, retiré ensuite ; suite complète non lancée. [observé] Le test c5 refuse un message tant que le reçu integration est ouvert (protected-phase) et l'admet, avec reprise native, après le retrait ; l'état aborted n'est écrit que dans withdraw (RuntimeConversations). Je n'ai pas fait de mutation propre à cette part.
  - Décidé par : reviewer
