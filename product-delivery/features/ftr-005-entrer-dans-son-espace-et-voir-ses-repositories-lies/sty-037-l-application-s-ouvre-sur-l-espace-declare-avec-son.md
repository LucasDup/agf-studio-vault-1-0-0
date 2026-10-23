---
id: sty-037
type: story
title: "L'application s'ouvre sur l'espace déclaré avec son aperçu"
status: done
template_version: 3
requirements: [req-028]
depends_on: [sty-034]
role: builder
repositories: [agf-studio-front]
---

# sty-037 · L'application s'ouvre sur l'espace déclaré avec son aperçu

## Description

Un product owner ou un business analyst arrive dans son espace à l'ouverture de l'application, sans choisir de vault, et y trouve l'accès aux repositories liés (`req-028`, `req-027`).

## Critères d'acceptation

- `req-028#ac2`

1. **Aucun choix de vault n'est proposé** (`sty-037#c1`)
   **Étant donné** un espace déclaré dans la configuration du poste, dont le dossier est un vault
   **Quand** l'utilisateur ouvre l'application
   **Alors** l'écran « Choix du vault » ne s'affiche pas
   **Et** l'aperçu de l'espace est la première page affichée
2. **Les repositories liés s'ouvrent depuis l'espace** (`sty-037#c2`)
   **Étant donné** l'aperçu de l'espace déclaré affiché
   **Quand** l'utilisateur ouvre l'affichage des repositories
   **Alors** la liste des repositories liés de cet espace s'affiche
3. **Aucun espace déclaré** (`sty-037#c3`) `[hypothèse]`
   **Étant donné** une configuration du poste qui ne déclare aucun espace
   **Quand** l'utilisateur ouvre l'application
   **Alors** le message d'état « Aucun espace n'est déclaré. » s'affiche
   **Et** aucun artefact n'est affiché
4. **Plusieurs espaces déclarés : le premier s'ouvre** (`sty-037#c4`) `[hypothèse]`
   **Étant donné** une configuration du poste qui déclare deux espaces, « ABC » puis « DEF »
   **Quand** l'utilisateur ouvre l'application
   **Alors** l'aperçu de l'espace « ABC » s'affiche
   **Et** l'écran « Choix du vault » ne s'affiche pas
   **Et** aucun artefact de « DEF » n'est affiché

## Limites

- À ne pas modifier : la liste des artefacts, la page d'un artefact et son historique.

## Références

- adr-072 — l'espace de la tranche locale est déclaré dans la configuration du poste, et `ftr-005` se construit comme elle a été remise (`ftr-004#d26`)
- contrat vaults (`vaults.yaml`) — liste des vaults configurés, réduite à l'espace déclaré sans changer de forme
- `sc-001`, `sc-001#st1`, `sc-002`, `sc-009`
- `ftr-005#d19`, `sc-001#st2` — ce qui s'ouvre quand le poste déclare zéro ou plusieurs espaces

## Questions ouvertes

## Décisions

- **d1** · 2026-10-22 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de conception ftr-005#d8 : ligne vérifiée sur la story.
  - Décidé par : reviewer
- **d2** · 2026-10-22 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de conception ftr-005#d8 : ligne vérifiée sur la story.
  - Décidé par : reviewer
- **d3** · 2026-10-22 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de conception ftr-005#d8 : ligne vérifiée sur la story.
  - Décidé par : reviewer
- **d4** · 2026-10-22 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de conception ftr-005#d8 : ligne vérifiée sur la story.
  - Décidé par : reviewer
- **d6** · 2026-10-22 · Verdict global : excellent. Revue de conception ftr-005#d24 : story inchangée depuis sty-037#d5 ; req-028#ac2, c1 et c2 couvrent l'ouverture sans choix de vault et l'accès aux repositories, c3 et c4 [hypothèse] suivent ftr-005#d19 et sc-001#st2. Aucun constat.
  - Raison : Revue de conception de la factory avant l'Accept, cinquième passe.
  - Remplace : sty-037#d5
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._

- **d7** · 2026-10-22 · Passage au statut ready confirmé pour les stories de ftr-005 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d8** · 2026-10-23 · Le plafond de 2 corrections rapides vient de la pile d'acceptation, pas du front : les fronts `-no-space`, `-two-spaces` et `-missing-folder` relayaient `/api/` vers `agf-studio-back`, parce que l'image du front régénère sa configuration nginx depuis son modèle. Le `main` de agf-studio-acceptance au commit `34a1ea4` fixe `AGF_STUDIO_BACK_URL` sur chacun d'eux, validé en réel : chaque front répond depuis son propre back end, et avec le front de sty-037 les scénarios c3 et c4 n'échouent plus. Le build fusionne `main` dans la branche de la story, qui porte déjà les deux corrections de test `c6bfb1b` et `fc8d3f8`. Le front n'est pas modifié pour cela.
  - Raison : Le plafond a été atteint à cause d'un défaut de la pile d'acceptation, corrigé sur le main de agf-studio-acceptance ; la relance peut repartir sans changer le front.
  - Décidé par : coordinateur
- **d9** · 2026-10-23 · Revue du code : passed au tour 1 (run code-reviewer-cc684199) : Validé : 0 blocker, 0 major, 2 minors (VaultPickerComponent devenu inatteignable, data-testid de la tranche partagée réutilisé pour l'erreur d'entrée). Les captures sont conformes à sc-001 et sc-002, sans écart de design certain.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d10** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-22 · sandbox-product-20261022t220938z-ftr-005-build-sty-037/build-8 · agf-studio-acceptance@c6bfb1be07d5632c0320cb0a0e335525978022a7, agf-studio-front@77fe44de7aac478933e79ef269804acb3515830b · build passed, unit passed, contract skipped, accessibility passed, acceptance failed
- 2026-10-23 · sandbox-product-20261023t064336z-ftr-005-build-sty-037/build-3 · agf-studio-front@bd479706920dc4f91a9f66eaf9274c83734674ba · build passed, unit passed, contract skipped, accessibility passed, acceptance passed
