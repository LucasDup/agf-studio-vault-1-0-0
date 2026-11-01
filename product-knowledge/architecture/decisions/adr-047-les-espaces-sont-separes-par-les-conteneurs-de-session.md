---
id: adr-047
type: adr
title: "Les espaces sont séparés par les conteneurs de session ; un seul trigramme sur le serveur au MVP"
status: superseded
template_version: 1
kind: decision
supersedes: adr-045
---

# adr-047 · Les espaces sont séparés par les conteneurs de session ; un seul trigramme sur le serveur au MVP

## Porte sur

all

## Empêche

Un agent d'un trigramme qui atteint le vault, le code ou les jetons d'un autre trigramme.

## Règle

Un conteneur de session ne voit que le worktree de sa conversation (adr-046) : aucun volume partagé entre espaces n'y est monté ; les clones des espaces restent sur le volume du back end, que seul le back end lit et écrit ; au MVP, le serveur ne porte qu'un espace, celui d'agf-studio (prd#d16). Le volume du back end est un volume EBS, attaché à un seul nœud et à une seule zone de disponibilité ; plusieurs exemplaires du back end demanderaient un volume partagé (EFS).

## Pourquoi

Revue de l'architecture du 2026-10-20 : adr-045 attribuait à tort au Copilot SDK un confinement par dossier qu'il ne fournit pas, et un volume EBS se limite à un nœud et à une zone, pas à un pod [document] (documentation AWS EBS, mode ReadWriteOnce). Principe du moindre privilège [document] (ck:7-securite#7-1-architecture-reseau/principe-du-moindre-privilege@49c6674). Remplace adr-045.

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
