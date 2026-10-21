---
id: sty-013
type: story
title: "La page montre les liens sortants"
status: done
template_version: 3
requirements: [req-020]
depends_on: [sty-005, sty-010, sty-032]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-013 · La page montre les liens sortants

## Description

Un product owner voit, à côté de la page d'un artefact, les artefacts vers lesquels pointent ses champs de lien, avec l'ID, le titre et le statut de chacun, et un ID absent du vault marqué introuvable ; cette story crée la route des liens et le panneau latéral, les liens entrants s'y ajoutent ensuite.

## Critères d'acceptation

- `req-020#ac1`
- `req-020#ac2`
- `req-020#ac3`
- `req-020#ac4`

## Limites

- À ne pas modifier : le reste de la page de l'artefact, qui s'affiche même quand les liens sont indisponibles.

## Références

- adr-022 — les liens sortants viennent des champs de lien et des citations du corps
- contrat artifact-links (`artifact-links.yaml`) — liens sortants
- `experience#sc5`, `experience#st8`, `experience#st10`, `design#cp4`, `design#cp13`

## Décisions

- **d1** · 2026-10-21 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d3** · 2026-10-21 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d4** · 2026-10-21 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d5** · 2026-10-21 · Passage au statut ready confirmé pour les stories de ftr-003 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d6** · 2026-10-21 · Revue du code : passed au tour 2 (run code-reviewer-b4652a0b) : Réussi : aucun blocker ni major. La route et le panneau des liens sortants suivent le contrat artifact-links et adr-031, req-020#ac1 à ac4 sont testés, et les cinq captures correspondent à sc5, st8 et st10. Deux minors : un fil reste occupé après un dépassement du délai, et le dédoublonnage est fait deux fois.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d7** · 2026-10-21 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-21 · sandbox-product-20261021t122645z-ftr-003-build-sty-013/build-14 · agf-studio-acceptance@fb381c11a466e8a708051bd22b7b608ff7fa4ce0, agf-studio-back@4014f158de6ddfef7956c907babc00f516a05546, agf-studio-front@69f6013f53e054398ec4f172c8c14e1da754f903 · build passed, unit passed, contract passed, accessibility passed, acceptance passed
