---
id: sty-104
type: story
title: "La rétention sauvegarde le travail et la fermeture nettoie seulement les branches autorisées"
status: ready
template_version: 4
requirements: [req-089, req-032]
depends_on: [sty-103, sty-102, sty-117]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-104 · La rétention sauvegarde le travail et la fermeture nettoie seulement les branches autorisées

## Description

Le runtime suspend puis reprend le travail conservé et clôt explicitement la conversation sans confondre rétention, abandon et nettoyage prouvé.

## Critères d'acceptation

- `req-089#ac2` « Une publication impossible est visible » — sauvegarde et nettoyage incertains.
- `req-032` — rotation et remise des jetons au runtime.

1. **Rétention du pod seulement** (`sty-104#c1`)
   **Étant donné** une conversation non close devenue inactive ou dont la rétention d'exécution est atteinte
   **Quand** son runtime est arrêté
   **Alors** pending-push précède wip au parent prouvé, la suspension reste reprenable et aucune perte n'est masquée par un nettoyage réussi

2. **Rotation sûre dans l'ordre d'adr-025, sonde avant toute suppression** (`sty-104#c2`)
   **Étant donné** un jeton GitLab changé, que le runtime détecte en recalculant l'empreinte du jeton courant avec le secret du pod et en la comparant à celle de la dernière remise des jetons (une empreinte absente valant écart), et que le refus `vault-token-replaced` de « OK » (sty-112) ou la reprise lance
   **Quand** la rotation s'exécute
   **Alors** le CLI est arrêté avec preuve de son arrêt terminal, puis l'auxiliaire est relancé en mode reprise avec les jetons courants, une nouvelle génération et un nouvel identifiant de remise, puis le fence est émis, puis la lecture `remote-probe` vérifie que le nouveau jeton du vault est accepté
   **Et** seulement si la sonde dit `accepted`, pending-push puis le commit de travail wip sont poussés et le pod est supprimé
   **Et** si elle dit `refused`, le pod et le travail non poussé sont gardés et rien n'est supprimé ; si elle dit `unreachable` ou ne répond pas, l'opération reste inconnue, rien n'est supprimé et la rotation peut être rejouée

3. **Fermeture gardée** (`sty-104#c3`)
   **Étant donné** une publication prouvée et lue ou un abandon utilisateur confirmé
   **Quand** close est exécuté
   **Alors** seules les deux refs propres à la conversation sont supprimées avec gardes SHA, jamais main, et l'abandon n'est plus proposé à la reprise

4. **Nettoyage partiel** (`sty-104#c4`)
   **Étant donné** une suppression perd sa réponse ou une ref a changé
   **Quand** le nettoyage est repris
   **Alors** chaque absence est prouvée, une ref recréée est préservée et l'état pending ou unknown reste visible sans retirer une publication déjà prouvée

5. **Première suspension sans approbation** (`sty-104#c5`)
   **Étant donné** une conversation sans commit approuvé ni branche distante, avec du travail non approuvé
   **Quand** sa première suspension sauvegarde le travail
   **Alors** la branche calculée est créée par push gardé du seul HEAD initial existant et prouvée avant le commit wip de ce parent
   **Et** aucun changement non approuvé ne devient un commit de cette branche, la reprise retrouve le travail via wip, et une ref inattendue ou un push inconnu interdit une destruction annoncée sans perte

6. **Le runtime passe de recovering à suspended ou unavailable** (`sty-104#c6`)
   **Étant donné** une rotation finie, pod supprimé après sauvegarde du travail
   **Quand** le journal enregistre l'état du runtime
   **Alors** la conversation n'est plus `recovering` mais `suspended`, ou `unavailable` que la reprise admet déjà, par un chemin du journal qui n'existait pas

7. **La route de reprise relance un pod avec les jetons courants** (`sty-104#c7`)
   **Étant donné** une conversation non close dont le runtime est `suspended` ou `unavailable`
   **Quand** un utilisateur autorisé de l'espace appelle `POST /api/v2/conversations/{id}/resumptions`
   **Alors** l'intention est admise sous son `requestId`, rejouée à l'identique, un pod est recréé avec les jetons courants de l'espace et de la session de la requête, et les empreintes de cette remise sont écrites
   **Et** quand le pseudonyme est celui de la conversation, que la session qui la lie est révoquée et que la conversation n'est pas close, la conversation est rattachée à cette session par un échange conditionnel sur l'ancien lien ; tout autre cas répond 404 `not-found` sans lancer de conteneur

8. **Une reprise ne perd pas un travail gardé** (`sty-104#c8`)
   **Étant donné** un pod gardé avec du travail non poussé après une sonde refusée
   **Quand** une reprise est demandée
   **Alors** elle est refusée en 409 tant que ce travail n'est pas poussé
   **Et** le travail non poussé est encore dans le pod

## Limites

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.
- Une image de l'auxiliaire antérieure à 1.3.0 n'a pas `remote-probe` : la rotation n'est pas lancée et le pod est gardé inchangé ; l'activation du profil complet de ftr-008 exige l'image 1.3.0 `[hypothèse]`.
- Le rattachement de la conversation à la nouvelle session et la remise du jeton au CLI relancé sont vérifiés par sty-114 ; le refus de « OK » qui lance la rotation est celui de sty-112.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — save-wip, close, resume et status
- interface conversations (`conversations-v2.json`) — fermeture et reprise
- interface conversations (`conversations-v2-connected-v1.json`) — règles `replacementRotation` et `sessionRebinding`, codes `vault-token-replaced` et `vault-token-rejected`
- interface git-auxiliary (`git-auxiliary-secret-scan-1.3.0.yaml`) — lecture `remote-probe`, appliquée par sty-117
- ftr-008#d13, ftr-008#d14, ftr-008#d19, ftr-008#d22, ftr-008#d23
- adr-024, adr-025
- req-053#d3
- sc-010, sc-016

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Suspension, rotation, fermeture gardée et nettoyage partiel ; clarification autorisée c5 exige preuve du HEAD initial seul avant wip, sans commit de travail non approuvé sur la branche de conversation.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-03 · Story ready affinée en place, statut conservé, sur ftr-008#d13, d14, d19, d22 et d23 : le critère c2 devient la rotation dans l'ordre d'adr-025 avec la sonde avant toute suppression ; c6 (passage de recovering à suspended ou unavailable), c7 (route POST resumptions) et c8 (reprise refusée en 409 tant qu'un travail gardé n'est pas poussé) sont ajoutés ; la story dépend de sty-117 pour la lecture remote-probe. Elle compte maintenant dix critères avec les deux cités, au-delà de la taille d'une session [hypothèse].
  - Raison : Demandé par le coordinateur après les réponses de l'Architect ; la story est ready et sa revue ftr-015 portait sur ses cinq critères d'origine, elle est à relire avant son démarrage.
  - Décidé par : exécution headless
