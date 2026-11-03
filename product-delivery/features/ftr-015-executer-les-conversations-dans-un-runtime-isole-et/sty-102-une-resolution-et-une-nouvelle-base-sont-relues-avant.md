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
- **d9** · 2026-11-03 · Verdict global : bon. Revue indépendante de la livraison de sty-102 pour c1 à c4 et pour la story dans son ensemble (c5 garde ses verdicts d7 et d8), sur le code et les preuves fusionnés : agf-studio-back #5 (800d9f7), synchronisations de contrat #7 et #9, changement c5 de #16 (34b8302, writerAdmissible) ; agf-studio-front #1 (3ae21dc) et #3 (7d5786e) ; preuves de agf-studio-front ci/evidence/sty-102/2026-11-03. Je n'ai écrit aucun de ces éléments et je n'ai lancé aucun tour fournisseur. c1 : les textes complets des quatre versions et la résolution proposée sont restitués (RuntimeResolutionTest c1 : sha256 de chaque version, empreinte recalculée côté client égale à celle du reçu), le rebase interrompu est conservé dans le pod, la distante et main sont intactes et aucun ordre merge n'est reçu avant l'accord ; côté client, l'approbation exige l'affichage de chaque version de chaque fichier, une empreinte vérifiée et un accusé, retirés si un fichier est replié. c2 : chaque arrêt suivant crée un reçu de rang suivant avec sa propre revue exacte et sa propre approbation ; AuxiliaryResolutionTest prouve le rejeu des commits sans éditeur ni hook (core.hooksPath=/dev/null, aucun exécutable lancé). c3 : la somme exacte contre le main courant est montrée avant la confirmation, et la revue integration ne crée aucun commit (assertions sur les ordres reçus et sur les têtes). c4 : le verrou d'espace est libre pendant l'attente (un autre acquiert et libère le verrou), un nouveau main entre revue et confirmation supersède le reçu (remote-advanced), relance la phase sûre sous la même intention et un seul Operation completion existe ; deux tests couvrent le cas, y compris la comparaison de main avant toute reprise. Conformité au supplément : routes, codes de refus (continuation-outdated, evidence-mismatch, resolution-unrepresentable, continuation-closed, operation-unavailable), états des reçus et cas (a)(b)(c) de writerAdmission vérifiés dans le code ; RuntimeV2ContractTest valide les schémas. Courses : confirm et decide prennent la porte de la conversation avant d'admettre l'enfant, refusent un reçu déjà confirming ou unknown, et marquent le reçu par un changement versionné (conflit : continuation-outdated, enfant bloqué) ; un doublon de requestId rejoue la même Operation ; aucune course trouvée. Aucun constat critique, élevé ou moyen.
  - Raison : Revue indépendante, rôle reviewer nommé par la requête, exécution headless. [mesure] Copies git archive des deux dépôts à leur main (agf-studio-back 34b8302, agf-studio-front 7d5786e), conteneur Mongo jetable retiré ensuite : RuntimeResolutionTest 15, RuntimeContinuationTest 22, RuntimeV2ContractTest 21, AuxiliaryResolutionTest 11, RuntimeCompletionTest 19, RuntimeCombinedCompletionTest 27, tous verts ; RuntimeCompletionAdversarialTest 20 sur 21 à la première exécution, l'échec étant une course du test lui-même (CompletionSecretScan parcourt un dossier temporaire pendant le renommage d'un fichier .record, NoSuchFileException), vert à la seconde exécution, sans rapport avec sty-102 ; front : 169 tests des specs runtime-resolution* verts (aucune spec runtime-continuation* n'existe, la logique des reçus est dans runtime-resolution*), avec node_modules lié. Suites complètes non lancées. [observé] Aucun jeton dans ci/evidence/sty-102 : seule la chaîne synthétique glpat-leaked-secret apparaît dans les noms des tests unitaires XML (test de non-écho de diagnostic externe). Constats faibles, non bloquants : (1) il n'existe aucune preuve datée propre à sty-102 côté agf-studio-back : la preuve back est la suite déterministe (git réel, HTTP signé, Mongo) ; le harnais du front dit lui-même « synthetic v2 fixtures only; no backend/runtime/provider acceptance » et ses vecteurs d'or ont été générés depuis la branche 5cbe699, antérieure à 800d9f7 ; les différences entre les deux ne touchent que la complétion (sty-101) et des tests, et la spec golden passe sur la tête ; aucun parcours navigateur contre un vrai back end n'est enregistré ; (2) le texte de writerAdmission du supplément (identique dans le vault et dans le back) dit encore « le code ne la tient pas encore » alors que #16 la tient : la phrase est périmée, sans effet sur le comportement ; elle demande un erratum compatible ; (3) les rapports unitaires du front (910 compact, 906 wide) précèdent #3 ; les 1190 tests du profil compact de ff5a000 sont dans la décision d7.
  - Décidé par : reviewer
