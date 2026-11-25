# Le code et ses références

## Écrire une référence de code

Un artefact désigne du code par `<repository>:<chemin>` : le nom du repository, deux-points, puis le chemin du fichier.
Le repository est le nom déclaré dans la configuration (`agf-method/config.toml`) ; le chemin part de la racine de ce repository.
Ces références explicites sont les seuls liens entre les artefacts et le code.
Les repositories sont clonés dans `repositories/`, ignoré par git.

## Le code graph

Le code graph est un index du code de chaque repository déclaré : ses fichiers, ses symboles (classes, fonctions, méthodes) et leurs liens (imports, appels, héritages).
Il est construit par Graphify, sans LLM, installé avec la commande `agf-method` quand l'index de packages répond (voir `install.md`).
Chaque index part de la dernière version de la branch déclarée du repository, telle que le clone la connaît : la commande ne fait aucun fetch, et ce qui n'est pas encore poussé n'est pas indexé.
Le code généré et les dossiers de build courants sont écartés de l'index.

Cinq commandes, à lancer depuis le vault :

- `agf-method codegraph status` dit, pour chaque repository déclaré, si son index est construit, s'il est à jour, et pourquoi il ne l'est pas ; elle ne construit rien.
- `agf-method codegraph build` construit l'index des repositories qui ont changé depuis le dernier build (`--force` reconstruit même sans changement).
- `agf-method codegraph query <repository> --term <texte>` cherche les symboles et les fichiers dont le nom contient le texte ; `agf-method codegraph query <repository> --path <chemin>` liste les symboles d'un fichier et ses voisins (ce qu'il appelle ou importe, et ce qui l'appelle).
  Une recherche reconstruit d'abord un index qui n'est plus à jour ; chaque résultat donne le fichier sous la forme `<repository>:<chemin>`, avec la ligne quand elle est connue.
- `agf-method codegraph links` donne les liens entre les repositories déclarés (`--kind` n'en garde qu'une sorte, `--no-build` répond avec les index existants) ; nommer un ou plusieurs repositories ne garde que les liens qui les touchent.
- `agf-method codegraph query <repository> --contract <clé>` cherche un texte dans la clé des liens de contrats, dans tous les repositories, et donne chaque fichier concerné sous la forme `<repository>:<chemin>`.

L'index vit dans `agf-method/cache/code-graph/`, ignoré par git : chacun le construit sur sa machine, en quelques secondes par repository, et il n'est jamais committé.

Les contrats entre repositories : `agf-method codegraph build` extrait aussi, sans LLM, ce que chaque repository déclare ou utilise, dans le fichier `contracts.json` de son index.
Il y en a quatre sortes, en mots simples : les librairies de build (celle qu'un repository définit et celle qu'un autre déclare utiliser), les contrats de données (les collections d'une base de données et les schémas JSON), les topics Kafka (ceux qu'un repository déclare, consomme ou référence) et les API (un fichier de description OpenAPI, ou une API exposée par une passerelle).
`agf-method codegraph links` relie ces contrats d'un repository à l'autre au moment de la lecture, sans rien enregistrer : une base partagée a l'état `shared`, `divergent` quand deux repositories ne pointent pas la même base, `unresolved` quand un côté ne se résout pas ; un topic est `declared`, `declared-private`, `external` (il appartient sans doute à un autre produit), `undeclared` ou `unknown` quand un repository n'est pas construit.
Un lien est une piste, jamais un lien confirmé : seule une référence `<repository>:<chemin>` écrite dans un artefact relie celui-ci au code.
Ce que le code graph ne contient pas : une description du code écrite par un LLM, les faits de déploiement et les opérations d'une API.

## Comment l'agent lit le code

Le découpage d'une feature (`agf-breakdown`), l'architecture d'un produit existant (`agf-architecture`) et l'onboarding d'un produit existant (`agf-onboarding`) lisent d'abord le code graph, puis les fichiers qu'il désigne avec l'outil de lecture de Copilot.
Quand le code graph n'est pas installé ou qu'un index ne peut pas être construit, un skill le dit et lit le code avec les outils de Copilot.
Ce que l'agent lit dans le code est noté `[observé]` (voir `artefacts.md`).
Les questions sur le code lui-même, hors du produit documenté, restent à Copilot seul.

Une référence de code `<repository>:<chemin>` reste la façon de relier un artefact au code : un résultat du code graph est une piste, jamais un lien confirmé.
