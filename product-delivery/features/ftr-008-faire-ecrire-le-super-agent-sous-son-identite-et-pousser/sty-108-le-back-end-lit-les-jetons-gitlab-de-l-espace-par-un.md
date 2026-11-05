---
id: sty-108
type: story
title: "Le back end lit les jetons GitLab de l'espace par un seul port, depuis le document espace chiffré"
status: in-progress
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

## Limites

- À ne pas modifier : l'enregistrement, le chiffrement et l'affichage des jetons GitLab livrés par `ftr-007`.
- À ne pas modifier : le clone de lecture, dont le passage à ce port est sty-111.
- L'adapter qui lit les variables d'environnement connexion éteinte n'est pas livré ici, il vient avec la story de la connexion éteinte.

## Références

- adr-025 — un seul port `GitLabTokenPort`, deux adapters ; ici celui du document espace
- adr-019 — le jeton GitLab n'est jamais renvoyé par l'API ni journalisé
- sty-055 — les deux jetons GitLab sont enregistrés chiffrés
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/gitlab/GitlabCredentialsService.java` — chiffre et déchiffre les jetons pour la saisie et l'état ; ne rend jamais le jeton en clair à un consommateur
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/runtime/conversation/RuntimeCredentials.java` — le lot de jetons que le runtime attend (GitHub, vault, code facultatif)

## Décisions

- **d1** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-008 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
