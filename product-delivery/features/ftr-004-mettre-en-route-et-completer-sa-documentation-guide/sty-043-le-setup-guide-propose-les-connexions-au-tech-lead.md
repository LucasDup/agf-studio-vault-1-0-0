---
id: sty-043
type: story
title: "Le guide ouvre la première des quatre étapes non faites et laisse choisir leur ordre"
status: draft
template_version: 4
requirements: [req-046]
depends_on: []
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-043 · Le guide ouvre la première des quatre étapes non faites et laisse choisir leur ordre

## Description

Un utilisateur ouvre son propre guide sur la première étape non faite et peut choisir librement entre connexions, repositories liés, inbox et démarrage (`req-046`).

## Critères d'acceptation

- `req-046#ac1` — le guide propre au membre et la première étape non faite
- `req-046#ac6` — les étapes peuvent être faites dans l'ordre choisi

1. **Vault illisible : aucune étape n'est montrée à faire à tort** (`sty-043#c1`)
   **Étant donné** l'espace « ABC » dont le vault ne peut pas être lu ou dont la lecture dépasse le délai
   **Quand** un membre de l'espace ouvre le setup
   **Alors** le setup répond 503 (`space-setup-unavailable`) et aucune des quatre étapes n'est montrée à faire

## Limites

- À ne pas modifier : les écrans de connexion et de repositories liés, que le setup ne fait que relier.
- À ne pas modifier : les artefacts du vault, que seule une conversation avec « OK » écrit (`adr-007`).

## Références

- jrn-012 — mettre en route notre espace
- adr-007 — chaque étape qui écrit un artefact passe par une conversation et « OK »
- `sc-012`, `sc-012#st2`
- `contracts/space-setup.yaml` (ftr-004) — les routes `getSpaceSetup` et `updateSpaceSetup`, à mettre en œuvre par le back end (ftr-004#q7)
- `ftr-007`, `sty-089` — fondation persistante de l'espace, qui remplace l'ancienne hypothèse de sty-043#d4 sur ftr-001

## Questions ouvertes

## Décisions

- **d1** · 2026-10-22 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
- **d2** · 2026-10-22 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
- **d3** · 2026-10-22 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
- **d4** · 2026-10-22 · [hypothèse] Les clones locaux de agf-studio-back et de agf-studio-front contiennent le code à étendre, et l'agrégat espace de ftr-001 existe quand cette story démarre.
  - Raison : Revue de spec de ftr-004 : sty-043#q1 était une hypothèse laissée en question ouverte, qui bloquait le passage à ready (D110) ; la question est close par cette décision.
  - Décidé par : exécution headless
- **d5** · 2026-10-22 · Revue de spec de ftr-004, second passage après le tour de correction (lentille critique, angles développeur, UX designer, product manager et architecte) : verdict bon. Corrigés depuis ftr-004#d7 : le chemin d'échec est couvert (sty-043#c1, 503 space-setup-unavailable, conforme à contracts/space-setup.yaml), le contrat est cité dans les Références, sty-043#q1 est devenue la décision [hypothèse] d4. Restent, sans correction appliquée : (moyen) la story n'a que deux critères (req-046#ac1 et sty-043#c1), la checklist en demande 3 à 8 avec les bornes ; (faible) la description fait deux phrases, la checklist en demande une ; (faible) sty-043#c1 dit seulement ce qui n'est pas montré, sans état dans sc-012 ni critère de req-046 (ftr-004#q6). Les lignes de gate du titre et de la checklist ne sont donc pas confirmées.
  - Raison : Revue de spec de la factory, second passage limité à sty-039 et sty-043 (agf-review, exécution headless, 2026-10-22) ; dimensions : développeur mince, UX designer correcte, product manager correcte, architecte solide ; check.py ne relève rien sur la story.
  - Décidé par : reviewer
- **d6** · 2026-10-22 · Each assumption is settled with the user or kept as a decision tagged `[hypothèse]`; no question is open; every reference resolves.
  - Raison : Revue de spec de ftr-004, second passage : l'hypothèse sur les clones et l'agrégat espace est la décision d4 taguée [hypothèse], aucune question n'est ouverte, check.py ne relève aucun lien cassé.
  - Décidé par : reviewer
- **d7** · 2026-11-01 · Préparation demandée par le coordinateur : quatre étapes, ordre libre, utilisateur de l'espace, agrégat fourni par ftr-007/sty-089 ; cette nouvelle préparation reste draft et ne reprend pas les anciens verdicts comme acceptation. [déclaré]
  - Raison : Remise en cohérence explicitement demandée par le coordinateur ; les décisions historiques restent traçables et une nouvelle revue est requise.
  - Décidé par : exécution headless
