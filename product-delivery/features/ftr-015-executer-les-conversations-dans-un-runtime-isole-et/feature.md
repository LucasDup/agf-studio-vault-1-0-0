---
id: ftr-015
type: feature
title: Exécuter les conversations dans un runtime isolé et durable
status: draft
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
| `git-auxiliary` | `git-auxiliary.yaml` | compatible | — |

Le contrat interne 1.1 proposé spécifie les payloads et résultats métier ; sty-090 a livré seulement l'enveloppe 1.0 et n'est pas revendiqué comme application de cette évolution. La nouvelle story d'interface sera attribuée après validation de la feature. La persistance, les séquences, le contrôle Docker en deux phases et la proposition complète de découpage sont décrits dans `product-knowledge/architecture/documents/runtime-isole-durable.md`. L'adaptation des API publiques existantes reste à vérifier à la revue, sans nouvelle route auxiliaire exposée au navigateur.

## Terminé quand

1. Le redémarrage avec une publication en attente conserve le travail approuvé et ne le publie pas deux fois (req-089#ac1).
2. Une récupération impossible ne se présente jamais comme une réussite (req-089#ac2).
3. Une commande d'une ancienne génération ne modifie pas la conversation reprise (req-089#ac3).
4. Deux sessions simultanées satisfont le test d'isolation de req-031, aucun secret n'apparaît selon req-032 et le stockage satisfait req-033.
5. Une fusion concurrente qui introduit une erreur de cohérence est bloquée selon req-101, sans blocage indu pour une erreur déjà présente ou exclue.

## Hypothèses

- La fondation du runtime précède l'activation complète de ftr-007 et ftr-008 ; leur préparation peut avancer indépendamment [hypothèse].
- Les enablers partagés sty-089, sty-090 et sty-091 sont livrés ; sty-094 prépare la relecture distante commune avec ftr-027. Aucun ne prouve seul l'activation ni la livraison du runtime [observé].

## Questions ouvertes

- **q1** · 2026-11-01 · open · Quels contrats de commande, reprise et persistance appliquent exactement adr-024 et adr-025, et quelles preuves de panne et d’isolation conditionnent l’activation du profil local complet ?
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : oui
