# Le code et ses références

## Écrire une référence de code

Un artefact désigne du code par `<repository>:<chemin>` : le nom du repository, deux-points, puis le chemin du fichier.
Le repository est le nom déclaré dans la configuration (`agf-method/config.toml`) ; le chemin part de la racine de ce repository.
Ces références explicites sont les seuls liens entre les artefacts et le code.
En mode embedded, l'application est elle-même le repository déclaré ; en mode external, les repositories sont clonés dans `repositories/`, ignoré par git.

## Comment l'agent lit le code

La méthode n'a pas de code graph.
Les skills qui lisent le code (onboarding d'un produit existant, architecture) utilisent les outils de recherche et de lecture de Copilot dans les repositories déclarés.
Ce que l'agent lit dans le code est noté `[observé]` (voir `artefacts.md`).
Les questions sur le code lui-même, hors du produit documenté, restent à Copilot seul.

## Un code graph ?

Non : il arrive dans la version 1 de la méthode, avec la description du code et son rattachement aux artefacts.
D'ici là, une référence de code `<repository>:<chemin>` reste la façon de relier un artefact au code.
