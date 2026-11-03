---
id: sty-116
type: story
title: "Connexion éteinte, « OK » pousse la branche principale avec le jeton du vault du poste sous l'identité git du poste"
status: draft
template_version: 4
requirements: [req-059]
depends_on: [sty-115, sty-111, sty-112]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-116 · Connexion éteinte, « OK » pousse la branche principale avec le jeton du vault du poste sous l'identité git du poste

## Description

Un utilisateur du poste, connexion éteinte et jeton du vault configuré, voit « OK » relire, fusionner et pousser la branche principale comme connexion allumée, avec l'auteur de la configuration git du poste, vers `req-059#ac12`.

## Critères d'acceptation

- `req-059#ac12` « Connexion éteinte avec un jeton du vault configuré »
  Cette tranche livre la conversation et le « OK » qui poussent ; le contrôle des jetons au démarrage est sty-115.

1. **Sans identité git sur le poste, aucune conversation qui écrit** `[hypothèse]` (`sty-116#c1`)
   **Étant donné** un poste connexion éteinte dont la configuration git n'a ni nom ni adresse
   **Quand** l'utilisateur ouvre une conversation qui écrit
   **Alors** l'ouverture est refusée en disant que l'identité git du poste manque
   **Et** aucun conteneur n'est lancé

2. **Le jeton Copilot du poste passe au CLI par l'entrée standard** (`sty-116#c2`)
   **Étant donné** `COPILOT_GITHUB_TOKEN` donné au back end connexion éteinte
   **Quand** une conversation s'ouvre
   **Alors** le conteneur du CLI reçoit ce jeton par l'entrée standard et aucun conteneur ne le porte dans sa configuration
   **Et** aucun jeton de session n'existe, aucune session n'étant ouverte

3. **Un jeton du vault devenu inutilisable refuse « OK » et mène à la configuration** (`sty-116#c3`)
   **Étant donné** un jeton du vault que GitLab refuse après le démarrage
   **Quand** l'utilisateur clique sur « OK »
   **Alors** rien n'est fusionné et les changements restent à relire
   **Et** la conversation dit que le jeton du vault est à corriger dans la configuration du poste, sans écran de saisie

## Limites

- À ne pas modifier : la conversation connexion éteinte sans jeton du vault, qui fusionne sans push (`ftr-002`).
- À ne pas modifier : les credentials git du poste, clé SSH et credential helper, qui ne servent jamais.
- Cette tranche s'exécute dans l'intégration explicite du runtime (`agf-studio.runtime-slice.enabled`), comme sty-115 ; l'activation du profil complet reste celle de sty-106 `[hypothèse]`.
- `COPILOT_GITHUB_TOKEN` est lue par l'accès connexion éteinte que cette tranche écrit, non par le port des jetons GitLab.
- L'identité git du poste est lue par la commande de démarrage et passée au back end ; la façon dont elle l'est dépend de la réponse à la question ci-dessous.

## Références

- sc-014#st5 — aucun jeton du vault utilisable
- adr-025 — jetons et identité connexion éteinte ; « OK » exécuté avec le jeton du vault
- adr-005 — canal de l'entrée standard vers le conteneur du CLI
- sty-115 — lecture et contrôle des jetons GitLab du poste
- sty-111 — « OK » qui pousse
- sty-112 — « OK » refusé avec sa raison
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeAccess.java` — l'accès attendu par le runtime ; connexion éteinte, aucun adaptateur ne le fournit hors des doubles de test
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/local/LaunchController.java` — le lancement du profil local connexion éteinte

## Questions ouvertes

- **q1** · 2026-11-03 · open · Comment le nom et l'adresse de la configuration git du poste atteignent-ils le back end connexion éteinte ? adr-025 dit « lus par la commande de démarrage et passés au back end par son environnement » sans fixer les noms des variables (la commande de démarrage est une hypothèse), et connexion éteinte aucun adaptateur de RuntimeAccess n'existe hors des doubles de test : qui fournit le principal fixe de l'espace du poste, cette story ou l'activation de sty-106 ? La story le fait, avec des variables d'environnement à nommer par l'Architect [hypothèse].
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : oui
