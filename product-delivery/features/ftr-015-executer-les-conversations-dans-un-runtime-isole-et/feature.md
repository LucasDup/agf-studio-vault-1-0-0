---
id: ftr-015
type: feature
title: Exécuter les conversations dans un runtime isolé et durable
status: validated
template_version: 7
slice: null
kpis: []
depends_on: [ftr-002]
---

# ftr-015 · Exécuter les conversations dans un runtime isolé et durable

## Pourquoi

adr-025 fait dépendre l'entrée en vigueur du profil local complet d'une feature de runtime encore absente du suivi de livraison [document].
Les utilisateurs doivent conserver leur travail approuvé au redémarrage et les conversations doivent rester isolées avant d'activer les credentials et le serveur partagé.

## Résultat attendu

Un utilisateur retrouve le travail approuvé de sa conversation après un redémarrage, avec un résultat de publication explicite et sans accès aux autres sessions.

## Périmètre

**Dans le périmètre**

- Le runtime local complet des conversations et sa reprise selon adr-024 et adr-025.
- L'état durable des espaces et conversations, le chiffrement et les verrous nécessaires au runtime selon adr-018 et adr-019.
- La publication avec les seuls credentials prévus, l'isolation des sessions et le contrôle avant fusion.
- L'activation du profil complet seulement quand ces garanties sont vérifiées ensemble.
- Le clone de lecture propre à chaque espace, avancé après publication et relu à intervalle borné selon adr-023.

**Hors périmètre**

- L'authentification GitHub et la saisie des credentials : ftr-007.
- Le déploiement partagé et la mesure d'usage : ftr-014.
- Les fichiers joints, dont le transfert reste architecture#q44.

**Contraintes**

- Réutiliser le harnais existant ; appliquer adr-024 et adr-025 sans remplacer l'auxiliaire par le git du poste.
- Le profil local actuel garde ses garanties tant que le profil complet ne peut pas être activé.
- L'accord d'hébergement de MongoDB en entreprise reste architecture#q29 ; il ne constitue pas une preuve de validation du runtime local.

## Évolutions d'interface

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| `git-auxiliary` | `git-auxiliary.yaml` | compatible | sty-095 |
| `conversations` | `conversations-v2.json` | compatible | sty-096 |

Le contrat interne 1.1 spécifie les payloads, résultats et fermeture gardée ; sty-090 a livré seulement l'enveloppe 1.0 et ne prend pas encore en charge `close`. sty-095 et sty-096 portent les deux évolutions d'interface. La famille publique v2 ajoute les conversations durables et leur découverte, sans modifier v1 éphémère ; sa migration cliente couvre tous les flux, sans repli sur v1 après un refus. La persistance, les séquences, le contrôle Docker en deux phases et le découpage sont décrits dans `product-knowledge/architecture/documents/runtime-isole-durable.md`. Aucune commande auxiliaire n'est exposée au navigateur.

## Terminé quand

