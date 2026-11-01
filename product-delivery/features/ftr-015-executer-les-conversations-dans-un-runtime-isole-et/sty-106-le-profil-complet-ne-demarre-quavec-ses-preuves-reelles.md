---
id: sty-106
type: story
title: "Le profil complet ne démarre qu’avec ses preuves réelles de reprise et d’isolation"
status: draft
template_version: 4
requirements: [req-031, req-032, req-033]
depends_on: [sty-105, sty-104, sty-094]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-106 · Le profil complet ne démarre qu’avec ses preuves réelles de reprise et d’isolation

## Description

L'utilisateur active explicitement le profil complet seulement après les vérifications réelles du runtime et conserve un refus clair quand une garantie manque.

## Critères d'acceptation

- `req-031`, `req-032`, `req-033` — matrice complète d'isolation et de confidentialité.

1. **Matrice d'activation réelle** (`sty-106#c1`)
   **Étant donné** deux utilisateurs, deux conversations et des tokens marqueurs de recette
   **Quand** les scénarios d'isolation, panne, chiffrement et fusion sont exécutés sur les vrais conteneurs et remotes
   **Alors** le rapport identifie chaque tentative et fenêtre de panne, sans test sauté ni double de pod présenté comme preuve

2. **Activation explicite** (`sty-106#c2`)
   **Étant donné** une configuration complète ou une dépendance manquante
   **Quand** la commande de lancement est exécutée
   **Alors** seul le choix explicite et valide expose v2 prête ; sinon le démarrage refuse ou expose indisponible, sans repli en mémoire ni credential du poste

3. **Frontières externes conservées** (`sty-106#c3`)
   **Étant donné** une fixture locale passe toutes les preuves
   **Quand** le résultat est consigné
   **Alors** il prouve le profil local complet, pas EKS ni les accords d'entreprise, qui restent ftr-014

4. **Ancien profil intact** (`sty-106#c4`)
   **Étant donné** la même application lancée selon son mode éphémère actuel
   **Quand** les parcours de lancement, lecture et conversation sont exécutés
   **Alors** aucun Mongo implicite, migration de session ou nouveau conteneur complet n'est activé et les tests de non-régression passent

## Limites

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- interface conversations (`conversations-v2.json`) — découverte et tous les parcours
- interface git-auxiliary (`git-auxiliary.yaml`) — garanties consommées
- adr-018, adr-019, adr-024, adr-025
- sc-010, sc-016
- agf-studio-back:ci/unit — ne prouve pas seul Docker
- agf-studio-front:ci/unit — tests navigateur
- req-089, req-101 — preuves des tranches précédentes vérifiées ensemble à l'activation
