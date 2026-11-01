---
id: adr-077
type: adr
title: "Le contexte et les événements de chaque tour sont durables et versionnés"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-077 · Le contexte et les événements de chaque tour sont durables et versionnés

## Porte sur

ftr-011, req-078, req-079, req-080, req-081, agf-studio-back, agf-studio-front

## Empêche

Un message envoyé sur B avec le brouillon de A, une reprise qui double les messages, ou un lien vers un artefact créé par l'agent qui cherche seulement sur la branche principale.

## Règle

La conversation garde son `artifact` initial et expose séparément `context {artifact, version}` ; null signifie « Espace entier ». Le changement explicite est un compare-and-set sur la version, seulement hors tour, finalisation ou fusion. L'envoi vérifie atomiquement la version et prend le verrou du tour. Le client de ftr-011 fournit toujours cette version ; les anciens clients qui l'omettent prennent le contexte courant atomiquement. Le contexte accepté devient un instantané immuable du tour et est transmis au SDK à chaque envoi, pas seulement à la création de session.

Les brouillons restent en mémoire, indexés par espace, conversation et clé de contexte (null compris). Un changement avec brouillon non vide demande confirmation ; Annuler ne change ni contexte ni texte ; Confirmer attend le succès du serveur avant de sélectionner B. Revenir à A retrouve son texte. Aucun changement de contexte ne supprime le cumul Git. Le masquage conserve service de flux, position et brouillon ; rechargement et reconnexion ne restaurent pas les brouillons.

L'agrégat conversation MongoDB d'adr-038 persiste les identifiants stables de messages, tours et événements, le contexte de chaque tour et un curseur croissant propre à la conversation. Le masque précède chiffrement et persistance des textes et charges utiles des événements (adr-051), puis leur publication. Le détail fournit les messages et un curseur de snapshot atomique ; Last-Event-ID rejoue strictement après ce curseur. Le client déduplique par ID, reconstruit les messages par messageId, puis reprend le flux. Un curseur inconnu ou hors rétention produit une erreur explicite demandant un nouveau snapshot, jamais un trou silencieux. La rétention des événements suit celle de la conversation ; aucune durée nouvelle n'est inventée. La limite de taille de l'agrégat est vérifiée avant admission d'un tour, avec erreur explicite ; pas de migration implicite hors adr-038.

Seuls les liens Markdown explicites `[libellé](agf:clé#qN)` (fragment dN également admis, fragment facultatif) deviennent références. Le backend valide clé canonique par les définitions installées et entrée par les entrées réellement présentes, historiques comprises ; il expose référence résolue ou indisponible. Mentions textuelles, chemins et URL arbitraires ne deviennent pas références. Au clic, une route de lecture limitée à la conversation retourne l'artefact du worktree avec identité de source et cibles d'entrées ; elle revalide la cible. Les chemins ne sont jamais fournis par le client. Le même onglet canonique est réutilisé en affichant clairement sa source conversation ; revenir à une ouverture depuis l'arbre recharge la source principale. Une entrée qN dans une liste est une cible réelle, sans dépendre d'un titre Markdown. L'ouverture ne change pas le contexte de l'agent.

## Pourquoi

Le prototype e76f2c4 a un store en mémoire et une instruction de contexte initiale ; ce n'est pas une preuve de persistance ou de changement de contexte. Réutiliser son moteur de session tout en ajoutant ces invariants évite un second moteur. Les identifiants durables permettent reprise et déduplication sans horloge locale ; une version protège les autres fenêtres. Les anciens champs et opérations restent compatibles.

## Depuis

2026-10-29

## Décidé par

Architecte, choix courants délégués par le product owner