1. Le redémarrage avec une publication en attente conserve le travail approuvé et ne le publie pas deux fois (req-089#ac1).
2. Une récupération impossible ne se présente jamais comme une réussite (req-089#ac2).
3. Une commande d'une ancienne génération ne modifie pas la conversation reprise (req-089#ac3).
4. Deux sessions simultanées satisfont le test d'isolation de req-031, aucun secret n'apparaît selon req-032 et le stockage satisfait req-033.
5. Une fusion concurrente qui introduit une erreur de cohérence est bloquée selon req-101, sans blocage indu pour une erreur déjà présente ou exclue.

## Hypothèses

- La fondation du runtime précède l'activation complète de ftr-007 et ftr-008 ; leur préparation peut avancer indépendamment [hypothèse].
- Les enablers partagés sty-089, sty-090 et sty-091 sont livrés ; sty-094 prépare la relecture distante commune avec ftr-027. Aucun ne prouve seul l'activation ni la livraison du runtime [observé].

## Décisions

- **d1** · 2026-11-01 · Correction de la revue indépendante autorisée par l’orchestrateur : la cible ajoute des routes publiques v2 pour ses conversations durables et garde v1 éphémère inchangée. Le commit suivi d’un push automatique et la fermeture définitive contredisent les promesses v1 ; une variation silencieuse était écartée. La migration de tous les flux du client et la découverte explicite font partie de l’activation. L’ordre interne close, ses gardes de refs et la reconstruction des revues depuis des objets Git retenus complètent les contrats ; sty-090 livré ne prend pas encore close en charge.
  - Raison : Écarts observés dans le contrat public courant face à adr-024/025 ; standard de version d’URL ck:2-architecture#2-3-conception-d-api-rest/versioning@524fcbd relu. Correction décidée par l’orchestrateur sur le constat du reviewer ; aucune approbation humaine ni réalisation attribuée.
  - Décidé par : reviewer
- **d2** · 2026-11-01 · Verdict global : bon — revue indépendante critique, cas limites et architecture de la feature et de ses requirements. Les payloads métier, intentions durables, reprise/fence, contrôle Docker isolé, approbation exacte et preuve distante couvrent les chemins nominaux, refus, concurrence, réponse perdue et récupération. Les écarts élevés ont été corrigés après décision de l’orchestrateur : close gardé, reconstruction immuable des revues et famille publique v2 avec migration complète du client. Les corrections sont écrites par ce reviewer, sans seconde revue indépendante revendiquée. OpenAPI et lint valides ; zéro erreur/avertissement sur les artefacts corrigés. Les accords de déploiement partagé restent hors activation locale ; aucune preuve d’implémentation runtime n’est revendiquée.
  - Raison : Validation acceptée par l’orchestrateur sur preuves de revue et corrections bornées. req-089, req-031/032/033 et req-101 ont été lus et vérifiés contre leur checklist ; q1 reçoit maintenant des contrats précis et une matrice de preuve. Une nouvelle revue indépendante portera le découpage créé ensuite.
  - Décidé par : reviewer
- **d3** · 2026-11-01 · The feature checklist passes.
  - Raison : Revue indépendante et corrections autorisées, verdict ftr-015#d2 ; accord de validation de l’orchestrateur. Gate effectivement vérifiée, pas une approbation humaine.
  - Décidé par : reviewer
- **d4** · 2026-11-01 · Every requirement that names this feature in its `features` passes the requirement checklist.
  - Raison : Revue indépendante et corrections autorisées, verdict ftr-015#d2 ; accord de validation de l’orchestrateur. Gate effectivement vérifiée, pas une approbation humaine.
  - Décidé par : reviewer
- **d5** · 2026-11-01 · The `edge-case-hunter` lens of `agf-review` has run on the feature and its requirements and its verdict is recorded in the decisions.
  - Raison : Revue indépendante et corrections autorisées, verdict ftr-015#d2 ; accord de validation de l’orchestrateur. Gate effectivement vérifiée, pas une approbation humaine.
  - Décidé par : reviewer
- **d6** · 2026-11-01 · The architect has also reviewed the feature, because it touches the architecture (it changes an interface, or it or a requirement naming it cites an adr).
  - Raison : Revue indépendante et corrections autorisées, verdict ftr-015#d2 ; accord de validation de l’orchestrateur. Gate effectivement vérifiée, pas une approbation humaine.
  - Décidé par : reviewer
- **d7** · 2026-11-01 · Passage au statut validated confirmé : La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions. ; L'Architect a aussi relu la feature, parce qu'elle touche l'architecture (elle change une interface, ou elle ou un requirement qui la nomme cite un adr).
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d8** · 2026-11-01 · Découpage formel créé : sty-095/096 portent les interfaces, sty-097 l’image/CI et sty-098 la persistance de conversation ; huit stories de comportement sty-099 à sty-106 livrent la cible entière. sty-099 est la première conversation navigateur avec deux vrais conteneurs et retour SSE durable. La migration cliente complète et l’activation sont explicites. Tous les tickets restent draft dans l’attente de la revue indépendante du découpage.
  - Raison : Découpage autorisé après validation par l’orchestrateur. Réutilise sty-089/090/091 et consomme sty-094 sans dupliquer son travail. Prérequis, dépendances et preuves bornés ; aucun accord externe de déploiement partagé ne remplace les preuves locales. Aucun second lecteur ni passage ready revendiqué.
  - Décidé par : architect

## Questions ouvertes
