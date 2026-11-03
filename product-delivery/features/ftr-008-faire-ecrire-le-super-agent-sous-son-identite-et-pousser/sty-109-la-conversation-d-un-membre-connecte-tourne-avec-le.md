---
id: sty-109
type: story
title: "La conversation d'un membre connecté tourne avec le jeton de sa session et ses commits portent son identité GitHub"
status: draft
template_version: 4
requirements: [req-059]
depends_on: [sty-108, sty-099, sty-100]
role: builder
repositories: [agf-studio-back]
---

# sty-109 · La conversation d'un membre connecté tourne avec le jeton de sa session et ses commits portent son identité GitHub

## Description

Un membre connecté à l'espace démo ouvre une conversation durable, grâce au fournisseur de production du port `Vaults` de l'accès connecté, dont la session de l'agent tourne avec le jeton de sa propre session et dont les commits portent son identité GitHub, vers `req-059`.

## Critères d'acceptation

- `req-059#ac1` « La conversation tourne avec le jeton de son utilisateur »
- `req-059#ac6` « L'auteur des commits »
  Cette tranche livre le nom du compte, le repli sur le login et l'adresse noreply ; l'auteur de la configuration du poste, connexion éteinte, vient avec la story de la connexion éteinte.

1. **Chaque conteneur reçoit ses jetons par l'entrée standard, jamais par sa configuration** (`sty-109#c1`)
   **Étant donné** « dev-a » connecté, dans un espace dont le jeton du vault est enregistré
   **Quand** il crée une conversation
   **Alors** le conteneur du CLI reçoit le jeton de la session de « dev-a » et le conteneur de l'auxiliaire reçoit les jetons GitLab de l'espace, chacun par l'entrée standard
   **Et** aucun de ces jetons n'est lisible dans la configuration d'un conteneur

2. **Deux membres, deux jetons** (`sty-109#c2`)
   **Étant donné** « dev-a » et « dev-b » connectés dans le même espace, chacun avec sa conversation
   **Quand** les deux conversations tournent en même temps
   **Alors** le conteneur du CLI de chaque conversation ne porte que le jeton de la session de son membre
   **Et** aucun conteneur ne porte le jeton de l'autre

3. **Le fournisseur de production du port `Vaults` ouvre la conversation** (`sty-109#c3`)
   **Étant donné** un espace connecté, déclaré dans la configuration du poste avec le remote de son vault et ses repositories de code liés
   **Quand** un membre autorisé crée une conversation
   **Alors** le fournisseur rend la charge d'ouverture de l'auxiliaire (remote du vault, branche de la conversation, version de la méthode du vault, identité du membre, repositories de code liés), les jetons de l'espace par le port de sty-108 et le jeton de la session, et le chemin d'un artefact à la tête exacte de la conversation

## Limites

- À ne pas modifier : la connexion, la session et l'accès à l'espace livrés par `ftr-007`.
- À ne pas modifier : la conversation du profil éphémère, qui reste sans connexion ni jeton de session.
- Aucune story de front n'est écrite pour cette tranche : le parcours dans le navigateur attend le client durable de sty-105 `[hypothèse]`.
- Le jeton de la session n'est ni en base, ni dans un fichier, ni dans une réponse de l'API, ni dans un journal (`req-032`).

## Références

- adr-005 — le jeton GitHub passe au conteneur du CLI par l'entrée standard ; la première story qui livre `req-059#ac1` vérifie ce canal
- adr-024 — l'auteur et le committer d'un commit approuvé sont l'utilisateur de la conversation
- adr-025 — identité connexion allumée : nom du compte GitHub ou login, adresse `<id>+<login>@users.noreply.github.com`
- sty-099 — la première conversation durable dans deux conteneurs isolés
- sty-108 — le port des jetons GitLab que le fournisseur appelle
- sty-100 — l'approbation produit un commit exact, à l'identité réservée avec l'intention
- sc-010
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/LoginRuntimeAccess.java` — adaptateur réel de l'accès : son nom de principal est le login, jamais le nom du compte ; son port `Vaults` n'a aucune implémentation hors tests
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/login/LoginRuntimeSessionConfiguration.java` — l'accès réel n'est créé que si un bean `Vaults` existe, donc jamais en production aujourd'hui
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/DockerConversationPods.java` — remise des secrets à l'entrée standard au lancement des deux conteneurs

## Questions ouvertes

- **q1** · 2026-11-03 · open · Qui écrit le chemin d'un artefact à la tête exacte d'une conversation (artifactPath du port Vaults) ? Le contrat décrit la lecture d'un artefact d'une conversation, avec un chemin résolu par la méthode et jamais par le client, mais aucune unité du back end ne le résout aujourd'hui pour l'accès connecté. Le fournisseur de production le fait-il par agf-method sur le clone de la conversation, ou une autre unité le porte-t-elle ? La story l'écrit dans le fournisseur [hypothèse].
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : oui
