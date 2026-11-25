---
id: req-056
type: requirement
title: Faire tourner le super agent par le harnais réutilisé, agents et skills d'agf-method chargés
status: active
template_version: 1
kind: non-functional
provenance: null
slice: null
opportunities: []
features:
  - ftr-002
replaces: null
adrs:
  - adr-024
  - adr-020
  - adr-014
---

# req-056 · Faire tourner le super agent par le harnais réutilisé, agents et skills d'agf-method chargés

## Requirement

Le système doit faire tourner chaque conversation avec le harnais d'agents existant retenu par l'architecture (le Copilot SDK et son CLI, `adr-024`), dans un conteneur de session piloté par le back end, en chargeant les agents et les skills d'agf-method tels qu'installés dans le vault de l'espace, sans harnais propre à agf-studio (`prd#d13`).
Si le harnais ne peut pas ouvrir une session (politique de l'organisation, modèle refusé, CLI absent), alors le système doit le dire dans la conversation en nommant la cause, et laisser l'artefact lisible (`req-029#ac3`).

## Catégorie

conformité

## Seuil

Sur un environnement de recette, pour une conversation ouverte dans agf-studio : (1) la session est un Copilot CLI lancé dans un conteneur de session, piloté par le SDK Java du back end ; (2) le super agent chargé est celui du vault (`agf-method/.github/agents/`), étendu par la configuration de l'espace (`adr-020`) ; (3) une demande d'écriture d'artefact exécute le skill d'agf-method correspondant, dont ses commandes `uv run agf-method/scripts/…`, sans qu'une personne approuve chaque appel d'outil ; (4) aucun fichier du vault n'est écrit par le code d'agf-studio lui-même (`adr-007`). Les quatre points sont tenus, ou l'exigence échoue ; les points de `architecture#q30` (politiques de l'organisation GitHub, conditions d'utilisation) se prouvent au même moment.

## Vérification

Spike avant toute story de la feature, puis test automatisé en recette : une conversation ouverte sur le vault de test demande une opportunity ; le test vérifie le processus CLI dans le conteneur, l'agent chargé, l'appel du skill `agf-opportunity` et le fichier `opp-<nnn>` écrit dans le worktree de la conversation par ce skill ; le développeur produit le rapport, et le résultat du spike est consigné en décision de la feature.

## Décisions

- **d1** · 2026-10-31 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par product owner
  - Décidé par : product owner
- **d2** · 2026-11-01 · Correction de référence : adr-024 est maintenue, règle regroupée (conteneur de session), adr-020 est maintenue, règle regroupée (super agent de la session) et adr-007 est maintenue, règle regroupée (seuls les skills d'agf-method écrivent un artefact). Aucun comportement, critère ni statut ne change.
  - Raison : Consolidation des ADR autorisée par architecture#d65 ; correction de référence vivante uniquement (mission 73-B).
  - Décidé par : Architect (mandat du product owner)
