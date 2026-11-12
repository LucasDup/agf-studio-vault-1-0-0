# LLM et réglages de Copilot

## Quel LLM choisir

Conseil vérifié le 13 octobre 2026 : les LLM changent souvent.

- GPT-6 Luna pour les tâches simples (questions, statuts, petites corrections).
- GPT-6.1 Sol pour les tâches complexes (PRD, capabilities, découpage, architecture).

Ce conseil ne porte que sur les LLM d'OpenAI.
La politique de votre entreprise peut désactiver un LLM : dans ce cas, choisissez-en un autre dans la liste de Copilot.

## Les réglages de VS Code du vault

Le setup crée le fichier `.vscode/settings.json` du vault quand il n'existe pas, à l'installation comme à la mise à jour.
Quand l'équipe en a déjà un, le setup le complète : il ajoute les réglages qui manquent et garde toujours la valeur de l'équipe pour ceux qu'elle a déjà posés, y compris une règle de `chat.tools.terminal.autoApprove` mise à `false`.
Un fichier que le setup ne sait pas lire n'est pas modifié : le setup le signale, et c'est à vous d'y ajouter les réglages ci-dessous.
C'est le cas d'un fichier qui contient des commentaires ou une virgule en trop, dont le contenu n'est pas un objet JSON, ou qui n'est pas en UTF-8.
Quand le setup complète un fichier, il le réécrit avec une indentation de quatre espaces et garde ses fins de ligne : le diff git peut toucher toutes les lignes, sans changer aucune valeur.
Un fichier vide est complété comme un fichier `{}`.
En mode external, la sauvegarde de l'installation (`agf-git`) inclut ce fichier, pour que toute l'équipe ait les mêmes réglages.
En mode embedded, le fichier reste à l'équipe : le setup le crée ou le complète, mais c'est elle qui l'enregistre dans git.
Le fichier contient :

- `chat.tools.terminal.autoApprove` lance sans vous demander les commandes de la méthode (`agf-method …`), `uv run …` et le réglage de l'identité git du vault (`git config --local user.name` ou `user.email`).
  Le risque : `uv run` peut lancer n'importe quel script Python, pas seulement ceux de la méthode.
- `chat.newSession.defaultMode` ouvre chaque nouvelle session sur le Supervisor.
- `python-envs.pythonProjects` déclare le dossier du vault comme projet Python avec un environnement `venv`.
- `chat.editing.autoAcceptDelay` est posé à `0.1` : VS Code garde automatiquement les modifications de l'agent au bout d'un dixième de seconde, sans que vous cliquiez sur « Keep ».
  Pour garder plus de temps pour relire, mettez un nombre de secondes plus grand ; `0` désactive l'acceptation automatique.
  Le risque : une modification fausse est conservée presque tout de suite, vous ne la voyez qu'après coup.

## Copilot CLI : éviter une validation par commande

Copilot CLI demande votre accord avant chaque commande, y compris celles de la commande `agf-method`.
La méthode n'installe aucun réglage : c'est vous qui lancez Copilot CLI avec les autorisations que vous choisissez.

Réglage conseillé :

```sh
copilot --allow-tool 'shell(agf-method:*)' --allow-tool 'shell(uv:*)' --allow-tool 'write'
```

- `shell(agf-method:*)` autorise toute commande qui commence par `agf-method`, donc les commandes de la méthode (`agf-method entries …`).
- `shell(uv:*)` autorise `uv`, pour les scripts propres à un skill (`uv run .github/skills/…/scripts/…`).
  Le risque : `uv` peut lancer n'importe quel script Python, pas seulement ceux de la méthode.
  Toute autre commande du terminal (`python3`, `cd`, `cat`, `sed`, `grep`, un pipe ou `&&`) n'est pas couverte : Copilot la demande ou la refuse.
  Les agents s'en tiennent à ce réglage : une commande `agf-method …` ou `uv run …` par appel, la lecture et la recherche par les outils de Copilot.
- `write` autorise l'outil de modification à écrire des fichiers, sans vous demander à chaque fois.
  Le risque : une modification fausse est écrite sans que vous la voyiez avant.
  Cette autorisation ne couvre pas les écritures faites depuis une commande du terminal.

Les options `--allow-all-tools` et `--allow-all` (`--yolo`) autorisent tout, sans exception.
Le risque : n'importe quelle commande peut s'exécuter sans vous demander, y compris supprimer des fichiers.
Les règles d'interdiction (`--deny-tool`) l'emportent sur les autorisations.

Le plugin de l'entreprise interdit d'écrire un fichier depuis le terminal (redirection `>` ou `>>`, `tee`, `cat <<`, `cp`, `mv`) : les skills de la méthode écrivent donc toujours avec une commande de la méthode ou avec l'outil de modification, jamais avec une commande du terminal.

## Une commande qui reçoit du texte

Les commandes de la méthode qui reçoivent du texte (`--input -`) le lisent en JSON sur l'entrée standard.
Un agent qui n'a que le terminal le donne dans un here-document entre guillemets, jamais avec `echo '…' |`, car une apostrophe française ferme la chaîne et coupe le texte :

```sh
agf-method entries decision prd --input - <<'EOF'
{"text": "L'équipe garde l'export.", "reason": "…", "by": "…"}
EOF
```

Lancé sans rien d'envoyé, la commande s'arrête aussitôt avec le code 2 et le dit.
Sous le SDK, chaque lecture est une autorisation à part : les agents lisent avec l'outil de lecture, et non avec `find … | head` ou `cat`.
