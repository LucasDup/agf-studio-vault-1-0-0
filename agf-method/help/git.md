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
