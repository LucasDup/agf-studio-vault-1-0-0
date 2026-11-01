---
id: sty-039
type: story
title: "La progression de l'espace présente les dix types et leurs comptes"
status: done
template_version: 4
requirements: [req-047]
depends_on: [sty-092]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-039 · La progression de l'espace présente les dix types et leurs comptes

## Description

Un membre voit sur l'accueil les dix types de la connaissance produit avec leurs comptes et états réels, par une tranche qui traverse le front, l'API et la lecture du vault (`req-047`).

## Critères d'acceptation

- `req-047#ac1` — Un compte par type
- `req-047#ac3` — Un seul type manquant
- `req-047#ac5` — Ce qui ne compte pas
- `req-047#ac6` — Une progression indisponible
- `req-047#ac8` — Un type dont tous les artefacts sont exclus
- `req-047#ac9` — Une opportunity faite est citée par un requirement non retired

1. **Vault illisible : aucun type n'est montré à faire à tort** (`sty-039#c1`)
   **Étant donné** l'espace « ABC » dont le vault ne peut pas être lu ou dont la lecture dépasse le délai
   **Quand** un membre de l'espace ouvre l'accueil
   **Alors** la progression répond 503 (`space-progress-unavailable`) et aucun des dix types n'est montré à faire

2. **Le profil de lecture respecte sa liaison explicite** (`sty-039#c2`)
   **Étant donné** le profil de lecture seul, deux vaults déclarés et une liaison explicite de l'espace vers le second vault
   **Quand** le membre ouvre ce vault avec un lancement autorisé
   **Alors** listLocalSpaceBindings permet de sélectionner exactement cet espace et sa progression est calculée depuis le second vault
   **Et** aucun runtime de conversation, client MongoDB ou droit de conversation n'est activé par cette lecture
   **Mais** sans liaison pour le vault affiché, le front indique « Aucun espace lié à ce vault », sans comptes ni choix du premier vault
   **Et** un trigramme dupliqué ou un vault inconnu donne « Progression indisponible », sans comptes, chemin ni secret

## Limites

- À ne pas modifier : les routes de lecture des artefacts et le contrat `vault-overview`.
- À ne pas modifier : les types de la livraison (feature, story, spike, bug), qui ne comptent pas dans la progression.

## Références

- jrn-012#d1 — seuls les types de la connaissance produit comptent
- jrn-014 — compléter la documentation de notre produit
- adr-015 — le vault se lit par les scripts d'agf-method
- ftr-027 — interface space-progress (`space-progress.yaml`), opération getSpaceProgress
- ftr-027 — interface space-progress (`space-progress.yaml`), opération listLocalSpaceBindings ; sélection exacte par nom du vault courant
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/local/LocalChat.java` — liaison existante trigram/vault ; la lecture indépendante ne doit pas instancier ce runtime
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/GetVaultOverviewService.java` — lecture existante à étendre sans changer vault-overview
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
- **d6** · 2026-10-22 · Revue de spec de ftr-004, second passage après le tour de correction (lentille critique, angles développeur, UX designer, product manager et architecte) : verdict excellent. Les constats de ftr-004#d7 sur sty-039 sont corrigés : le chemin d'échec est couvert (sty-039#c1, 503 space-progress-unavailable, conforme à contracts/space-progress.yaml), le contrat est cité dans les Références, sty-039#q1 est devenue la décision [hypothèse] d5, et la story a trois critères. Un constat faible reste, sans correction appliquée : sty-039#c1 dit seulement ce qui n'est pas montré ; ce que voit le membre quand le vault est illisible n'a pas d'état dans sc-015 et ce comportement durable n'est porté par aucun critère de req-047 (ftr-004#q6, sc-015#q1).
  - Raison : Revue de spec de la factory, second passage limité à sty-039 et sty-043 (agf-review, exécution headless, 2026-10-22) ; dimensions : développeur solide, UX designer correcte, product manager solide, architecte solide ; check.py ne relève rien sur la story.
  - Décidé par : reviewer
- **d7** · 2026-10-22 · Each assumption is settled with the user or kept as a decision tagged `[hypothèse]`; no question is open; every reference resolves.
  - Raison : Revue de spec de ftr-004, second passage : l'hypothèse sur les clones est la décision d5 taguée [hypothèse], aucune question n'est ouverte, check.py ne relève aucun lien cassé.
  - Décidé par : reviewer
- **d8** · 2026-10-22 · The checklist passes, and for a story in a feature, the feature is not `dropped`.
  - Raison : Revue de spec de ftr-004, second passage : trois critères dont un chemin d'échec, description en une phrase, références par ID, rien ne contredit req-047 ni les contrats ; le seul constat restant est faible ; ftr-004 est validated.
  - Décidé par : reviewer
- **d9** · 2026-11-01 · Transfert autorisé vers ftr-027 et alignement sur les comptes, exclusions, indisponibilité et opportunities de req-047 ; le contrat d'interface doit encore recevoir sa story avant le traceur. [déclaré]
  - Raison : Remise en cohérence explicitement demandée par le coordinateur ; les décisions historiques restent traçables et une nouvelle revue est requise.
  - Décidé par : exécution headless
- **d10** · 2026-11-01 · Verdict global : bon — la tranche et ses critères sont vérifiables, ses références se résolvent, ses prérequis sont réels et le périmètre reste celui de req-047 ou de son interface. La readiness ne vaut pas preuve d'implémentation. Corrections de découverte locale autorisées par le coordinateur, contrôlées par leur auteur après revue ; aucune seconde revue indépendante revendiquée.
  - Raison : Revue indépendante du découpage ftr-027 et décision explicite du coordinateur d'accepter les corrections bornées ; titre, description, critères, taille, hypothèses et checklist relus. La preuve de fraîcheur distante reste sty-093 et n'est pas déclarée prête.
  - Décidé par : reviewer
- **d11** · 2026-11-01 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d12** · 2026-11-01 · Verdict global : excellent — req-047#ac1, ac3, ac5, ac6, ac8, ac9 et c1-c2 sont vérifiés pour la tranche locale déclarée : dix types ordonnés, KPI multiples, requirements rattachés aux features, opportunities promues, exclusions, absence et erreurs sans faux comptes, liaison au second vault et démarrage sans MongoDB ni conversation. [observé] [mesure]
  - Raison : Revue indépendante du calcul fondé sur les sorties agf-method, des tests métier/CLI réels et des composants navigateur ; six contrôles combinés réels ont confirmé sélection, comptes, ETag, panne et reprise (/tmp/agf-progression-integration-review/combined-summary.json). Les tests de liaisons et de service couvrent inconnus, doublons, saturation, échéance et absence de repli. Intégration agf-studio-back e3e4a71 / agf-studio-front 3c3640a ; 195 tests combinés et construction passent. La connexion métier reste fermée par défaut en attendant ftr-007 : aucune autorisation partagée ni fraîcheur distante n’est présentée comme vérifiée.
  - Décidé par : reviewer
- **d13** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
