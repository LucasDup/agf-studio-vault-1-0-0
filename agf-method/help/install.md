# Setup et update

## Le vault

Un vault est un repository git qui contient les dossiers `agf-method/`, `product-knowledge/` et `product-delivery/`.
Les repositories du code sont clonés dans un dossier `repositories/` ignoré par git.
Aucun repository n'est demandé au setup : on documente le produit d'abord, et « ajoute un repository » en déclare un plus tard.
Un vault par application, ou un seul pour plusieurs applications qui forment un même produit : l'équipe choisit.
La racine du vault est le dossier le plus proche qui contient `agf-method/`.

## Installer le plugin

La méthode est un plugin de Copilot CLI, `bpi-agf-method`, qui apporte les skills ; le vault ne contient aucun skill livré.
Depuis la marketplace de l'entreprise :

```bash
copilot plugin install bpi-agf-method@bpi-marketplace
```

Sans la marketplace, copier la branch `release` à la version voulue (par son tag), puis charger le plugin depuis ce dossier :

- `copilot plugin install <URL git>` l'installe ;
- `copilot --plugin-dir <dossier>` le charge le temps d'une session.

Une fois le plugin installé, dire « installe agf-method » dans Copilot suffit : le skill `agf-setup` installe lui-même la commande `agf-method` depuis le wheel du plugin quand elle manque ou qu'elle est en retard, puis prépare le vault ; Copilot demande une permission, une seule fois, pour cette installation depuis le dossier du plugin.
Les installateurs du plugin servent à la première installation des outils (git, `uv`, jq) et au zip hors ligne.
Sur une machine sans accès à l'index de packages, utiliser le zip hors ligne : il contient le même plugin et les bibliothèques de la commande, et se décompresse n'importe où.

## Faire le setup (une fois par produit, par une seule personne)

Sous Windows :

