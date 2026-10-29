---
id: sty-081
type: story
title: "Finaliser les tours et fusionner le cumul relu sans doublon"
status: draft
template_version: 4
requirements: [req-085]
depends_on: [sty-078]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-081 · Finaliser les tours et fusionner le cumul relu sans doublon

## Description

Finaliser les tours et faire approuver le cumul entier dans le processus local, avec commits sur disque et répétitions idempotentes tant que ce processus vit.

## Critères d'acceptation

- `req-085#ac1` — Relire tous les changements.
- `req-085#ac2` — Ne pas valider seulement le commit consulté.
- `req-085#ac3` — Relire une correction.

### c1 · Révision périmée

```gherkin
Étant donné une relecture suivie d’une avance de main pendant la file de fusion
Quand OK est traité
Alors une nouvelle relecture est requise même sans conflit et rien de périmé n’est accepté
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
Étant donné un callback terminal répété ou deux OK sur la même révision dans le même processus
Quand la finalisation ou la fusion locale est traitée
Alors le backend conserve un seul commit par tour modificateur et une seule opération de fusion
Et le résultat indique local-only après réussite, jamais avant le contrôle des secrets et de Git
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

- adr-081 — limite locale explicite ; c2 différé et non réussi.
- sc-014
- adr-048
- adr-049
- adr-078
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
