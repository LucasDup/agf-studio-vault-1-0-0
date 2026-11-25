---
id: req-087
type: requirement
title: Restaurer la lecture dans le seul espace courant
status: active
template_version: 1
kind: functional
provenance: null
slice: navigation
opportunities: []
features: [ftr-012]
replaces: null
adrs: []
---

# req-087 · Restaurer la lecture dans le seul espace courant

## Requirement

Quand l'utilisateur masque puis restaure la lecture dans un espace ouvert, le système doit conserver en mémoire les onglets, leur sélection et leurs positions de lecture, sans exposer cet état dans un autre espace ; une cible explicite prime sur la position mémorisée et seule la dernière lecture demandée pour cet onglet fait foi, sans qu'une réponse devenue obsolète puisse modifier la navigation courante.

## Critères d'acceptation

### ac1 · Masquer puis restaurer la lecture

```gherkin
Étant donné deux onglets ouverts à des passages différents
Quand le panneau central est masqué puis restauré par « Afficher la lecture »
Alors les deux onglets, leur ordre, leur sélection et leurs positions sont retrouvés
Et l'arbre et la recherche restent utilisables pendant le masquage
Et le focus passe au contrôle de restauration au masquage puis à l'onglet actif à la restauration
```

### ac2 · Donner priorité à la cible explicite

```gherkin
Étant donné le panneau central masqué avec plusieurs positions mémorisées
Quand l'utilisateur ouvre un artefact avec une ancre explicite depuis une adresse ou un lien
Alors ce panneau revient sur la cible explicite selon req-086
Et les positions des autres onglets restent conservées
Et sans ancre explicite la position mémorisée de l'artefact est restaurée après son rendu
```

### ac3 · Revalider la lecture restaurée

```gherkin
Étant donné un artefact supprimé pendant le masquage
Quand l'utilisateur restaure son onglet
Alors le détail est relu et l'artefact apparaît indisponible
Et son ancien corps n'est pas présenté comme courant
Et une erreur réseau présente une erreur réessayable et non une absence
```

### ac4 · Isoler les espaces

```gherkin
Étant donné une recherche, des onglets, une lecture masquée et une réponse réseau en attente dans l'espace A
Quand l'utilisateur ouvre l'espace B
Alors B ne montre aucun onglet, recherche, position ou contenu de A, même après l'arrivée de la réponse tardive
Et B ouvre son aperçu ou la cible explicite de son adresse
Et revenir à A réinitialise la navigation, sauf la cible explicitement portée par l'adresse
Et un rechargement ne promet aucune restauration au-delà de cette adresse
```

### ac5 · Faire prévaloir la dernière lecture demandée

```gherkin
Étant donné une lecture R1 en attente puis une lecture R2 demandée pour le même artefact, de même clé dans le même espace et le même onglet
Quand R1 se termine après la demande de R2, par un succès ou une erreur
Alors cette réponse de R1 ne remplace ni le contenu ni l'état de lecture correspondant à R2
Et cette priorité reste la même que R2 soit encore en attente ou ait abouti à un contenu, une absence ou une erreur réessayable
Et après un succès de R2 avec la version 2, un succès tardif de R1 avec la version 1 ou une erreur tardive de R1 laisse la version 2 affichée
Et après une absence ou une erreur de R2, aucun succès ou erreur tardif de R1 ne remplace cet état ni ne réaffiche un ancien contenu
Et aucune réponse de R1 ne change la sélection, l'adresse, le focus ou la position de lecture courants
```

### ac6 · Préserver la navigation après une lecture devenue obsolète

```gherkin
Étant donné une lecture de l'artefact X en attente dans un espace
Quand l'utilisateur ferme l'onglet de X ou sélectionne un autre onglet Y avant la fin de cette lecture, puis reçoit son succès ou son erreur
Alors cette réponse ne rouvre pas l'onglet fermé et ne sélectionne pas X
Et elle ne remplace ni le contenu ni l'état du panneau courant, même si celui-ci est revenu à l'aperçu après fermeture du dernier onglet
Et elle ne change ni l'adresse, ni le focus, ni la position de lecture courants, ni la visibilité du panneau
Et si X a été fermé puis rouvert entre-temps, seule la lecture demandée pour cette nouvelle ouverture peut déterminer son contenu et son état
```

## Sources

- Mission 01 du 2026-10-29 : conservation en mémoire et isolation des espaces [déclaré] ; sc-017 [document].
- Revue indépendante ID04-F1 et mission 07 du 2026-10-29 : priorité observable entre lectures du même espace et de la même clé, y compris après changement de navigation [document].

## Hors périmètre

- Conversation, brouillons et agent en cours restent dans req-079 et req-080, livrés par ftr-011.

## Décisions

- **d1** · 2026-10-29 · Validation indépendante ID04 : structure et périmètre solides ; couverture des cas limites mince. Constat moyen : la priorité entre réponses successives du même artefact dans le même espace n'est pas spécifiée. La checklist des requirements n'est pas confirmée.
  - Raison : [document] ac3 exige une relecture lors de la restauration et distingue suppression et erreur ; ac4 isole les espaces. Deux restaurations peuvent lire deux versions successives, puis recevoir R2 avant R1 : aucun critère ne dit que R1 ne doit plus remplacer le résultat de R2. Ajouter un critère observable de réponse obsolète sans prescrire de mécanisme technique et le couvrir dans sty-075. Conserver tous les critères existants.
  - Décidé par : reviewer
- **d2** · 2026-10-29 · [document] Correction proposée pour ID04-F1 : ac5 fixe la priorité de la dernière lecture demandée pour le même espace, la même clé et le même onglet ; ac6 empêche une réponse devenue obsolète de modifier la navigation après fermeture, changement de sélection ou réouverture. ac1 à ac4 restent inchangés, notamment l'isolation entre espaces.
  - Raison : Mission 07 et revue ID04 : préciser le résultat observable sans imposer d'annulation, d'identifiant de requête ou autre mécanisme. La décision indépendante d1 est conservée ; cette correction d'auteur ne confirme pas la checklist et attend la nouvelle revue indépendante.
  - Décidé par : analyste, correction de spécification
- **d3** · 2026-10-29 · Verdict global : excellent — relecture indépendante ID08 : ID04-F1 est résolu par ac5 et ac6 ; la checklist du requirement passe.
  - Raison : [document] Revue des six combinaisons R2 terminé/R1 tardif, des deux issues pendant R2 en attente et des fermetures, sélection et réouverture. ac1 à ac4 et leurs effets sont conservés. Aucune solution technique imposée, aucun test exécuté. Cette nouvelle conclusion porte sur la correction07 ; d1 et d2 restent immuables.
  - Décidé par : reviewer
- **d4** · 2026-11-01 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par coordinateur (sous mandat du product owner ; req-087 ne remplace rien et n'a pas de provenance)
  - Décidé par : coordinateur (sous mandat du product owner ; req-087 ne remplace rien et n'a pas de provenance)
