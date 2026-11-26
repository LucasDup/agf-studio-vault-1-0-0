---
id: sty-143
type: story
title: "Les repositories liés sont relus, nettoyés au démarrage et verrouillés"
status: done
template_version: 1
requirements: [req-066, req-046]
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-143 · Les repositories liés sont relus, nettoyés au démarrage et verrouillés

## Description

Le back end relit les remotes des repositories liés au moins toutes les 30 s, reprend ou supprime les clones laissés par un arrêt, et retire ceux que le vault ne déclare plus (req-066).

## Critères d'acceptation

- `req-066#ac3` « Un clone en retard est avancé à la relecture »
- `req-066#ac10` « Un clone interrompu par un arrêt du back end »
- `req-066#ac11` « Jeton révoqué ou remote injoignable à la relecture »
- `req-066#ac12` « Un repository que le vault ne déclare plus »
- `req-046#ac10` « Les repositories liés suivent le clone du poste »

1. **Relecture au moins toutes les 30 s** (`sty-143#c1`)
   **Étant donné** un repository lié dont le remote a avancé
   **Quand** la relecture suivante passe, au plus 30 s après
   **Alors** le clone est avancé en avance rapide seule à la dernière révision de la branche déclarée, `revision` et `lastReadAt` changent, et le repository reste `lie`
2. **Relecture en échec** (`sty-143#c2`)
   **Étant donné** un jeton du code révoqué ou un remote injoignable à la relecture
   **Alors** le clone est gardé à sa dernière révision, l'état reste `lie`, `lastReadError` dit laquelle des deux causes s'applique, et l'étape du guide ne change pas
3. **Clone interrompu repris au démarrage** (`sty-143#c3`)
   **Étant donné** un clone partiel laissé par un arrêt du back end
   **Quand** le back end redémarre
   **Alors** le clone partiel est supprimé, le repository est `clonage` puis cloné de nouveau, et il n'est `lie` qu'une fois son clone complet
   **Et** un clone présent sous `code/{trigramme}/` sans repository dans la liste liée est supprimé
4. **Repository que le vault ne déclare plus** (`sty-143#c4`)
   **Étant donné** un repository lié que le vault ne déclare plus
   **Quand** le vault est relu
   **Alors** il n'est plus listé, il est retiré de la liste liée et son clone est supprimé
5. **Nouvel essai après un échec** (`sty-143#c5`)
   **Étant donné** un repository en `echec`
   **Alors** la relecture suivante relance son clone `[hypothèse]`, comme le contrat le dit de l'état `echec`

## À préserver

- À ne pas modifier : la route `refresh` ; les branches principales (ftr-004#d30) ; le volume du profil partagé (architecture#q45) ; l'interface (sty-144).

## Références

- adr-023, contrat `space-code-repositories` de ftr-004, ftr-004#d37

## Décisions

- **d1** · 2026-11-06 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d2** · 2026-11-06 · Preuve de sty-143 : fusion back `d0067c5` (--no-ff), porte : `Tests run: 1999, Failures: 1` = le bug-007 connu, build 0. Un cycle par `agf-studio.code-clones.interval` (30 s par défaut) : un clone lié est avancé en fast-forward seulement, sur place, `revision` et `lastReadAt` mis à jour ; une relecture en échec garde le clone et note `lastReadError` code-token-refused ou remote-unreachable ; un repository en `echec` est recloné au cycle suivant ; au démarrage, le dossier de préparation, les dossiers sans nom lié et les noms liés sans clone complet sont nettoyés ou reclonés ; un nom lié que le vault ne déclare plus est délié et son clone supprimé, jamais sur un échec de lecture de la liste déclarée. Un remote réécrit de force laisse le clone intact (prouvé). Revue R4 : un premier tour de correction (P1 : un test Spring liant un espace `demo` lançait le nettoyage de démarrage sur le vrai `~/.agf-studio/data` du développeur), corrigé par l'interrupteur `agf-studio.code-clones.enabled` (vrai par défaut), chaque contexte de test pointant `agf-studio.code-clones.data-directory` sur `target/test-code-clones` et désactivant l'ordonnanceur ; puis fusion après la relecture. [hypothèse] Suites : connexion allumée sans `local-spaces`, l'ordonnanceur ne fait rien (le profil partagé n'a ni relecture, ni reprise, ni nettoyage au démarrage : une prochaine story doit lui fournir les espaces de l'agrégat) ; un remote réécrit est noté `remote-unreachable` faute d'autre valeur dans l'énumération du contrat ; un jeton absent à la relecture est noté `code-token-refused` ; un dossier lié qui n'est pas un clone lisible reste `clonage` jusqu'au délien ; `lastReadError` n'existe qu'en mémoire ; un dossier `.staging` lui-même lien symbolique serait suivi ; aucun contexte Spring n'exerce le vrai câblage de l'ordonnanceur car tous le désactivent ; un DELETE derrière une longue relecture attend puis répond 503 alors que son worker reste bloqué sur le verrou.
  - Raison : Les critères sont vérifiés par la porte de la fusion et la revue R4.
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d3** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
