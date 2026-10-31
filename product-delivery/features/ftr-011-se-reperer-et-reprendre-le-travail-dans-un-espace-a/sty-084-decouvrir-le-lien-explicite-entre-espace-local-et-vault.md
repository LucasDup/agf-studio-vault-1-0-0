---
id: sty-084
type: story
title: "Découvrir le lien explicite entre espace local et vault sans base de données"
status: in-progress
template_version: 4
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-084 · Découvrir le lien explicite entre espace local et vault sans base de données

## Description

Cette story de livraison applique l'interface de découverte locale et son raccordement front, prérequis de la conversation sans base, sans ajouter de requirement métier.

## Critères d'acceptation

### c1 · Démarrage sans base

```gherkin
Étant donné le mode local éphémère et un vault existant configuré
Quand le service démarre sans MongoDB ni clé de chiffrement de base
Alors la découverte locale répond avec un runtimeId neuf et aucun service de base n'est requis
Et les fichiers et commits déjà présents restent intacts
```

### c2 · Liaison explicite ou refus

```gherkin
Étant donné une liaison déclarée agf vers le vault nommé agf-studio
Quand le front ouvre ce vault
Alors il découvre agf sans le déduire du nom et conserve les URLs du vault
Et une configuration absente, multiple, ambiguë, invalide ou vers un vault inconnu refuse le démarrage local
Et une demande de conversation pour un trigramme non lié répond space-not-found sans accès au disque
```

### c3 · Aucun contournement de profil

```gherkin
Étant donné un profil authentifié ou partagé
Quand la découverte locale est demandée
Alors elle répond local-mode-disabled sans liaison ni chemin
Et les contrôles de propriété des espaces restent actifs
Et en local GET spaces continue de répondre login-disabled
```

### c4 · Durée de session visible

```gherkin
Étant donné un client qui conserve un ancien runtimeId
Quand il retrouve le serveur avec un nouveau runtimeId
Alors il invalide les anciennes conversations et leurs brouillons sans réenvoi automatique
Et il annonce la perte des conversations avec conservation des fichiers et commits
Et il propose une nouvelle conversation sans interface de récupération inventée
```

## Limites

Pas de ftr-004, clonage, provisionnement, authentification, stockage de conversation ni déplacement de fichiers. L'interface est additive ; absence de découverte ne vaut jamais autorisation de fabriquer un espace. Le runtime épinglé et sa preuve fournisseur de backend45 restent un travail distinct, réutilisable sans attendre cette interface.

## Références

- adr-081 — phase locale ; revue indépendante attendue.
- ftr-011 — interface local-spaces (`local-spaces.yaml`), opération `listLocalSpaces`.
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/VaultsProperties.java — catalogue réel à 15c4d2e.
- sc-010

## Décisions

- **d1** · 2026-10-29 · Tranche de livraison/interface de mission 44, quatre contrôles : démarrage sans base, liaison explicite, refus hors mode et durée de session. Cette configuration autorisée ne prouve aucun runtime ; la story reste draft et attend la revue de la phase locale.
  - Raison : Prérequis concret des appels par trigramme de sty-077 et sty-078 ; conservation du catalogue de vaults et des contrôles de profils.
  - Décidé par : analyste, auteur mission 44
- **d2** · 2026-10-29 · Mission53, revue indépendante du périmètre local : Verdict global : bon. Structure et contenu corrects ; checklist de préparation satisfaite, critères finis/vérifiables et tranche bornée.
  - Raison : Quatre contrôles de livraison/interface : sans base, liaison exacte, refus autres profils et durée de session ; prérequis concret077/078. Revue de spécification sous délégation, pas exécution des critères ni clôture.
  - Décidé par : reviewer
- **d3** · 2026-10-29 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
