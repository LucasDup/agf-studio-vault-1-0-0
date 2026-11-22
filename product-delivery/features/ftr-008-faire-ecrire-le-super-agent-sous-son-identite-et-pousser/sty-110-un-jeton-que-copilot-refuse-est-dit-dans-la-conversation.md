---
id: sty-110
type: story
title: "Un jeton que Copilot refuse est dit dans la conversation avec sa cause"
status: done
template_version: 4
requirements: [req-059]
depends_on: [sty-109]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-110 · Un jeton que Copilot refuse est dit dans la conversation avec sa cause

## Description

Un membre dont le jeton est refusé par Copilot voit la conversation dire que Copilot refuse le jeton et pourquoi, par la lecture des refus que le supplément public `conversations-v2-connected-v1.json` ajoute, sans que rien ne soit écrit dans le vault, vers `req-059`.

## Critères d'acceptation

- `req-059#ac2` « Un jeton que Copilot refuse »

1. **Chaque refus a sa cause fermée** (`sty-110#c1`)
   **Étant donné** un jeton sans la permission « Copilot Requests », un jeton qui appartient à une organisation, et un compte sans licence Copilot
   **Quand** chacun envoie un message au super agent
   **Alors** l'opération porte la refusal `copilot-token-refused` avec la cause `permission-missing`, `organization-token` ou `license-missing` qui correspond
   **Et** un refus que le back end ne sait pas classer porte la cause `unknown`, jamais une autre cause ni une phrase générique

2. **Aucun texte de Copilot ni aucun jeton ne sort** (`sty-110#c2`)
   **Étant donné** un refus de Copilot dont le texte brut contient le jeton de la session
   **Quand** la refusal est lue
   **Alors** seule la cause fermée sort
   **Et** ni la réponse, ni l'opération, ni le journal ne contiennent ce texte ni ce jeton

3. **Les autres refus d'ouverture gardent leur message** (`sty-110#c3`)
   **Étant donné** un refus par la politique de l'organisation, un modèle refusé ou un CLI absent
   **Quand** la conversation s'ouvre
   **Alors** chacun garde le message et le code qu'il a aujourd'hui, et aucun n'est pris pour un refus de jeton

4. **Le supplément public est appliqué et les refus se lisent** (`sty-110#c4`)
   **Étant donné** le supplément `conversations-v2-connected-v1.json` du dossier de la feature
   **Quand** le propriétaire du back end l'applique au fichier canonique et qu'un membre autorisé lit les refus d'une conversation
   **Alors** la lecture des refus est décrite et rend la refusal écrite avec l'état final de l'opération, sans rien changer aux routes et aux schémas de la base
   **Et** une conversation d'un autre membre ou d'un compte retiré de la liste répond comme les autres routes de la conversation

## Limites

- À ne pas modifier : le message d'un refus de modèle, d'une politique d'organisation ou d'un CLI absent, ni le profil éphémère.
- À ne pas modifier : `ErrorCode` du profil éphémère, ni `Operation`, `Event`, `Message`, `Snapshot` et `Problem` de la base, qui restent fermés.
- Les causes de Copilot sont une classification `[hypothèse]` à prouver avec le vrai harnais ; si le texte de Copilot doit être dit, la question ftr-008#q5 refait cette tranche.

## Références

- sc-010#st2
- adr-005 — la permission « Copilot Requests » et le jeton fine-grained du compte
- interface conversations (`conversations-v2-connected-v1.json`) — lecture des refus `listDurableConversationRefusals`, code `copilot-token-refused`
- ftr-008#d9, ftr-008#d17 — contrat des refus et classification fermée
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/agent/OpenFailureCause.java` — classe un échec d'ouverture d'après le message du SDK ; aucun motif ne reconnaît un jeton refusé
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/model/ConversationEvent.java` — l'énumération du profil éphémère, qui ne change pas

## Décisions

- **d1** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-008 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d2** · 2026-11-22 · Preuves et exceptions pour le passage à done. [observé] Back (agf-studio-back, commits 7592873, 1e2b240 et 4e68615 fusionnés en 5ee3214 sur main, base 374c3be, puis 2468aac fusionné en ee75722, fusions --no-ff) : sty-110#c1 à #c4 prouvés par des tests @Tag dans CopilotTokenRefusalTest (#c1, #c3), RuntimeTurnRefusalRecordedTest (#c1, #c4 : un tour refusé laisse la refusal copilot-token-refused et sa cause sur l'opération, dans la même écriture que l'état final ; le test échoue quand le câblage est coupé), RuntimeTokenRefusalLeakTest (#c2), OpenFailureCauseUnchangedTest (#c3) et RuntimeRefusalsReadTest (#c4) ; sur main 13b5406, 12 tests exécutés pour #c1 et #c3, 2 pour #c2, et la lecture listDurableConversationRefusals est décrite dans contracts/openapi.yaml, le supplément copié étant identique à celui du vault. Front (agf-studio-front, commits 15576c8 et 2fac86d fusionnés en b6dc1d7 sur main, base 82282cc, fusion --no-ff) : la conversation dit le refus et sa cause par quatre phrases fixes, sans texte du serveur, specs de #c3 et #c4 dans runtime-client.spec.ts, runtime-conversation-pane.component.spec.ts et runtime-feedback.spec.ts. Portes du coordinateur sur main après les fusions : back 13b5406, ci/unit code 0 (Tests run 2013, Failures 0, Errors 0, Skipped 24), ci/build puis ci/contract code 0 contre le contrat convenu ; front 67bc12e, ci/unit code 0 (1659 puis 13 specs), ci/lint code 0. Revues indépendantes R01a, R01b et R01c : fusionner, aucun P0 ni P1. Exceptions acceptées [déclaré] par le product owner le 2026-11-22 : (1) un 401 ou un 403 dont le texte n'est pas reconnu est rangé en refus de jeton de cause unknown, y compris un refus d'organisation formulé sans le mot « policy », ce qui touche #c3 (P2 de R01a) ; (2) les 24 tests appuyés sur MongoDB n'ont pas tourné sur ce Mac, Docker étant arrêté : l'aller-retour BSON de la refusal, le tri et la pagination de la lecture ne sont prouvés que sur des collections simulées. Non prouvé par ailleurs : le chemin d'échec à l'ouverture (seul le tour est mené par un test), le texte réel de Copilot (la classification reste une hypothèse, comme le dit la limite de la story), l'application dans un navigateur. Rien n'est poussé.
  - Raison : Passage à done après les fusions de back 5ee3214 et ee75722 et de front b6dc1d7 sur main et les revues indépendantes R01a, R01b et R01c, sur la délégation du product owner.
  - Décidé par : coordinateur (délégation du product owner, 2026-11-22)
- **d3** · 2026-11-22 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-11-22)
  - Décidé par : coordinateur (délégation du product owner, 2026-11-22)

## Questions ouvertes
