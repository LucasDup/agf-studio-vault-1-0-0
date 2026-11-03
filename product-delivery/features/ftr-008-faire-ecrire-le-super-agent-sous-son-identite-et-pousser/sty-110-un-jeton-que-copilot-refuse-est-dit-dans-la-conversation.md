---
id: sty-110
type: story
title: "Un jeton que Copilot refuse est dit dans la conversation avec la cause donnée par Copilot"
status: draft
template_version: 4
requirements: [req-059]
depends_on: [sty-109]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-110 · Un jeton que Copilot refuse est dit dans la conversation avec la cause donnée par Copilot

## Description

Un membre dont le jeton est refusé par Copilot voit la conversation dire que Copilot refuse le jeton et pourquoi, sans que rien ne soit écrit dans le vault, vers `req-059`.

## Critères d'acceptation

- `req-059#ac2` « Un jeton que Copilot refuse »

1. **Chaque refus a la cause donnée par Copilot** (`sty-110#c1`)
   **Étant donné** un jeton sans la permission « Copilot Requests », un jeton qui appartient à une organisation, et un compte sans licence Copilot
   **Quand** chacun envoie un message au super agent
   **Alors** la conversation dit que Copilot refuse le jeton
   **Et** elle donne, pour chacun, la cause que Copilot rend, sans la remplacer par un message générique

2. **La cause ne laisse échapper aucun jeton** (`sty-110#c2`)
   **Étant donné** un refus de Copilot dont le texte contient le jeton de la session
   **Quand** la conversation dit la cause
   **Alors** le jeton est masqué dans le message, dans l'événement et dans le journal

3. **Les autres refus d'ouverture gardent leur message** (`sty-110#c3`)
   **Étant donné** un refus par la politique de l'organisation, un modèle refusé ou un CLI absent
   **Quand** la conversation s'ouvre
   **Alors** chacun garde le message et le code qu'il a aujourd'hui, et aucun n'est pris pour un refus de jeton

## Limites

- À ne pas modifier : le message d'un refus de modèle, d'une politique d'organisation ou d'un CLI absent, ni le profil éphémère.
- Le code d'erreur et le champ qui portent la cause dépendent de la réponse à ftr-008#q3.

## Références

- sc-010#st2
- adr-005 — la permission « Copilot Requests » et le jeton fine-grained du compte
- ftr-008#q3 — contrat du refus
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/agent/OpenFailureCause.java` — classe un échec d'ouverture d'après le message du SDK ; aucun motif ne reconnaît un jeton refusé
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/model/ConversationEvent.java` — l'énumération des causes d'erreur n'a pas de cause « jeton refusé »

## Questions ouvertes

- **q1** · 2026-11-03 · open · Cette story attend la réponse de ftr-008#q3 : quel code ou quel champ du contrat conversations-v2 et du flux d'événements porte ce qu'elle doit dire à l'utilisateur ? Tant que l'Architect ne l'a pas écrit, la story ne peut pas démarrer, et l'acceptation de la feature ne doit pas la passer ready.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : oui
