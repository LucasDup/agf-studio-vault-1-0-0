# Documenter un produit existant petit à petit

Il ne faut pas tout documenter avant de commencer.
La méthode se construit progressivement, à partir de ce qu'on a déjà.

## Créer ou reprendre ?

- **Un produit avec des utilisateurs en production** et **un produit qui démarre** commencent tous deux par « Démarrer un produit » (PM, `ONB`).
- Pour un produit qui démarre, les capabilities restent `draft` ; pour un produit existant, elles sont `active` une fois la liste validée par le Business Analyst.

## Démarrer un produit

Le skill onboarding fait suite au setup.
Il demande ce que l'équipe a déjà : une page Neurones, un repository, des documents déposés dans `inbox/`, ou une simple description.
Pour un produit existant, il lit aussi le code des repositories déclarés, avec les outils de lecture de Copilot.
Il commence par un PRD de base (finalité, utilisateurs, périmètre), qui reste `draft` ; le product glossary et un KPI de succès sont proposés, jamais imposés.

Il affiche ensuite la couverture du vault (combien de capabilities sont décrites, avec combien de requirements et de journeys) et demande quoi faire ensuite :

1. compléter le PRD ;
2. décrire les capabilities, chacune avec sa seule description (un squelette de capability), une fois la liste validée par le Business Analyst ;
3. écrire les journeys, qui peuvent ne citer que des capabilities ;
4. ajouter une source, par exemple une liste d'idées ou un export de support, que l'opportunity sait découper en demandes ;
5. l'architecture, une fois le PRD et au moins une capability écrits (ou un repository donné).

Vous pouvez revenir à cette question quand vous voulez, et vous pouvez faire une pause quand vous voulez.
Les sources restent hors du vault : les artefacts les citent par titre, date et lieu.

## Déposer vos documents

Déposez ce que vous avez (comptes rendus, exports, documents de cadrage, présentations) dans `inbox/`, dans les dossiers que vous voulez et dans n'importe quel format.
Demandez ensuite au PM de traiter l'inbox (`INB`, skill inbox) : à côté de chaque fichier, il écrit un résumé du même nom avec `.md` en plus (`rapport.pdf` donne `rapport.pdf.md`), avec qui, ce que dit le document, des pistes pour le produit et les questions ouvertes.
Un document Word, PowerPoint, Excel ou PDF est d'abord converti en texte (dans `agf-method/cache/inbox/`, non enregistré dans git) : au premier usage sur un poste, la récupération du convertisseur demande le réseau, ou l'index Python de l'entreprise (variable `UV_INDEX_URL`) ; les conversions suivantes n'attendent plus rien.
Un résumé n'est pas un artefact : il n'a ni identifiant ni statut, et les vérifications ne le lisent pas.
Les documents d'origine restent sur la machine de la personne qui les a déposés ; seuls les fichiers `.md` (les résumés) sont enregistrés dans git, et un collègue peut les lire sans l'original.

## Ensuite, au fil de l'eau

- Un requirement existant n'est écrit que lorsqu'un travail le touche ; il est alors écrit `active`, avec sa provenance (`[document]`, `[observé]`…).
- Les capabilities peuvent donc rester sans requirements longtemps : c'est normal.
- Le PM peut approfondir une section du PRD avec une méthode de réflexion (`ELC`, skill elicitation).
- L'architecture se complète section par section, selon ce que les sources et le code permettent d'affirmer ; elle n'a pas de template allégé.

## Où se renseigner

- Le Supervisor répond aux questions sur le produit à partir de ce qui est documenté, et dit « non documenté » pour le reste.
- Le chemin d'une demande est dans `path.md`, les types d'artefacts dans `artefacts.md`.
