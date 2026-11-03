---
id: sty-107
type: story
title: "La conversation conserve le contexte du fournisseur après une revue"
status: in-progress
template_version: 4
requirements: [req-088]
depends_on: [sty-100]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-107 · La conversation conserve le contexte du fournisseur après une revue

## Description

L'utilisateur poursuit normalement sa conversation après une revue, avec ou sans approbation, sans perdre le contexte effectif du fournisseur ni les gardes du travail relu.

## Critères d'acceptation

- `req-088#ac2` « Approuver exactement l’instantané » — conserver l'unicité du commit et la séparation de la publication principale pendant la continuation.
- `req-088#ac3` « Refuser une relecture périmée » — une ancienne revue ne permet pas d'approuver les changements d'un tour ultérieur.

1. **Contexte conservé après approbation** (`sty-107#c1`)
   **Étant donné** un premier tour du harnais réel qui établit une décision conversationnelle distinctive absente des fichiers et du contexte de travail injecté, et propose des changements
   **Et** l'utilisateur relit et approuve ces changements, puis le push du commit exact sur la branche est prouvé
   **Quand** il demande un tour suivant sans répéter cette décision
   **Alors** le fournisseur applique cette décision dans sa réponse ou son travail au sein de la même conversation et de la même branche
   **Et** la preuve relie les deux tours à la continuité effective du contexte fournisseur, au commit approuvé et à sa preuve de push, sans remplacer la conversation par un contexte fournisseur vide

2. **Retour de revue sans approbation** (`sty-107#c2`)
   **Étant donné** une revue ouverte après un tour portant cette décision conversationnelle et des changements non approuvés
   **Quand** l'utilisateur revient explicitement à la conversation sans approuver et demande une suite sans répéter la décision
   **Alors** le harnais réel poursuit avec le contexte fournisseur conservé, les mêmes conversation et branche et les changements non approuvés préservés
   **Et** aucun commit ni push n'est créé par ce retour ou par la fin du nouveau tour, et la revue précédente ne vaut pas accord sur le nouvel état

3. **Contexte de travail exact au tour suivant** (`sty-107#c3`)
   **Étant donné** un contexte d'artefact versionné et une tête de travail issus de la revue ou de l'approbation
   **Quand** un nouveau tour est admis, y compris après un changement de contexte autorisé entre les tours
   **Alors** il reçoit l'instantané immuable de la version acceptée et l'état de travail courant de cette conversation, sans reprendre un ancien contexte de fichier
   **Et** une version périmée est refusée avant l'appel fournisseur ; cette vérification est distincte de la preuve de mémoire conversationnelle des deux premiers critères

4. **Revue et publication protègent les écritures** (`sty-107#c4`)
   **Étant donné** une revue encore ouverte sans retour explicite, une approbation en cours, une publication pending-push ou un effet unknown non réconcilié
   **Quand** une continuation ou une écriture tardive de l'ancien tour est tentée
   **Alors** aucun écrivain ne reprend pendant cette phase protégée et aucun nouveau tour fournisseur n'est lancé
   **Et** une demande de continuation alors que la publication reste indéterminée est refusée explicitement, sans devenir un accord, un commit ou une publication

5. **Une seule continuation par intention** (`sty-107#c5`)
   **Étant donné** une continuation admissible dont la réponse est perdue ou dont l'envoi est répété avec la même intention
   **Quand** le client retrouve son résultat
   **Alors** un seul nouveau tour effectif et un seul ensemble de messages et événements lui correspondent
   **Et** aucun second commit ou push ne résulte du rejeu du message ou de l'approbation précédente, sans second écrivain concurrent

6. **Contexte indisponible dit sans substitution** (`sty-107#c6`)
   **Étant donné** que le contexte fournisseur précédent ne peut pas être continué par le mécanisme pris en charge par le harnais
   **Quand** l'utilisateur demande la suite
   **Alors** le refus est explicite, le travail et les preuves d'approbation restent conservés, et aucun contexte fournisseur vide n'est présenté comme une continuation réussie
   **Et** ce cas négatif ne remplace pas la réussite des deux parcours normaux prouvés par le harnais réel

## Limites

