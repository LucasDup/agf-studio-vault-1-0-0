---
id: sty-108
type: story
title: "Le back end lit les jetons GitLab de l'espace par un seul port, depuis le document espace chiffré"
status: draft
template_version: 4
requirements: []
depends_on: [sty-055]
role: builder
repositories: [agf-studio-back]
---

# sty-108 · Le back end lit les jetons GitLab de l'espace par un seul port, depuis le document espace chiffré

## Description

Mise en place sans requirement : la première conversation connectée ne peut remettre aucun jeton du vault à l'auxiliaire tant qu'un seul port ne lit pas, déchiffrés, les jetons GitLab que `ftr-007` enregistre dans le document de l'espace.

## Critères d'acceptation

1. **Le jeton du vault enregistré est lu déchiffré, en mémoire seulement** (`sty-108#c1`)
   **Étant donné** un espace dont le jeton du vault a été enregistré chiffré par la saisie de `ftr-007`
   **Quand** le runtime ou le clone de lecture demande le jeton du vault de cet espace
   **Alors** le port rend le jeton en clair pour cet usage seul
   **Et** aucune réponse de l'API, aucun journal ni aucune erreur ne le contient

2. **Chaque jeton inutilisable a son refus** (`sty-108#c2`)
   **Étant donné** un espace dont le jeton du vault est absent, expiré ou illisible avec la clé courante
   **Quand** le port est interrogé
   **Alors** il refuse en disant lequel des trois états s'applique
   **Et** le refus ne porte aucune valeur de jeton

3. **Le jeton remplacé est celui que l'on lit ensuite** (`sty-108#c3`)
   **Étant donné** un jeton du vault remplacé par la saisie de `ftr-007`
   **Quand** le port est interrogé de nouveau
   **Alors** il rend le jeton remplacé, jamais le précédent

4. **Le jeton du code reste distinct et facultatif** (`sty-108#c4`)
   **Étant donné** un espace sans jeton du code
   **Quand** le runtime demande les jetons de l'espace
   **Alors** il reçoit le jeton du vault seul et rien ne refuse
   **Et** quand les deux existent, le jeton du code n'est jamais rendu à la place de celui du vault

5. **Le clone de lecture d'un espace connecté s'authentifie par ce port** (`sty-108#c5`)
   **Étant donné** un espace du profil connecté dont le jeton du vault est enregistré
   **Quand** le clone de lecture de cet espace avance
   **Alors** il lit le remote avec le jeton rendu par le port
   **Et** aucune variable d'environnement nommée par espace n'est consultée pour cet espace

## Limites

- À ne pas modifier : l'enregistrement, le chiffrement et l'affichage des jetons GitLab livrés par `ftr-007`.
- À ne pas modifier : le clone de lecture des espaces du profil éphémère, qui garde son jeton lu par le nom de variable déclaré.
- L'adapter qui lit les variables d'environnement connexion éteinte n'est pas livré ici, il vient avec la story de la connexion éteinte.

## Références

- adr-025 — un seul port `GitLabTokenPort`, deux adapters ; ici celui du document espace
- adr-019 — le jeton GitLab n'est jamais renvoyé par l'API ni journalisé
- sty-055 — les deux jetons GitLab sont enregistrés chiffrés
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/gitlab/GitlabCredentialsService.java` — chiffre et déchiffre les jetons pour la saisie et l'état ; ne rend jamais le jeton en clair à un consommateur
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/readclone/VaultCredentialsPort.java` — port du clone de lecture, dont l'unique adapter lit une variable d'environnement
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/runtime/conversation/RuntimeCredentials.java` — le lot de jetons que le runtime attend (GitHub, vault, code facultatif)
