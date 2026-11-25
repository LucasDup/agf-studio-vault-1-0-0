---
id: adr-013
type: adr
title: "Le vault dans git est la seule source des artefacts, écrite par les seuls skills d'agf-method de l'agent ; agf-studio ne tient aucun état d'artefact"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-11-01
decided_by: "product owner d'agf-studio (cadrage, décision 3) ; Architect"
review_before: null
---

# adr-013 · Le vault dans git est la seule source des artefacts, écrite par les seuls skills d'agf-method de l'agent ; agf-studio ne tient aucun état d'artefact

## Porte sur

all

## Empêche

Un état ou un support propre au produit (statut, approbation, rejet, demande, journal, copie) à tenir en accord avec l'artefact écrit dans git.

## Règle

- Le vault dans git est la seule source des artefacts. Un artefact, une entrée ou un statut n'y change que par les skills d'agf-method que l'agent exécute dans la conversation (le super agent qui résout un conflit de fusion, arbitré par l'utilisateur, `adr-024`, est l'agent de la conversation) ; le produit n'écrit lui-même aucun contenu d'artefact.
- agf-studio ne tient aucun état d'artefact : ni approbation, ni rejet, ni statut qui s'écarte de celui écrit dans l'artefact, ni revue de gouvernance, ni miroir de commentaire de commit, ni demande de modification (ni en base ni dans git).
- L'approbation d'un commit par l'utilisateur et le suivi de son push (`adr-024`) relèvent du cycle git de la conversation, pas d'un état d'artefact.
- Le produit ne tient pas de preuve à part : le back end ne calcule, pour tracer ou prouver un changement, ni chaîne de hash, ni signature, ni export forensique, et ne copie aucun artefact ni son historique vers un stockage S3 ou un autre stockage WORM ; la trace est celle de git, de l'historique et du journal des décisions de la méthode. Le code de signature, de chaînage, de revue, de rejet et de demande de modification de BMAD-IHM n'est pas repris.
- Le clone de lecture de l'espace, le contexte et les événements durables de la conversation (`adr-021`) ne sont pas des supports d'artefacts : le vault en reste la source.
- Le dépôt des fichiers joints, qui n'est pas un artefact, relève d'`adr-007` et d'`architecture#q44`, pas de cet ADR.

## Pourquoi

Le cadrage d'agf-studio a retiré la chaîne de preuve de BMAD-IHM (journal chaîné et archivé, validation à quatre yeux, demandes de modification) `[déclaré]` (Cadrage d'agf-studio, décision 3 ; Hors périmètre du PRD). Le produit montre le vault et fait écrire l'agent : un état ou une copie à côté de git divergerait de l'artefact, et git donne déjà la trace.