- Continuation normale dans le runtime courant, sans panne ni redémarrage du backend : la récupération durable reste sty-103, sans ajout implicite de critères à cette story.
- Les résolutions, confirmations de nouvelle base et corrections de contrôle restent sty-102 ; cette tranche fournit la continuité nécessaire à leurs échanges, sans revendiquer leur preuve intégrée.
- Aucun nouvel entrepôt persistant d'état fournisseur, aucun contexte fournisseur vide de substitution, aucun changement de fournisseur/modèle/facturation ou d'autorisation de publication.
- Une reprise ou réhydratation documentée du harnais est admise si les preuves montrent la continuité effective de l'historique fournisseur et respectent la politique de persistance existante ; aucun identifiant de session, processus ou mécanisme SDK particulier n'est imposé par ce ticket.
- Conserver les preuves d'arrêt des écrivains et l'approbation exacte ; réactiver une capacité d'écriture exige la transition normale autorisée, jamais la simple lecture d'une revue ou d'un historique.
- La rétention des messages dans le frontend, un mock, une réponse codée en dur ou la seule version du contexte d'artefact ne prouvent pas la mémoire fournisseur. Les deux parcours normaux exigent des tours réels du harnais, avec des entrées conservées montrant que le second message et le contexte de travail ne réinjectent pas la décision comme raccourci.
- La préparation du ticket n'exécute aucun tour provider. Les preuves ultérieures doivent conserver les identifiants de conversation/tours, les liens de continuité fournisseur, les versions de contexte, les SHA, les compteurs d'effets et le nettoyage, sans secrets ; aucun appel payant n'est autorisé par la seule rédaction de ce ticket.
- Les écrans et contrats existants restent la référence ; une adaptation d'interface nécessaire doit être portée par son propriétaire avant son implémentation, sans API privée implicite.

## Références

- interface conversations (`conversations-v2-review-returns-v1.json`) — retour explicite de revue sans approbation ; objets fermés historiques inchangés.
- interface cli-continuity-control (`cli-continuity-control-v1.json`) — clôture et redémarrage signés du CLI dans le profil Docker local, selon adr-027.

- req-088 — Hors périmètre : conversation utilisable pour de nouveaux tours sur la même branche ; aucune modification de ce requirement.
- adr-020 — contexte de conversation préservé par le harnais et ses voix.
- adr-021 — contexte d'artefact versionné par tour et événements durables, distincts de la mémoire fournisseur.
- adr-024 — arrêt des écritures, approbation exacte et push prouvé ; correction avant reprise du contrôle.
- sc-010 — conversation, revue et retour aux échanges.
- interface conversations (`conversations-v2.json`) — messages, contexte, revue, approbation et opérations existants.
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeConversations.java` — la revue arrête le CLI et retire la session active [observé].
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/agent/RuntimeCopilotSession.java` — l'adaptateur ouvre actuellement une session avec createSession, sans preuve de continuation [observé].

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — story prête pour ready après revue indépendante. Périmètre, continuité fournisseur, contexte d’artefact, gardes, effets, preuves et dépendances solides ; traçabilité correcte. Aucun constat critique, élevé ou moyen restant. Les deux parcours réels sont obligatoires ; une reprise ou réhydratation documentée peut satisfaire la continuité sans mécanisme arbitraire imposé, mais un contexte vide substitué ne peut pas la prouver.
  - Raison : [observé] Reviewer indépendant continuation_ticket_review : un constat moyen corrigé, ajout du prérequis sty-107 dans sty-102 en conservant sty-101. Nouvelle lecture confirme arbre sans cycle, sty-103 intacte et exception bornée explicitement autorisée dans ftr-015#d21. [mesure] Contrôle du ticket sans erreur/avertissement, trois gates script ready passent, aucune question ouverte. Les six gates de contenu ont été examinées : une phrase, requirement existant, citations et six checks Gherkin, tranche bornée, choix déjà autorisés et checklist satisfaite. La faisabilité SDK et les scénarios réels restent des preuves d’implémentation, pas des résultats de cette préparation.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyste, mandat explicite du product owner et revue indépendante
  - Décidé par : analyste, mandat explicite du product owner et revue indépendante
