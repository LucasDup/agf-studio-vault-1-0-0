---
id: sty-035
type: story
title: "Le remote d'un repository lié s'affiche sans credential"
status: done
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
- **d6** · 2026-10-22 · Verdict global : excellent. Revue de conception ftr-005#d24 : story inchangée depuis sty-035#d5 ; req-027#ac4 et c1 à c3 [hypothèse] suivent ftr-005#d20, la journalisation cite ftr-005#d21. Aucun constat propre à la story.
  - Raison : Revue de conception de la factory avant l'Accept, cinquième passe.
  - Remplace : sty-035#d5
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._

- **d7** · 2026-10-22 · Passage au statut ready confirmé pour les stories de ftr-005 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d8** · 2026-10-23 · Revue du code : passed au tour 1 (run code-reviewer-6bd43f7a) : Validé : aucun retour. Le diff n'ajoute que trois tests unitaires, étiquetés sty-035#c1 à c3, qui vérifient sur LinkedRepository (le retrait des credentials était déjà livré par sty-034) le retrait du jeton seul et du paramètre d'adresse https, du mot de passe ssh, et la conservation telle quelle d'un remote sans schéma. Ils sont conformes à ftr-005#d20 et aucune capture d'écran n'a été fournie.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d9** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Questions ouvertes

## Trace

- 2026-10-22 · sandbox-product-20261022t220938z-ftr-005-build-sty-035/build-3 · agf-studio-back@f6291e622f23430c82a6ed9adc51954b499d3cb9 · build passed, unit passed, contract passed, accessibility skipped, acceptance passed
