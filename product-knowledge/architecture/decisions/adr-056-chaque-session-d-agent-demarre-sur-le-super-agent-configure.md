---
id: adr-056
type: adr
title: "Chaque session d'agent démarre sur le super agent, configuré par l'espace pour prendre la voix des autres agents et exécuter leurs skills"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-056 · Chaque session d'agent démarre sur le super agent, configuré par l'espace pour prendre la voix des autres agents et exécuter leurs skills

## Porte sur

cap-super-agent, cap-administration

## Empêche

Un sélecteur d'agent dans agf-studio, ou un redémarrage de session pour changer d'agent, qui ferait perdre le contexte de la conversation.

## Règle

La session Copilot d'une conversation est ouverte avec le seul agent super agent ; la configuration d'agf-method de l'espace (custom/) étend le Supervisor pour qu'il adopte la voix et les principes de l'agent concerné (PM, Business Analyst, Architect, UX Designer) et exécute ses skills au lieu d'orienter l'utilisateur ; le message affiche la voix prise ; l'écart avec le Supervisor de la méthode, qui n'écrit aucun artefact, est remonté à agf-method en feedback, et la personnalisation est remplacée par la version de la méthode qui le permettra.

## Pourquoi

prd#d34, décision du product owner d'agf-studio [déclaré] (2026-10-20) ; agf-method/help/agents.md : le Supervisor oriente et n'écrit pas ; agf-customize permet d'étendre un agent dans custom/ [document] (agf-method/help/customization.md). Risque : un seul agent cumule les principes de quatre rôles ; à mesurer sur le taux de bonnes réponses (garde-fou de kpi-001).

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
