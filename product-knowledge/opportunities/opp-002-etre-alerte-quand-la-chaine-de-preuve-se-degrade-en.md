---
id: opp-002
type: opportunity
title: "Être alerté quand la chaîne de preuve se dégrade en silence"
status: dropped
template_version: 2
capabilities:
  - cap-journal-preuve
  - cap-audit
  - cap-nfr
kpis: []
---

# opp-002 · Être alerté quand la chaîne de preuve se dégrade en silence

## Besoin

Plusieurs choix délibérés du produit laissent la chaîne de preuve continuer quand une écriture annexe échoue (WORM, snapshot, journal du système, entrée d'export), parce qu'un échec de traçabilité ne doit pas bloquer une Approbation.
La détection de ces échecs repose sur des alertes que personne n'a encore construites : requêtes de rapprochement, surveillance du partitionnement, visibilité pour l'Auditeur.
L'équipe de développement et l'exploitation veulent savoir qu'une entrée manque avant qu'un Auditeur ne la cherche [hypothèse].

## Demandes

- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.1 : « Aucune surveillance/alerting sur la santé du partitionnement `pg_partman` » ; avec `premake = 12`, un défaut de maintenance cause un échec d'INSERT sur `event_log` « environ 12 mois » plus tard. À instruire avec l'équipe infra/observabilité. [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.2 : pas de nouvelle tentative sur échec WORM transitoire ; « la détection repose entièrement sur une requête d'alerting (`event_log LEFT JOIN event_log_worm_ref ... WHERE worm_ref IS NULL`) qui n'est elle-même pas encore implémentée (job planifié, alerte PagerDuty) ». [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.3 : une capture de snapshot ratée « est journalisée dans `system_log` mais ne produit aucune entrée dans `event_log`/l'UI d'audit trail » ; « à réévaluer si les auditeurs ont besoin de visibilité sur ces échecs ». [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, transverse : « Pas de job d'alerting automatisé pour les jointures `LEFT JOIN ... IS NULL` (event_log/WORM, snapshot/WORM) », jamais implémenté (ni scheduler, ni règle PagerDuty). [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.6 : l'échec de l'écriture de l'événement d'export dans `event_log` est avalé (fail-open) : « l'entrée […] pour l'export peut être silencieusement absente sans que l'API échoue ». [document]
- **2026-09-23** · Revue de code (développement), BMAD-IHM · revue de code, Story 5.2 : une exception de `systemLogWriter.log()` peut se propager après un effacement RGPD déjà validé ; la fiabilité des écritures dans `system_log` relève « d'une décision architecturale plus large » (retry, alerting). [document]

## Disposition

Abandonnée le 2026-10-20 : le produit est réorienté en agf-studio, une interface de lecture des vaults agf-method ; la demande relevait de la gouvernance de BMAD-IHM, qui n'est plus la direction du produit (inbox/cadrage-agf-studio-2026-10-20.md, section 2).

## Décisions

- **d1** · 2026-10-20 · Passage au statut dropped confirmé : La section Disposition donne la raison.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
