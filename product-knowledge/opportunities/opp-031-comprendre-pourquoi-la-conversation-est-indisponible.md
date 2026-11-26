---
id: opp-031
type: opportunity
title: "Comprendre pourquoi la conversation est indisponible et comment l'activer"
status: new
horizon: null
template_version: 1
capabilities:
  - cap-super-agent
outcomes: []
---

# opp-031 · Comprendre pourquoi la conversation est indisponible et comment l'activer

## Besoin

Un product owner novice qui ouvre le panneau Conversation du profil local par défaut lit « La conversation n'est pas disponible sur ce serveur » et un bouton « Actualiser » qui n'y change rien : il ne sait pas si c'est une panne, un droit manquant ou un réglage à faire `[observé]`.
Il voudrait que l'écran dise pourquoi la conversation est éteinte, qui peut l'activer et ce qu'il faut pour cela, et qu'il ne lui propose pas une action sans effet `[hypothèse]`.
Aujourd'hui l'activation demande un réglage technique (`agf-studio.runtime=local-ephemeral`, un seul espace déclaré, Docker, un jeton Copilot), hors de portée d'un product owner `[observé]` ; la conversation est pourtant le cœur du produit, et sans elle la première expérience d'un nouvel utilisateur en est privée `[observé]`.
`req-029` demande déjà que le système dise dans la conversation que le super agent ne peut pas répondre `[document]` ; ce qui manque est la cause et le chemin pour la lever, dits à une personne non technique `[hypothèse]`.
La capability qui porte ce besoin est cap-super-agent `[hypothèse]`.
Deux points ne sont pas connus, à demander au product owner d'agf-studio (un type d'artefact `opportunity` ne porte pas de section de questions) :

- à qui l'écran s'adresse : le product owner seul, ou une équipe dont un tech lead active la conversation ;
- s'il faut rester dans le panneau pour l'activer ou seulement dire qui contacter.

Voir aussi : opp-019, opp-030.

## Demandes identifiées

- **2026-10-31** · Product owner novice, agf-studio · revue du premier usage de l'application réelle (`src-014`, § 4 et § 6.1) : « La conversation n'est pas disponible sur ce serveur », avec un bouton « Actualiser » sans effet ; proposition : « La conversation n'est pas activée sur ce poste. Demandez à votre tech lead. » `[document]`
