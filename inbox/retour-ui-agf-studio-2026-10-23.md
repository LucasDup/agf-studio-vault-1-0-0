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
