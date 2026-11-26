---
id: sty-100
type: story
title: "Une approbation produit le commit exact relu et rend son push durable explicite"
status: done
template_version: 1
requirements: [req-032, req-088, req-089]
depends_on: [sty-099]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-100 · Une approbation produit le commit exact relu et rend son push durable explicite

## Description

L'utilisateur relit son travail entier puis approuve un commit exact dont la publication de branche et les échecs restent visibles.

## Critères d'acceptation

- `req-032` — non-divulgation des jetons et secrets dans les réponses et journaux du parcours livré.
- `req-088` — relecture des changements indexés, approbation exacte et refus d'une revue périmée ; aucune acceptation de l'ensemble du requirement par cette seule tranche.
- `req-089#ac1` « Le travail approuvé est retrouvé » — intention et SHA stables de l'approbation ; la reprise complète reste à la tranche de récupération.

1. **Revue exacte retenue** (`sty-100#c1`)
   **Étant donné** un tour terminé avec modifications
   **Quand** l'utilisateur demande puis relit une revue
   **Alors** diff et manifeste complets sont liés à HEAD, arbre, copie et génération, reconstruits des objets retenus sans texte de diff dans le journal

2. **Mutation refusée** (`sty-100#c2`)
   **Étant donné** une modification après la revue ou un secret détecté
   **Quand** une approbation est demandée
   **Alors** aucun commit n'est créé et une nouvelle revue est exigée sans exposer le secret

3. **Commit déterministe** (`sty-100#c3`)
   **Étant donné** une identité, date et message réservés avec l'intention
   **Quand** la réponse est perdue après création du commit puis l'appel repris
   **Alors** le même parent, arbre et SHA sont retrouvés, sans second commit ni identité de bot

4. **Push aussitôt explicite** (`sty-100#c4`)
   **Étant donné** un commit approuvé
   **Quand** son push est accepté, rejeté ou sans réponse
   **Alors** le navigateur distingue pending-push, pushed prouvé et résultat inconnu, et le pod n'est pas détruit pour inactivité avant réconciliation

## À préserver

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.
- La reprise complète après redémarrage et sa publication exactement une fois restent exigées et non prouvées dans sty-103 ; l'exception de clôture acceptée est consignée ci-dessous. La continuation normale du contexte fournisseur reste à prouver dans sty-107. Cette clôture ne vaut ni acceptation complète de req-032, req-088 ou req-089, ni clôture de ftr-015.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — review, approve, push et status
- interface conversations (`conversations-v2.json`) — revues, approbations et opérations
- adr-024, adr-019
- sc-010
- `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/infrastructure/auxiliary/runtime/AuxiliaryRuntimeTest.java` — c1, c2, c3 : lignes 232, 243 et 255 à la révision intégrée 8724ff3 ; objets retenus, refus sans commit et commit humain déterministe après perte d'accusé.
- `agf-studio-back:docs/runtime-approval.md` — c4 : publication prouvée, rejetée ou inconnue, conservation du pod sans nettoyage d'inactivité avant réconciliation.
- `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeApprovalTest.java` — fenêtres R1 de panne de stockage après effet, rejeu de même intention et exclusion des nouvelles mutations.
- Preuves locales : `/tmp/agf-backend-review-20261102.json`, `/tmp/sty100-r1-targeted-final.log`, `/tmp/agf-front-integration-20261102/browser/runtime-approval-desktop.json` ; verdict final et périmètre historique distingués dans les décisions ci-dessous.

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Revue exacte retenue, mutation ou secret refusés, identité/date/parent/arbre déterministes et états pending-push/inconnu séparés ; cas de réponse perdue couvert.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-02 · Exception ACCEPTÉE pour le gate done de req-089#ac1 « Le travail approuvé est retrouvé » : sty-100 prouve l'intention stable, le commit exact et la publication immédiate gardée, pas la reprise complète après redémarrage du back end. Cette reprise et sa publication exactement une fois restent obligatoires et non prouvées dans sty-103, conformément à la délimitation déjà écrite avant implémentation. Aucun critère c1-c4 n'est supprimé ni réduit ; aucune acceptation complète de req-089, req-088, req-032 ou ftr-015 n'est revendiquée.
  - Raison : [déclaré] Autorisation explicite du coordinateur après son audit indépendant des critères sur main accepté. [document] agf-ticket/artefacts/story/artefact.toml, gate done : chaque critère doit être vérifié ou faire l'objet d'une exception acceptée consignée. L'exception est locale à la clôture de sty-100 ; elle ne dispense pas sty-103 de la preuve du redémarrage, de la distinction approuvé/non approuvé et de l'absence de doublon. Le libellé erroné de req-032 est corrigé en non-divulgation des secrets et req-088 est lié comme requirement réel de revue exacte, sans modifier ces requirements.
  - Décidé par : coordinateur, mandat explicite du product owner
- **d4** · 2026-11-02 · Verdict global : bon — c1-c4 vérifiés dans le périmètre intégré, clôture bornée acceptée. Structure, portée, critères observables et dépendances : solides ; aucun constat élevé ou moyen restant de l'audit indépendant. Backend main 8724ff302a2b47d218e4161d11eeba08e1504baf ; frontend main 6197b68f0691b35fa6b7037e3ab17c578dc2ab57 contient e7f9ccd et le travail antérieur 9346014. c1 : diff/manifeste complets reconstruits depuis les références retenues, sans texte de diff journalisé ; c2 : mutation ou secret refusé sans changement de HEAD ; c3 : même parent/arbre/SHA et identité humaine, un seul commit malgré l'accusé perdu ; c4 : publication acceptée, rejetée et inconnue distinguée, volumes conservés et aucun nettoyage d'inactivité avant réconciliation.
  - Raison : [observé] Audit indépendant du coordinateur : preuves de code citées en Références, AuxiliaryRuntimeTest lignes 232/243/255 et runtime-approval.md ligne 13. [mesure] Verdict final /tmp/agf-backend-review-20261102.json supersède son statut historique changes-requested : 17 tests indépendants finaux et 30 tests ciblés retenus passent ; hachages source/log R1 contrôlés, échecs avant/après persistance de completeCommand, deux saveApproval et résultats publics, rejeu de même intention sans nouvelle mutation ni fausse publication. [mesure] Preuve frontend finale : 648 tests unitaires, 5 larges et 14 cas navigateur synthétiques passent, dont pending/unknown/failed. Limite de composition explicite : ancien navigateur intégré sur backend 2ec6089/frontend 9346014 ; contrôles finaux backend et tests de contrat frontend ultérieurs, sans nouveau navigateur combiné avec backend final. Aucun tour fournisseur réel de continuation, reprise sty-103, réparation automatique des métadonnées, activation de production ou couverture entière des requirements n'est revendiqué.
  - Décidé par : analyste, sur audit indépendant du coordinateur
- **d5** · 2026-11-02 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par coordinateur, autorisation explicite après audit indépendant et exception sty-100#d3
  - Décidé par : coordinateur, autorisation explicite après audit indépendant et exception sty-100#d3
