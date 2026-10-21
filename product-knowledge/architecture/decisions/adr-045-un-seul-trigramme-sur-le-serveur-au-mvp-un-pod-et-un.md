---
id: adr-045
type: adr
title: "Un seul trigramme sur le serveur au MVP ; un pod et un volume par espace avant le deuxième trigramme"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-045 · Un seul trigramme sur le serveur au MVP ; un pod et un volume par espace avant le deuxième trigramme

## Porte sur

all

## Empêche

Un agent d'un trigramme qui lit le vault, le code ou les jetons d'un autre trigramme sur le volume ou dans le pod partagés.

## Règle

Au MVP, le serveur ne porte qu'un espace, celui d'agf-studio (prd#d16) ; chaque session d'agent reçoit le seul worktree de sa conversation comme dossier de travail, et les règles de permission du Copilot SDK refusent tout accès hors de ce dossier ; aucun deuxième trigramme n'est ouvert sur le serveur avant que chaque espace ait son propre pod d'agents, avec son propre volume et ses seuls jetons, le back end principal n'orchestrant que les sessions.

## Pourquoi

Les agents ont des outils de fichiers et de commandes, et tous les processus Copilot CLI d'un même pod partagent l'utilisateur système : un dossier par espace ne sépare pas les trigrammes. Principe du moindre privilège de l'entreprise [document] (ck:7-securite#7-1-architecture-reseau/principe-du-moindre-privilege@49c6674). Séparation en deux temps confirmée par le product owner d'agf-studio [déclaré] (2026-10-20). Écarté : un pod par conversation, trop lourd pour le gain.

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
