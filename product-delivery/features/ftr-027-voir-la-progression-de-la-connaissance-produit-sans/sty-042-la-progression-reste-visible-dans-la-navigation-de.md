---
id: sty-042
type: story
title: "La progression reste visible dans la navigation de tous les écrans de l'espace"
status: done
template_version: 1
requirements: [req-047]
depends_on: [sty-039, sty-092]
role: builder
repositories: [agf-studio-front]
---

# sty-042 · La progression reste visible dans la navigation de tous les écrans de l'espace

## Description

Un membre retrouve la progression à jour dans la navigation et sur l'accueil de son espace (`req-047`).

## Critères d'acceptation

- `req-047#ac1` — la même liste, depuis la navigation
- `req-047#ac6` — Une progression indisponible

1. **La progression est la même sur l'accueil et dans la navigation** (`sty-042#c1`)
   **Étant donné** l'espace « ABC » dont le vault a un PRD active et des KPI active, et aucun artefact des autres types
   **Quand** un membre de l'espace ouvre la page d'un artefact
   **Alors** la navigation montre la progression avec PRD et KPI faits et les huit autres types à faire
2. **Les relectures partagent un même état pour l'espace** (`sty-042#c2`)
   **Étant donné** un membre passant de l'accueil à une page du même espace
   **Quand** la relecture périodique reçoit une progression modifiée, un 304 ou une indisponibilité
   **Alors** l'accueil et la navigation utilisent la même réponse, sans requêtes périodiques concurrentes pour ces deux emplacements
   **Et** après changement d'espace, une ancienne réponse ne remplace jamais la progression du nouvel espace

## À préserver

- À ne pas modifier : la mise en page des écrans de lecture des artefacts.
- Cette tranche fournit le rafraîchissement du front, pas la preuve de fraîcheur distante de req-047#ac7, détenue par sty-093.

## Références

- `sc-015`
- ftr-027 — interface space-progress (`space-progress.yaml`), opération getSpaceProgress ; même réponse et même indisponibilité sur les deux emplacements
- `adr-023` — relecture distante au plus toutes les 30 s et lecture du front au plus toutes les 30 s
- `ftr-015` — fondation du clone de lecture ; son activation ne peut être simulée pour prétendre prouver req-047#ac7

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
- **d6** · 2026-11-01 · Transfert autorisé vers ftr-027 ; la navigation doit montrer l'indisponibilité et la fraîcheur distante réelle de req-047#ac7, après la fondation du clone de lecture de ftr-015. [déclaré]
  - Raison : Remise en cohérence explicitement demandée par le coordinateur ; les décisions historiques restent traçables et une nouvelle revue est requise.
  - Décidé par : exécution headless
- **d7** · 2026-11-01 · Verdict global : bon — la tranche et ses critères sont vérifiables, ses références se résolvent, ses prérequis sont réels et le périmètre reste celui de req-047 ou de son interface. La readiness ne vaut pas preuve d'implémentation.
  - Raison : Revue indépendante du découpage ftr-027 et décision explicite du coordinateur d'accepter les corrections bornées ; titre, description, critères, taille, hypothèses et checklist relus. La preuve de fraîcheur distante reste sty-093 et n'est pas déclarée prête.
  - Décidé par : reviewer
- **d8** · 2026-11-01 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d9** · 2026-11-01 · Verdict global : excellent — req-047#ac1, ac6 et c1-c2 vérifiés : accueil et navigation consomment le même état et une seule relecture ; les réponses anciennes ne traversent pas un changement d’espace, une panne retire les comptes, et un 304 valide préserve la représentation autorisée. [observé] [mesure]
  - Raison : Tests du service et des composants relus indépendamment : navigation sur un artefact, source unique, absence de requêtes concurrentes, annulation lors du changement de vault, ETag et Retry-After. La vérification navigateur sans simulation HTTP a observé une modification réelle du clone local en 29,365 s puis une panne et sa reprise (/tmp/agf-progression-integration-review/combined-summary.json). Back e3e4a71 et front 3c3640a intégrés ; tests combinés et construction réussis. Ce délai local ne prouve pas req-047#ac7 : sty-093 conserve la mesure depuis un vrai remote, et ftr-027 reste incomplète.
  - Décidé par : reviewer
- **d10** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
