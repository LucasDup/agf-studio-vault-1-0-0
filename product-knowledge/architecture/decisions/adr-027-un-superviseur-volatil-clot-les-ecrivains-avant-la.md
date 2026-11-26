---
id: adr-027
type: adr
title: "Un superviseur volatil clôt les écrivains avant la reprise native du fournisseur"
status: accepted
template_version: 1
kind: exception
supersedes: null
accepted_on: 2026-11-02
decided_by: "Architecte, sur mandat d'implémentation bornée du product owner ; revue indépendante avant acceptation."
review_before: 2026-11-15
---

# adr-027 · Un superviseur volatil clôt les écrivains avant la reprise native du fournisseur

## Porte sur

req-088, req-032, sty-107 ; continuation normale de ftr-015 après revue, avec ou sans approbation, dans le seul profil local Docker d'adr-025. ftr-011 est consommateur du même parcours. La reprise après panne de sty-103 reste distincte. Cette décision ne décrit ni n'autorise un transport de bootstrap Kubernetes, un droit pods/attach ou une extension de NetworkPolicy EKS.

## Empêche

Une reprise qui oublie le contexte fournisseur, réveille un ancien écrivain ou confond l'accès au réseau du pod avec une autorisation de reprendre les écritures.

## Règle

Le conteneur du CLI garde un superviseur immuable PID1 non root, toutes capacités retirées, sans élévation de privilège et racine en lecture seule. Avant tout descendant, il rend sa mémoire non lisible par les autres processus (`PR_SET_DUMPABLE(0)`, valeur relue et exigée). Interpréteur isolé, imports immuables, répertoire fixe, aucun descripteur de contrôle ni environnement du parent transmis aux outils. Aucune autorité n'est déduite du même utilisateur système ou du réseau partagé.

Le back end génère une clé technique de contrôle indépendante de 32 octets, remise au seul superviseur par l'entrée standard initiale. Elle reste seulement en mémoire du back end et du superviseur ; jamais dans les arguments, fichiers, volumes, variables des processus CLI/outils ou journaux. **Le secret HMAC du pod d'adr-024 reste exclusivement dans l'auxiliaire git et le back end ; il n'entre jamais dans le conteneur du CLI.** Perdre la clé technique exige l'arrêt du conteneur possédé ; aucune adoption avec une nouvelle clé ni preuve non signée.

Le contrôle interne local n'offre que démarrer ou arrêter le CLI fixe, sur un port du réseau privé de la conversation jamais publié à l'hôte. Requête et réponse authentifient leurs octets exacts par HMAC-SHA256 avec domaines distincts, conversation, génération, incarnation aléatoire, numéro monotone, opération et empreinte de requête. Corps bornés à 4 Kio, échéance absolue d'une seconde pour lire en-têtes et corps même envoyés au compte-gouttes, aucune commande arbitraire. Le back end attend au plus huit secondes par ordre, acquisition du contrôle et réponse comprises, puis déclenche indépendamment l'arrêt terminal possédé ; aucun reçu absent ou douteux n'autorise la revue. Même requête rejouée : même reçu sans nouveau démarrage ; contenu différent ou numéro périmé : refus. Aucun ordre par signal, fichier modifiable, `docker exec` ou nouvel `attach`.

Avant toute revue, le superviseur tue tous les autres processus de son espace de PID, y compris descendants détachés, puis les récolte et vérifie leur absence. Le délai total est de trois secondes ; échec, interruption ou preuve manquante interdisent revue et redémarrage et imposent l'arrêt terminal du conteneur. Ni gel/dégel ni arrêt du seul groupe de processus ne valent preuve. La révocation de session et l'arrêt terminal gardent la priorité sur tout démarrage tardif.

Toute reprise après expiration ou révocation d'un propriétaire, ou modification de génération, rend définitivement le superviseur courant inutilisable : le back end arrête et confirme l'arrêt terminal du conteneur CLI avant reprise du verrou, revue ou admission du nouveau propriétaire. La réacquisition normale après libération ordonnée, à génération inchangée, n'est pas une telle reprise et conserve le superviseur. L'auxiliaire et les volumes suivent le protocole de clôture inchangé d'adr-024. Aucun reçu d'arrêt des seuls descendants ne remplace cet arrêt terminal pour un changement de génération. La perte du contexte natif entraîne le refus explicite prévu, hors continuation normale ; aucune clé de remplacement n'adopte l'ancien superviseur.

