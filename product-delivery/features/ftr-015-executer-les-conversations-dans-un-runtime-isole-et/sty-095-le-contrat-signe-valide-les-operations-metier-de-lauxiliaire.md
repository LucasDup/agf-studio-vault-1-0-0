---
id: sty-095
type: story
title: "Le contrat signé valide les opérations métier de l’auxiliaire et sa fermeture gardée"
status: draft
template_version: 4
requirements: []
depends_on: [sty-090]
role: builder
repositories: [agf-studio-back]
---

# sty-095 · Le contrat signé valide les opérations métier de l’auxiliaire et sa fermeture gardée

## Description

Cette story de livraison applique le contrat interne métier, nécessaire aux consommateurs runtime sans prétendre exécuter leurs effets Git.

## Critères d'acceptation

1. **Payloads fermés** (`sty-095#c1`)
   **Étant donné** chaque opération et ses variantes décrites par le contrat
   **Quand** un producteur émet une commande et le consommateur valide sa réponse
   **Alors** les formes valides concordent, et champ inconnu, variante invalide ou résultat incompatible sont refusés avant effet

2. **Fermeture nouvelle explicite** (`sty-095#c2`)
   **Étant donné** le protocole livré ne connaît pas encore close
   **Quand** la version métier est appliquée
   **Alors** producteur, consommateur et validation reconnaissent close avec ses gardes, et un handler absent demeure refusé

3. **Compatibilité vérifiée** (`sty-095#c3`)
   **Étant donné** les vecteurs et tests signés de sty-090
   **Quand** les schémas métier sont intégrés
   **Alors** les garanties HMAC, anti-rejeu, clôture et reprise restent prouvées, sans listener métier simulé annoncé livré

4. **Contrat exécutable** (`sty-095#c4`)
   **Étant donné** les fichiers appliqués au repository
   **Quand** le contrôle de contrat et les tests de cas limites sont lancés
   **Alors** ils valident chaque opération, les deux variantes check et les refus sans activer le runtime

## Limites

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — `git-auxiliary#executeGitCommand`
- adr-024, adr-025
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/auxiliary/protocol/AuxiliaryProtocol.java — enveloppe livrée
