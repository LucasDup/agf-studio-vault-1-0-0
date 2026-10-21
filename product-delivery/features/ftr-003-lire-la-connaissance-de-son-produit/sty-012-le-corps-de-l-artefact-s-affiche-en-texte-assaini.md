---
id: sty-012
type: story
title: "Le corps de l'artefact s'affiche en texte assaini"
status: done
template_version: 3
requirements: [req-018]
depends_on: [sty-010, sty-032]
role: builder
repositories: [agf-studio-front]
---

# sty-012 · Le corps de l'artefact s'affiche en texte assaini

## Description

Un product owner lit le corps markdown d'un artefact en texte mis en forme, sans les symboles du markdown, et un script ou du HTML actif dans le corps ne s'exécute pas ; le corps arrive déjà dans la réponse de l'artefact, le front le rend et l'assainit [hypothèse : assainissement par le front, `EXPERIENCE.md`].

## Critères d'acceptation

- `req-018#ac1`
- `req-018#ac2`
- `req-018#ac3`
- `req-018#ac4`

## Limites

- À ne pas modifier : le frontmatter de la page, rendu par une autre story.

## Références

- contrat artifact (`artifact.yaml`) — corps markdown
- `ck:7-securite#7-5-securite-frontend-typescript` (`43cd2ce`) — rendu d'un corps markdown sans HTML actif
- `experience#sc4`, `design#cp9`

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
- **d5** · 2026-10-21 · The checklist passes, and for a story in a feature, the feature is not `dropped`.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d6** · 2026-10-21 · Passage au statut ready confirmé pour les stories de ftr-003 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d7** · 2026-10-21 · Revue du code : passed au tour 2 (run code-reviewer-41cfd54a) : Réussite : aucun blocker ni major. Le rendu markdown (marked, HTML brut échappé, puis assaini par Angular) couvre req-018#ac1 à ac4, avec des tests et des captures conformes. Un seul minor : l'espacement et le style des intertitres rendus ne suivent pas exactement cp9.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d8** · 2026-10-21 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-21 · sandbox-product-20261021t122645z-ftr-003-build-sty-012/build-6 · agf-studio-front@4a9a7ec7f914dc1f80afc5393482ba8c521d56f2 · build passed, unit passed, contract skipped, accessibility passed, acceptance passed
