---
id: req-109
type: requirement
title: Naviguer dans un arbre Méthode et dossiers du vault
status: active
template_version: 4
kind: functional
provenance: null
slice: navigation
opportunities: []
features: []
replaces: req-076
adrs: []
---

# req-109 · Naviguer dans un arbre Méthode et dossiers du vault

## Requirement

Tant qu'un espace est ouvert, le système doit présenter à gauche un arbre dépliable séparant Méthode et les dossiers racine du vault, écrits tels que la liste des artefacts les renvoie, avec les artefacts du vault rangés dans les dossiers de leur chemin et les entrées Équipe des agents, Artefacts et cycles de vie, Personnalisation dans Méthode.

## Critères d'acceptation

### ac1 · Les sections

```gherkin
Étant donné un espace contenant une capability dans product-knowledge et une feature dans product-delivery
Quand l'utilisateur ouvre cet espace
Alors l'arbre présente Méthode, product-delivery et product-knowledge
Et la capability est accessible sous product-knowledge
Et la feature est accessible sous product-delivery
Et Méthode présente Équipe des agents, Artefacts et cycles de vie et Personnalisation
```

### ac2 · Replier puis déplier une section

```gherkin
Étant donné la section product-knowledge dépliée
Quand l'utilisateur la replie puis la déplie
Alors ses artefacts sont à nouveau accessibles dans l'arbre
Et les sections Méthode et product-delivery restent accessibles
```

### ac3 · Ranger les artefacts par dossier du chemin

```gherkin
Étant donné la liste des artefacts avec leur type et leur chemin
Quand l'arbre est affiché
Alors chaque artefact est rangé dans les dossiers de son chemin, chaque nom de dossier écrit comme dans le chemin
Et aucun dossier n'est renommé : un sous-dossier comme `journeys` ou `adrs` est écrit `journeys` ou `adrs`, jamais d'un nom d'affichage
Et aucun groupe de type ni groupe de remplacement n'est ajouté par l'arbre, y compris pour un chemin hors de product-knowledge et de product-delivery
Et un document vivant est rangé dans le dossier de son chemin comme tout autre artefact
Et le dossier d'une feature est écrit par son nom de dossier seul, sans le titre de la feature
Et ces dossiers restent des groupes non ouvrables comme artefacts
Et la clé d'un artefact n'est pas répétée à côté de son titre quand elle lui est identique
Et les clés canoniques et les chemins ne changent pas
Et aucun fichier technique absent de la liste ne devient un artefact
Et chacune des trois entrées Méthode ouvre au centre les explications de la méthode installée, décrites par req-083
```

### ac4 · Distinguer attente, erreur et absence

```gherkin
Étant donné une liste en chargement, en échec ou chargée sans artefact
Quand l'utilisateur consulte l'arbre
Alors ces états portent respectivement une attente, une erreur avec Réessayer ou une indication de section vide
Et les sections, la recherche et le retour à l'aperçu restent accessibles
Et un échec ne présente pas les artefacts d'un autre espace
```

### ac5 · Placer les accès dans leur contexte

```gherkin
Étant donné un espace et un artefact possédant des entrées courantes ou historiques
Quand l'utilisateur parcourt la navigation et ouvre cet artefact
Alors Repositories liés est accessible sous Méthode
Et aucun accès global Tous les artefacts ou Journal des décisions n'est affiché
Et le journal de cet artefact présente ses seules entrées, historiques comprises
Et les comptes et le filtre de statut ouvrent encore la liste filtrée
Et les artefacts restent accessibles par arbre et recherche
```

### ac6 · Ranger les dossiers par ordre alphabétique à chaque niveau

```gherkin
Étant donné un arbre dont les dossiers racine sont product-knowledge et product-delivery
Quand l'arbre est affiché
Alors, à chaque niveau, les dossiers sont rangés par ordre alphabétique de leur nom tel qu'il est écrit, avec la collation française
Et product-delivery précède product-knowledge, après Méthode
Et les artefacts d'un dossier gardent leur ordre, celui du nom de fichier de leur chemin puis de leur clé, et précèdent les sous-dossiers
```

### ac7 · Écrire le titre sur la ligne de chaque artefact

```gherkin
Étant donné un artefact, vivant ou non, que la liste renvoie avec son titre
Quand l'arbre est affiché
Alors sa ligne écrit ce titre
Et aucun libellé tiré du nom de fichier n'est écrit à la place
```

## Sources

- Décision du product owner d'agf-studio, 2026-11-11 [déclaré] : « the file tree on the left > I don't want intelligence from studio as it should read a clean file tree from method. » ; réponses à `sty-148#q1` et `sty-148#q3` (le titre de chaque ligne, dossiers par ordre alphabétique à chaque niveau).
- Décision du product owner d'agf-studio, 2026-11-11 [déclaré], réponse à `sty-148#d4` (option « Drop them too ») : les noms d'affichage des sous-dossiers du front sont retirés aussi.
- Remplace `req-076`, dont les critères ac2, ac4 et ac5 sont repris à l'identique ; ac1 et ac3 changent, ac6 et ac7 s'ajoutent.
- Demande déposée à agf-method pour fournir les noms d'affichage de l'arbre : umbrella `delivery/inbox/feedback.md`, puce du 2026-11-11 « links artefacts renvoie une liste plate avec un path », commit `db28527` [document].

## Hors périmètre

- Les noms d'affichage des dossiers racine, un groupe « Autres artefacts », le titre d'une feature sur son dossier et le libellé d'un document vivant par son nom de fichier : retirés jusqu'à ce que la méthode les fournisse.
- Le contenu explicatif de Méthode est un comportement distinct.
- La recherche : `req-110`.

## Décisions

- **d1** · 2026-11-11 · Passage à active : ligne « If `replaces` is set, the replaced requirement becomes `retired` in the same change. » tient, req-109 remplace req-076, qui devient retiré dans le même changement. Ligne « If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed. » sans objet : aucune provenance n'est portée par req-109. Relecture indépendante R03 du 2026-11-11 : ac1 à ac7 de req-109 tiennent, chacun avec une spec nommée, et sty-148 est done. Verdict du reviewer, consigné par l'exécution headless depuis la revue R03.
  - Raison : Revue R03 : tous les critères de req-109 tiennent ; sty-148, qui les cite tous, est done.
  - Décidé par : reviewer
- **d2** · 2026-11-11 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
