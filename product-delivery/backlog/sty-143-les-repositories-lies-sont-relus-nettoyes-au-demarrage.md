---
id: sty-143
type: story
title: "Les repositories liés sont relus, nettoyés au démarrage et verrouillés"
status: in-progress
template_version: 4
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

## Limites

- À ne pas modifier : la route `refresh` ; les branches principales (ftr-004#d30) ; le volume du profil partagé (architecture#q45) ; l'interface (sty-144).

## Références

- adr-023, contrat `space-code-repositories` de ftr-004, ftr-004#d37

## Décisions

- **d1** · 2026-11-06 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
