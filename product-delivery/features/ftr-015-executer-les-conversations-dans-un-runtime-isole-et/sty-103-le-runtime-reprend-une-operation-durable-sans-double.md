---
id: sty-103
type: story
title: "Le runtime reprend une opération durable sans double effet ni ancien propriétaire actif"
status: done
template_version: 1
requirements: [req-089]
depends_on: [sty-100, sty-101]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-103 · Le runtime reprend une opération durable sans double effet ni ancien propriétaire actif

## Description

Une reprise après panne restaure la phase prouvée de la conversation et rend une perte ou une publication inconnue explicite à l'utilisateur.

## Critères d'acceptation

- `req-089#ac1` « Le travail approuvé est retrouvé »
- `req-089#ac2` « Une publication impossible est visible »
- `req-089#ac3` « Une ancienne session ne reprend pas les écritures »

1. **Fenêtres de panne exercées** (`sty-103#c1`)
   **Étant donné** des arrêts réels avant et après intention, commit, push de branche et push main
   **Quand** le backend ou l'auxiliaire redémarre
   **Alors** les cas nommés dans le rapport retrouvent les mêmes intentions et SHA sans second commit ni publication annoncée sans preuve

2. **Clôture avant reprise** (`sty-103#c2`)
   **Étant donné** un CLI et un auxiliaire de l'ancienne génération encore présents
   **Quand** le backend reprend
   **Alors** il arrête le CLI puis clôt l'auxiliaire avant tout nouvel effet ; sans preuve de fence aucun nouveau propriétaire n'écrit

3. **Reprise auxiliaire fermée** (`sty-103#c3`)
   **Étant donné** un auxiliaire arrêté dont les volumes subsistent
   **Quand** il redémarre
   **Alors** aucun clone ni ordre hors fence ne précède la clôture, puis pending-push est prouvé avant wip

4. **Perte visible** (`sty-103#c4`)
   **Étant donné** un pod disparu ou une preuve distante impossible
   **Quand** l'utilisateur consulte sa conversation
   **Alors** perdue et unknown sont distincts, aucun clone vide ne remplace le travail et aucune fusion concurrente ne contourne unknown

