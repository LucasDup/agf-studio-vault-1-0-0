# Lire Neurones : le personal access token

Les skills peuvent lire une page de Neurones (le wiki de l'entreprise) et ses pages filles, en lecture seule, quand vous leur désignez une page.
Pour cela, il faut un personal access token.

## Créer votre token

Pour en créer un : cliquez sur votre bulle de profil en haut à droite, puis « Configurer une clé API » et « Ajouter un token ».
Dans la fenêtre qui s'ouvre, donnez-lui un nom (agf-method), choisissez le type « Bearer », puis « Créer ».
Copiez-le tout de suite : il ne s'affiche qu'une fois.
Ouvrez ensuite le fichier `agf-method/.env` et renseignez le token : `NEURONE_AT=<votre token>`.
Ne le collez jamais dans la conversation.
Dites-moi quand c'est fait, je relance la lecture.

## Où il se trouve

Le token se lit dans la variable d'environnement `NEURONE_AT`, ou à défaut dans le fichier `agf-method/.env`, sur une ligne `NEURONE_AT=<votre token>`.
Quand le token manque, la lecture crée ce fichier avec une ligne `NEURONE_AT=` vide, à remplir à la main.
Le fichier `.env` est personnel : il ne doit jamais être enregistré dans git (voir `git.md`).
Si git le suit déjà, la commande `git rm --cached agf-method/.env` le retire du suivi sans le supprimer.
Le token n'est jamais affiché ni écrit ailleurs.

## Si la lecture échoue

- « le token est absent, expiré ou invalide » : en créer un nouveau.
- « le token n'a pas le droit de lire cette page » : demander l'accès à la page à son responsable.
- Dans les deux cas, on peut aussi coller le contenu de la page dans la conversation.
