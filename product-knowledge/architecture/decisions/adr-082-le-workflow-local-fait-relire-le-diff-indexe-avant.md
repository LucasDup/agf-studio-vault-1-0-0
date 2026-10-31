---
id: adr-082
type: adr
title: "Le workflow local fait relire le diff indexé avant commit puis synchronise fusionne et publie sur demande explicite"
status: superseded
template_version: 1
kind: decision
supersedes: adr-048
---

# adr-082 · Le workflow local fait relire le diff indexé avant commit puis synchronise fusionne et publie sur demande explicite

## Porte sur

ftr-011, req-084, req-085, req-088, sty-078, sty-081, sty-082, sty-085, agf-studio-back, agf-studio-front

## Empêche

Un commit automatique avant relecture, un commit qui inclut des fichiers modifiés après l’accord, ou un succès annoncé quand la synchronisation, la fusion ou le push a échoué.

## Règle

**Choix utilisateur [déclaré, 2026-10-29].** Dans le flux local courant, seul le backend fait stage, commit, synchronisation, fusion et push. Le moteur réel Copilot Docker et les skills AGF travaillent dans un worktree et une branche dédiés à une évolution, initialement `feat/test`. Une nouvelle évolution demande une nouvelle branche valide et libre ; collision ou branche déjà utilisée : refus explicite, jamais adoption implicite. Le clone configuré, sa branche principale `main` et son remote `origin` sont utilisés sans provisionnement ftr-004. L’API déclare la branche, pas un chemin libre. Le backend valide la référence Git et refuse noms d’options, chemins arbitraires et cible main. Aucun changement de repository de code monté en lecture seule.

**Avant commit.** La fin d’un tour arrête les écritures du tour et publie son résultat/les changements disponibles, sans commit ni push. La demande explicite de relecture indexe l’ensemble des modifications du seul worktree d’évolution, après contrôle des secrets, puis produit un instantané : HEAD parent, arbre de l’index, empreinte du worktree (contenu, modes et fichiers non suivis, sans suivre de lien hors périmètre), branche, génération et runtimeId. Les fichiers ignorés ne sont jamais ajoutés implicitement, mais une mutation du worktree invalide la relecture. L’index n’est pas un modèle de propositions parallèle. Le diff original `git diff --cached`, sans diff externe ni conversion textconv imposée par le worktree, et le manifeste entier portent exactement cet arbre contre son HEAD, avec suppressions/renommages/binaires explicites. Limites existantes : 500 fichiers, 2 Mio de diff ; incomplet/erreur interdit l’approbation, aucun changement complet n’autorise un faux commit.

**Approbation.** L’utilisateur voit « Valider et enregistrer le commit », distinct de « Terminer et publier ». La requête cite reviewId et revision opaques. Sous verrou exclusif de conversation/worktree, agent arrêté d’écrire, le backend revalide runtimeId, HEAD, index, empreinte et génération puis les contrôles de secrets/méthode. Toute mutation depuis la revue refuse avec review-outdated ; aucune approbation n’est transférée au nouvel état. Il crée un commit dont le parent et l’arbre sont exactement ceux relus, identité Git configurée, et avance la référence de branche seulement si le parent attendu tient encore. Aucun hook ou filtre ne peut réécrire le contenu après accord ; si la voie choisie ne peut garantir l’arbre exact elle est refusée. Comparer l’arbre du commit résultant à l’arbre relu fait partie de la preuve. La requête répétée avec le même requestId et le même contenu retourne le même résultat dans ce processus, jamais un second commit ; même clé avec autre contenu : request-conflict. D’autres tours peuvent continuer sur cette branche et exigent un nouvel accord pour leurs changements.

**Fin explicite du workflow.** Requête distincte « Terminer et publier », sur le HEAD de branche explicitement attendu, seulement lorsque tour arrêté, index/worktree sans changements non approuvés et aucun commit/fusion en cours. Les fusions sont sérialisées par espace. Configurer origin/main et le credential de publication côté backend est un prérequis ; absence/refus ne déclenche ni mode local-only ni récupération de credential dans le conteneur. Aucun secret n’est transmis dans une URL/log ni au CLI. Les credentials Git configurés du backend, éventuellement ceux du poste explicitement choisis pour ce remote, restent hors conteneur ; ce choix de publication n’active ni auth produit ni ftr-004.

