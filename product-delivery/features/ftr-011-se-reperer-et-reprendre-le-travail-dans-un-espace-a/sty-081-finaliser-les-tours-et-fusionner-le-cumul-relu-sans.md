---
id: sty-081
type: story
title: "Finaliser les tours et fusionner le cumul relu sans doublon"
status: in-progress
template_version: 4
requirements: [req-085]
depends_on: [sty-085]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-081 · Finaliser les tours et fusionner le cumul relu sans doublon

## Description

Terminer explicitement le workflow approuvé en synchronisant main, fusionnant et publiant, avec arrêt explicite sur conflit ou échec.

## Critères d'acceptation

- `req-085#ac1` — Relire tous les changements.
- `req-085#ac2` — Ne pas valider seulement le commit consulté.
- `req-085#ac3` — Relire une correction.

### c1 · Révision périmée

```gherkin
Étant donné une fin de workflow demandée sur un HEAD attendu
Quand le HEAD de l’évolution change avant son traitement
Alors la demande est refusée sans intégration
Et une avance distante de main est synchronisée seulement en fast-forward propre, jamais par rebase, stash ou écrasement
```

### c2 · Reprise idempotente

```gherkin
Étant donné un arrêt entre commit, persistance et publication
Quand le traitement reprend
Alors le même tour ou la même opération de fusion ne crée pas un second commit ni une seconde intégration
```

**Différé — phase persistante uniquement.** Ce critère reste non vérifié ; il ne passe pas grâce à un test en mémoire et ne fait pas partie de la recette locale autorisée par le choix utilisateur.


### c3 · Diff incomplet

```gherkin
Étant donné un manifeste ou un patch dépasse les limites ou échoue
Quand la relecture est demandée
Alors l’indisponibilité est explicite et OK reste interdit
```

### c4 · Répétition dans le même processus

```gherkin
Étant donné une fin de workflow explicitement demandée puis répétée dans le même processus
Quand la synchronisation, fusion et publication sont traitées
Alors une seule opération est conservée et published exige la preuve du résultat distant
Et un conflit arrête sans résolution automatique et ouvre un vrai point produit par le rôle propriétaire
Et push rejeté ou sans réponse reste un échec ou une issue inconnue, jamais un succès local-only
```

### c5 · Arrêt sans reprise inventée

```gherkin
Étant donné un arrêt du serveur pendant une écriture ou une fusion
Quand le service redémarre
Alors les anciens agents sont arrêtés avant toute nouvelle écriture ou celle-ci est refusée
Et les fichiers et commits restent sur disque sans suppression, rejeu ou déclaration de réussite de l’ancienne opération
Et aucune ancienne conversation n’est reconstituée
```

## Limites

Les critères des requirements restent entiers. Cette story ne vaut ni acceptation de la feature ni preuve de ses autres tranches. Les décisions de navigation et de reprise déjà acceptées restent applicables.

## Références

- adr-081 — mémoire locale ; c2 différé et non réussi.
- adr-084 — publication explicite, prioritaire sur les clauses historiques de commit automatique (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts).
- ftr-011 — evolution-workflow.yaml, opérations completeEvolution et getEvolutionCompletion.
- sc-014
- adr-084 (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- adr-086 (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- adr-085 (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- ftr-011 — conversation-review.yaml

## Décisions

- **d1** · 2026-10-29 · Verdict global : bon pour la revue de spécification de mission 30. Structure correcte, tranche cohérente, critères cités ou vérifications propres décidables, références résolues et hypothèses couvertes par les choix explicites. La checklist documentaire passe ; statut draft conservé tant que la feature n'est pas acceptée.
  - Raison : [document] Six critères et vérifications ; cumul, crash et file de fusion selon adr-078. Publication ambiguë et rollback sûr sont explicités ; aucun test Git/runtime déduit. Aucune preuve d'exécution des critères ni autorisation de démarrage ne découle de ce verdict.
  - Décidé par : reviewer
- **d2** · 2026-10-29 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-10-29 · Phase locale mission 44 : c2 reste textuellement conservé et différé, non testé/non réussi ; c4 garde l’idempotence dans le processus, c5 interdit une reprise inventée et protège les fichiers au redémarrage. Les trois critères req-085 et c1/c3 restent entiers. Publication locale annoncée après réussite Git ; aucun push ou état durable simulé.
  - Raison : Choix utilisateur explicite sans base ; nouvelle portée à revoir indépendamment avant ready et toute exception de clôture.
  - Décidé par : analyste, auteur mission 44
- **d4** · 2026-10-29 · Mission47 : dépend de sty-085 pour des commits approuvés ; finalisation explicite synchronise main en FF-only propre, fusionne et pousse. c1 vérifie la tête d’évolution attendue et une synchronisation non destructive ; c4 vérifie opération répétée, preuve distante et arrêt sur conflit avec vrai point produit. c2 reste intact, différé/non réussi ; c3/c5 conservés. Aucune résolution automatique, publication locale-only ou réussite de push inventée.
  - Raison : Même tranche d’intégration, nouvelle portée utilisateur ; ancien verdict historique inchangé et recontrôle ciblé requis.
  - Décidé par : analyste, auteur mission 47
- **d5** · 2026-10-29 · Mission53, revue indépendante du périmètre local : Verdict global : bon. Structure et contenu corrects ; checklist de préparation satisfaite, critères finis/vérifiables et tranche bornée.
  - Raison : Huit contrôles dont c2 persistant différé/non passé ; dépend085, HEAD attendu, sync FF-only, publication prouvée, conflit/point et restart honnête. Revue de spécification sous délégation, pas exécution des critères ni clôture.
  - Décidé par : reviewer
- **d6** · 2026-10-29 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d7** · 2026-11-01 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur (mandat du product owner, 2026-10-31)
  - Décidé par : coordinateur (mandat du product owner, 2026-10-31)
- **d8** · 2026-11-01 · Passage en cours : le cumul des changements approuvés (GET /conversations/{id}/review, scope cumulative, mergeReady), le diff par commit et la barrière « Terminer et publier » sur mergeReady sont fusionnés sur main du back (234dcec) et du front (1c1ad7a) et poussés, après revues indépendantes « mergeable » (rapports 03e, 03g). c3 et req-085#ac1–ac3 sont couverts par des tests exécutés ; c1, c4, c5 restent à confirmer par une vérification indépendante contre main avant done ; c2 reste différé (d3, d4).
  - Raison : [observé] suites vertes sur les deux main (570 tests back, 338 specs front) ; sous le mandat du product owner pour les lignes de gate des stories.
  - Décidé par : coordinateur (sous mandat du product owner)
