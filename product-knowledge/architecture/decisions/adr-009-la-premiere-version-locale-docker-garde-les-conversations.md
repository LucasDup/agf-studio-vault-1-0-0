---
id: adr-009
type: adr
title: "La première version locale Docker garde les conversations en mémoire et lie explicitement espace et vault"
status: accepted
template_version: 1
kind: exception
supersedes: null
---

# adr-009 · La première version locale Docker garde les conversations en mémoire et lie explicitement espace et vault

## Porte sur

ftr-011, sty-078, sty-081, sty-084, agf-studio-back, agf-studio-front

## Empêche

Un front qui transforme un nom de vault en trigramme, un back end qui exige MongoDB pour le premier démarrage local, ou une conversation disparue présentée comme récupérable parce que ses fichiers existent encore.

## Règle

**Phase locale explicite [déclaré, ADOPTÉ par le product owner le 2026-10-29].** La première version utilisable tourne localement avec Docker, sans base de données. La formalisation technique de cette exception reste proposed jusqu'à sa revue indépendante ; ce choix utilisateur n'est pas une preuve d'implémentation. Le réglage `agf-studio.runtime=local-ephemeral` est explicite, limité à un seul processus back end et un seul espace ; il est incompatible avec connexion allumée ou profil partagé. L'exposition du service sur le poste reste limitée à 127.0.0.1. Aucun MongoDB, volume de base ou clé de chiffrement de base n'est requis pour ce mode. Aucun changement du fournisseur, du modèle ni des versions épinglées d'adr-020.

**Identités.** La configuration ajoute `agf-studio.local-spaces`, liste d'exactement une entrée `{trigram, vault}` : trigram respecte `^[a-z]{3}$`, vault correspond exactement à un nom existant de `agf-studio.vaults`. Exemple déclaré : `agf` vers `agf-studio`, dont le chemin reste celui du catalogue existant. Le démarrage refuse entrée absente, plusieurs entrées, doublon, trigramme invalide, nom de vault inconnu ou catalogue ambigu ; aucun repli, troncature ou égalité implicite entre les deux identités. Aucun chemin ni secret n'est renvoyé au front. Le catalogue garde ses URLs `/vaults/{vault}` ; les routes de conversation et d'aide utilisent le trigramme obtenu par cette liaison. Un trigramme demandé non lié répond 404 `space-not-found` avant toute lecture de fichier. Un nom de vault ne devient jamais un trigramme.

**Découverte.** `GET /api/v1/local-spaces`, contrat `ftr-011:local-spaces.yaml`, renvoie la liaison et le `runtimeId` opaque neuf à chaque démarrage. Le front sélectionne la correspondance exacte du vault ouvert ; il n'invente pas de liaison si elle manque. Cette route ne sert que le mode local explicite ; ailleurs elle répond 404 `local-mode-disabled`, et les contrôles authentifiés existants restent obligatoires. `GET /api/v1/spaces` reste 404 `login-disabled` en local. Aucun document espace MongoDB, clonage, provisionnement, guide ou nouvelle authentification n'est activé ; l'entrée en vigueur de ftr-004 dans adr-025 reste distincte.

**État volatil.** Conversations, messages, contexte/version, IDs de tours et événements, curseurs de rejeu, opérations et verrous de finalisation/fusion restent en mémoire du processus. Pendant cette vie : snapshot atomique, CAS du contexte, IDs stables, rejeu après curseur et déduplication, exclusion tour/finalisation/fusion et idempotence restent exigés. Masquer un panneau ou couper sa connexion ne termine pas le tour. Limite de conversation : 12 Mio UTF-8 sérialisés de messages et événements masqués, réserve de 2 Mio avant admission ; événement de 64 Kio au plus. Saturation explicite, conservation du partiel et terminal d'échec, jamais troncature silencieuse. Le catalogue de conversations du backend reste uniquement en mémoire, masqué avant stockage et émission. Les fichiers techniques nécessaires au CLI 1.0.102 sont distincts : `HOME=/tmp`, `COPILOT_HOME=/tmp/.copilot`, `--log-dir /tmp/.copilot/logs --log-level none`, dans le tmpfs privé du seul conteneur propriétaire, rootfs en lecture seule. Sa destruction à l’arrêt/suppression détruit cet état ; aucun montage persistant de ce répertoire. La configuration effective ne peut hériter d’un chemin du vault ou du poste qui sorte de cette frontière ; caches, sessions et mémoire du CLI restent sous cette racine volatile. Aucun export/autosave de session vers le worktree, montage persistant, couche d’image ou journaux applicatifs/exportés n’est configuré ou autorisé. Les artefacts produit explicitement demandés via les skills restent du travail produit, pas un export automatique de conversation. Aucun secret en clair dans les logs ; aucun credential de publication/GitLab, clé du backend ou secret d’un autre utilisateur dans le conteneur. Les seuls secrets de session explicitement transmis à son propriétaire restent ceux d’adr-005/067. Il n’existe ici aucune promesse de CLI sans fichiers ni de flag SDK qui les désactive tous. L’inspection du conteneur réel et des montages persistants/hôte après sa destruction reste une preuve à fournir ; tmpfs seul ne la prouve pas. Le parseur shell d’adr-020 ne prétend pas confiner le code arbitraire exécuté par uv. Le chiffrement et la taille BSON de la phase persistante ne sont pas simulés.

