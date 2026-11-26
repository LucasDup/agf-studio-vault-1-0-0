---
id: sty-106
type: story
title: "Le profil complet ne démarre qu’avec ses preuves réelles de reprise et d’isolation"
status: in-progress
template_version: 1
requirements: [req-031, req-032, req-033]
depends_on: [sty-105, sty-104, sty-094, sty-119, sty-120]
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

## À préserver

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- interface conversations (`conversations-v2.json`) — découverte et tous les parcours
- interface git-auxiliary (`git-auxiliary.yaml`) — garanties consommées
- adr-018, adr-019, adr-028, adr-025
- sc-010, sc-016
- agf-studio-back:ci/unit — ne prouve pas seul Docker
- agf-studio-front:ci/unit — tests navigateur
- req-089, req-101 — preuves des tranches précédentes vérifiées ensemble à l'activation

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Activation explicite seulement avec matrice réelle isolation/pannes/chiffrement, prérequis matériels et ancien profil préservé ; ne prétend pas prouver EKS.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-03 · [déclaré] sty-119 et sty-120 sont ajoutées aux prérequis de sty-106, en conservant sty-105, sty-104 et sty-094 : le profil complet ne démarre qu'avec la découverte par une session neuve (sty-119) et le client de la reprise après panne (sty-120), coupés de sty-105. Aucun critère de sty-106 n'est changé, retiré ni déclaré prouvé.
  - Raison : [déclaré] Instruction explicite de l'orchestrateur, sur la délégation du product owner du 2026-11-02, après la revue indépendante sty-105#d4 : sty-106 dépend de sty-105 et des deux nouvelles stories. Cette décision est prise par l'exécution autonome, aucun humain ni rôle n'y a participé. État ready conservé : seul le lien aval change, comme pour sty-102#d3.
  - Décidé par : exécution headless
- **d4** · 2026-11-05 · adr-028 remplace adr-024 (acceptée le 2026-11-05) ; les règles citées sont inchangées, seul l'ordre de la clôture change. Décidé par : Analyst.
  - Raison : adr-024 est devenu superseded à l'acceptation d'adr-028 (VLT-07) ; la citation du ticket suit l'ADR en vigueur.
  - Décidé par : analyst
