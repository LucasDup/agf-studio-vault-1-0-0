---
id: sty-035
type: story
title: "Le remote d'un repository lié s'affiche sans credential"
status: draft
template_version: 3
requirements: [req-027]
depends_on: [sty-034]
role: builder
repositories: [agf-studio-back]
---

# sty-035 · Le remote d'un repository lié s'affiche sans credential

## Description

Un product owner ou un business analyst ne voit jamais l'identifiant ni le mot de passe d'un remote, car le back end les retire avant l'envoi (`req-027`).

## Critères d'acceptation

- `req-027#ac4` — identifiant et mot de passe d'une URL https ; les autres formes de credential attendent la réponse à `ftr-005#q7`

## Limites

- À ne pas modifier : un remote sans credential, envoyé tel que le vault le déclare (`req-027#ac1`).

## Références

- contrat repositories (`repositories.yaml`) — champ `remote` de la liste des repositories liés
- `ftr-005#q7` — les autres formes de credential
- `ftr-005#d3` — la sortie de la configuration du vault ne se journalise pas

## Questions ouvertes

- **q1** · 2026-10-22 · open · Quelles parties d un remote faut-il retirer en plus de l identifiant et du mot de passe (jeton seul, jeton en paramètre, remote qui n est pas une URL) ? Voir ftr-005#q7. [hypothèse] : cette story ne retire que l identifiant et le mot de passe d une URL https.
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
