---
id: adr-054
type: adr
title: "Les journaux d'agf-method d'une session d'agent sont copiés tels quels dans MongoDB à la fin de la conversation"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-054 · Les journaux d'agf-method d'une session d'agent sont copiés tels quels dans MongoDB à la fin de la conversation

## Porte sur

cap-mesure-usage, cap-super-agent

## Empêche

La perte, avec le conteneur de session, des journaux d'usage, de feedback et de snapshot que les hooks d'agf-method écrivent dans agf-method/logs/, gitignoré.

## Règle

À la fin d'une conversation, avant de détruire le conteneur (adr-046), le back end lit agf-method/logs/ du worktree et écrit chaque fichier tel quel dans une collection MongoDB d'agrégat « journal de session » (trigramme, date, nom du fichier, contenu), sans le lire ni le transformer ; cette collection n'est pas chiffrée au-delà du chiffrement de la base, agf-method n'y écrivant jamais le texte de l'utilisateur (agf-method/help/privacy.md) ; les responsables de la méthode l'exportent eux-mêmes. UsageEventPort n'est pas concerné.

## Pourquoi

Revue du MVP par le coordinateur : la boucle de feedback de la méthode mourrait avec le conteneur. Choix du product owner d'agf-studio [déclaré] (2026-10-20) : « on peut être paresseux et stocker dans MongoDB pour commencer, pas idéal mais le plus rapide ». Alternative notée : un puits distant fourni par agf-method, feedback donné.

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
