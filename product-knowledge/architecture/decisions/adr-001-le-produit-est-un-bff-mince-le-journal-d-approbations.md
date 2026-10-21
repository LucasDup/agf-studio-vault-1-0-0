---
id: adr-001
type: adr
title: "Le produit est un BFF mince : le journal d'approbations signé fait foi, Git reste la source des artefacts"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-001 · Le produit est un BFF mince : le journal d'approbations signé fait foi, Git reste la source des artefacts

## Porte sur

all

## Empêche

Un état de gouvernance (approbation, rejet) porté par le dépôt Git ou par une table modifiable, qui ferait diverger la décision de sa preuve.

## Règle

Toute décision de gouvernance est une entrée du journal d'approbations (table event_log) écrite par le seul EventLogWriter ; la projection artifact_index n'est qu'un cache de lecture et ne décide jamais ; aucun autre composant n'insère dans event_log.

## Pourquoi

Choix du 2026-05-10 [document] (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, Architecture Decision A, option 4). Écartés : un back lourd avec base métier riche (périmètre trop large pour un développeur seul), un BFF sans base (le journal ne survivrait pas à la suppression du dépôt, scénario d'acceptation réglementaire en échec), Git ou GitLab seuls (l'auditeur n'a pas de compte Git, concentration DORA article 28). Conséquence : schéma métier réduit à 5+1 entités. [observé] EventLogWriter est le seul INSERT dans event_log (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java) et artifact_index est décrit comme projection reconstructible (bmad-ihm:db/migration/V000000000012__create_event_log.sql).

## Depuis

2026-10-20

## Décidé par

exécution headless
