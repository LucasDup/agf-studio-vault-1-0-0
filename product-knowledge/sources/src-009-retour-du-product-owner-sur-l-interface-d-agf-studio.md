---
id: src-009
type: source
title: "Retour du product owner sur l'interface d'agf-studio"
status: active
template_version: 1
origin: stakeholder-claim
dated: 2026-10-23
from: "inbox/retour-ui-agf-studio-2026-10-23.md"
sha256: "12d92b4661387393b4c3ba351d92a88190475a24dd98fdee5598d52ac157e9f5"
author: "responsable produit, Agentic Factory"
replaces: null
---

# src-009 · Retour du product owner sur l'interface d'agf-studio

## Résumé

### Qui

- Le product owner, responsable de l'Agentic Factory : auteur de la demande.
- Le coordinateur : a déposé la note et résumé l'audit.

### Ce que dit le document

- Le product owner juge l'interface « horrible » et demande de lui donner un bon aspect (§ 1) `[déclaré]`.
- Le vault contient déjà un design complet ; le front construit n'en met en œuvre qu'environ 5 % (§ 2) `[observé]`.
- Aucun jeton, aucune police, aucune coque, aucune largeur maximale : tout s'affiche dans le style par défaut du navigateur (§ 2, constats transversaux) `[observé]`.
- Les écrans (accueil, aperçu, page d'un artefact, historique, états) s'écartent chacun du design, l'aperçu liste 308 artefacts en une seule page et l'historique montre le markdown brut (§ 2, constats par écran) `[observé]`.
- L'audit propose dix changements, du chargement des jetons et des polices jusqu'à l'accueil (§ 2) `[hypothèse]`.

### Pistes

- Une feature d'interface qui charge d'abord les jetons et les polices, puis la coque et la pastille, puis chaque écran.
- Des décisions du design sur la bibliothèque de composants, les polices, la liste des apparences « vues partout » et le chargement ; une décision de l'experience sur la liste plate.

### Questions ouvertes

- Ce que le product owner appelle « bon aspect » et ce qu'il trouve « vu partout » n'est pas dit.
- Les écrans qui le gênent le plus ne sont pas nommés.

## Texte promu

```text
# Retour sur l'interface d'agf-studio · déclaration du product owner · 2026-10-23

Document source déposé dans l'inbox par le coordinateur, le 2026-10-23.
Il contient la demande du product owner d'agf-studio (responsable de l'Agentic Factory), transmise par écrit au coordinateur, puis le résumé de l'audit de l'interface construite.
C'est une preuve `[déclaré]` pour la demande et `[observé]` pour l'audit : les agents la citent, ils ne la modifient pas.

## 1. Demande du product owner (2026-10-23, texte original en anglais)

> Try to make this looks good at some point, UI is horrible

Traduction de travail du coordinateur : « Essayez de lui donner un bon aspect à un moment donné, l'interface est horrible. »

Le product owner ne dit pas quels écrans le gênent le plus ni ce qu'il appelle « bon aspect » ; la direction visuelle est celle des artefacts design et experience, que la présente note complète.

## 2. Audit de l'interface construite (2026-10-23, résumé)

L'audit a été fait sur l'application lancée en local (front à la fin de ftr-003, vault de 308 artefacts), à 1440 px de large, avec des captures de chaque écran ; les captures ne sont pas copiées ici.
Constat d'ensemble `[observé]` : le vault contient déjà un design complet (`design`, `src-005`), et le front n'en met en œuvre qu'environ 5 %.

Constats transversaux `[observé]` :

- aucune feuille de style globale : ni jetons, ni polices chargées, ni remise à zéro ; tout s'affiche dans la police par défaut du navigateur ;
- les couleurs sont écrites en dur dans sept feuilles de style de composants, dont quelques valeurs hors palette ;
- aucune coque d'application : ni bandeau, ni marque, ni navigation de l'espace, ni repère de l'écran courant ;
- aucune mise en page : le contenu court d'un bord à l'autre à 1440 px, sans largeur maximale (sauf le corps d'un artefact) ;
- la pastille de statut existe en deux versions qui ne se ressemblent pas, et les statuts sans famille n'ont pas de traitement ;
- aucun élément fort par écran, aucune icône, aucune marque.

Constats par écran `[observé]` :

- accueil : une liste à une ligne, avec le mot « vault » dans le titre ;
- aperçu : trois tuiles de chiffres collées à gauche, un décompte par type en texte brut, douze boutons de statut identiques, puis les 308 artefacts en une seule liste d'environ 22 000 px de haut, avec le chemin du fichier sous chaque ligne ;
- page d'un artefact : le titre apparaît deux fois, les critères d'acceptation en gherkin sont coupés à droite, et 450 px vides séparent le texte du panneau des liens ;
- historique : le texte comparé s'affiche en markdown brut, la modification tient en un mot noyé dans la page, les dates sont au format AAAA-MM-JJ et les objets de commit sont bruts ;
- états : une route inconnue donne une page blanche, l'artefact introuvable n'a ni titre ni sortie, les messages disent « vault » et « configuration ».

Dix changements proposés par l'audit, par effet `[hypothèse]` : jetons et polices ; coque ; pastille unique ; aperçu ; liste d'artefacts ; page d'un artefact ; différences lues comme du texte ; frise de l'historique ; composant d'état et route inconnue ; accueil à supprimer ou refaire.
Les questions ouvertes du design que cette direction touche : `design#q15`, `design#q16`, `design#q18`, `design#q19`, `design#q22`, `design#q24`, `design#q25`, et `experience#d9` (la liste plate).
```
