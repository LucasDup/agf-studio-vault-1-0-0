---
id: adr-003
type: adr
title: "Chaque entrée signée est copiée dans un stockage WORM S3 Object Lock derrière un port"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-003 · Chaque entrée signée est copiée dans un stockage WORM S3 Object Lock derrière un port

## Porte sur

cap-journal-preuve, cap-nfr

## Empêche

Une preuve qui disparaît avec la base de données, ou des appels S3 dispersés dans l'application.

## Règle

Après le commit en base, l'entrée signée est copiée dans un bucket S3 Object Lock en mode GOVERNANCE, rétention de 10 ans (3653 jours), chiffrement KMS, par l'adapter derrière WormWriterPort ; la référence est insérée dans event_log_worm_ref ; aucun autre composant n'appelle S3.

## Pourquoi

Choix du 2026-05-10 [document] (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, D1.1 et D1.2) : le plus crédible devant un auditeur, alternative sur site (filer WORM) écartée pour son coût d'investissement ; le port permet de remplacer l'adapter. [observé] bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/worm/S3ObjectLockWormWriterAdapter.java ; la référence est dans une table à part et non dans event_log.worm_ref comme prévu, parce que le rôle d'écriture du journal ne peut pas faire d'UPDATE (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java).

## Depuis

2026-10-20

## Décidé par

exécution headless
