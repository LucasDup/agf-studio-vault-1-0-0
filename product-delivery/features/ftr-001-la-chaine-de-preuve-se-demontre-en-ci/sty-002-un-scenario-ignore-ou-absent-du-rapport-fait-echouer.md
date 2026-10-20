---
id: sty-002
type: story
title: "Un scénario ignoré ou absent du rapport fait échouer le job et bloque la fusion"
status: dropped
template_version: 3
requirements: [req-001]
depends_on: [sty-001]
role: devops
repositories: [bmad-ihm]
---

# sty-002 · Un scénario ignoré ou absent du rapport fait échouer le job et bloque la fusion

## Description

Le job des scénarios d'acceptation réglementaires échoue, et la merge request n'est plus fusionnable, dès qu'un des quatre scénarios échoue, est ignoré ou manque au rapport, pour `req-001`.

## Critères d'acceptation

- `req-001#ac2` — le job et le pipeline échouent ; la non-fusionnabilité de la merge request dépend d'un réglage du projet sur la plateforme (voir la question q1)
- `req-001#ac3` — la totalité du critère

1. **Un scénario absent du rapport fait échouer le job** (`sty-002#c1`)
   **Étant donné** un rapport de tests qui liste seulement trois des quatre scénarios
   **Quand** le job évalue le rapport
   **Alors** le job se termine en échec
   **Et** le rapport nomme le scénario qui n'a pas été exécuté
2. **Le job est présent dans les pipelines de la branche par défaut et des merge requests** (`sty-002#c2`)
   **Étant donné** une merge request qui ne modifie que de la documentation
   **Quand** son pipeline s'exécute
   **Alors** le job des scénarios d'acceptation réglementaires s'exécute
   **Et** le pipeline de la branche par défaut le contient aussi

## Limites

- À ne pas modifier : le seuil d'accessibilité mesuré par le même job et le comportement des autres jobs du pipeline.

## Références

- ftr-001 — Contraintes (un scénario ignoré compte comme un échec) et Terminé quand 2
- adr-009 — le test E2E bloquant en CI garde la séparation des tâches
- `bmad-ihm:.gitlab-ci.yml` — job `e2e:playwright` (`allow_failure: false`)
- `bmad-ihm:frontend/playwright.config.ts` — rapport JUnit et nouvelles tentatives en CI

## Questions ouvertes

- **q1** · 2026-10-20 · open · Qui règle sur la plateforme que seul un pipeline réussi autorise la fusion d'une merge request vers la branche par défaut ? Le code du pipeline ne peut pas le garantir (req-001#ac2).
  - Posée par : exécution headless
  - Responsable : tech lead
  - Bloquante : non
- **q2** · 2026-10-20 · open · Un scénario qui échoue puis réussit à une nouvelle tentative (la CI en autorise deux) compte-t-il comme réussi ? La contrainte de la feature compte un scénario ignoré comme un échec, mais ne dit rien des nouvelles tentatives.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non

## Décisions

- **d1** · 2026-10-20 · Story abandonnée le 2026-10-20 : la feature ftr-001 est abandonnée, le produit est réorienté en agf-studio, une interface de lecture des vaults agf-method ; la chaîne de preuve de BMAD-IHM sort de la direction du produit.
  - Raison : Décision du product owner d'agf-studio, voir inbox/cadrage-agf-studio-2026-10-20.md, section 2, point 4.
  - Décidé par : coordinateur
- **d2** · 2026-10-20 · Passage au statut dropped confirmé : Une décision enregistre pourquoi le ticket est `dropped` (retiré de la feature, ne sera pas corrigé, doublon).
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
