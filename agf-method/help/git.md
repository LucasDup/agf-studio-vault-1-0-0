# Git : sauvegarde et git conflicts

## Sauvegarder votre travail

L'agent s'occupe de la sauvegarde et des opérations git pour vous : vous n'avez rien à taper.
À la fin d'un travail sur un artefact, il enregistre sans rien vous demander les fichiers que le travail a écrits, avec un message qui dit ce qui a changé, puis vous le dit en une ligne.
Vous pouvez aussi le lui demander à tout moment : « sauvegarde mon travail ».
Si vous lui dites de ne pas sauvegarder, il ne le fait pas et ne recommence pas pour les mêmes changements.
Il ne fait aucun push vers GitLab et aucun merge : cela reste à l'équipe.
Si l'équipe enregistre elle-même son travail dans git, dites-le à l'agent : il ne sauvegarde plus.
Le setup et ses updates sont enregistrés de la même façon ; seuls restent à l'équipe les fichiers que la sauvegarde laisse volontairement de côté.

## Un git conflict dans un artefact

Le contrôle de cohérence signale les marqueurs de git conflict (`<<<<<<<`, `=======`, `>>>>>>>`) dans un artefact.
Un skill refuse d'écrire dans un fichier qui en contient et propose d'aider à résoudre le git conflict.
Résoudre un git conflict, c'est garder le texte voulu des deux côtés, supprimer les marqueurs, puis relancer le contrôle.
On ne renomme jamais un ID à la main.

## Intégrer le travail d'un collègue

Quand l'équipe a fusionné la branch d'un collègue, lancez `agf-method check` : il signale les ID en collision.
Les ID sont uniques dans tout le vault, pas par capability : deux artefacts de capabilities différentes ne peuvent pas porter le même ID.
Pour un artefact entrant dont l'ID est déjà pris, lancez `agf-method ids renumber <fichier>` : la commande renumérote l'artefact entrant et ses liens, et n'écrit qu'avec `--apply`.
C'est la seule façon de changer un ID, d'où « on ne renomme jamais un ID à la main ».
Relancez ensuite `agf-method check` pour confirmer que le vault est cohérent.
