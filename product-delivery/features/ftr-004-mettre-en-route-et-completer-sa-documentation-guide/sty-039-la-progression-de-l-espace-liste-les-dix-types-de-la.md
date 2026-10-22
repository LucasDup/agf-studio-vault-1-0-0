---
id: sty-039
type: story
title: "La progression de l'espace liste les dix types de la connaissance produit, faits ou à faire"
status: draft
template_version: 3
requirements: [req-047]
depends_on: []
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-039 · La progression de l'espace liste les dix types de la connaissance produit, faits ou à faire

## Description

Un membre de l'espace voit sur l'accueil les dix types de la connaissance produit dans l'ordre de la méthode, chacun fait ou à faire ; c'est la première tranche, qui traverse le front, l'API et la lecture du vault (`req-047`).

## Critères d'acceptation

- `req-047#ac1` — la liste des dix types dans l'ordre, avec leur marque fait ou à faire
- `req-047#ac3` — un seul type manquant : il est marqué à faire

1. **Vault illisible : aucun type n'est montré à faire à tort** (`sty-039#c1`)
   **Étant donné** l'espace « ABC » dont le vault ne peut pas être lu ou dont la lecture dépasse le délai
   **Quand** un membre de l'espace ouvre l'accueil
   **Alors** la progression répond 503 (`space-progress-unavailable`) et aucun des dix types n'est montré à faire

## Limites

- À ne pas modifier : les routes de lecture des artefacts et le contrat `vault-overview`.
- À ne pas modifier : les types de la livraison (feature, story, spike, bug), qui ne comptent pas dans la progression.

## Références

- jrn-012#d1 — seuls les types de la connaissance produit comptent
- jrn-014 — compléter la documentation de notre produit
- adr-018 — le vault se lit par les scripts d'agf-method
- `contracts/space-progress.yaml` (ftr-004) — la route `getSpaceProgress`, à mettre en œuvre par le back end (ftr-004#q7)
- `sc-015`, `sc-015#st2`, `sc-015#st3`

## Questions ouvertes

## Décisions

- **d1** · 2026-10-22 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
- **d2** · 2026-10-22 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
- **d3** · 2026-10-22 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
- **d4** · 2026-10-22 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
- **d5** · 2026-10-22 · [hypothèse] Les clones locaux de agf-studio-back et de agf-studio-front contiennent le code de lecture des artefacts décrit par l architecture, à étendre, sans story de mise en place.
  - Raison : Revue de spec de ftr-004 : sty-039#q1 était une hypothèse laissée en question ouverte, qui bloquait le passage à ready (D110) ; la question est close par cette décision.
  - Décidé par : exécution headless
