---
id: adr-044
type: adr
title: "Un clone du vault par espace, un worktree et une branche poussée dans GitLab par conversation, fusion par le bot sur « OK »"
status: superseded
template_version: 1
kind: decision
supersedes: adr-030
---

# adr-044 · Un clone du vault par espace, un worktree et une branche poussée dans GitLab par conversation, fusion par le bot sur « OK »

## Porte sur

cap-super-agent, cap-administration

## Empêche

Deux conversations qui écrivent dans le même dossier, une fusion concurrente sur la branche principale, ou le travail d'une conversation abandonnée perdu avec le volume.

## Règle

Chaque espace a un clone de son vault sur le volume ; chaque conversation travaille dans son propre worktree, sur une branche agf-studio/conv-<id> poussée dans GitLab à chaque écriture d'un agent, avec le jeton du vault ; au clic sur « OK », le bot fusionne la branche dans la branche principale, une fusion à la fois par espace, puis supprime la branche ; un conflit que l'agent ne résout pas bloque la fusion ; une branche abandonnée est supprimée à la fin de sa rétention (jrn-013#q1) ; les repositories de code ne sont jamais écrits, leur jeton est en lecture seule ; le volume n'est qu'un cache, recréé depuis GitLab.

## Pourquoi

Décisions du product owner d'agf-studio [déclaré] : prd#d30 (branche par conversation, fusion par le bot), cap-super-agent#d4 (relecture et « OK »), recommandation de pousser les branches confirmée le 2026-10-20. Remplace adr-030 : agf-studio écrit désormais dans le vault. Droit de fusion du jeton et ordre des fusions à prouver (architecture#q27).

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
