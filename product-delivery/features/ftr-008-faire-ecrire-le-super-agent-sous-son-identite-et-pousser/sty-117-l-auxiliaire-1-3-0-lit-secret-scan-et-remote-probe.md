---
id: sty-117
type: story
title: "L'auxiliaire 1.3.0 lit secret-scan et remote-probe et classe les échecs du remote"
status: done
template_version: 1
requirements: []
depends_on: [sty-102]
role: builder
repositories: [agf-studio-back]
---

# sty-117 · L'auxiliaire 1.3.0 lit secret-scan et remote-probe et classe les échecs du remote

## Description

Mise en place sans requirement, qui applique l'évolution d'interface git-auxiliary 1.3.0 : sty-113, sty-112 et la rotation de sty-118 ne peuvent ni dire un secret à la fin du tour, ni sonder un jeton du vault, ni classer l'échec d'un remote tant que l'auxiliaire ne les rend pas.

## Critères d'acceptation

1. **`secret-scan` dit un secret sans effet ni extrait** (`sty-117#c1`)
   **Étant donné** un auxiliaire 1.3.0 et un tour terminé dont les changements contiennent un secret
   **Quand** le back end lit `secret-scan` par le canal de lecture signé
   **Alors** le résultat dit qu'un secret est trouvé, sans chemin ni extrait
   **Et** aucun index, aucun commit et aucune ref ne change

2. **`remote-probe` dit si le jeton du vault est accepté, sans texte de GitLab** (`sty-117#c2`)
   **Étant donné** un remote qui accepte le jeton, un remote qui le refuse et un remote injoignable
   **Quand** le back end lit `remote-probe`
   **Alors** le résultat est `accepted`, `refused` ou `unreachable`, par une lecture authentifiée du remote qui n'écrit rien
   **Et** le résultat et le journal ne contiennent aucun texte rendu par GitLab

3. **Un échec de rebase ou de fusion rend une cause de remote fermée** (`sty-117#c3`)
   **Étant donné** un auxiliaire 1.3.0 et un fetch ou un push que le remote refuse (jeton refusé, droit refusé, branche protégée, non fast-forward, dépôt introuvable, limite de débit, injoignable)
   **Quand** les ordres `rebase` et `merge` du sélecteur `contract` 1.3.0 échouent
   **Alors** l'échec porte une cause de l'énumération fermée de remote, ou `unknown` quand rien ne la classe
   **Et** les ordres 1.2.0 et 1.1.0 gardent leur échec sans cause de remote

4. **L'étiquette de l'image décide des fonctions, en entiers** (`sty-117#c4`)
   **Étant donné** les étiquettes d'image 1.1.0, 1.2.0, 1.3.0 et 1.10.0
   **Quand** le back end choisit les fonctions de l'auxiliaire
   **Alors** une étiquette supérieure ou égale à 1.3.0, lue comme des entiers, permet les fonctions de 1.3.0, une étiquette supérieure ou égale à 1.2.0 celles de 1.2.0, toute autre celles de 1.1.0
   **Et** une image 1.3.0 n'est plus prise pour une image 1.1.0

5. **Le fichier canonique du back end porte le supplément** (`sty-117#c5`)
   **Étant donné** le supplément `git-auxiliary-secret-scan-1.3.0.yaml` du dossier de la feature
   **Quand** le propriétaire du back end le copie dans `contracts/`
   **Alors** les schémas des ordres `rebase` et `merge` 1.3.0 existent sans élargir ceux de 1.2.0
   **Et** le contrôle de contrat du back end passe

## À préserver

- À ne pas modifier : les ordres et les résultats de git-auxiliary 1.1.0 et 1.2.0, le canal de lecture de 1.2.0 hors l'ajout des deux lectures, la signature, la fraîcheur et le fence.
- Aucun texte de GitLab ni de git ne sort de l'auxiliaire.
- Ce que le back end fait de ces lectures est sty-113 (secret à la fin du tour), sty-112 (refus de « OK ») et la rotation de sty-118.

## Références

- interface git-auxiliary (`git-auxiliary-secret-scan-1.3.0.yaml`) — lectures `secret-scan` et `remote-probe`, cause de remote des ordres `rebase` et `merge`
- adr-028 — l'auxiliaire est le seul à parler au remote et à ne rendre aucun texte brut
- adr-025 — jeton du vault inutilisable, séquence de reprise de l'auxiliaire
- sty-102 — le canal de lecture signé 1.2.0 que cette tranche étend
- ftr-008#d9, ftr-008#d17, ftr-008#d22
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/DockerConversationPods.java` — `auxiliaryContract` compare l'étiquette à l'égalité avec 1.2.0 et rendrait 1.1.0 pour 1.3.0
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/auxiliary/runtime/AuxiliaryCompletion.java` — fetch et push du remote, dont l'échec n'est pas classé

