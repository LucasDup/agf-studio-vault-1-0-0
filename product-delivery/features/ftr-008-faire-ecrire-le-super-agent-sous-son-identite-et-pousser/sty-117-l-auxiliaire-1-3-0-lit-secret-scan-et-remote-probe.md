---
id: sty-117
type: story
title: "L'auxiliaire 1.3.0 lit secret-scan et remote-probe et classe les échecs du remote"
status: in-progress
template_version: 4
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

## Limites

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
