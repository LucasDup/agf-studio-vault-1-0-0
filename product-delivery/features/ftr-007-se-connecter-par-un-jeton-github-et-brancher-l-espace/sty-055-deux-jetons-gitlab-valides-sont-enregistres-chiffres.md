---
id: sty-055
type: story
title: "Deux jetons GitLab valides sont enregistrés chiffrés, les autres sont refusés sans rien enregistrer"
status: draft
template_version: 4
requirements: [req-043]
depends_on: [sty-049, sty-050, sty-054]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-055 · Deux jetons GitLab valides sont enregistrés chiffrés, les autres sont refusés sans rien enregistrer

## Description

Un membre de l'espace démo saisit le jeton du vault et le jeton du code dans l'écran d'administration, et lit pourquoi un jeton est refusé quand il l'est (`req-043`).

## Critères d'acceptation

- `req-043#ac1` « Deux jetons valides sont enregistrés sans être réaffichés »
- `req-043#ac2` « Un jeton du code avec droit d'écriture est refusé »
- `req-043#ac3` « Un jeton refusé par GitLab »
- `req-043#ac4` « Un jeton du vault sans droit d'écriture est refusé »
- `req-043#ac5` « Un jeton du vault qui n'ouvre pas le repository du vault est refusé »
- `req-043#ac6` « Le jeton du code se juge sur ses portées »
- `req-043#ac9` « Un jeton vide »

1. **Les jetons sont chiffrés au repos** (`sty-055#c1`)
   **Étant donné** deux jetons GitLab valides enregistrés pour l'espace démo
   **Quand** le stockage de l'espace est inspecté
   **Alors** aucun des deux jetons n'y figure en clair
   **Et** chaque jeton porte la version de la clé qui l'a chiffré

## Limites

- À ne pas modifier : l'espace démo s'ouvre sans jeton GitLab, et les jetons déjà enregistrés ne changent que par une saisie qui réussit.
- À ne pas modifier : la valeur d'un jeton n'est ni renvoyée par l'API ni journalisée.

## Références

- adr-052 — les jetons GitLab sont chiffrés au repos, avec la version de leur clé
- adr-048 — le jeton du code est en lecture seule
- contrat space-gitlab-tokens (`space-gitlab-tokens.yaml`) — saisie des jetons, codes 400, 422 et 503
- `sc-013`, `sc-013#st1`, `sc-013#st2`, `sc-013#st13`, `sc-013#st14`, `sc-013#st15`
- architecture#q29 — MongoDB n'est pas encore dans le back end, l'accord d'ABD n'est pas obtenu

## Décisions

- **d1** · 2026-10-22 · Verdict global : faible — les critères et les états de sc-013 sont justes, mais la story ne peut pas se construire : le document espace qui porte les jetons chiffrés vit dans MongoDB (adr-068, proposed), absent du back end, livré par la première story de ftr-002, dont ftr-007 ne dépend plus (ftr-007#d7) ; la question bloquante sty-055#q1 reste à l'architecte (architecture#q29).
  - Raison : Revue de conception du reviewer de ftr-007, constat élevé consigné en ftr-007#d11.
  - Décidé par : reviewer

## Questions ouvertes

- **q1** · 2026-10-22 · open · Le document espace qui porte les jetons GitLab chiffrés vit dans MongoDB (adr-068), absent du back end : l'accord d'ABD n'est pas obtenu (architecture#q29) et sa première story est dans ftr-002. Quelle story livre la dépendance MongoDB et l'agrégat espace avant la saisie des jetons ?
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : oui