## Décisions

- **d1** · 2026-11-05 · adr-028 remplace adr-024 (acceptée le 2026-11-05) ; les règles citées sont inchangées, seul l'ordre de la clôture change. Décidé par : Analyst.
  - Raison : adr-024 est devenu superseded à l'acceptation d'adr-028 (VLT-07) ; la citation du ticket suit l'ADR en vigueur.
  - Décidé par : analyst
- **d2** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-008 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d4** · 2026-11-06 · Preuves et exceptions pour le passage à done. [observé] Back (agf-studio-back, commits 47deace pour c5, 0ac3491 pour c4, f3f662f pour c1 à c3 et c229b54 pour le tour de corrections de R12, fusionnés en 639c8e0 sur main, fusion --no-ff, base a387127) : sty-117#c1 à #c5 prouvés par des tests @Tag dans AuxiliaryRemoteReadsTest (5 : git réel sur disque, serveur HTTP simulé en 401, 403, 404, 429, 503, 418 et port fermé), AuxiliaryCompletionTest (13 : les poussées 1.3.0 de merge contre un dépôt nu à vrai hook pre-receive donnent push-rejected avec protected-branch ; un 403 donne permission-denied ; un dépôt mort donne unknown et state-unproven sans remote ; les ordres 1.2.0 et sans sélecteur n'ont pas remote), DockerConversationPodsTest (43 : étiquettes 1.1.0, 1.2.0, 1.2.9, 1.3.0, 1.10.0 et illisible ; les deux Dockerfile lus et vérifiés en 1.3.0), RuntimeV2ContractTest (23) et AuxiliaryBusinessContractTest (90). Après la fusion, ci/unit : Tests run 1895, Failures 1 (l'unique échec est le test préexistant du bug-007, LocalEvolutionGitTest, theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse) ; ci/build rc=0 ; ci/contract sort en 2 sur ce Mac faute de yq, le contrat est prouvé par OpenApiContractTest, ContractCoverageTest et RuntimeV2ContractTest. Revue indépendante R12 : corriger d'abord puis fusionner à c229b54. Conception : secret-scan (clean, secret-found ou too-large, avec worktreeDigest, sans chemin ni extrait, octets du dépôt identiques avant et après) et remote-probe (accepted, refused ou unreachable, refused seulement pour les cinq causes du supplément) sur le canal de lecture signé ; RemoteCauseV13 sur les échecs rebase et merge en 1.3.0, avec repli unknown ; la garde de la branche principale avant poussée pose non-fast-forward sur un ordre 1.3.0 ; comparaison entière des étiquettes dans DockerConversationPods.auxiliaryContract ; contracts/internal/git-auxiliary-secret-scan-1.3.0.yaml copié du dossier de la feature. Exceptions acceptées [déclaré], à l'Architecte : la copie ne diffère du supplément du coffre que par x-supplement.baseSha256 (c79a0e9fc948589c08a34da80ba355df12d8d556b509104cbeb6c89fc8f37b44, SHA-256 de git-auxiliary-resolution-1.2.0.yaml) et x-supplement.root.sha256 (81fff285dfb61eccad160f3a8b4a81c301faa7ebb9e1fb3cd11c211726adb841, SHA-256 de git-auxiliary.yaml, passé en 1.3.0 pour adr-030 après l'écriture du supplément ; son root.version dit encore 1.1.0 dans la copie du coffre) ; le champ libre remoteReason de la racine (ftr-015#d41) et le champ fermé remote du supplément coexistent maintenant sur un push-rejected 1.3.0 ; les schémas des requêtes de lecture vivent dans le code (AuxiliaryBusinessContract.SCAN_SCHEMAS, tenus égaux au supplément par un test) parce que pom.xml n'embarque que trois YAML. Exceptions acceptées [déclaré] (P3 de R12) : la branche observée différente de main après la poussée et la garde de la sonde n'ont pas de test de bout en bout ; la dérivation de FailureV13 dans le code n'est pas comparée au supplément ; le back-end n'envoie pas encore contract 1.3.0 ni n'appelle les nouvelles lectures (sty-113, sty-112 et sty-118). Rien n'est poussé.
  - Raison : Passage à done après la fusion de back 639c8e0 sur main et la revue indépendante R12, sur la délégation du product owner ; remplace sty-117#d3, dont un mot était fautif.
  - Remplace : sty-117#d3
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
_1 décision remplacée, voir l'historique._

- **d5** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
