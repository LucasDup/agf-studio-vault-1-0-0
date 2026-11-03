---
id: sty-112
type: story
title: "Un « OK » qui ne peut pas aboutir ne fusionne rien et dit pourquoi, jusqu'à la saisie du jeton du vault"
status: draft
template_version: 4
requirements: [req-059]
depends_on: [sty-111, sty-108, sty-103, sty-110, sty-113, sty-117, sty-118]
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
  Le compte retiré garde le `403` `space-forbidden` à l'admission de « OK » et à la lecture des refus ; aucune refusal n'est écrite pour lui.

1. **Seule la cause fermée de GitLab sort** (`sty-112#c1`)
   **Étant donné** un refus de GitLab dont le texte brut contient le jeton du vault ou celui du code
   **Quand** la refusal est lue
   **Alors** elle porte le code (`push-rejected` ou `remote-unreadable`) et la cause fermée classée par l'auxiliaire
   **Et** ni la réponse, ni l'opération, ni le journal ne contiennent aucun texte de GitLab ni aucun jeton

2. **Le jeton du vault est relu à chaque « OK »** (`sty-112#c2`)
   **Étant donné** un jeton du vault valide à l'ouverture de la conversation, puis expiré ou à saisir de nouveau
   **Quand** l'utilisateur clique sur « OK »
   **Alors** l'état courant du jeton est contrôlé avant tout rebase
   **Et** un jeton inutilisable refuse « OK » sans toucher à la branche distante

3. **Un jeton remplacé après l'ouverture lance la rotation de l'auxiliaire** (`sty-112#c3`)
   **Étant donné** un jeton du vault remplacé par la saisie de l'espace après l'ouverture de la conversation
   **Quand** l'utilisateur clique sur « OK »
   **Alors** l'écart des empreintes est détecté avant tout rebase, sans toucher à la branche distante, et ce constat lance la rotation de sty-118 dans l'ordre d'adr-025
   **Et** la rotation finie, la refusal est `vault-token-replaced` et les changements relus restent à relire
   **Et** si la sonde du nouveau jeton le refuse, le pod et le travail sont gardés et la refusal est `vault-token-rejected`

## Limites

- À ne pas modifier : le push d'un « OK » qui réussit et la fusion annoncée seulement après le push (sty-111).
- À ne pas modifier : la saisie et l'affichage des jetons GitLab de l'espace (`ftr-007`) ; cette tranche y mène seulement par un accès direct.
- La cause de GitLab est une classification fermée `[hypothèse]` à prouver avec un vrai GitLab ; si le texte de GitLab doit être dit, la question ftr-008#q5 refait cette tranche.
- Une image auxiliaire antérieure à 1.3.0 n'a pas de sonde : la rotation n'est pas lancée, « OK » est bloqué avec `vault-token-replaced`.

## Références

- sc-014#st4, sc-014#st5, sc-014#st6, sc-014#st8
- sc-013#st5, sc-013#st6 — les deux états de jeton vers lesquels l'accès direct mène
- adr-025 — un jeton du vault inutilisable (expiré, révoqué, refusé au push) refuse « OK » ; un pod dont un jeton GitLab a changé suit la séquence de reprise de l'auxiliaire
- adr-024 — « OK » : un échec laisse les changements à relire, jamais une fusion annoncée
- sty-103 — reprise de l'auxiliaire en mode reprise avec les jetons courants
- sty-118 — détection de l'écart des empreintes et rotation de l'auxiliaire, sonde avant suppression
- interface conversations (`conversations-v2-connected-v1.json`) — codes `vault-token-*`, `remote-unreadable` et `push-rejected`, règle `replacementRotation`
- interface git-auxiliary (`git-auxiliary-secret-scan-1.3.0.yaml`) — `remote-probe` et cause de remote, appliquées par sty-117
- ftr-008#d9, ftr-008#d13, ftr-008#d17, ftr-008#d22
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeConversations.java` — `failed` réduit chaque échec à cinq causes sans raison ; `secret-unavailable` et `push-rejected` ne disent pas lequel des jetons ni la réponse de GitLab
- `agf-studio-front:src/app/runtime/runtime-tracer.component.ts` — `completionCause` écrit « La publication a été refusée. » et « Un accès nécessaire est indisponible. », sans raison ni lien vers la saisie du jeton
- `agf-studio-front:src/app/app.routes.ts` — la route de saisie des jetons GitLab d'un vault existe déjà
- `agf-studio-front:src/app/session/session-state.ts` — un `403` `space-forbidden` fait déjà passer l'application à l'état « accès refusé »

## Questions ouvertes

- **q2** · 2026-11-03 · open · Le plafond de huit stories de comportement est atteint (sty-109 à sty-116, hors sty-108). Cette story réunit quatre refus de « OK » (ac4, ac5, ac8, ac10) et touche le back end et le front : faut-il la scinder en deux si une session ne la finit pas, et alors scinder aussi la feature, puisqu'elle compterait neuf stories de comportement ?
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : non
