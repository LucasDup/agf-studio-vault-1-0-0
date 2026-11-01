---
id: req-079
type: requirement
title: Masquer et restaurer les panneaux sans perdre le travail
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-011]
replaces: null
adrs: []
---

# req-079 · Masquer et restaurer les panneaux sans perdre le travail

## Requirement

Quand l'utilisateur masque puis restaure le panneau central ou le panneau de conversation, le système doit rétablir ses onglets, positions de lecture, conversation et brouillon de message, sans abandonner la conversation ni interrompre l'agent, le panneau restant occupant l'espace libéré et l'accès de réouverture de la conversation restant disponible en bas à droite ; une section explicitement ciblée prime sur l'ancienne position de lecture de l'onglet concerné.
Si un artefact ouvert a été supprimé pendant le masquage, alors le système doit indiquer qu'il est introuvable à la restauration de son onglet.

## Critères d'acceptation

### ac1 · Retrouver les onglets et leur lecture

```gherkin
Étant donné deux onglets centraux ouverts à des passages différents
Quand l'utilisateur masque le panneau central puis le restaure en ouvrant un de ces artefacts dans l'arbre
Alors les deux onglets sont conservés avec leur position de lecture
Et l'onglet demandé est sélectionné
```

### ac2 · Retrouver la conversation et le brouillon

```gherkin
Étant donné une conversation positionnée sur un message et le brouillon « Préciser ce point » saisi
Quand l'utilisateur masque la conversation puis active son accès en bas à droite
Alors la même conversation revient à cette position
Et le brouillon « Préciser ce point » est conservé
```

### ac3 · L'agent continue pendant le masquage

```gherkin
Étant donné un agent en cours de réponse
Quand l'utilisateur masque la conversation
Alors le masquage ne déclenche ni interruption de l'agent ni abandon de la conversation
```

### ac4 · Utiliser l'espace libéré

```gherkin
Étant donné le panneau central et la conversation visibles
Quand l'utilisateur masque l'un des deux panneaux
Alors l'autre panneau utilise l'espace libéré
```

### ac5 · Artefact supprimé pendant le masquage

```gherkin
Étant donné un artefact ouvert puis supprimé pendant que le panneau central est masqué
Quand l'utilisateur restaure cet onglet
Alors l'artefact est indiqué comme introuvable
Et son ancien contenu n'est pas présenté comme une lecture courante du vault
```

### ac6 · Une section ciblée prime sur la position restaurée

```gherkin
Étant donné une capability ouverte au début du document puis le panneau central masqué
Quand l'utilisateur suit dans la conversation un lien vers sa question q1 située plus bas
Alors le panneau central est restauré sur la question q1
Et les positions de lecture des autres onglets sont conservées
```

### ac7 · Retrouver les commandes avec deux panneaux masqués

```gherkin
Étant donné le panneau central et la conversation masqués
Quand l'utilisateur consulte l'espace
Alors arbre, recherche, « Afficher la lecture » et « Ouvrir la conversation » restent accessibles
Et la zone centrale propose de choisir un artefact ou d'afficher la lecture
Et aucune conversation ni aucun envoi n'est lancé par le masquage
```

### ac8 · Rouvrir sans notification automatique

```gherkin
Étant donné une conversation masquée
Quand une réponse de l'agent arrive
Alors le bouton fixe « Ouvrir la conversation » reste en bas à droite sans notification
Et le panneau ne se rouvre pas automatiquement
Et activer le bouton sans conversation existante ouvre son démarrage sans envoyer de message
```

### ac9 · Rechercher pendant que seule la conversation est visible

```gherkin
Étant donné le panneau central masqué et la conversation visible
Quand l'utilisateur accède à la recherche
Alors il peut saisir un titre ou un ID sans afficher préalablement le panneau central
Et l'ouverture d'un résultat sélectionne sa lecture sans changer le contexte de la conversation
```

## Sources

- Choix du 2026-10-29 : `experience#d21` [document].

## Hors périmètre

- Conservation limitée au masquage dans l'espace ouvert ; rechargement et reconnexion restent exclus. La restauration de lecture suit req-087 et le brouillon suit req-080.

## Décisions

- **d1** · 2026-10-29 · Revue indépendante de mission 30, lentille analyste : verdict global bon. Structure correcte, comportement testable, critères décidables, périmètre borné et provenance honnête. La checklist du requirement est satisfaite ; statut proposed conservé.
  - Raison : [document] Neuf critères couvrent restauration, position, brouillon, agent continuant, largeur, suppression, priorité d'ancre, double masquage et accès recherche ; conservation bornée au masquage, sans promesse de restauration du brouillon après rechargement. Cette revue de spécification ne vérifie pas l'exécution des critères.
  - Décidé par : reviewer
- **d2** · 2026-11-01 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par analyst (mandat du product owner)
  - Décidé par : analyst (mandat du product owner)
