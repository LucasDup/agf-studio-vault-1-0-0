---
id: req-023
type: requirement
title: Afficher le graphe global des artefacts d'un vault
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-015
features: [ftr-016]
replaces: null
adrs: []
---

# req-023 · Afficher le graphe global des artefacts d'un vault

## Requirement

Quand l'utilisateur demande le graphe global d'un vault ouvert, le système doit afficher un point par artefact du vault et un trait orienté par paire source-cible distincte issue des champs de lien du frontmatter, sans auto-lien ni citation du corps.

Si la lecture échoue ou ne peut être achevée dans son délai, alors le système doit signaler une indisponibilité réessayable sans présenter un graphe partiel comme complet.

Si l'utilisateur ne peut pas lire le vault demandé, alors le système doit refuser le graphe sans en révéler les artefacts ni les liens.

## Critères d'acceptation

### ac1 · Un point par artefact, un trait par lien

```gherkin
Étant donné un vault de trois artefacts A, B et C, où les champs de lien du frontmatter de A citent B et ceux de B citent C
Quand l'utilisateur demande le graphe global
Alors le graphe contient trois points et deux traits
Et un trait relie A à B et un trait relie B à C
```

### ac2 · Un artefact sans lien

```gherkin
Étant donné un vault de deux artefacts A et B sans aucun lien
Quand l'utilisateur demande le graphe global
Alors le graphe contient deux points isolés et aucun trait
```

### ac3 · Aller à un artefact

```gherkin
Étant donné le graphe global affiché
Quand l'utilisateur choisit le point de l'artefact A
Alors la page de A s'affiche
```

### ac4 · Un lien vers un ID absent du vault `[hypothèse]`

```gherkin
Étant donné un vault de deux artefacts A et B, où A cite B et cite aussi `ftr-901`, absent du vault
Quand l'utilisateur demande le graphe global
Alors le graphe contient un point « ftr-901 » marqué introuvable, en plus des points A et B
Et un trait relie A à ce point
```

### ac5 · Deux champs qui lient la même paire

```gherkin
Étant donné un vault de deux artefacts A et B, où A cite B dans deux champs de lien différents
Quand l'utilisateur demande le graphe global
Alors un seul trait relie A à B
```

### ac6 · Un vault sans artefact

```gherkin
Étant donné un vault qui ne contient aucun artefact
Quand l'utilisateur demande le graphe global
Alors le système dit que le vault ne contient aucun artefact
Et aucun point ni trait n'est affiché
```

### ac7 · Une lecture indisponible ne devient pas un graphe vide

```gherkin
Étant donné un vault autorisé dont la lecture du graphe échoue ou dépasse son délai
Quand l'utilisateur demande le graphe global
Alors le système indique « Le graphe est indisponible. » et propose de réessayer
Et aucun graphe partiel ni message de vault vide n'est présenté
```

Traitement issu d'adr-015, formulé pour ce parcours [hypothèse].

### ac8 · Un vault non autorisé ne révèle aucun graphe

```gherkin
Étant donné un utilisateur sans accès en lecture au vault demandé
Quand il demande son graphe global
Alors l'accès est refusé sans afficher ni lire ses artefacts et ses liens
Et aucun graphe d'un autre vault ne le remplace
```

Application des droits existants de l'espace, sans droit nouveau [hypothèse].

### ac9 · Une réponse ancienne ne remplace pas le vault courant

```gherkin
Étant donné une lecture du graphe de A en cours
Quand l'utilisateur quitte A pour ouvrir le vault B avant la fin de cette lecture
Alors aucun point ni trait de A ne s'affiche dans B
Et seule la lecture de B peut remplir son graphe
```

Isolation du vault courant et réponse périmée, précisées par la revue ftr-016#d1 [hypothèse].

### ac10 · Deux artefacts qui se citent l'un l'autre

```gherkin
Étant donné deux artefacts A et B dont les champs de lien du frontmatter se citent réciproquement
Quand l'utilisateur demande le graphe global
Alors le graphe contient deux points, A et B
Et un trait va de A à B et un autre de B à A
```

### ac11 · Un artefact qui se cite lui-même

```gherkin
Étant donné un vault contenant seulement A dont un champ de lien contient son propre ID
Quand l'utilisateur demande le graphe global
Alors le graphe contient le point A et aucun trait
```

### ac12 · Une citation dans le corps n'est pas un lien

```gherkin
Étant donné deux artefacts A et B sans champ de lien entre eux
Et le corps Markdown de A cite B
Quand l'utilisateur demande le graphe global
Alors le graphe contient les deux points A et B sans trait entre eux
```

## Sources

- cap-navigation#d1 et adr-016 : seuls les champs de lien du frontmatter constituent des liens ; les citations dans le corps sont exclues [document].
- adr-015 : lecture complète ou indisponible, processus et échéance bornés [document].
- req-022#ac8 et req-022#ac9 : conventions du graphe local pour les liens réciproques et les auto-liens [document], confirmées dans agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/GetArtifactGraphService.java [observé] ; reprises pour le graphe global [hypothèse].
- prd#d44 : graphe global dans la tranche partagée ; prd#d52 : navigateur sur poste de travail, clavier et accessibilité [document].

## Hors périmètre

- Filtrer le graphe par type ou par statut : aucune opportunity ne le demande.
- Le product owner d'agf-studio dit le graphe global « plus pour le plaisir qu'autre chose » `[déclaré]` (opp-015).

## Décisions

- **d1** · 2026-11-02 · Revue initiale de ftr-016#d1 : « Lecture échouée ou réponse ancienne après changement de vault — un résultat partiel ou étranger peut passer pour complet » et « demande sans autorisation du vault — des identités et relations peuvent être révélées ». Les cas ac7 à ac9 précisent les issues d'échec et d'isolation du même graphe [hypothèse], sous adr-015 et les droits existants ; aucun filtre ni droit nouveau n'est introduit.
  - Raison : Correction du requirement proposed par agf-capability à la demande de la revue agf-review, avant découpage de ftr-016.
  - Décidé par : exécution headless
- **d2** · 2026-11-02 · [déclaré] À la demande du coordinateur de réconcilier la sémantique avec le graphe local, ac10 et ac11 explicitent les liens réciproques et l'omission des auto-liens, à partir de req-022#ac8/ac9 et du code existant ; ac12 explicite l'exclusion des citations du corps d'adr-016. La reprise de ces conventions au graphe global reste soumise à la revue de ftr-016 [hypothèse].
  - Raison : Suite au constat ftr-016#d1 sur les conventions ambiguës ; le requirement est proposed, ses critères antérieurs gardent leur numéro, aucun filtre type/statut ni cible mobile n'est ajouté.
  - Décidé par : exécution headless
