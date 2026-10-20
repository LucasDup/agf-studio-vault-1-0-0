---
id: sty-006
type: story
title: "Le calcul rétroactif des hashes du journal aboutit après une interruption et ne se déclare pas réussi en cas d'échec"
status: dropped
template_version: 3
requirements: [req-004]
depends_on: [sty-004, sty-005]
role: builder
repositories: [bmad-ihm]
---

# sty-006 · Le calcul rétroactif des hashes du journal aboutit après une interruption et ne se déclare pas réussi en cas d'échec

## Description

Le calcul rétroactif des hashes et des signatures du journal d'approbations est démontré par des tests qui exécutent le calcul lui-même : il aboutit à un journal chaîné et signé, y compris après une interruption, et ne se déclare jamais réussi quand le service de signature échoue, pour `req-004`.

## Critères d'acceptation

- `req-004#ac1` — la totalité du critère
- `req-004#ac2` — la totalité du critère
- `req-004#ac3` — la totalité du critère
- `req-004#ac4` — la totalité du critère

1. **L'interruption à la première ou à la dernière entrée se rattrape à la relance** (`sty-006#c1`)
   **Étant donné** un journal de dix entrées dont aucune n'a de hash
   **Et** un service de signature qui échoue à la première demande, puis à la dixième lors d'une autre exécution
   **Quand** le calcul rétroactif est relancé avec un service de signature disponible après chaque échec
   **Alors** les dix entrées ont un hash de précédent, un hash d'entrée et une signature
   **Et** la vérification de la chaîne du journal ne signale aucune rupture

## Limites

- À ne pas modifier : les entrées déjà chaînées et signées, que le calcul ne recalcule pas.
- À ne pas modifier : le déclenchement du calcul, hors du périmètre de `req-004`.

## Références

- ftr-001 — Périmètre et Terminé quand 6
- adr-002 — le journal est chaîné et signé par le service de signature
- architecture#q11 — l'écriture concurrente pendant le calcul est hors de cette story
- sty-005 — le faux service de signature en échec est partagé
- `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogHashChainBackfillJob.java` — calcul rétroactif
- `bmad-ihm:backend/src/test/java/tech/bank/bmadihm/application/eventlog/EventLogHashChainBackfillJobTest.java` — tests du calcul rétroactif

## Questions ouvertes

- **q1** · 2026-10-20 · open · Qu'est-ce qui consigne le calcul rétroactif « comme terminé avec succès » (req-004#ac2) ? [observé] aujourd'hui seule une ligne de log le dit, et le test du calcul en reproduit la logique au lieu d'exécuter le calcul lui-même. Un test a besoin d'un signal observable : le comportement attendu est-il une erreur levée et aucune ligne de succès, ou une trace dans le journal ou la base ?
  - Posée par : exécution headless
  - Responsable : architecte
  - Bloquante : non

## Décisions

- **d1** · 2026-10-20 · Story abandonnée le 2026-10-20 : la feature ftr-001 est abandonnée, le produit est réorienté en agf-studio, une interface de lecture des vaults agf-method ; la chaîne de preuve de BMAD-IHM sort de la direction du produit.
  - Raison : Décision du product owner d'agf-studio, voir inbox/cadrage-agf-studio-2026-10-20.md, section 2, point 4.
  - Décidé par : coordinateur
- **d2** · 2026-10-20 · Passage au statut dropped confirmé : Une décision enregistre pourquoi le ticket est `dropped` (retiré de la feature, ne sera pas corrigé, doublon).
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
