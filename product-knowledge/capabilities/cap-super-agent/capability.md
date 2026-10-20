---
id: cap-super-agent
type: capability
title: Discussion avec le super agent
status: active
template_version: 3
---

# cap-super-agent · Discussion avec le super agent

## Finalité

**Intention :** Un product owner ou un business analyst peut discuter avec le super agent à côté de l'artefact qu'il lit, pour interagir directement avec cet artefact.

## Utilisateurs servis

- **Product owner** et **business analyst** : discutent avec le super agent à côté d'un artefact `[déclaré]` (cadrage d'agf-studio, 2026-10-20).

## Frontière

**Inclut :**

- La discussion avec le super agent, affichée à côté de l'artefact lu.

**N'inclut pas :**

- Modifier un artefact depuis la discussion (voir `cap-super-agent#q1`).
- Le choix du runtime du super agent : il revient à l'Architect, qui le consigne en décision d'architecture (voir `prd#q10`).

## Contraintes

- La discussion est hors de la première feature (source : `prd#d7`).

## Provenance

- Cadrage d'agf-studio, product owner d'agf-studio, 2026-10-20 (`inbox/cadrage-agf-studio-2026-10-20.md`, transcription : « Idéalement, pouvoir discuter avec le super agent sur le côté, pour interagir directement avec ces artefacts » ; décision 7) `[déclaré]`

## Questions ouvertes

- **q1** · 2026-10-20 · open · La discussion avec le super agent peut-elle modifier un artefact, ou seulement l'expliquer et y répondre ? Le cadrage dit « interagir directement avec ces artefacts » [déclaré] ; le PRD écrit que les agents agiront plus tard par le super agent depuis le produit [déclaré], alors qu'agf-studio est une vue en lecture [document] : le périmètre exact de l'interaction reste à fixer.
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : non

## Décisions

- **d1** · 2026-10-20 · Passage au statut active confirmé : la capability passe de `draft` à `active` une fois que l'analyste a approuvé le squelette de capability ; `agf-onboarding` crée la capability directement `active`, après l'approbation de toute la liste par l'analyste (D71). ; L'identifiant est `cap-<nom-descriptif>` (ASCII en minuscules, mot français), unique et identique au nom du dossier ; `cap-nfr` est réservé aux non-functional requirements du produit entier. ; Le squelette de capability énonce une intention et au moins une ligne d'inclusion ou d'exclusion ; le signal de succès et les utilisateurs servis sont facultatifs.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
