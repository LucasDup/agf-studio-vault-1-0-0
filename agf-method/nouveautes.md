# Nouveautés d'agf-method

Ce que chaque version change pour celles et ceux qui travaillent dans le vault, la plus récente d'abord.
Le super-agent s'en sert pour présenter, en peu de mots, ce qui a changé depuis la dernière fois.

## 1.0.0

agf-method s'installe comme un plugin de Copilot CLI, ou depuis un zip hors ligne, et chaque skill vérifie à son démarrage que le plugin, la commande et le vault sont à la même version.
Un vault est toujours un repository git à part, et les repositories de code sont clonés dans `repositories/`.
Les documents déposés dans `inbox/` reçoivent un résumé dans `inbox/digests/`, que les artefacts citent section par section.
Le PRD porte la roadmap et la carte des fonctionnalités, et un script vérifie chaque passage de statut dès qu'une règle le permet.
Un vault créé avec une version 0.x reste en 0.x : la version 1.0.0 ne le met pas à jour.
