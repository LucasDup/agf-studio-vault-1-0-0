---
id: sty-034
type: story
title: "L'affichage liste les repositories liés avec leur nom, leur remote et leur branche"
status: draft
template_version: 3
requirements: [req-027]
depends_on: [sty-033]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-034 · L'affichage liste les repositories liés avec leur nom, leur remote et leur branche

## Description

Un product owner ou un business analyst voit, de l'écran des repositories liés au back end, ce que le vault déclare ; c'est la première tranche, qui traverse le front, l'API et la lecture de la configuration du vault par les scripts d'agf-method (`req-027`).

## Critères d'acceptation

- `req-027#ac1` — nom, remote et branche ; le remote est montré sans identifiant ni mot de passe, comme l'exige `req-027#ac4`
- `req-027#ac2`
- `req-027#ac3`
- `req-027#ac4` — identifiant et mot de passe d'une URL https ; les autres formes de credential attendent la réponse à `ftr-005#q7`

## Limites

- À ne pas modifier : les fichiers du vault, qui ne se lisent que par les scripts d'agf-method.
- À ne pas modifier : les routes de lecture des artefacts.

## Références

- adr-018 — le vault se lit par les scripts d'agf-method
- adr-043 — les appels de scripts restent bornés et le vault de l'URL est validé contre la configuration avant tout appel
- contrat repositories (`repositories.yaml`) — liste des repositories liés d'un vault
- `sc-009`, `sc-009#st1`
- `ftr-005#d3` — la sortie de la configuration du vault ne se journalise pas

## Questions ouvertes

- **q1** · 2026-10-22 · open · Le clone local de agf-studio-front est absent du vault : son état est inconnu. [hypothèse] : il contient l écran Choix du vault et les routes décrits par l architecture, à étendre.
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
- **q2** · 2026-10-22 · open · Faut-il une règle d architecture qui interdit de journaliser la sortie de resolve.py --config, qui peut porter un remote avec credential (ftr-005#q9) ? [hypothèse] : oui, l architecte l écrit avant cette story.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non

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
