---
id: sty-086
type: story
title: "Démonstration réelle : le Copilot CLI en conteneur répond, sans jeton exposé, sous la politique headless"
status: draft
template_version: 4
requirements: [req-056]
depends_on: [sty-020]
role: builder
repositories: [agf-studio-back]
---

# sty-086 · Démonstration réelle : le Copilot CLI en conteneur répond, sans jeton exposé, sous la politique headless

## Description

Sur un poste avec Docker et un jeton Copilot, l'équipe montre que le vrai Copilot CLI d'un conteneur de session répond, que le jeton reste secret et que la politique headless tient, ce que les tests de sty-020 ne prouvent qu'avec un faux lanceur et un faux client.

## Critères d'acceptation

- `req-056` — le point (1) du seuil, le Copilot CLI en conteneur piloté par le SDK, dans sa preuve réelle ; les points (2) et (4) restent portés par sty-020

1. **Le jeton Copilot n'est lisible ni dans le worktree, ni dans le journal, avec le vrai CLI** (`sty-086#c1`)
   **Étant donné** une session réelle ouverte à connexion éteinte, avec le jeton Copilot dans la variable `COPILOT_GITHUB_TOKEN` du back end
   **Quand** le conteneur de session se lance et que le vrai CLI répond à un message
   **Alors** le CLI du conteneur s'authentifie auprès de Copilot
   **Et** le jeton n'apparaît ni dans le worktree ni dans le journal
   **Et** la preuve est un compte rendu de démonstration (commandes lancées, sorties masquées), pas un test unitaire
2. **Le vrai CLI en conteneur est piloté à distance par le SDK** (`sty-086#c2`)
   **Étant donné** un Copilot CLI réel lancé en serveur dans un conteneur de session
   **Quand** le back end le pilote par setCliUrl
   **Alors** le SDK Java envoie le message à ce CLI, et la réponse revient par le flux de la conversation
3. **La politique headless est effective dans une session réelle** (`sty-086#c3`)
   **Étant donné** une session réelle ouverte sur le super agent avec la configuration d'adr-079
   **Quand** une écriture hors du worktree, une commande composée et un exécutable non épinglé sont demandés
   **Alors** chacun est refusé avec une raison lisible, sans approbation interactive ni allow-all
   **Et** les écritures dans le worktree et les exécutables agf-method ou uv épinglés sont permis
4. **La méthode installée est celle qui est épinglée, et le fichier écrit passe le contrôle** (`sty-086#c4`)
   **Étant donné** une image contenant réellement agf-method 0.11.0 et les versions épinglées par adr-079, vérifiées au démarrage, puis un skill qui écrit un artefact dans la session
   **Quand** la fin de workflow est demandée sur cette conversation
   **Alors** `agf-method check --paths` appliqué au fichier écrit ne rend aucune erreur
   **Et** une version absente ou divergente refuse explicitement le démarrage, sans installation flottante
5. **L'entrypoint reçoit le jeton Copilot par l'entrée standard et ne l'exporte que dans le processus du CLI** (`sty-086#c5`)
   **Étant donné** l'entrypoint du conteneur de session, lancé avec le jeton Copilot écrit sur son entrée standard
   **Quand** l'entrypoint démarre le CLI
   **Alors** le jeton est lu depuis l'entrée standard, sans argument ni variable posée avant le lancement
   **Et** le jeton n'est exporté que dans l'environnement du processus du CLI, pas dans celui de l'entrypoint ni d'un autre processus du conteneur

## Limites

- À ne pas modifier : les fichiers du vault, que le code d'agf-studio n'écrit jamais.
- Cette story est la porte de recette de la tranche locale de ftr-002 : elle n'est pas un test unitaire et ne peut être faite que sur un poste avec Docker, l'image de session et un jeton Copilot.
- Le contrôle du fichier écrit à chaque réponse (ancien sty-020#c8) relève de la tranche plateforme (adr-086) ; en local, le contrôle se fait à la fin de workflow, selon la règle que la version locale suit encore (ARCHITECTURE.md, Écarts).

## Références

- sty-020 — les critères c5 à c9 d'origine, déplacés ici et renumérotés c1 à c5 (sty-020#c5 devient sty-086#c1, c6 devient c2, c7 devient c3, c8 devient c4, c9 devient c5)
- adr-083 — un conteneur par session d'agent (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- adr-087 — le profil local, connexion éteinte : le jeton Copilot passe par l'entrée standard du conteneur
- adr-079 — politique effective et runtime méthode 0.11 acceptés
- adr-086 — le contrôle de cohérence de la plateforme (la version locale contrôle à la fin de workflow, règle remplacée suivie telle qu'écrite sur le poste : ARCHITECTURE.md, Écarts)
- `agf-studio-back:container/entrypoint.sh` — entrée du conteneur de session, non testée
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/agent/HeadlessPermissionPolicy.java` — politique couverte par des tests unitaires seulement
