---
id: sty-110
type: story
title: "Un jeton que Copilot refuse est dit dans la conversation avec sa cause"
status: in-progress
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

## Questions ouvertes
