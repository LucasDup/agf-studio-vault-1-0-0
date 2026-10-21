---
id: adr-002
type: adr
title: "Le journal est chaîné par hash SHA-256 et signé en ECDSA P-384 par Vault Transit"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-002 · Le journal est chaîné par hash SHA-256 et signé en ECDSA P-384 par Vault Transit

## Porte sur

cap-journal-preuve, cap-audit

## Empêche

Un journal dont l'intégrité ne se vérifie qu'avec le produit, ou une clé de signature présente dans l'application.

## Règle

Chaque entrée de event_log porte prev_hash, entry_hash (SHA-256 du hash du payload, du hash précédent, de l'horodatage UTC, de la source, du type et du projet) et une signature ECDSA P-384 calculée par Vault Transit ; la clé privée ne quitte jamais Vault, la clé publique voyage avec l'export forensique ; le journal est en ajout seul, écrit par un rôle Postgres limité à INSERT et SELECT.

## Pourquoi

Choix du 2026-05-10 [document] (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, D1.3 et D2.8) : chaîne linéaire (arbre de Merkle différé), signature par Vault pour que la clé privée reste hors de l'application, courbe P-384 pour des signatures courtes vérifiables avec OpenSSL, afin de tenir le scénario d'acceptation sur la vérification hors système. [observé] chaîne dans bmad-ihm:backend/src/main/java/tech/bank/bmadihm/infrastructure/crypto/HashChainBuilder.java, signature dans bmad-ihm:backend/src/main/java/tech/bank/bmadihm/infrastructure/crypto/VaultTransitSigner.java, rôle limité dans bmad-ihm:db/migration/V000000000019__restrict_event_log_writer_role.sql (le planning ne prévoit pas ce rôle, la migration le justifie par une décision du sponsor sans date). La contrainte d'entreprise ck:7-securite#7-2-cryptographie@6e987c9 recommande ECDSA P-384.

## Depuis

2026-10-20

## Décidé par

exécution headless
