# Comment les artefacts sont reliés

Les artefacts d'un vault ne vivent pas seuls : un requirement vient d'une opportunity, une feature livre des requirements, une story en couvre les critères.
Cette page montre qui est relié à qui, qui écrit le lien et ce qu'on en tire.
Les statuts de chaque artefact sont dans les pages `statuts-besoin.md`, `statuts-specification.md`, `statuts-conception.md` et `statuts-livraison.md`.

![Les liens entre les artefacts : la conception du produit (product-knowledge/) et la planification du travail (product-delivery/)](artefact-links.png)

Un trait plein est un lien écrit dans l'artefact.
Un trait pointillé est un lien lâche : il se lit dans le texte ou dans l'organisation des dossiers, sans champ à remplir.
La flèche va de l'artefact amont vers l'artefact aval, pas du côté qui écrit le lien : la story écrit les requirements qu'elle couvre, alors que la flèche part du requirement vers la story.
Le schéma appelle « conception » tout `product-knowledge/` et « planification » tout `product-delivery/` ; Design et product glossary n'ont aucune flèche, parce qu'ils ne pointent vers rien et que d'autres artefacts s'y réfèrent.

## La règle d'écriture

Un lien est écrit une seule fois, **du côté qui dépend de l'autre** : celui qui a besoin de l'autre le nomme.
Une story écrit les requirements qu'elle couvre ; un requirement n'écrit pas ses stories.
Le lien dans l'autre sens est calculé à la lecture : « quelles stories couvrent ce requirement ? », « quels requirements contient cette capability ? ».
Les liens citent des ID (`req-245`, `ftr-003`), jamais des chemins : on peut renommer un fichier sans casser un lien.

## Du besoin à la livraison

| Lien | Écrit par | Ce qu'il dit |
|---|---|---|
| opportunity vers capability ou outcome | PM | La demande peut toucher cette capability ou cet outcome. |
| opportunity vers requirement | Business Analyst | Le requirement répond à l'opportunity : il la liste dans `opportunities`. |
| capability vers requirement | Business Analyst | Le requirement est dans le dossier de sa capability : le dossier est le lien (trait pointillé). |
| journey vers capability | UX Designer | Les capabilities que la journey traverse. |
| requirement vers feature | Business Analyst | La feature qui livre le requirement : il la nomme dans `features`. |
| feature vers outcome | PM | Le changement que la feature doit faire bouger. |
| story, spike ou bug vers requirement | Business Analyst | Les requirements et critères d'acceptation que le ticket couvre. |
| feature vers story, spike ou bug | Business Analyst | Le ticket est dans le dossier de sa feature : le dossier est le lien (trait pointillé). |
| ticket vers ticket | Business Analyst | `depends_on` : les tickets qui doivent être faits avant lui. |
| feature vers feature | PM | `depends_on` : les features qui doivent être livrées avant elle. |
| outcome vers capability | PM | Les capabilities dont parle l'outcome, s'il y en a. |

Deux conséquences à retenir :

- Une opportunity devient `promoted` (calculé) tant qu'un requirement qui n'est pas `retired` la cite : personne n'écrit ce statut.
- Une feature ne copie pas les requirements : ce sont eux qui la nomment, et la feature les retrouve par le lien inverse.

## La conception

| Lien | Écrit par | Ce qu'il dit |
|---|---|---|
| PRD vers capabilities et journeys | PM | Le PRD décrit le produit et cadre ses journeys, sans les lister : les dossiers sont la liste. |
| experience vers journeys | UX Designer | L'experience cite les journeys par leur ID ; les flux restent dans les journeys. |
| experience vers screens | UX Designer | Les screens sont des fichiers du dossier de l'experience. |
| screen vers journey | UX Designer | Les journeys qui passent par cet écran ; un écran qu'aucune journey n'atteint est signalé. |
| architecture vers ADR | Architect | Chaque décision est un ADR dans le dossier de l'architecture. |
| requirement vers ADR | Business Analyst | Le requirement s'appuie sur cette décision, dans `adrs`. |
| ADR vers ADR | Architect | `supersedes` : la décision qu'il remplace. |
| feature ou ticket vers ADR ou screen | PM, Business Analyst | Une feature ou un ticket cite l'ADR ou l'écran dans son texte : le contrôle du vault le vérifie, mais il n'y a pas de champ dédié, donc pas de flèche. |

## Les remplacements

Un artefact qui en remplace un autre le dit, et l'ancien reste lisible.

- Un requirement qui en remplace un autre écrit `replaces` ; l'ancien devient `retired` dans le même changement.
- Un ADR qui en remplace un autre écrit `supersedes` ; l'ancien passe seul à `superseded` quand le nouveau est `accepted`.
- Une source promue de nouveau, parce que son fichier de l'inbox a changé, écrit `replaces`.

## Les preuves

Une source est un document de l'inbox promu en artefact, avec son résumé, son auteur et sa date.
Un artefact avancé (`validated`, `ready`, `in-progress`, `done`, `active` ou `accepted`) qui s'appuie sur un document le cite par son résumé de `inbox/digests/`, jamais par le fichier déposé : sinon le contrôle du vault le signale comme une erreur, et comme un simple avertissement avant ces statuts.
Les sources n'ont pas de lien obligatoire vers un artefact : elles servent de preuve dans le texte, avec leur origine (`[document]`, `[mesure]`…).

## Les liens vers le code et les interfaces

- Un lien vers du code s'écrit `<repository>:<chemin>` (voir `code.md`).
- Une interface fournie ou consommée est une ligne de l'architecture, une ligne par fichier de description (`agf-method links interactions` en affiche la carte ; `agf-method links roadmap` affiche les cibles du PRD et les opportunities par horizon) ; une feature la cite dans son tableau « Évolutions d'interface », et une story ou une décision cite une opération sous la forme `<interface>#<opération>` (voir `artefacts.md`).

## Voir ce qui est relié

« Qu'est-ce qui est relié à ce requirement ? », « quelles stories couvrent ce critère ? » : demandez au Supervisor, qui répond depuis le vault en citant les ID, et « non documenté » quand le vault ne le dit pas.
