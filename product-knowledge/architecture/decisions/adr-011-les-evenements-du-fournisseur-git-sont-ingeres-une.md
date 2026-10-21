---
id: adr-011
type: adr
title: "Les événements du fournisseur Git sont ingérés une seule fois, par webhook signé et par relève de secours"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-011 · Les événements du fournisseur Git sont ingérés une seule fois, par webhook signé et par relève de secours

## Porte sur

cap-journal-preuve, cap-administration

## Empêche

Un événement livré deux fois qui crée deux entrées du journal, ou un webhook accepté sans signature valide.

## Règle

Un webhook n'est accepté qu'avec une signature HMAC-SHA256 valide, sans session ; une relève toutes les 15 minutes rattrape les événements manqués par le même chemin ; une entrée du journal est identifiée par (source, source_event_id) et un doublon est ignoré.

## Pourquoi

Choix du 2026-05-10 [document] (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, D2.7 et D3.7) : webhook prioritaire pour tenir la synchronisation sous 30 secondes, relève de secours si le pare-feu sortant est strict. [observé] bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/webhook/GitWebhookController.java, bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/sync/GitPollingScheduler.java (toutes les 15 minutes) et la contrainte d'unicité de bmad-ihm:db/migration/V000000000012__create_event_log.sql.

## Depuis

2026-10-20

## Décidé par

exécution headless