Le backend vérifie que le checkout principal est propre et contrôlé, exécute fetch origin main, puis l’équivalent de pull **fast-forward-only** vers origin/main : aucun stash, reset, rebase, force-push ou écrasement de travail tiers. Main divergent ou localement en avance sans opération connue : arrêt explicite. Sous verrou, il revalide le HEAD de l’évolution ; une avance de main proprement incorporée par cette synchronisation est autorisée par la demande de fin de workflow, sans résolution automatique. Il tente la fusion de la branche d’évolution dans main, effectue le contrôle installé `agf-method check --paths` des artefacts concernés sur le résultat, puis pousse main sur origin. Le succès publié exige la preuve que le remote contient le résultat attendu. Un push rejeté laisse le résultat local conservé et annonce non publié, jamais un rollback destructeur. Réponse réseau perdue : état unknown, relire le remote avant toute nouvelle mutation ; bloquer une autre publication tant que l’issue reste ambiguë. Reprise explicite dans le même processus avec le même requestId retrouve l’opération et les SHA, sans refusionner ; aucune récupération d’opération n’est promise après redémarrage.

Après publication prouvée, arrêter la session propriétaire et détruire son état CLI volatile ; retirer seulement son worktree encore propre dont tous les commits sont contenus dans le résultat publié, en conservant la branche et l’historique Git. Un échec de nettoyage est signalé sans nier une publication déjà prouvée ; jamais de suppression forcée, ni de nettoyage de worktree non fusionné ou après redémarrage sans preuve de propriété.

**Conflit.** À la synchronisation ou fusion : arrêter, ne pas demander à l’agent de résoudre, ne pas committer ni pousser un conflit. Abandonner seulement la tentative de fusion possédée, sans supprimer les commits de l’évolution ni les autres changements. Afficher phase, erreur et chemins sûrs, sans secret. Ouvrir un point produit sur la gestion des conflits en routant vers le rôle PM / skill agf-prd, qui utilise `agf-method entries question prd --input` dans le worktree d’évolution ; texte borné décrivant le conflit, propriétaire product owner, question non bloquante au niveau du PRD mais opération de publication bloquée. Le rôle n’est autorisé ici qu’à enregistrer ce point, pas à résoudre les fichiers. Vérifier que prd existe et accepte les questions selon les définitions installées ; sinon signaler pointCreation=failed, jamais inventer une référence. La réponse expose la vraie référence de question ou l’échec. Ce changement produit reste non committé, à relire et approuver comme les autres ; aucune exception d’auto-commit. La même opération ne crée qu’un point dans le processus. Un conflit dont l’abandon n’est pas sûr bloque toute nouvelle écriture ; la création du point est alors failed avec l’erreur, pas une écriture risquée.

**Portée et compatibilité.** Ce cycle remplace pour le flux local le commit par tour et le OK-fusion automatique d’adr-048, ainsi que les clauses incompatibles de finalisation d’adr-078 et l’intégration/résolution par agent d’adr-049. ADR081 garde identité, mémoire et redémarrage, avec sa règle locale-only remplacée. Les autres profils gardent leur périmètre historique tant qu’ils ne sont pas livrés ; aucune ancienne décision acceptée n’est réécrite par l’auteur. Les opérations dédiées sont dans `ftr-011:evolution-workflow.yaml`. L’ancienne POST merges répond workflow-action-required en local : elle ne permet ni commit ni fusion par une approbation ancienne. GET review reste une consultation du cumul des commits approuvés, jamais un substitut au diff indexé. Les références de commit ne sont émises qu’après approbation réussie. Contextes, message IDs, rejeu en mémoire, local-spaces, runtimeId, limites et ADR079 sont conservés. Un redémarrage perd conversations/revues/opérations et conserve fichiers, index et Git ; aucun ancien accord n’est reconstruit.

## Pourquoi

Le but utilisateur actuel remplace explicitement le plan de commits par tour et publication locale-only : relire l’index natif, approuver exactement, continuer puis terminer en synchronisant/fusionnant/publiant. Distinguer approbation de commit et fin du workflow évite un bouton ambigu. Le contrôle de l’arbre et du parent rend l’accord vérifiable ; l’arrêt sur conflit évite une résolution automatique non demandée. La preuve fournisseur existante sur ce6431f est réutilisée comme faisabilité du runtime, pas comme validation de ce nouveau cycle HTTP/UI/Git.

## Depuis

2026-10-29

## Décidé par

Product owner pour le but explicite ; architecte pour le contrat borné, revue indépendante attendue
