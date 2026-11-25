---
id: adr-021
type: adr
title: "Une conversation est une suite d'événements durables, poussée au front en SSE et rejouée après le dernier reçu ; son contexte est versionné et figé par tour"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-11-01
decided_by: "Architect, avec le product owner d'agf-studio"
review_before: null
---

# adr-021 · Une conversation est une suite d'événements durables, poussée au front en SSE et rejouée après le dernier reçu ; son contexte est versionné et figé par tour

## Porte sur

cap-super-agent, ftr-011, req-078, req-079, req-080, req-081, agf-studio-back, agf-studio-front

## Empêche

Une réponse affichée en fin de tour, un second transport (WebSocket), une reprise qui double ou perd des messages, un envoi avec le contexte d'une autre fenêtre.

## Règle

**Flux.** La réponse de l'agent arrive en `text/event-stream` sur la route `conversation-stream` ; le reste de l'API reste en requête-réponse. Le flux se reprend à partir du dernier événement reçu (`Last-Event-ID`). Le commentaire de maintien de connexion n'a pas d'identifiant et n'avance jamais le curseur.

**Événements durables.** L'agrégat conversation (adr-018) persiste les identifiants stables des messages, tours et événements, le contexte de chaque tour et un curseur croissant propre à la conversation. Le masque précède chiffrement, persistance et publication des textes et charges utiles (adr-019). La lecture d'une conversation fournit ses messages et un curseur de snapshot atomique ; la reprise rejoue strictement après lui. Le client déduplique par identifiant. Un curseur inconnu, étranger ou hors rétention produit une erreur explicite demandant un nouveau snapshot, jamais un trou silencieux. La rétention suit celle de la conversation ; la taille de l'agrégat est vérifiée avant l'admission d'un tour, avec erreur. Sous le profil local (exception adr-009), il n'y a ni persistance ni chiffrement en base : les mêmes invariants valent pour la vie du processus.

**Contexte.** La conversation expose `context {artifact, version}` (null : « Espace entier »), séparé de son `artifact` initial. Le changement est un compare-and-set sur la version, hors tour, finalisation ou fusion. L'envoi vérifie atomiquement la version et prend le verrou de conversation (adr-024) ; le client de ftr-011 fournit toujours la version, les anciens clients qui l'omettent prennent le contexte courant. Le contexte accepté devient l'instantané immuable du tour, transmis au SDK à chaque envoi. Changer de contexte ne supprime pas le cumul Git.

**Références.** Seuls les liens Markdown explicites `[libellé](agf:clé#qN)` (`#dN` admis, fragment facultatif) deviennent des références. Le back end valide la clé par les définitions installées et l'entrée par les entrées présentes, historiques comprises, et expose une référence résolue ou indisponible ; mentions, chemins et URL n'en sont pas. Au clic, une route limitée à la conversation lit l'artefact dans l'état de travail de la conversation (sa branche, adr-024), y compris un artefact créé par l'agent, et revalide la cible ; le client ne fournit jamais de chemin. L'ouverture d'une référence ne change pas le contexte de l'agent.

## Pourquoi

req-039 demande la réponse au fil de l'eau ; SSE suffit au flux descendant et passe les proxys HTTP de l'entreprise sans règle nouvelle `[hypothèse]`, d'où WebSocket écarté. Des identifiants durables donnent reprise et déduplication sans horloge locale ; la version protège les autres fenêtres.
