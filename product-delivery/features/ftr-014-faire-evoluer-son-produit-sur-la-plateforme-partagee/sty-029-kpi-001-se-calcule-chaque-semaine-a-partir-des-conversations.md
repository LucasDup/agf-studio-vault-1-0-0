---
id: sty-029
type: story
title: "out-001 se calcule chaque semaine à partir des conversations, avec un pseudonyme stable"
status: blocked
template_version: 4
requirements: [req-054]
depends_on: [sty-020]
role: builder
repositories: [agf-studio-back]
---

# sty-029 · out-001 se calcule chaque semaine à partir des conversations, avec un pseudonyme stable

## Description

Les responsables du produit lisent out-001 pour chaque semaine calendaire, calculé sur les messages d'utilisateur des conversations, sans identité dans les données d'usage, vers les trois critères de `req-054`.

## Critères d'acceptation

- `req-054#ac1`
- `req-054#ac2`
- `req-054#ac3`

1. **Chaque message d'utilisateur porte le pseudonyme** (`sty-029#c1`)
   **Étant donné** un utilisateur qui envoie un message dans une conversation
   **Quand** le message est enregistré
   **Alors** il porte le pseudonyme de l'utilisateur, sans rôle
   **Et** il ne porte ni son identifiant ni son nom

## Références

- adr-018 — le pseudonyme est un HMAC à clé secrète, stable d'une session à l'autre
- adr-019 — le contenu des messages est chiffré
- cap-mesure-usage#d3 — out-001 se calcule sur les événements d'usage écrits par UsageEventPort, sans rôle
- out-001
- ftr-002#d1 — les autres événements d'usage attendent la tranche partagée

## Décisions

- **d1** · 2026-10-21 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d3** · 2026-10-21 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d4** · 2026-10-21 · Each assumption is an open question offered to the user; no blocking question is open; every reference resolves.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d5** · 2026-10-21 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d6** · 2026-10-21 · The checklist passes, and for a story in a feature, the feature is not `dropped`.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d7** · 2026-10-23 · Verdict global : bon — revue de spécification de ftr-002 (ftr-002#d23) : la story tient, ses critères se vérifient sans le code et suivent le contrat conversations ; il ne reste que des références périmées, constat faible.
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d8** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-002 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d9** · 2026-11-03 · [observé] Le constructeur de sty-029, arrêté sur la branche sty-029 d'agf-studio-back (9b7e254, non fusionnée), a relevé cinq conflits entre la spécification et le code ou l'existant. Ils sont à lire par le product manager avec l'acceptation de ftr-014 (sty-029#q1) et par la nouvelle revue qui la suivra. (a) Le journal durable garde `data` comme une chaîne JSON opaque : un out-001 hebdomadaire ne peut que parcourir toutes les conversations. (b) adr-018 demande un UsageEventPort qui écrit des événements d'usage, alors que cap-mesure-usage#d2 limite la tranche locale aux conversations, et que le banc d'acceptation attend des collections usage_events et kpi_weekly. (c) Le rôle product owner / business analyst n'a aucune source : les espaces ne connaissent que les rôles user et viewer. (d) Aucune route de consultation ni aucun contrat n'existe pour out-001. (e) Le banc d'acceptation attend /internal/clock et des propriétés agf-studio.local-user.* que la spécification ne définit pas. Aucun statut ni critère n'est changé ; la story reste blocked.
  - Raison : [observé] Constat du constructeur transmis par l'orchestrateur, sur la délégation du product owner du 2026-11-02 ; cette exécution n'a pas relu la branche du back end. [document] Relu dans le vault : adr-018 (« seul UsageEventPort l'écrit, et il porte le pseudonyme et le rôle de l'utilisateur ») et cap-mesure-usage#d2 (la tranche locale se limite à out-001, calculé sur les conversations, les événements d'usage venant avec la tranche partagée) se contredisent bien sur (b). Cette décision est prise par l'exécution autonome, aucun humain ni rôle n'y a participé, et elle ne tranche aucun des cinq points.
  - Décidé par : exécution headless
- **d11** · 2026-11-03 · [document] Conséquence de la décision du product owner (ftr-014#d4, out-001#d3, [déclaré] 2026-11-03) : le critère sty-029#c1 devient « Chaque message d'utilisateur porte le pseudonyme » : il ne porte plus de rôle, out-001 se comptant par pseudonyme seul. Dans sty-029#d9, le point (c) (le rôle n'a aucune source) tombe avec ce choix, le point (b) (UsageEventPort contre cap-mesure-usage#d2) est tranché en faveur des événements d'usage écrits, et le point (d) (aucune route de lecture) est tranché sans route : out-001 se construit à partir des journaux, il n'y a aucune API à ajouter. Les points (a) et (e) restent à traiter par la réécriture sur le journal durable de ftr-015 et par les points devops de ftr-014#d5. La story reste blocked : sty-029#q1 demande l'acceptation de ftr-014, qui n'a pas eu lieu, puis une nouvelle revue indépendante avant ready.
  - Raison : Libellé de l'analyste, exécution headless [hypothèse] : seule la mention du rôle est retirée de c1, sans autre changement de sens. Aucun statut n'est changé. Remplace sty-029#d10, dont la phrase sur les points de sty-029#d9 était mal numérotée.
  - Remplace : sty-029#d10
  - Décidé par : exécution headless
_1 décision remplacée, voir l'historique._

## Questions ouvertes

- **q1** · 2026-11-03 · open · ftr-014 doit être acceptée par le product manager (agf-feature, Accept) avant que sty-029 reprenne : la feature est draft (ftr-014#d1 : son périmètre attend l'auxiliaire git et le pod Docker d'adr-025 et les réponses de l'entreprise ; ftr-014#d2 : son acceptation exige les preuves partagées) et ftr-014#q1, ouverte, n'est pas levée. La story a été démarrée à tort : agf-method acceptait in-progress sans contrôler la feature, alors que ready exige l'acceptation (feature-not-accepted). Sa spécification précède le journal durable de ftr-015 : après l'acceptation, elle demande une nouvelle revue indépendante avant ready.
  - Posée par : exécution headless
  - Responsable : product manager
  - Bloquante : oui