- **d3** · 2026-11-03 · Verdict global : bon. Revue indépendante de la livraison de sty-107 dans agf-studio-back (sandbox/agf-studio-back#2, #12, #13, #14, HEAD 403e3bc) et des preuves payantes du 2026-11-03 (container/continuity/evidence/2026-11-03/) ; je n'ai écrit aucun de ces éléments et je n'ai lancé aucun tour fournisseur. Critères c1 à c6 et req-088#ac2, ac3 : prouvés par la preuve réelle native-continuation.json (overall true, 53 contrôles sur 53, aucun en échec, trois envois fournisseur exactement) et par les tests déterministes. Aucun constat critique, élevé ou moyen. Constats faibles, non bloquants : (1) le rappel de la décision aux tours 2 et 3 prouve la mémoire du fournisseur parce que la décision MEMORYADF548A5E5EB41ECF058 est absente de tous les prompts après le tour 1 (promptSha256 et texte conservés), de l'arbre de travail (382 fichiers) et de l'historique approuvé, mais la preuve repose sur un seul jeton synthétique et une seule exécution réussie ; (2) l'attestation d'identité (#13) lie la position, le type, l'id et le parentId de chaque événement persistant, jamais leur contenu : une reprise du même identifiant natif avec les mêmes identités d'événements mais un contenu altéré passerait, et un événement sans id n'est lié que par son type et sa position ; le contenu d'un historique tronqué, réordonné, remplacé ou plus court est refusé ; la mémoire réelle est prouvée par le rappel, non par l'attestation ; (3) les compteurs sdkSendsBefore et sdkSendsAfter valent -1 dans le rapport payant, les envois sont comptés à la frontière de session du back end (limite écrite) ; (4) la suite Python de la preuve exige un dépôt git (git status) : sur une copie git archive, 19 tests échouent pour cette seule raison, sur le dépôt ils passent.
  - Raison : Revue indépendante, rôle reviewer nommé par la requête, exécution headless. [mesure] Tests rejoués sur une copie git archive de agf-studio-back à 403e3bc avec un conteneur Mongo jetable, retiré ensuite : RuntimeNativeContinuationTest 19, RuntimeContinuationTest 22, NativeSdkDoubleTest 3, CliContinuityControlTest 15, tous verts, 0 échec ; harnais Python (unittest discover container/continuity/tests) : 47 tests verts sur le dépôt ; suite complète non lancée. Le code source n'a pas changé entre 5d63bb7, candidat épinglé par le rapport payant, et 403e3bc (git diff src vide). [observé] Preuve : tour 1 propose des changements, revue, approbation avec publication prouvée et commit approuvé 5837c5ba égal à la tête distante, main inchangée ; tour 2 après changement de contexte (version 1 à 2) et rejeu de même intention en une seule opération, rappel exact ; revue, retour sans approbation, tour 3 avec rappel exact, changements non approuvés préservés, tête inchangée, aucun commit en plus ; identité native constante, deux reprises attestées (97 puis 144 événements), nettoyage propre. c3, c4, c5 et c6 sont couverts par RuntimeContinuationTest (refus avant fournisseur d'une revue ouverte ou d'un contexte périmé, ancienne revue non réactivable, contexte natif manquant : refus explicite, travail conservé, écrivains arrêtés) et RuntimeNativeContinuationTest (historique perdu, tronqué, réordonné ou différent refusé sans createSession ni contexte vide, aucun contenu d'historique dans les refus). Les limites de la preuve (pas de redémarrage ni sty-103, publication pending ou unknown déterministe seulement, facturation non mesurée, refus sans historique prouvé par test et non par le pilote) sont écrites dans le rapport et le README, honnêtes, et les deux échecs payants antérieurs (tour 2 bloqué sur la sérialisation complète) sont conservés avec leur cause. Contrôle des jetons : les trois JSON, y compris les diagnostics et fins de journaux du second échec, ne contiennent aucune forme de jeton (ghp_, github_pat_, sk-, Bearer, eyJ, en-têtes, variables d'environnement) ni chaîne longue autre que des SHA git et empreintes ; seul l'étiquette d'autorisation du propriétaire owner-2026-11-03-sty107 y figure, identifiant d'exécution et non un secret. Les lacunes de masquage trouvées par la revue antérieure sont corrigées en 3f33f26.
  - Décidé par : reviewer
