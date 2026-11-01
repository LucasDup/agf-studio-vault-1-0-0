---
id: adr-085
type: adr
title: "La fin d’un tour, l’approbation d’un commit et la fusion d’une conversation sont des opérations durables, reprises par identifiant, sous un verrou de conversation et un verrou d’espace tenus par le back end"
status: accepted
template_version: 1
kind: decision
supersedes: null
---

# adr-085 · La fin d’un tour, l’approbation d’un commit et la fusion d’une conversation sont des opérations durables, reprises par identifiant, sous un verrou de conversation et un verrou d’espace tenus par le back end

## Porte sur

cap-super-agent, ftr-002, ftr-011, req-084, req-085, agf-studio-back ; profil partagé, et profil local dès que l'auxiliaire git y est livré (adr-083)

## Empêche

Un redémarrage du back end qui double un commit, refusionne un résultat déjà intégré ou annonce une fusion avant sa publication ; deux opérations du back end, ou deux pods, qui écrivent en même temps sur une conversation ; un verrou d'espace qui expire au milieu d'une fusion, ou qui attend un utilisateur absent ; un état de conversation qui ne vit que dans un pod ; deux écrivains d'un même verrou.

## Règle

**L'agrégat conversation** (MongoDB, adr-097 ; en mémoire du processus tant que dure l'exception adr-081) a pour seul écrivain le service de conversation du back end (adr-097) et porte : le nom de sa branche, la génération de son pod, le SHA du dernier push prouvé, chaque approbation (`reviewId`, `requestId`, SHA, état `approved`, `pending-push`, `pushed` ou `perdue`), l'opération de fusion en cours (`requestId`, têtes attendues, phase, dont `attente-utilisateur` avec la tête de `main` vue, SHA résultants, table ancien SHA → nouveau SHA) et le résultat de chaque tour (adr-100). La fin d'un tour ne committe rien (adr-084) ; elle persiste le message terminal masqué et chiffré (adr-098), les événements et le résultat du tour, puis libère le verrou de conversation. Un tour de lecture n'a aucun faux commit ; une erreur ou une interruption conserve les messages partiels et les fichiers écrits, avec un résultat terminal durable.

**Deux verrous, tenus par le back end, écrits par le seul service de conversation.** Le **verrou de conversation** (propriétaire, échéance, jeton de clôture croissant, dans l'agrégat) couvre un tour, une approbation, un rebase et une résolution ; aucun envoi ne s'intercale. Le **verrou d'espace**, dans une collection `space-locks` à part (un document par espace : propriétaire, échéance, jeton de clôture croissant), sérialise les étapes machine des séquences « OK » de l'espace (adr-084) ; le back end le tient sur ces étapes seulement, le renouvelle par battement avant son échéance, le relâche avant toute attente de l'utilisateur, et une durée maximale par étape fait passer l'opération `bloquee` au lieu de la laisser tenir le verrou. Un verrou dont l'échéance est passée n'est repris qu'après **clôture de l'ancien propriétaire** : le back end incrémente la génération dans l'agrégat et envoie à l'auxiliaire git l'ordre signé `fence(génération)`, qui n'accepte qu'une génération plus grande que la sienne, remet à zéro la numérotation des ordres pour cette génération et fait refuser tout ordre antérieur sans redémarrer le pod ; au démarrage, le back end clôt ainsi chaque pod vivant avant tout autre ordre (adr-083) ; si l'auxiliaire ne répond pas, le pod est supprimé selon adr-083 (travail non approuvé poussé sur la branche `wip` quand c'est encore possible, sinon `perdue`). Un ancien propriétaire ne peut ni approuver ni fusionner.

**Idempotence et reprise.** Toute approbation et toute fusion persistent leur intention et leur phase avant d'ordonner git ; la même requête avec le même `requestId` et le même contenu retourne la même opération et les mêmes SHA, même après redémarrage, sans second commit ni seconde fusion ; même `requestId` avec un autre contenu : `request-conflict`. Une reprise après arrêt compare les têtes attendues à l'état réel du remote avant d'agir, reprend la phase manquante et ne refusionne jamais un résultat déjà intégré. Une fusion n'est publiée (`fusionnee`) qu'après la preuve que le remote porte le résultat et l'avance du clone de lecture ; un push rejeté reste `bloquee` avec sa phase et sa cause ; une réponse perdue reste `unknown` jusqu'à la relecture du remote, et aucune autre fusion de l'espace ne démarre pendant ce temps. La révision d'une relecture reste opaque et lie exactement la tête de branche, la tête de `main` incorporée et la génération ; la relecture après fusion pointe les nouveaux SHA.

**Sur le poste**, jusqu'à l'ADR qui portera l'auxiliaire sur Docker, la version locale continue de suivre la règle d'un ADR antérieur telle qu'écrite, dans la mesure où adr-081 ne la diffère pas ; cet écart est tenu dans l'architecture.

## Pourquoi

un ADR antérieur écrivait la durabilité autour du commit par tour et du « OK »-fusion d'adr-084 ; adr-084 change ce cycle (commit à l'approbation, push à chaque commit, rebase et avance rapide, résolution arbitrée), et les revues indépendantes du 2026-10-31 ont montré qu'un verrou d'espace à échéance fixe laissait une fenêtre entre le contrôle et le push de `main`, qu'un verrou tenu pendant une attente humaine gelait l'espace, qu'un second pod pouvait écraser le premier, et qu'une génération incrémentée dans la base ne clôt l'ancien propriétaire que si l'auxiliaire l'apprend. Cette décision reprend d'un ADR antérieur ce qui tient encore (intention persistée avant git, reprise par identifiant, deux têtes dans la révision, publication prouvée) et le réaligne : un seul écrivain nommé, le verrou d'espace rangé à part, tenu sur les étapes machine seulement, la clôture par `fence`, et l'état durable d'une conversation entièrement dans l'agrégat et dans GitLab. Une opération durable coûte un état de reprise ; elle rend vérifiables les arrêts entre git, MongoDB et le réseau sans prétendre à une transaction distribuée.

Écartés : un verrou tenu par l'auxiliaire git, qui meurt avec son pod ; un seul verrou pour la conversation et l'espace, qui bloquerait les tours des autres conversations pendant une fusion ; le verrou d'espace dans l'agrégat espace, qui lui donnerait deux écrivains.

## Depuis

2026-10-31

## Décidé par

Architect, sur les choix du product owner d'agf-studio du 2026-10-31
