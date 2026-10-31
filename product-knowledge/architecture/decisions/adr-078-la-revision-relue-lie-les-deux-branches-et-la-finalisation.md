---
id: adr-078
type: adr
title: "La révision relue lie les deux branches et la finalisation durable du tour"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-078 · La révision relue lie les deux branches et la finalisation durable du tour

## Porte sur

ftr-011, req-084, req-085, agf-studio-back, agf-studio-front

## Empêche

Un OK portant sur un seul commit, un cumul périmé fusionné après attente, ou un redémarrage qui double un commit ou annonce une fusion avant sa publication.

## Règle

Le backend conserve le cycle d'adr-048 et adr-049. Sous verrou durable de conversation, la fin d'un tour suit : agent arrêté d'écrire ; message terminal masqué et chiffré ; inspection de tous les fichiers modifiés et contrôle des secrets ; commit backend si changement ; publication selon le profil ; persistance du résultat du tour, du SHA et de la génération de relecture ; événements changes puis end ; libération du verrou. Un tour de lecture n'a aucun faux commit. Erreur et interruption conservent messages partiels et fichiers écrits, avec résultat terminal durable ; un échec de finalisation ou de publication ne rend jamais la conversation prête à fusionner.

La finalisation est reprise par turnId : intention persistée avant Git, SHA parent attendu et marqueur de tour dans le commit permettent de retrouver un commit créé avant un arrêt, sans en produire un second. Les callbacks répétés ne recommencent pas l'opération. Le verrou MongoDB possède propriétaire, échéance et jeton de clôture ; une reprise arrête d'abord l'ancien conteneur et vérifie son arrêt avant toute nouvelle écriture. Un ancien propriétaire ne peut publier ni terminer le nouveau tour. Les phases durables permettent de reprendre publication et événements après un arrêt.

Review.revision reste opaque et lie exactement tête de conversation, tête principale incorporée et génération de finalisation. Le diff source cumulé compare cette base à cette tête ; le diff d'un tour compare son parent à son SHA immuable, uniquement pour un commit associé à un tour de la conversation. La liste réelle des fichiers, leurs anciens et nouveaux chemins, nature, indicateur binaire et patch source incluent frontmatter, créations, suppressions et renommages. `complete=false`, limite atteinte ou erreur ne signifie jamais « aucun changement ». Les segments historiques restent disponibles dans Review.changes ; ils ne sont pas convertis en patch.

POST merges garde `revision`, 202, Location et le suivi Merge/événement merge. Le backend persiste une opération unique par conversation et révision ; répéter la même demande retourne cette opération, même après redémarrage. Il prend le verrou de conversation et attend le verrou sérialisant les fusions de l'espace. Après attente, il recontrôle les deux têtes et la génération. Si main a avancé, il l'incorpore et contrôle le résultat selon adr-049, puis renouvelle la relecture et bloque l'ancienne opération (review-outdated, ou conflict/conflict-resolved), même sans conflit textuel. Seul un nouvel OK autorise ce nouveau cumul.

Le verrou couvre tour, finalisation et fusion ; aucun envoi ne s'intercale. L'intention de fusion, les SHA résultants et la phase de publication sont persistés. Une reprise compare les têtes attendues avant d'agir ; elle ne refusionne pas un résultat déjà intégré. `fusionnee` n'est publié qu'après réussite de la publication configurée ; un échec de push reste `bloquee` avec issue recoverable et phase explicite. Un refus certain applique le rollback local sûr de req-059 ; une réponse perdue impose de relire le remote avant de conclure, annuler ou réessayer. Une reprise ne réécrit jamais une tête avancée par une autre opération ; la sérialisation de l’espace demeure tant que l’issue est ambiguë. Un POST identique reprend la phase manquante avec les mêmes SHA et intention, sans créer une nouvelle intégration. Aucun nouveau OK sur une autre révision n'est accepté pendant cette récupération. Une publication locale seule n'est possible que sous les conditions déjà définies d'adr-072 avec ftr-004 ; elle n'est pas activée ici.

## Pourquoi

Conserver les routes et champs existants permet de compléter le prototype sans second moteur Git. Les deux têtes évitent un OK périmé même si le seul contenu de conversation n'a pas changé. Une opération durable coûte un état de reprise mais rend vérifiables les arrêts entre Git, MongoDB et le réseau, sans prétendre une transaction distribuée.

## Depuis

2026-10-29

## Décidé par

Architecte, choix courants délégués par le product owner
