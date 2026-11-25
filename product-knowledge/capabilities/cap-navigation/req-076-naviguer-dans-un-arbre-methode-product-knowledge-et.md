---
id: req-076
type: requirement
title: Naviguer dans un arbre Méthode, Product Knowledge et Product Delivery
status: retired
template_version: 1
kind: functional
provenance: null
slice: navigation
opportunities: []
features: [ftr-012]
replaces: null
adrs: []
---

# req-076 · Naviguer dans un arbre Méthode, Product Knowledge et Product Delivery

## Requirement

Tant qu'un espace est ouvert, le système doit présenter à gauche un arbre dépliable séparant Méthode, Product Knowledge et Product Delivery, avec les artefacts du vault dans leur section respective et les entrées Équipe des agents, Artefacts et cycles de vie, Personnalisation dans Méthode.

## Critères d'acceptation

### ac1 · Les trois sections

```gherkin
Étant donné un espace contenant une capability dans product-knowledge et une feature dans product-delivery
Quand l'utilisateur ouvre cet espace
Alors l'arbre présente Méthode, Product Knowledge et Product Delivery
Et la capability est accessible sous Product Knowledge
Et la feature est accessible sous Product Delivery
Et Méthode présente Équipe des agents, Artefacts et cycles de vie et Personnalisation
```

### ac2 · Replier puis déplier une section

```gherkin
Étant donné la section Product Knowledge dépliée
Quand l'utilisateur la replie puis la déplie
Alors ses artefacts sont à nouveau accessibles dans l'arbre
Et les sections Méthode et Product Delivery restent accessibles
```

### ac3 · Ranger les artefacts par dossier source

```gherkin
Étant donné la liste des artefacts avec leur type et leur chemin source
Quand l'arbre est affiché
Alors Product Knowledge précède Product Delivery après Méthode
Et les artefacts living apparaissent directement dans la racine indiquée par leur chemin source, sans dossier intermédiaire
Et leur libellé conserve la casse du nom de fichier source : ARCHITECTURE, DESIGN, EXPERIENCE, PRD, PRODUCT-GLOSSARY
Et les autres artefacts sont rangés dans les dossiers de leur chemin source, sans groupe de type ajouté par l'arbre
Et ces dossiers restent des groupes non ouvrables comme artefacts
Et la clé d'un artefact n'est pas répétée à côté de son libellé quand elle lui est identique
Et les clés canoniques et les chemins source ne changent pas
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

## Sources

- Direction explicite du product owner du 2026-10-29, complément de mission 24 : feuilles living directement sous leur racine, casse source conservée ; ids patterns et noms source vérifiés, sans déplacement ni changement d’ID.

- Navigation retenue le 2026-10-29, `experience#d19`, coque `sc-017` [document].

- Navigation par dossiers source sans type synthétique et clé redondante masquée, `experience#d29` [document] ; les trois entrées Méthode ouvrent les explications de la méthode installée, `ftr-011#d8` [document].

## Hors périmètre

- Les chemins source déterminent la racine et les dossiers de l'arbre ; les types living de la méthode installée sont des feuilles directement sous leur racine, selon ac3. Repositories liés est sous Méthode et le journal est dans le contexte de son artefact ; l’historique reste dans la lecture ; aucun nouveau graphe n'est requis ici.
- Le contenu explicatif de Méthode est un comportement distinct.

## Décisions

- **d1** · 2026-11-01 · ac3 aligné sur le livré : l'arbre range les artefacts par les dossiers de leur chemin source sans groupe de type ajouté (experience#d29), les cinq living sont des feuilles à la racine avec leur casse, et chacune des trois entrées Méthode ouvre les explications de la méthode installée (req-083, ftr-011#d8) au lieu de « Explications à venir ». La clé redondante est masquée. Les puces « Hors périmètre » et « Sources » suivent. Approuvé par le product owner le 2026-11-01 [déclaré].
  - Raison : Le critère décrivait un état antérieur de l'écran : deux de ses lignes contredisaient experience#d29 et ftr-011#d8.
  - Décidé par : analyst
- **d2** · 2026-11-01 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par analyst (mandat du product owner)
  - Décidé par : analyst (mandat du product owner)
- **d4** · 2026-11-11 · [déclaré] Ce requirement est remplacé par req-109 (product owner d'agf-studio, 2026-11-11) : l'arbre écrit les dossiers tels que la liste de la méthode les renvoie, sans nom d'affichage des racines ni groupe « Autres artefacts », dossiers par ordre alphabétique à chaque niveau, avec le titre sur la ligne de chaque artefact et sans cas particulier pour un document vivant. Le product owner : « the file tree on the left > I don't want intelligence from studio as it should read a clean file tree from method. » Les critères ac1 et ac3 changent ; ac2, ac4 et ac5 sont repris à l'identique (noms des racines mis à jour dans ac2). req-076 devient `retired` quand req-109 devient `active`, c'est-à-dire quand sty-148 est `done`. Les règles d'affichage reviennent quand la méthode fournit les noms d'affichage de l'arbre : demande déposée dans l'inbox de l'umbrella agf-factory (delivery/inbox/feedback.md, puce du 2026-11-11 « links artefacts renvoie une liste plate avec un path », commit db28527).
  - Raison : Un critère change : c'est un nouveau requirement qui remplace celui-ci (agf-capability, étape 4), non une suspension en place ; req-076#d3 disait à tort que des critères ne s'appliquaient plus alors que le requirement restait actif.
  - Remplace : req-076#d3
  - Décidé par : product owner d'agf-studio
_1 décision remplacée, voir l'historique._

- **d5** · 2026-11-11 · Passage à retired : ligne « Either replaced by an `active` requirement (that requirement names it in `replaces`), or every feature in `features` is `dropped`, or the behaviour was removed by a `done` feature. » tient : req-109 est `active` et nomme req-076 dans `replaces`. Ligne « The file is kept, never deleted. » tient : le fichier reste. Verdict du reviewer, consigné par l'exécution headless depuis la revue R03.
  - Raison : req-109, qui remplace req-076, est active depuis la clôture de sty-148 (revue R03).
  - Décidé par : reviewer
- **d6** · 2026-11-11 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
