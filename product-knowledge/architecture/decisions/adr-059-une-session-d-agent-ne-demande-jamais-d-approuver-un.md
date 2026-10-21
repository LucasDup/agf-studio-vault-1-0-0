---
id: adr-059
type: adr
title: "Une session d'agent ne demande jamais d'approuver un outil : la liste d'autorisations de la méthode, étendue par le spike, et l'isolation du conteneur comme filet"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-059 · Une session d'agent ne demande jamais d'approuver un outil : la liste d'autorisations de la méthode, étendue par le spike, et l'isolation du conteneur comme filet

## Porte sur

cap-super-agent, cap-nfr

## Empêche

Une session d'agent bloquée sur une demande d'approbation d'outil qu'aucun écran d'agf-studio ne porte, ou un Copilot CLI lancé avec tous les outils autorisés en comptant sur la seule isolation.

## Règle

Le Copilot CLI d'une session démarre avec la liste d'autorisations que la méthode conseille (shell(uv:*) et write, agf-method/help/copilot.md), étendue des seuls outils que le spike spk-001 observe appelés par les skills de la méthode, listés dans cet ADR quand le spike est fait ; la session ne demande jamais à l'utilisateur d'approuver un outil, aucun écran d'agf-studio ne portant cette approbation ; l'isolation du conteneur de session (req-031, adr-046) est le filet de sécurité, pas la politique ; --allow-all-tools et --allow-all sont exclus.

## Pourquoi

[déclaré] (product owner d'agf-studio, 2026-10-21) : réponse à ftr-002#q4, qui opposait la liste conseillée par la méthode à l'autorisation de tout sous l'isolation du conteneur. La liste de la méthode est [document] (agf-method/help/copilot.md, section « Copilot CLI : éviter une validation par commande ») ; elle précise que shell(uv:*) laisse uv lancer n'importe quel script Python, risque que l'isolation du conteneur borne (req-031, adr-046). Écarté : tout autoriser (--allow-all-tools), qui ne laisse aucune règle d'interdiction à une session dont le shell est ouvert ; demander l'approbation à l'utilisateur, impossible sans écran. Les outils ajoutés par le spike sont [hypothèse] tant que spk-001 n'est pas fait. À revoir avant le 2026-11-20, après le spike (le script n'accepte une date de revue que pour une exception).

## Depuis

2026-10-21

## Décidé par

coordinateur (délégation du product owner, 2026-10-21)
