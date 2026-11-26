---
id: sty-040
type: story
title: "« Documentation complète » s'affiche seulement quand toutes les lignes sont au vert"
status: done
template_version: 1
requirements: [req-047]
depends_on: [sty-039, sty-092]
role: builder
repositories: [agf-studio-front]
---

# sty-040 · « Documentation complète » s'affiche seulement quand toutes les lignes sont au vert

## Description

Un membre de l'espace voit la mention « Documentation complète » dès que les dix types sont faits (`req-047`).

## Critères d'acceptation

- `req-047#ac2` — l'affichage de « Documentation complète » ; l'ouverture d'une conversation avec le super agent est celle de `ftr-002`, que cette tranche ne change pas
- `req-047#ac3` — Un seul type manquant
- `req-047#ac8` — Un type dont tous les artefacts sont exclus

## À préserver

- À ne pas modifier : la liste des dix types et leurs marques (`sty-039`).

## Références

- `sc-015`, `sc-015#st1`
- jrn-014 — compléter la documentation de notre produit
- ftr-027 — interface space-progress (`space-progress.yaml`), opération getSpaceProgress ; complete porte le résultat calculé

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
- **d5** · 2026-10-22 · Each assumption is settled with the user or kept as a decision tagged `[hypothèse]`; no question is open; every reference resolves.
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
- **d6** · 2026-11-01 · Transfert autorisé vers ftr-027 ; la complétude exige toutes les lignes au vert, pas seulement un artefact de chaque type, et les critères de données absentes sont cités. [déclaré]
  - Raison : Remise en cohérence explicitement demandée par le coordinateur ; les décisions historiques restent traçables et une nouvelle revue est requise.
  - Décidé par : exécution headless
- **d7** · 2026-11-01 · Verdict global : bon — la tranche et ses critères sont vérifiables, ses références se résolvent, ses prérequis sont réels et le périmètre reste celui de req-047 ou de son interface. La readiness ne vaut pas preuve d'implémentation.
  - Raison : Revue indépendante du découpage ftr-027 et décision explicite du coordinateur d'accepter les corrections bornées ; titre, description, critères, taille, hypothèses et checklist relus. La preuve de fraîcheur distante reste sty-093 et n'est pas déclarée prête.
  - Décidé par : reviewer
- **d8** · 2026-11-01 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d9** · 2026-11-01 · Verdict global : excellent — req-047#ac2, ac3 et ac8 vérifiés : la mention Documentation complète exige les dix lignes vertes avec des totaux non nuls ; un type absent ou dont tous les artefacts sont exclus reste à faire. [observé] [mesure]
  - Raison : Revue indépendante du calcul et des assertions de composants : AgfMethodProgressReaderTest vérifie complétude, absence, exclusions et promotion ; space-progress.component.spec.ts et space-progress.service.spec.ts vérifient le rendu et rejettent une réponse contradictoire. Les corrections finales ont passé 179 tests navigateur ciblés et construction, et le back intégré e3e4a71 a passé 195 tests combinés sans échec. Front intégré 3c3640a. Cette preuve du rendu ne déclare ni la connexion partagée ni la fraîcheur distante livrées.
  - Décidé par : reviewer
- **d10** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
