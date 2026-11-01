---
id: sty-034
type: story
title: "L'affichage liste les repositories liés avec leur nom, leur remote et leur branche"
status: done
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
- `req-027#ac4` — le credential du remote est retiré comme `ftr-005#d20` le précise

## Limites

- À ne pas modifier : les fichiers du vault, qui ne se lisent que par les scripts d'agf-method.
- À ne pas modifier : les routes de lecture des artefacts.

## Références

- adr-015 — le vault se lit par les scripts d'agf-method
- adr-015 — les appels de scripts restent bornés et le vault de l'URL est validé contre la configuration avant tout appel
- contrat repositories (`repositories.yaml`) — liste des repositories liés d'un vault
- `sc-009`, `sc-009#st1`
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
- **d5** · 2026-10-22 · Le clone d'agf-studio-front est présent sous repositories/ du vault : agf-studio-front:src/app/artifacts/vault-picker.component.ts est l'écran « Choix du vault », routé à la racine par agf-studio-front:src/app/app.routes.ts avec les routes vaults/:vault, vaults/:vault/artifacts/:key et son historique, et l'écran des repositories liés y est à ajouter [observé].
  - Raison : Lecture du clone le 2026-10-22 (dernier commit « Merge sty-015 ») : aucune route ni composant des repositories liés n'existe ; le composant et les routes décrits par l'architecture sont bien ceux à étendre.
  - Décidé par : business analyst
- **d7** · 2026-10-22 · Verdict global : bon. Revue de conception ftr-005#d24 : story inchangée depuis sty-034#d6, dont les deux constats tiennent. Moyenne : la story cite req-027#ac4 « comme ftr-005#d20 le précise », donc toute la règle de retrait du credential que sty-035 (c1 à c3) porte (correction : retirer req-027#ac4 et ftr-005#d20, ou ne garder que l'identifiant et le mot de passe https). Moyenne : aucune référence ne dit ce que l'écran des repositories montre quand la route répond 404, 422 ou 503, sc-009 n'ayant pas cet état (correction : citer l'état d'erreur que agf-ux ajoute à sc-009).
  - Raison : Revue de conception de la factory avant l'Accept, cinquième passe ; constats à reprendre par agf-ticket et agf-ux.
  - Remplace : sty-034#d6
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._

- **d8** · 2026-10-22 · Passage au statut ready confirmé pour les stories de ftr-005 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d9** · 2026-10-23 · Le blocage de sty-034#q3 est un faux positif du contrôle des parties figées de la factory : la base de comparaison était l'étiquette d'acceptation de ftr-005 au lieu de main, la branche de la story n'existant pas encore, et les deux stubs de ftr-006 sont sur main depuis son étape devops ; le correctif du tri, le commit 0d60eb9 de agf-studio-acceptance (branche sty-034, une ligne de RepositoriesSteps.java), est gardé et la construction reprend.
  - Raison : Analyse de la cause : le tri n'a touché aucun fichier de stubs ; revenir sur 0d60eb9 annulerait un correctif juste sans rien changer à la cause.
  - Décidé par : coordinateur
- **d10** · 2026-10-23 · Revue du code : passed au tour 1 (run code-reviewer-0191f405) : Réussite : aucun blocker ni major, 1 minor (au dépassement du délai, seul le processus `uv` est arrêté, pas le processus python qu'il lance). Le vault est validé avant tout appel de script (adr-015), le credential est retiré dès la construction du modèle et ne finit dans aucun journal (ftr-005#d20, d21), req-027#ac1 à ac4 sont testés, et la capture de sc-009#st1 correspond à la phrase et au message d'état cp8.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d11** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-22 · sandbox-product-20261022t215428z-ftr-005-build-sty-034/build-4 · agf-studio-acceptance@0d60eb9681b361143f76862b403aa4dce70202a3, agf-studio-back@3d6ffead2de8d7eff71eeaa913cb39b59545a2b0, agf-studio-front@023bcc9dc34b36c9d8450cfe221fc8da09d1316e · build passed, unit passed, contract passed, accessibility passed, acceptance failed
