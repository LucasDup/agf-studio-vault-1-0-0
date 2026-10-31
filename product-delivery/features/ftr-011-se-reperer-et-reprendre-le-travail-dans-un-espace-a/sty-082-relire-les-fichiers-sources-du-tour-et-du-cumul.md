---
id: sty-082
type: story
title: "Relire les fichiers sources du tour et du cumul"
status: in-progress
template_version: 4
requirements: [req-084, req-085]
depends_on: [sty-081]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-082 · Relire les fichiers sources du tour et du cumul

## Description

Présenter le diff source unifié et le patch original, en distinguant un tour de la portée entière de OK.

## Critères d'acceptation

- `req-084#ac1` — Relire un tour modificateur.
- `req-084#ac2` — Choisir un commit antérieur.
- `req-085#ac1` — Relire tous les changements.
- `req-085#ac2` — Ne pas valider seulement le commit consulté.
- `req-085#ac3` — Relire une correction.

### c1 · Fichiers particuliers

```gherkin
Étant donné des changements de frontmatter, création, suppression, renommage pur et binaire
Quand le diff est consulté
Alors chaque fichier est accessible avec sa nature et le patch original reste disponible
```

### c2 · Lecture accessible

```gherkin
Étant donné un diff contenant du HTML hostile et des marqueurs de fin de ligne
Quand il est lu au clavier et au lecteur d’écran
Alors le contenu reste inerte, les commandes sont accessibles et les marqueurs restent lisibles dans le patch original
```

## Limites

Les commits consultés sont ceux approuvés après relecture indexée, pas des commits automatiques par tour. La première vue d’approbation indexée est livrée par sty-085 ; cette story conserve la consultation historique et cumulée.

Les critères des requirements restent entiers. Cette story ne vaut ni acceptation de la feature ni preuve de ses autres tranches. Les décisions de navigation et de reprise déjà acceptées restent applicables.

## Références

- sc-014
- adr-080
- adr-085 (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- ftr-011 — conversation-review.yaml

## Décisions

- **d1** · 2026-10-29 · Verdict global : bon pour la revue de spécification de mission 30. Structure correcte, tranche cohérente, critères cités ou vérifications propres décidables, références résolues et hypothèses couvertes par les choix explicites. La checklist documentaire passe ; statut draft conservé tant que la feature n'est pas acceptée.
  - Raison : [document] Sept critères et vérifications ; source de tour/cumul, binaires, renommages, accessibilité et contenu hostile selon adr-080. Dépend de sty-081 ; les essais du paquet ne prouvent pas le rendu Angular du produit. Aucune preuve d'exécution des critères ni autorisation de démarrage ne découle de ce verdict.
  - Décidé par : reviewer
- **d2** · 2026-10-29 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-10-29 · Mission47 : les commits historiques consultés ont été approuvés après relecture indexée ; le cumul précède Terminer et publier. La première vue d’approbation est dans sty-085. Critères de lecture et contrôle du rendu conservés, sans commit automatique.
  - Raison : Réconciliation des citations req-084/085 après changement explicite du cycle Git.
  - Décidé par : analyste, auteur mission 47
- **d4** · 2026-10-29 · Mission53, revue indépendante du périmètre local : Verdict global : bon. Structure et contenu corrects ; checklist de préparation satisfaite, critères finis/vérifiables et tranche bornée.
  - Raison : Sept contrôles de diff source, complets et sûrs ; consultation des seuls commits approuvés et cumul, distincte du stage085. Revue de spécification sous délégation, pas exécution des critères ni clôture.
  - Décidé par : reviewer
- **d5** · 2026-10-29 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d6** · 2026-11-01 · Passage en cours : la relecture du cumul et du diff d'un commit approuvé (manifeste par fichier, patch original, nature des fichiers : renommage, binaire, suppression) est fusionnée sur main du back (234dcec) et du front (1c1ad7a) et poussée, après revues indépendantes « mergeable » (rapports 03e, 03g). c1 est couvert sur le manifeste et le patch original ; c2 l'est pour le contenu inerte et les marqueurs de fin de ligne ; l'usage au clavier et au lecteur d'écran reste à vérifier avant done. Écart accepté pour cette tranche : la liste des commits approuvés vit dans la session du navigateur (pas de turnId), une liste côté back est en cours.
  - Raison : [observé] suites vertes sur les deux main (570 tests back, 338 specs front) ; sous le mandat du product owner pour les lignes de gate des stories.
  - Décidé par : coordinateur (sous mandat du product owner)