Le seul état fournisseur que ce mécanisme conserve volontairement est l'état natif déjà présent dans le tmpfs du même conteneur. Aucun volume, transcript persistant côté back end ni exception à adr-019 n'est ajouté. Les chemins natifs fixes sont contrôlés avant démarrage et après clôture prouvée des descendants ; une redirection symbolique détectée impose refus de continuation et arrêt terminal. Ce contrôle aux frontières ne prouve pas l'absence d'une copie malveillante ou d'une redirection temporaire pendant le tour, déjà possible avec le même UID et uv dans le confinement accepté ; il n'étend pas ce confinement ni ne promet un stockage exclusivement en RAM physique, le tmpfs pouvant utiliser le swap. Limites et destruction du conteneur restent applicables. La reprise utilise l'API documentée du SDK installé, session native identifiée, travail en attente non continué automatiquement ; impossibilité de retrouver le contexte : refus explicite, jamais contexte vide substitué. Une preuve réelle du harnais doit démontrer la continuité effective, distincte du contexte versionné d'artefact transmis à chaque tour.

Une revue ouverte ne se quitte que par un retour explicite lié à son identité et à la révision attendue, invalidant son ancien accord avant toute reprise. Après approbation, seul un push de branche prouvé autorise le prochain tour. Approbation en cours, pending-push, résultat inconnu ou publication non résolue refusent tout écrivain. Aucun retour, redémarrage du CLI ou tour ne vaut approbation, commit ou push.

## Pourquoi

[observé] SDK Java Copilot 1.0.25 installé : `resumeSession` existe et `close` détache la session ; CLI épinglé 1.0.102. Arrêter le conteneur entier perd son tmpfs ; pause/unpause réveille les descendants détachés. Le superviseur conserve la durée de vie du tmpfs tout en supprimant les écrivains. [document] Documentation native : https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/session-persistence ; aucune sémantique de réhydratation inventée.

[mesure] Prototype isolé backend 385a9d5 : sept tests de protocole hors ligne et preuve Docker 29.9.2 sans réseau ni fournisseur ; lectures `/proc/1` refusées, aucun contrôle hérité, descendants détachés détruits, aucun ancien écrivain réveillé et redirection vers le montage de travail refusée. Cette preuve mécanique ne vaut ni intégration ni continuité fournisseur réelle. [document] Moindre privilège : `ck:7-securite#7-1-architecture-reseau/principe-du-moindre-privilege@49c6674` ; HMAC spécifique non documenté dans les contraintes d'entreprise, mécanisme déjà adopté par adr-024.

## Portée de l'exception

Écart précis, dans le seul profil Docker local, aux formulations « deux secrets » du conteneur CLI d'adr-024 et « Ses seuls secrets sont ceux de l'utilisateur » d'adr-020 : une clé **technique de contrôle du superviseur** entre aussi par l'entrée standard initiale d'adr-025, sans être accessible aux processus CLI/outils. Les deux secrets utilisateur permis restent seuls accessibles à ces processus ; aucun jeton GitLab ni secret de pod ne s'y ajoute. Aucun autre écart à adr-020/024/025, aucune extension de persistance, permission, consentement ou activation. Les requirements req-088/032 et les parcours ftr-011/ftr-015 restent inchangés. Le profil Kubernetes reste soumis à ses transports et règles réseau acceptés ; aucune conformité ou activation de ce mécanisme sur EKS n'est revendiquée.

## Risque et parades

Un défaut d'isolation du superviseur donnerait l'autorité de reprendre les écritures. Les preuves obligatoires couvrent lecture mémoire/environnement/descripteurs/alias racine par le même UID, absence d'héritage, requête et réponse falsifiées, rejeu, descendants double-fork et fork concurrent, dépassement du délai, arrêt terminal contre démarrage tardif et chemin natif redirigé. Tout résultat douteux ferme le contrôle ; les limites de ressources et le refus d'activation sans preuves restent en vigueur. La perte du conteneur reste une perte du contexte natif, sans promesse de reprise sty-103.

## À revoir avant le

2026-11-15
