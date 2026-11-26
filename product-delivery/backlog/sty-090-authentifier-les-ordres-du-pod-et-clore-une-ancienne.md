---
id: sty-090
type: story
title: Authentifier les ordres du pod et clore une ancienne génération
status: done
template_version: 1
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-090 · Authentifier les ordres du pod et clore une ancienne génération

## Description

Cette story de livraison fournit le protocole interne signé réutilisable par les runtimes local et partagé, prérequis de ftr-015, ftr-008 et ftr-014, sans activer le profil complet ni prétendre livrer leurs parcours utilisateur.

## Critères d'acceptation

1. **Une commande authentique atteint son seul destinataire** (`sty-090#c1`)
   **Étant donné** un producteur et un consommateur utilisant le contrat git-auxiliary et une clé de pod fictive
   **Quand** une commande correctement signée pour cette conversation est envoyée
   **Alors** le handler enregistré reçoit exactement une exécution et la réponse signée est corrélée à la commande
   **Et** des vecteurs de test fixes vérifient les octets signés indépendamment des deux implémentations.

2. **Un refus ne change aucune donnée** (`sty-090#c2`)
   **Étant donné** une commande altérée, non signée, destinée à un autre pod, de génération périmée, rejouée ou de forme interdite
   **Quand** le consommateur la reçoit, y compris deux appels simultanés portant le même numéro
   **Alors** aucun handler ni compteur ne change pour le refus et au plus une des commandes concurrentes identiques est exécutée
   **Et** une signature valide ne rend pas acceptable une clé JSON dupliquée, un compteur hors plage, une opération inconnue ou un corps hors limite.

3. **Une réponse non prouvée ne vaut pas réussite** (`sty-090#c3`)
   **Étant donné** une réponse absente, non signée, modifiée ou portant une autre conversation, opération, requête, génération ou séquence
   **Quand** le producteur traite cette réponse ou un statut HTTP modifié
   **Alors** il refuse le résultat sans annoncer le succès ni rejouer automatiquement l'effet
   **Et** le prochain envoi doit utiliser un nouveau numéro fourni par son propriétaire, jamais réutiliser le numéro incertain.

4. **La clôture attend la fin réelle des effets précédents** (`sty-090#c4`)
   **Étant donné** un effet contrôlé encore en cours et un ordre fence signé de génération supérieure
   **Quand** la clôture est demandée
   **Alors** son succès attend la fin ou l'annulation prouvée de cet effet avant d'installer la nouvelle génération
   **Et** aucun effet de l'ancienne génération n'écrit après ce succès, même en concurrence ; un timeout ne vaut jamais clôture réussie.

5. **La reprise reste fermée avant sa clôture** (`sty-090#c5`)
   **Étant donné** un consommateur relancé en mode reprise avec sa dernière génération persistée
   **Quand** il reçoit un ordre ordinaire, puis un fence valide et une nouvelle commande
   **Alors** le premier est refusé sans effet, le fence avance la génération avec séquence 1 et la nouvelle commande fonctionne à séquence supérieure
   **Et** un fence égal ou inférieur, un payload non vide ou une séquence différente de 1 est refusé.

6. **La fondation reste isolée et ne divulgue rien** (`sty-090#c6`)
   **Étant donné** les parcours de succès et de refus avec des marqueurs secrets
   **Quand** les tests observent les journaux, erreurs et réponses du protocole
   **Alors** aucun marqueur ni corps brut ne s'y retrouve et un handler absent ne renvoie aucun succès simulé
   **Et** le workflow local existant et ses routes restent inchangés, sans dépendance à MongoDB ou au démarrage d'un pod réel.

## À préserver

- Cette tranche prouve le protocole avec un handler contrôlable ; les opérations git, les compteurs durables du producteur et la reprise de pods restent ftr-015. Les tests ne doivent pas être présentés comme la preuve d'isolation réelle de req-031.
- Le contrat filaire proposé reste soumis à la revue indépendante avant ready ; le builder ne complète pas silencieusement les payloads métier non spécifiés.

## Références

- adr-024, ordres signés et clôture ; adr-025, mode reprise local.
- ftr-015 ; `product-delivery/features/ftr-015-executer-les-conversations-dans-un-runtime-isole-et/contracts/git-auxiliary.yaml`.
- `product-knowledge/architecture/documents/runtime-isole-durable.md`, frontières et plan de livraison.
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/agent/ContainerEngine.java` — frontière actuelle du runtime, à préserver.

## Décisions

- **d1** · 2026-11-01 · Verdict global : excellent. [observé] Revue indépendante critique et cas limites : authentification des octets exacts, anti-rejeu atomique, corrélation de réponse, clôture concurrente et reprise fermée sont vérifiables. Les deux lacunes de forme sont corrigées : 400/413 vides non signés pour un corps non corrélable, et admission bornée 503 sans consommation du numéro. [déclaré] L'orchestrateur accepte ces précisions et la réalisation. Aucun parcours métier ni activation complète n'est revendiqué.
  - Raison : Les six critères, la checklist et les références ont été relus ; zéro finding et aucune gate script échouée. Les valeurs des limites restent une configuration explicite, non un engagement produit implicite.
  - Décidé par : reviewer
- **d2** · 2026-11-01 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-01 · Verdict global : excellent. [observé] La revue indépendante du code fff19aa ne relève aucun défaut bloquant ; l'orchestrateur accepte son intégration. [mesure] Les critères c1 à c6 sont vérifiés : vecteurs HMAC indépendants et réponse corrélée ; refus de schémas ambigus et replay concurrent sans effet ; réponse altérée ou incertaine jamais réussie ; fence attend la fin réelle de l'effet ; reprise fermée jusqu'à une génération supérieure ; erreurs et représentations sans corps ni secret. Le contrôle supplémentaire indépendant refuse aussi une propriété dupliquée via échappement Unicode sans consommer le numéro. [observé] Intégration locale au backend 3c4dbde, sans activation du runtime ni modification des routes existantes.
  - Raison : [mesure] Candidate : 104 tests ciblés et package réussis. Combinaison avec sty-091 : 162 tests dans 12 classes, zéro échec, erreur ou saut, puis package réussi ; rapports /tmp/agf-security-combined-tests/junit et summary.json, logs /tmp/agf-security-combined-tests.log et /tmp/agf-security-combined-build.log, vérification indépendante /tmp/agf-security-review/boundary-result.txt. Chaque vérification propre à la story est prouvée ; le ticket restera inchangé après done. Les garanties Docker, git réel et persistance des compteurs restent hors de cette fondation, comme ses limites l'exigent.
  - Décidé par : reviewer
- **d4** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
