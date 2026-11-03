---
id: sty-112
type: story
title: "Un « OK » qui ne peut pas aboutir ne fusionne rien et dit pourquoi, jusqu'à la saisie du jeton du vault"
status: draft
template_version: 4
requirements: [req-059]
depends_on: [sty-111, sty-108, sty-103, sty-104]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-112 · Un « OK » qui ne peut pas aboutir ne fusionne rien et dit pourquoi, jusqu'à la saisie du jeton du vault

## Description

Un membre dont « OK » ne peut pas aboutir (push refusé, branche distante illisible, jeton du vault inutilisable, compte retiré de la liste) voit la raison dans la conversation, retrouve ses changements à relire et, pour le jeton du vault, accède directement à sa saisie, vers `req-059`.

## Critères d'acceptation

- `req-059#ac4` « Un push refusé annule la fusion »
- `req-059#ac5` « Un espace sans jeton du vault utilisable »
- `req-059#ac8` « La branche distante ne se relit pas »
- `req-059#ac10` « Un compte retiré de la liste »

1. **La raison de GitLab ne laisse échapper aucun jeton** (`sty-112#c1`)
   **Étant donné** un refus de GitLab dont le texte contient le jeton du vault ou celui du code
   **Quand** la conversation dit la raison du refus
   **Alors** le jeton est masqué dans le message, dans l'opération et dans le journal

2. **Le jeton du vault est relu à chaque « OK »** (`sty-112#c2`)
   **Étant donné** un jeton du vault valide à l'ouverture de la conversation, puis expiré ou à saisir de nouveau
   **Quand** l'utilisateur clique sur « OK »
   **Alors** l'état courant du jeton est contrôlé avant tout rebase
   **Et** un jeton inutilisable refuse « OK » sans toucher à la branche distante

3. **Un jeton remplacé après l'ouverture est détecté à l'entrée de « OK »** (`sty-112#c3`)
   **Étant donné** un jeton du vault remplacé par la saisie de l'espace après l'ouverture de la conversation
   **Quand** l'utilisateur clique sur « OK »
   **Alors** l'écart entre le jeton remis à l'auxiliaire et le jeton courant est détecté avant tout rebase
   **Et** « OK » est refusé sans toucher à la branche distante, les changements relus restant à relire ; la rotation sûre de l'auxiliaire est celle de sty-104

## Limites

- À ne pas modifier : le push d'un « OK » qui réussit et la fusion annoncée seulement après le push (sty-111).
- À ne pas modifier : la saisie et l'affichage des jetons GitLab de l'espace (`ftr-007`) ; cette tranche y mène seulement par un accès direct.
- Les champs et codes qui portent la raison de GitLab et l'état du jeton dépendent de la réponse à ftr-008#q3.

## Références

- sc-014#st4, sc-014#st5, sc-014#st6, sc-014#st8
- sc-013#st5, sc-013#st6 — les deux états de jeton vers lesquels l'accès direct mène
- adr-025 — un jeton du vault inutilisable (expiré, révoqué, refusé au push) refuse « OK » ; un pod dont un jeton GitLab a changé suit la séquence de reprise de l'auxiliaire
- adr-024 — « OK » : un échec laisse les changements à relire, jamais une fusion annoncée
- sty-103 — reprise de l'auxiliaire en mode reprise avec les jetons courants
- sty-104 — rotation sûre d'un jeton GitLab changé, détecté par son empreinte (`sty-104#c2`)
- ftr-008#q3 — contrat des raisons
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeConversations.java` — `failed` réduit chaque échec à cinq causes sans raison ; `secret-unavailable` et `push-rejected` ne disent pas lequel des jetons ni la réponse de GitLab
- `agf-studio-front:src/app/runtime/runtime-tracer.component.ts` — `completionCause` écrit « La publication a été refusée. » et « Un accès nécessaire est indisponible. », sans raison ni lien vers la saisie du jeton
- `agf-studio-front:src/app/app.routes.ts` — la route de saisie des jetons GitLab d'un vault existe déjà
- `agf-studio-front:src/app/session/session-state.ts` — un `403` `space-forbidden` fait déjà passer l'application à l'état « accès refusé »

## Questions ouvertes

- **q2** · 2026-11-03 · open · Le plafond de huit stories de comportement est atteint (sty-109 à sty-116, hors sty-108). Cette story réunit quatre refus de « OK » (ac4, ac5, ac8, ac10) et touche le back end et le front : faut-il la scinder en deux si une session ne la finit pas, et alors scinder aussi la feature, puisqu'elle compterait neuf stories de comportement ?
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : non
- **q3** · 2026-11-03 · open · Cette story attend la réponse de ftr-008#q3 : quel code ou quel champ du contrat conversations-v2 et du flux d'événements porte ce qu'elle doit dire à l'utilisateur ? Tant que l'Architect ne l'a pas écrit, la story ne peut pas démarrer, et l'acceptation de la feature ne doit pas la passer ready.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : oui
- **q4** · 2026-11-03 · open · La détection d'un jeton du vault remplacé après l'ouverture se fait-elle par l'empreinte HMAC de sty-104#c2 (aucune empreinte n'est gardée dans le code livré), et sty-104 expose-t-elle cet écart à l'entrée de « OK » ? sty-112#c3 s'arrête à la détection et au refus ; la rotation et la relance de l'auxiliaire sont celles de sty-104 [hypothèse].
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : oui