## À préserver

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.
- La preuve de reprise ne couvre pas une reprise complète sur le démon réel avec un remote Git réel et l'image réelle du CLI, ni une seconde mort du back end au milieu d'une reprise sur le démon réel (les arrêts pendant reprise utilisent le double de démon) : ces preuves réelles restent à sty-106#c1. La garde 409 d'une approbation déjà existante pour le même reviewId est une question non bloquante de la feature (ftr-015#q3). Cette clôture ne vaut ni activation de req-089, dont req-089#ac2 reste cité par sty-104 et sty-105, ni clôture de ftr-015.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — fence, status, resume, push et save-wip
- interface conversations (`conversations-v2.json`) — reprise et opérations
- adr-024, adr-025
- sc-010, sc-016
- `agf-studio-back:container/runtime-acceptance/evidence/2026-11-03/sty-103-recovery-evidence.json` — preuve de reprise : code fusionné en 666a755 (PR sandbox/agf-studio-back#8), gate `ci/runtime-recovery` (103 tests, 0 échec, 0 ignoré, 23 cas d'arrêt nommés sur 23), image auxiliaire sha256:9cee7079c115516a09f240a3212939f0e8df0a56c0cc07566cc33cd3d9625ea2 construite depuis agf-method bf50c2883eee6ca5c5a11f94f7136c26a390fb41.
- `agf-studio-back:container/runtime-acceptance/evidence/2026-11-03/sty-103-recovery-evidence.md` — lecture de la même preuve : cas d'arrêt nommés, critères c1 à c4 et req-089#ac1 à ac3, périmètre et limites.
- `agf-studio-back:docs/runtime-recovery.md` — règles de reprise : prise de propriété, fence, perdue et unknown.
- `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeLostApprovalContinuationTest.java` — approbation perdue après reprise : 5 tests ; correction fusionnée en 77669c4 (PR sandbox/agf-studio-back#11).
- `agf-studio-front:ci/runtime-recovery-desktop.mjs` — harnais de bureau de la reprise (22 contrôles), fusionné en 7231b35 (PR sandbox/agf-studio-front#2).
- `agf-studio-front:ci/evidence/sty-103/2026-11-03/` — harness-report.json, axe-findings.json, unit-compact-1004.xml, unit-wide-1001.xml et captures de chaque état de reprise.

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Fenêtres de panne avant/après intentions et effets, ancien propriétaire clôturé, reprise auxiliaire fermée, perte distincte d’inconnu ; rapports réels explicitement requis.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-03 · Verdict global : bon. Revue indépendante du back end de sty-103 (reprise après panne, sandbox/agf-studio-back#8, fusionnée en 666a755) : un premier verdict « à corriger » a été rendu, puis un second verdict : bon sur la version corrigée. Périmètre : critères c1 à c4 et req-089#ac1 à ac3 côté back end ; le front end est revu à part.
  - Raison : [observé] Revue indépendante du reviewer sur le code fusionné du back end et sur sa preuve de reprise agf-studio-back:container/runtime-acceptance/evidence/2026-11-03/sty-103-recovery-evidence.json. Verdict rendu par le reviewer sur le travail déjà fusionné ; aucun humain n'y a participé.
  - Décidé par : reviewer
- **d4** · 2026-11-03 · Verdict global : bon. Revue indépendante de la correction de l'approbation perdue après reprise (sandbox/agf-studio-back#11, fusionnée en 77669c4) : une approbation déclarée LOST par la reprise ne bloque plus la conversation (résolue = PUSHED ou LOST ; RuntimeRecovery.headOf ignore un commit LOST), rien d'infondé ne devient publiable. Constat non bloquant : approve() n'a pas de garde explicite 409 pour une approbation déjà existante du même reviewId ; seuls les contrôles d'arbre et d'empreinte de l'auxiliaire arrêtent une nouvelle approbation d'une revue perdue.
  - Raison : [mesure] 64 tests runtime passent, dont les tests d'arrêt du back end, de l'auxiliaire et pendant la reprise ; RuntimeLostApprovalContinuationTest : 5 tests, dont celui d'une seconde reprise qui ne prend jamais le commit perdu pour tête. [observé] Le constat non bloquant est repris en question de la feature ftr-015#q3, sans changer ce verdict.
  - Décidé par : reviewer
- **d5** · 2026-11-03 · Verdict global : bon. Revue indépendante du front end de sty-103 (sandbox/agf-studio-front#2, fusionnée en 7231b35) : un premier verdict « à corriger » a été rendu, puis un second verdict : bon sur la version corrigée. Périmètre : modèle, store et composant de reprise, harnais de bureau ci/runtime-recovery-desktop.mjs (22 contrôles), disposition compacte, preuves d'accessibilité axe ; critère sty-103#c4 (perdue et unknown distincts, aucun clone vide) côté client.
  - Raison : [observé] Revue indépendante du reviewer sur le front end déjà fusionné ; aucun humain n'y a participé. [mesure] Preuves du dépôt : agf-studio-front:ci/evidence/sty-103/2026-11-03/ (harness-report.json, axe-findings.json, unit-compact-1004.xml).
  - Décidé par : reviewer
- **d7** · 2026-11-03 · Clôture de sty-103 sans exception bornée : chacun des critères sty-103#c1 à c4 et req-089#ac1 à ac3 est vérifié contre une preuve fusionnée sur main le 2026-11-03 (agf-studio-back 77669c4, agf-studio-front 7231b35). Aucun critère n'est supprimé ni réduit. Cette clôture ne vaut ni activation de req-089 (sty-104 et sty-105 citent encore req-089#ac2) ni clôture de ftr-015. Le constat non bloquant de la revue (garde 409 d'une approbation déjà existante pour le même reviewId) n'est pas une condition de clôture : il est posé en question de la feature, ftr-015#q3, pour l'analyste, et rien n'est déplacé vers sty-104 dont aucun critère ne le porte.
  - Raison : [déclaré] Instruction de l'orchestrateur, sur la délégation du product owner du 2026-11-02 : clore sty-103 après vérification de chaque critère contre les preuves sur main, sans exception sauf si un critère en exige une ; cette décision est prise par l'exécution autonome, non par un humain, et aucun rôle n'y a participé. [observé] Preuve de reprise du back end agf-studio-back:container/runtime-acceptance/evidence/2026-11-03/sty-103-recovery-evidence.json (lecture : sty-103-recovery-evidence.md), fusionnée dans 666a755 : 103 tests, 0 échec, 0 ignoré, aucun problème, 23 cas d'arrêt nommés sur 23 attendus, liée à l'image auxiliaire sha256:9cee7079c115516a09f240a3212939f0e8df0a56c0cc07566cc33cd3d9625ea2, à agf-method bf50c2883eee6ca5c5a11f94f7136c26a390fb41 et au code c42987066b787c5a3d905a9304f467acacba61b1. c1 : 23/23 arrêts réels du JVM du back end (9), du back end en reprise (5) et de l'auxiliaire (9) avant et après intention, effet de commit, push de branche et push main, mêmes intentions et SHA, aucun second commit, aucune publication sans preuve. c2 : 2/2, CLI ancien arrêté, auxiliaire ancien arrêté puis clôture par FENCE signé avant tout effet nouveau (RetainedRelaunchLiveTest sur le démon réel avec l'image auxiliaire réelle ; AuxiliaryFencingTest 5/5). c3 : 10/10, auxiliaire relancé fermé sur les volumes conservés, aucun ordre avant la clôture, pending-push prouvé avant wip. c4 : 5/5 côté back end (RuntimeRecoveryTest.a_fresh_session_consults_unknown_and_perdue_as_two_different_answers_and_never_an_empty_clone) et, côté client, agf-studio-front:ci/evidence/sty-103/2026-11-03/harness-report.json : 22 contrôles sur 22 dont ac2-approval-lost-distinct-and-conversation-continues, ac2-approval-publication-unknown-distinct-from-lost et 410-conversation-lost-no-resume-no-empty-clone, avec axe-findings.json (12 pages, 0 violation), unit-compact-1004.xml (1004 tests, 0 échec) et unit-wide-1001.xml (1001 tests, 0 échec). req-089#ac1 : 2/2, commit approuvé publié une fois après redémarrage, travail non approuvé distinct. req-089#ac2 : 4/4, cause indiquée, jamais de succès déclaré, perte non récupérable explicite ; la correction sandbox/agf-studio-back#11 (77669c4) garde la conversation utilisable après une approbation LOST, avec agf-studio-back:src/test/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeLostApprovalContinuationTest.java (5 tests). req-089#ac3 : 20/20, commande de l'ancienne génération refusée sans modifier le travail courant. Balayage req-032 de marqueurs plantés (RuntimeRecoveryTest.planted_credentials_never_leave_the_recovery_path...) avec contrôle positif. Verdicts du reviewer : sty-103#d3, d4 et d5. [document] Gate done de la story : chaque critère vérifié ou exception acceptée consignée ; aucune n'est nécessaire ici. [hypothèse] La preuve de reprise JSON date de 666a755 et n'est pas régénérée après 77669c4 ; la correction est couverte par ses propres tests et par la relecture du reviewer (64 tests runtime), non par un nouveau rapport. Non prouvé par sty-103 et gardé à sty-106#c1 (preuves réelles sans double de pod) : une reprise complète sur le démon réel avec un remote Git réel et l'image réelle du CLI, et une seconde mort du back end au milieu d'une reprise sur le démon réel (les arrêts pendant reprise utilisent le double de démon). Ces limites ne sont pas des critères de sty-103. Les tests n'ont pas été rejoués dans cette session (MongoDB indisponible) : les chiffres sont ceux des rapports fusionnés.
  - Remplace : sty-103#d6
  - Décidé par : exécution headless
_1 décision remplacée, voir l'historique._

- **d8** · 2026-11-03 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
