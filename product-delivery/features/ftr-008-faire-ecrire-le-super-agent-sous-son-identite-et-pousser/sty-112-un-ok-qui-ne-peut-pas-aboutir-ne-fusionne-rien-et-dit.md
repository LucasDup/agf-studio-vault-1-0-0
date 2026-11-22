---
id: sty-112
type: story
title: "Un « OK » qui ne peut pas aboutir ne fusionne rien et dit pourquoi, jusqu'à la saisie du jeton du vault"
status: in-progress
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
- adr-028 — « OK » : un échec laisse les changements à relire, jamais une fusion annoncée
- sty-103 — reprise de l'auxiliaire en mode reprise avec les jetons courants
- sty-118 — détection de l'écart des empreintes et rotation de l'auxiliaire, sonde avant suppression
- interface conversations (`conversations-v2-connected-v1.json`) — codes `vault-token-*`, `remote-unreadable` et `push-rejected`, règle `replacementRotation`
- interface git-auxiliary (`git-auxiliary-secret-scan-1.3.0.yaml`) — `remote-probe` et cause de remote, appliquées par sty-117
- ftr-008#d9, ftr-008#d13, ftr-008#d17, ftr-008#d22
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeConversations.java` — `failed` réduit chaque échec à cinq causes sans raison ; `secret-unavailable` et `push-rejected` ne disent pas lequel des jetons ni la réponse de GitLab
- `agf-studio-front:src/app/runtime/runtime-tracer.component.ts` — `completionCause` écrit « La publication a été refusée. » et « Un accès nécessaire est indisponible. », sans raison ni lien vers la saisie du jeton
- `agf-studio-front:src/app/app.routes.ts` — la route de saisie des jetons GitLab d'un vault existe déjà
- `agf-studio-front:src/app/session/session-state.ts` — un `403` `space-forbidden` fait déjà passer l'application à l'état « accès refusé »

## Décisions

- **d1** · 2026-11-03 · [déclaré] Réponse à sty-112#q2 : sty-112 reste entière. Elle n'est scindée en une story du back end et une story du front que si une seule session de construction ne peut pas la finir ; la scission est alors faite par l'exécution qui le constate, et la scission de la feature qui en résulte (neuf stories de comportement, au-delà du plafond indicatif de huit) est acceptée d'avance. Les critères c1 à c4 et les refus de req-059 (ac4, ac5, ac8, ac10) ne changent pas.
  - Raison : [déclaré] Direction donnée par l'orchestrateur, sur la délégation du product owner du 2026-11-03 (« pour le reste je vous fais confiance »), exécutée sans humain dans la boucle : aucun rôle n'a participé à cette décision. [hypothèse] Garder la story entière évite un découpage prématuré ; le signal de scission (une session ne la finit pas) est un fait de construction, non une prévision de l'analyste. ftr-008#q5 (ftr-008#d26) laisse sty-110 et sty-112 inchangées, donc la taille de sty-112 ne grandit pas.
  - Décidé par : exécution headless
- **d2** · 2026-11-05 · adr-028 remplace adr-024 (acceptée le 2026-11-05) ; les règles citées sont inchangées, seul l'ordre de la clôture change. Décidé par : Analyst.
  - Raison : adr-024 est devenu superseded à l'acceptation d'adr-028 (VLT-07) ; la citation du ticket suit l'ADR en vigueur.
  - Décidé par : analyst
- **d3** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-008 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)

## Questions ouvertes
