---
id: sty-115
type: story
title: "Connexion éteinte, le back end lit les jetons GitLab du poste, les fait contrôler au démarrage ou refuse en nommant la variable refusée"
status: ready
template_version: 4
requirements: [req-059]
depends_on: [sty-108]
role: builder
repositories: [agf-studio-back]
---

# sty-115 · Connexion éteinte, le back end lit les jetons GitLab du poste, les fait contrôler au démarrage ou refuse en nommant la variable refusée

## Description

Sur un poste dont la connexion est éteinte, le back end lit les jetons GitLab du vault et du code dans leurs variables par le port de sty-108, les fait contrôler par GitLab au démarrage et refuse de démarrer en nommant la variable d'un jeton refusé, vers `req-059#ac12`.

## Critères d'acceptation

- `req-059#ac12` « Connexion éteinte avec un jeton du vault configuré »
  Cette tranche livre le jeton du vault valide donné par la configuration du poste ; le « OK » qui pousse avec ce jeton est sty-116.

1. **Les deux variables GitLab fixées par adr-025 sont les seules lues par le port** (`sty-115#c1`)
   **Étant donné** `AGF_STUDIO_GITLAB_VAULT_TOKEN` et `AGF_STUDIO_GITLAB_CODE_TOKEN` donnés au back end connexion éteinte
   **Quand** le runtime ou le clone de lecture demande les jetons GitLab de l'espace du poste
   **Alors** le port rend le jeton du vault et celui du code depuis ces variables
   **Et** aucune autre variable, aucun fichier du vault ni aucune configuration de `gh` n'est lu

2. **Un jeton refusé par GitLab empêche le démarrage et nomme sa variable** (`sty-115#c2`)
   **Étant donné** un jeton du vault ou du code que GitLab refuse
   **Quand** le back end démarre connexion éteinte
   **Alors** il refuse de démarrer en nommant la variable du jeton refusé
   **Et** ni la valeur du jeton ni un morceau de celle-ci n'est écrit

3. **Le jeton du vault est exigé, les deux autres non** (`sty-115#c3`)
   **Étant donné** un poste connexion éteinte sans jeton du vault
   **Quand** le back end démarre
   **Alors** il refuse de démarrer en disant que le jeton du vault manque
   **Et** un jeton du code ou GitHub absent ne bloque pas le démarrage

4. **Connexion allumée, le démarrage ne contrôle aucun jeton** (`sty-115#c4`)
   **Étant donné** le back end démarré connexion allumée, sans variable de jeton GitLab
   **Quand** il démarre
   **Alors** il démarre sans contrôler de jeton, et les jetons restent ceux du document de l'espace

## Limites

- À ne pas modifier : la saisie des jetons GitLab, qui n'existe pas connexion éteinte (`session`, `spaces` et `space-gitlab-tokens` répondent `404` `login-disabled`).
- À ne pas modifier : le démarrage du profil éphémère actuel, qui ne contrôle aucun jeton GitLab.
- `COPILOT_GITHUB_TOKEN` n'est pas lue par ce port, qui ne rend que des jetons GitLab : l'accès connexion éteinte de sty-116 la lit.
- Ces contrôles s'appliquent dans l'intégration explicite du runtime (`agf-studio.runtime-slice.enabled`) ; l'activation du profil complet reste celle de sty-106 `[hypothèse]`.
- Le droit de pousser sur une branche principale protégée ne se vérifie pas sans pousser `[hypothèse]` (architecture#q27) : le contrôle ne le prétend pas.

## Références

- adr-025 — les trois variables, un seul port, la vérification au démarrage et le refus de démarrer en nommant la variable
- adr-019 — un jeton n'est jamais journalisé
- sty-108 — le port et son adapter du document espace
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/gitlab/GitlabHttpVerifier.java` — contrôle déjà un jeton du vault et du code auprès de GitLab pour la saisie de `ftr-007`
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/readclone/ReadCloneConfiguration.java` — le port du clone de lecture lit aujourd'hui une variable dont le nom est configuré par espace
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/space/SpacePersistenceConfig.java` — composition du document espace, que le profil connexion éteinte n'utilise pas pour les jetons

## Décisions

- **d1** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-008 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