**Frontière de confiance de la session (clarification 47a).** ADR064 transmet explicitement le jeton Copilot au CLI de la session par stdin ; cela l’exclut de la configuration Docker persistante, pas des processus d’outils de même UID/espace PID. ADR067 empêche l’accès aux secrets d’un autre utilisateur et admet intentionnellement le token Neurones du propriétaire pour ses outils ; ADR079 admet du code uv arbitraire et prend le conteneur comme frontière. La preuve synthétique de revue48 montre que ce code peut lire le jeton de son propre CLI via /proc. C’est une exposition réelle dans cette frontière de confiance par session, pas une preuve d’évasion vers une autre session ; les sources acceptées ne promettent pas une séparation outil/CLI pour le secret de ce propriétaire. Les outils autorisés et le CLI appartiennent ici au même domaine de confiance. Stdin, suppression de variables de l’environnement enfant, parseur shell et masque de l’API ne prouvent donc aucune impossibilité de lecture ou d’exfiltration directe par ce code. Aucune exfiltration réseau réelle n’a été démontrée par cette preuve sans réseau. Les interdictions de req-032 restent absolues pour réponses API/journaux ; masque avant stockage/flux et contrôle des secrets avant commit restent à implémenter/vérifier. Cette clarification n’autorise ni divulgation, ni export persistant d’un jeton, ni secret de publication/GitLab ou d’un autre utilisateur dans le conteneur. Une garantie future « les outils ne peuvent lire le jeton du CLI propriétaire » nécessiterait une nouvelle décision d’isolation entre ces deux principaux et une preuve effective ; elle n’est ni adoptée ni déclarée réalisée ici. Aucun changement d’authentification, fournisseur ou facturation.

**Git et approbation — amendement utilisateur prioritaire.** Le cycle courant est adr-024 : worktree et branche dédiés à l’évolution (initialement feat/test), propositions indexées, diff Git natif relu avant approbation explicite puis commit exact sur cette branche. Aucun commit automatique par tour. « Terminer et publier » est distinct : synchroniser main, fusionner sans résolution automatique et pousser ; tout conflit arrête et ouvre un point produit par la méthode. La règle locale-only de mission 44 est remplacée pour ce flux ; aucun échec de push ne devient un succès local. Isolation, contrôles de secrets et adr-020 restent exigés.

**Redémarrage honnête.** Chaque démarrage crée un nouveau runtimeId et un catalogue de conversations vide ; anciens IDs : 404 `conversation-not-found`, jamais réassociation à une nouvelle conversation. Le front annonce « Les conversations sont conservées pendant cette session du serveur ; un redémarrage les efface. Les fichiers et commits restent sur disque. » Changement de runtimeId : abandon des abonnements/IDs/brouillons de conversation périmés et proposition d'ouvrir une nouvelle conversation ; aucun envoi automatique. Les fichiers, branches et commits existants restent intacts, y compris travail non fusionné ou résultat d'une opération interrompue. Aucune reconstruction de conversation, reprise automatique d'un tour, fusion, push ou suppression de worktree orphelin. Un résultat de fusion perdu n'est pas annoncé réussi ou annulé. Avant de rouvrir les écritures après arrêt anormal, le runtime arrête et vérifie l'arrêt de ses anciens conteneurs de session identifiables par labels Docker d'instance ; s'il ne peut garantir cet arrêt ou l'exclusivité du clone, il refuse les nouvelles écritures. Les labels ne contiennent ni messages ni secrets et ne constituent pas une récupération de conversation. Le confinement ne dépend jamais du seul prompt.

## Pourquoi

Le product owner choisit explicitement Docker local puis l'abandon de la persistance pour cette première version [déclaré]. Le catalogue réel accepte des noms arbitraires (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/VaultsProperties.java`, révision 15c4d2e) ; `Space{trigram,vault}` distingue déjà ces identités. Une liaison configurée et une découverte additive suffisent sans activer ftr-004. Les contrats HTTP conservent les formes existantes ; leurs garanties de durée deviennent explicitement dépendantes du mode. Les contraintes REST lues sont `ck:2-architecture#2-3-conception-d-api-rest@a02aa42` ; Problem reste celui du produit, sans nouvelle déclaration de conformité globale.

## Depuis

2026-10-29

## Décidé par

Product owner pour le choix de phase ; architecte pour sa formalisation, sous délégation

## Portée de l'exception

Uniquement `local-ephemeral` de ftr-011 : diffère la base d'adr-018, le chiffrement en base d'adr-019, la reprise inter-processus d'adr-021 et d'adr-024, ainsi que la récupération durable des opérations. La publication demandée explicitement est désormais celle d’adr-024 ; elle n’est plus différée. Ne remplace globalement aucune ADR acceptée. Les profils authentifié/partagé et la future phase persistante gardent leurs exigences. adr-025 n'est pas activée ; adr-020, isolation, streaming et approbation du cumul sont retenus. Le défaut TCP de backend39 reste ouvert, sans nouvelle architecture de transport ni dérogation.

## Risque et parades

Perte volontaire des conversations et du suivi des opérations au redémarrage, annoncée avant usage ; fichiers et Git conservés mais jamais présentés comme un historique de conversation. Arrêt vérifié des anciens agents avant écriture, aucune suppression/reprise automatique, contrôle des secrets et refus des liaisons ambiguës. Pas d'interface de récupération ou de rétention ajoutée à cette tranche. sty-078#c2 et sty-081#c2 restent non vérifiés et différés, jamais réussis par un test en mémoire.

## À revoir avant le

2026-11-15