1. Décompresser le zip hors ligne et double-cliquer sur `installer-agf-method-windows.bat` (le plugin installé par Copilot n'a pas besoin de cette étape, sauf pour installer git, `uv` et jq).
2. Le programme installe Scoop et les outils manquants (git, `uv`, jq), puis ne demande qu'une chose : le dossier du vault.
   Il installe aussi les lecteurs de documents Word, PowerPoint, Excel et PDF depuis l'index de packages de l'entreprise ; s'il ne répond pas, il le dit et installe la méthode sans eux, et ces fichiers de l'inbox ne seront lus qu'après un nouveau lancement de l'installateur.
   Un repository git existant est utilisé tel quel ; un dossier qui n'est pas un repository git est transformé en repository git, qu'il soit vide ou non (il faudra créer le projet sur GitLab et pousser).
   Il fait ensuite le setup sans autre question ; en cas d'erreur, il affiche le log du setup.
3. Redémarrer VS Code, ouvrir le dossier, faire confiance au dossier, puis demander au Supervisor de finir le setup : il applique le plan sans poser de question sur les repositories, et ne demande un accord que si le plan retire des fichiers.
   Le plan crée aussi le fichier `.vscode/settings.json` du vault s'il n'existe pas, ou le complète sans changer aucune valeur de l'équipe ; ses réglages sont dans `help/copilot.md`.
   Si le dossier contient le code d'une application, il vous demande de créer un nouveau dossier pour le vault et s'arrête ; sinon il ne pose aucune question de mode, et le Supervisor propose de déplacer dans `inbox/` ce que le dossier contenait déjà.
   Un vault d'usine (`factory = true` dans `agf-method/config.toml`, réponse donnée sur demande, jamais posée) laisse le verdict enregistré du rôle reviewer confirmer les lignes de gate à jugement.
4. Le setup se termine par un état, puis le Supervisor enregistre les fichiers du setup dans git (skill git, voir `git.md`) ; le travail suivant est enregistré de la même façon, sans rien vous demander.
   Si le repository n'a pas encore de remote, le Supervisor dit que l'on pourra demander plus tard au tech lead de créer le repository sur GitLab (ou le faire directement) ; quand l'URL du projet est donnée, il relie lui-même le vault à ce projet.
   Il propose enfin une présentation de la méthode avec un exemple, ou de commencer.

Le programme règle aussi `UV_SYSTEM_CERTS`, pour que `uv` fasse confiance au certificat de l'entreprise sur le réseau interne.
Il vérifie VS Code et dit comment l'obtenir s'il manque, sans l'installer.
Il peut être relancé sans risque.

Sous macOS, par double-clic :

1. Décompresser le zip hors ligne et double-cliquer sur `installer-agf-method-macos.command` (le plugin installé par Copilot n'a pas besoin de cette étape, sauf pour installer git, `uv` et jq).
2. Le programme installe Homebrew s'il manque, puis les outils manquants (git, `uv`, jq), règle `UV_SYSTEM_CERTS`, vérifie VS Code sans l'installer, et ne demande qu'une chose : le dossier du vault, à glisser dans la fenêtre.
   Il installe aussi les lecteurs de documents Word, PowerPoint, Excel et PDF depuis l'index de packages de l'entreprise ; s'il ne répond pas, il le dit et installe la méthode sans eux, et ces fichiers de l'inbox ne seront lus qu'après un nouveau lancement de l'installateur.
   Il installe les mêmes outils que `installer-agf-method-windows.bat` et pose la même question, avec les mêmes règles pour le dossier ; il peut être relancé sans risque.
3. Si macOS bloque le fichier, faire un clic droit puis « Ouvrir », ou lancer `bash installer-agf-method-macos.command` dans un terminal.
4. Continuer ensuite comme sous Windows, à l'étape 3 ci-dessus.

Avec Copilot CLI, ou sans le programme, en terminal :

1. Installer le plugin, ou décompresser le zip hors ligne n'importe où.
2. Créer le repository vide du vault sur GitLab et le cloner.
3. Dans un terminal, installer la commande `agf-method` : `uv tool install --force --python 3.14 --find-links "<package>/agf-method/dist" "<package>/agf-method/dist/agf_method-<version>-py3-none-any.whl[convert,codegraph]"`, qui installe aussi les lecteurs de documents Word, PowerPoint, Excel et PDF et le code graph (voir `code.md`) ; sans accès à l'index de packages, retirer `[convert,codegraph]` et ajouter `--no-index` : ces fichiers de l'inbox ne seront alors pas lus, et le code graph ne sera pas construit.
   Puis, à la racine du vault, lancer `agf-method install --package-root <package>`.
   La commande montre le plan : prérequis, fichiers à copier, ce qui manque.
   La relancer avec `--apply` copie les fichiers, génère les agents et ajoute le fichier de hooks, le bloc de `.github/copilot-instructions.md`, les entrées de `.gitignore` et le bloc de `.gitattributes`.
4. Dans Copilot, le Supervisor lance le skill setup : il applique le plan sans poser de question sur les repositories, et ne demande un accord que si le plan retire des fichiers.
5. Le setup se termine par un état, puis le Supervisor enregistre les fichiers du setup dans git (skill git, voir `git.md`) ; le travail suivant est enregistré de la même façon, sans rien vous demander.

Le dossier `agf-method/dist/` du package contient le package Python et les bibliothèques nécessaires pour Python 3.14 : macOS arm64, Linux x86_64 et aarch64 avec glibc 2.17 ou ultérieur, et Windows x86_64.
Conserver tous ses fichiers ensemble : `uv` choisit ceux de la machine ; seuls les lecteurs de documents (`[convert]`) viennent de l'index de packages.
Sans `[convert]` et avec `--no-index`, l'installation de ces packages fonctionne hors ligne ; Python 3.14, `uv`, git et jq doivent déjà être disponibles pour que toute l'installation se fasse hors ligne.
Dans la commande ci-dessus, `<package>` désigne le dossier décompressé qui contient `.github/` et `agf-method/`.
Si son chemin contient des espaces, mettre aussi le chemin du fichier `.whl` entre guillemets, avec son nom complet.

## Prérequis

git, `uv` (il télécharge Python 3.11 ou plus récent au premier usage), jq et un shell pour les hooks d'usage, et Copilot CLI (0.0.422 ou plus) ou VS Code (1.109.3 ou plus).
Le shell est `sh` sous Windows (Scoop l'apporte avec git : `scoop install git`, `scoop install uv`, `scoop install jq`) et `bash` ailleurs.
La commande de setup vérifie chaque prérequis et dit comment installer celui qui manque.

## Un collègue arrive

Il clone le vault avec git : le vault est enregistré dans git, mais les scripts ne sont plus dans le vault : ils sont dans la commande `agf-method`, que le programme d'installation met sur son poste.
Sous Windows (`installer-agf-method-windows.bat`) ou sous macOS (`installer-agf-method-macos.command`), il décompresse le package et double-clique sur le programme, en donnant le dossier cloné : le programme prépare son poste et ne change rien quand la version du package est celle du vault.
Puis il redémarre VS Code et ouvre le dossier du vault.

Si son package est plus ancien que le vault, le programme le refuse.
Il lance alors la commande déjà installée sur son poste (`agf-method install --apply`, sans `--package-root`), qui garde la version installée et clone les repositories.

Ailleurs, il clone le vault et parle au Supervisor.
Le programme de setup clone les repositories déclarés qui manquent ; le Supervisor vérifie l'état et signale un clone qui manquerait encore.

## Où en est le setup

Demander « où en est le setup ? » : le Supervisor lance l'état, répond en français et finit par la seule chose à faire ensuite.
L'état signale aussi quand la version installée diffère de celle du package.
Il donne les trois versions : celle du plugin (les skills), celle de la commande `agf-method` et celle du vault, et dit laquelle mettre à jour.
Chaque skill fait la même vérification à son démarrage et s'arrête en le disant quand les trois versions diffèrent.

## Faire une update

1. Mettre à jour le plugin (marketplace, nouvelle copie de la branch `release`, ou nouveau zip hors ligne décompressé), puis la commande, puis le vault, dans cet ordre, comme l'état du setup le dit.
   Sous Windows (`installer-agf-method-windows.bat`) ou sous macOS (`installer-agf-method-macos.command`), double-cliquer sur le programme et donner le dossier du vault : il lance les étapes 2 et 3.
   Le programme refuse un package plus ancien que la version installée dans le vault, et liste les fichiers que l'update retire.
   Il refuse aussi de mettre à jour un vault installé avant la 1.0.0 vers la 1.0.0 ou une version suivante : le vault reste dans sa version 0.x, et la 1.0.0 démarre d'un nouveau vault.
2. Lancer `agf-method install --package-root <package>` à la racine du vault : le plan montre le changement de version, les fichiers remplacés, les agents régénérés et les nouvelles questions.
3. Le relancer avec `--apply`.
4. Dans Copilot, le Supervisor ne pose que les nouvelles questions.
5. À l'ouverture de la session suivante, le Supervisor commence par annoncer que la méthode a changé, dit ce que l'update a laissé à refaire et propose de le faire, puis raconte en mots simples ce qui est nouveau depuis la dernière fois, même si plusieurs versions ont été sautées.

Pour savoir quoi mettre à jour quand les trois versions diffèrent :

- le plugin en retard : mettre à jour le plugin (le réinstaller avec `copilot plugin install <URL git>` depuis la dernière version, ou recharger son dossier avec `copilot --plugin-dir <dossier>`) ;
- la commande en retard : dire « installe agf-method » dans Copilot, `agf-setup` la réinstalle depuis le plugin ;
- le vault en retard : lancer `agf-setup` (ou `agf-method install --package-root <package>` à la racine du vault).

Une update remplace seulement ce qui vient de la méthode (les agents préfixés `agf-`, la commande `agf-method`, l'aide ; les skills `agf-` ne sont plus dans le vault, Copilot les charge depuis le plugin).
Elle ne modifie jamais les réponses du setup dans `config.toml` (elle y note seulement la dernière version dont les nouveautés vous ont été présentées), ni `custom/`, ni les logs, ni les dossiers du produit, ni `repositories/`, ni les skills et agents de l'équipe.
Une version majeure peut casser des choses : lire le plan avant d'appliquer.

## Charger les skills depuis un dossier local

Les skills `agf-` viennent du plugin, pas du vault.
Quand le plugin n'est pas installé, lancer Copilot avec le dossier du plugin : `copilot --plugin-dir <dossier du plugin>` (le dossier `package/` d'un checkout, ou le package décompressé).
