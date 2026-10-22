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

- `req-027#ac4` — identifiant et mot de passe d'une adresse https

1. **Un jeton seul ou un paramètre d'adresse ne s'affiche pas** (`sty-035#c1`) `[hypothèse]`
   **Étant donné** un repository « api » dont le remote est `https://jeton-secret@example.org/produit/api.git?acces=abc`
   **Quand** l'utilisateur ouvre l'affichage des repositories
   **Alors** la ligne de « api » montre le remote `https://example.org/produit/api.git`
   **Et** ni « jeton-secret » ni « abc » ne s'affiche
2. **Le mot de passe d'une adresse ssh ne s'affiche pas** (`sty-035#c2`) `[hypothèse]`
   **Étant donné** un repository « api » dont le remote est `ssh://git:secret-a@example.org/produit/api.git`
   **Quand** l'utilisateur ouvre l'affichage des repositories
   **Alors** la ligne de « api » montre le remote `ssh://git@example.org/produit/api.git`
   **Et** « secret-a » ne s'affiche pas
3. **Un remote qui n'est pas une adresse à schéma est montré tel quel** (`sty-035#c3`) `[hypothèse]`
   **Étant donné** un repository « api » dont le remote est `git@example.org:produit/api.git`
   **Quand** l'utilisateur ouvre l'affichage des repositories
   **Alors** la ligne de « api » montre le remote `git@example.org:produit/api.git`

## Limites

- À ne pas modifier : un remote sans credential, envoyé tel que le vault le déclare (`req-027#ac1`).

## Références

- contrat repositories (`repositories.yaml`) — champ `remote` de la liste des repositories liés
- `ftr-005#d20` — les parties d'un remote à retirer
- `ftr-005#d21` — la sortie de la configuration du vault ne se journalise pas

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
- **d5** · 2026-10-22 · Verdict global : excellent. Revue de conception ftr-005#d22 : req-027#ac4 et les trois critères [hypothèse] suivent ftr-005#d20 (jeton seul et paramètre d'adresse, mot de passe ssh, adresse sans schéma montrée telle quelle), et la journalisation cite ftr-005#d21. Aucun constat propre à la story ; le recouvrement avec sty-034 est porté par sty-034.
  - Raison : Revue de conception de la factory avant l'Accept, quatrième passe.
  - Décidé par : reviewer
