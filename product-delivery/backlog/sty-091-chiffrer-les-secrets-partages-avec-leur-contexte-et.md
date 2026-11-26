---
id: sty-091
type: story
title: Chiffrer les secrets partagés avec leur contexte et leur version de clé
status: done
template_version: 1
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-091 · Chiffrer les secrets partagés avec leur contexte et leur version de clé

## Description

Cette story de livraison fournit le chiffrement partagé consommé par les credentials de ftr-007 et les conversations de ftr-015 puis ftr-014, sans activer le stockage ni revendiquer à elle seule la couverture de req-033.

## Critères d'acceptation

1. **Un chiffré retrouve son contenu dans son contexte** (`sty-091#c1`)
   **Étant donné** une clé active de 256 bits et un contexte autorisé du contrat partagé
   **Quand** un contenu est chiffré puis déchiffré
   **Alors** les octets originaux sont retrouvés par AES-256-GCM avec version de format, identifiant de clé, nonce de 12 octets et tag de 16 octets
   **Et** des vecteurs indépendants vérifient le format, l'AAD et le tag sans se limiter à un aller-retour du même code.

2. **L'échange de données et la corruption sont refusés** (`sty-091#c2`)
   **Étant donné** un chiffré changé d'espace, de message ou d'usage, ou dont nonce, contenu, tag, version ou clé sont invalides
   **Quand** le déchiffrement est demandé
   **Alors** un échec typé ne restitue aucun texte clair, même partiel
   **Et** l'enveloppe d'origine reste intacte ; l'erreur ne devient jamais une chaîne vide.

3. **Deux chiffrements n'emploient pas un nonce prévisible ou fixe** (`sty-091#c3`)
   **Étant donné** la même clé et le même contenu chiffrés plusieurs fois
   **Quand** les enveloppes sont produites
   **Alors** les nonces proviennent d'un générateur cryptographique et changent à chaque chiffrement
   **Et** une source de hasard défaillante échoue sans produire de chiffré ; les tests vérifient l'usage d'un nouveau nonce sans prétendre prouver statistiquement l'absence de collision universelle.

4. **La rotation ne perd pas la donnée ancienne** (`sty-091#c4`)
   **Étant donné** une enveloppe produite par une ancienne clé encore disponible et une nouvelle clé active
   **Quand** son rechiffrement est demandé
   **Alors** le nouveau chiffré porte la clé active et restitue le même contenu au même contexte
   **Et** une clé ancienne absente ou une erreur de chiffrement laisse l'enveloppe originale intacte, sans écriture de stockage cachée.

5. **Le contrat commun est non ambigu** (`sty-091#c5`)
   **Étant donné** des identifiants comportant des caractères JSON à échapper
   **Quand** les contextes espace, message et secret de pod sont sérialisés
   **Alors** les octets UTF-8 de l'AAD sont identiques chez les deux consommateurs, déterministes et distincts selon le propriétaire et l'usage
   **Et** les tests couvrent champs vides, base64 invalide, tableau modifié et clés de longueur invalide sans laisser de contexte construit depuis un chiffré non autorisé.

6. **Aucune clé ni donnée sensible ne sort de la fondation** (`sty-091#c6`)
   **Étant donné** des clés et contenus marqueurs dans les parcours de succès, d'erreur et de rotation
   **Quand** les sorties, exceptions, journaux et représentations textuelles sont inspectés
   **Alors** aucun marqueur n'est exposé et aucune clé n'est enregistrée dans un fichier ou un composant de session
   **Et** le profil local existant démarre sans clé de chiffrement puisque cette fondation ne l'active pas ; seul le consommateur explicite exige ses clés.

## À préserver

- Ni MongoDB, ni API de credentials, ni écriture de conversation : leurs services restent les seuls écrivains. La présence d'un primitive chiffrante ne prouve pas que tous leurs champs sont déjà chiffrés.
- La forme de l'AAD et le contrat interne restent soumis à la revue indépendante avant ready ; la clé ne vient jamais d'une valeur par défaut commitée.

## Références

- adr-019 ; req-033 ; ftr-007 ; ftr-015 ; ftr-014.
- `product-knowledge/architecture/documents/persistence-espaces-et-secrets.md`, contrat de SecretCipherPort.
- `agf-studio-back:pom.xml` — Java 21 et pile existante ; aucune mise à niveau demandée par cet enabler.

## Décisions

- **d1** · 2026-11-01 · Verdict global : excellent — les six critères sont vérifiables indépendamment, les gates mécaniques passent et la fondation reste distincte de son activation. La revue précise UTF-8 et les échappements JSON sans normalisation Unicode, le base64 canonique, les bornes avant décodage, le chargement explicite des clés et la propriété sty-091. Ces précisions sont acceptées par la décision conditionnelle de l'orchestrateur après revue ; aucune approbation humaine ni livraison de consommateur n'est revendiquée.
  - Raison : [observé] Contrat relu contre adr-019 et standards épinglés AES-GCM-256 et gestion des secrets ; [déclaré] décision d'orchestration autorisant la construction après ces corrections. Aucun constat bloquant ne reste ; les erreurs sont typées sans cause sensible et la rotation ne modifie jamais le stockage.
  - Décidé par : reviewer
- **d2** · 2026-11-01 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-01 · Verdict global : excellent. [observé] La revue indépendante du code da2de17 ne relève aucun défaut bloquant ; l'orchestrateur accepte son intégration. [mesure] Les critères c1 à c6 sont vérifiés : vecteur AES-GCM indépendant avec AAD et tag ; rejet d'altération et de contexte différent sans texte partiel ; nonce issu de SecureRandom renouvelé et panne explicite ; rotation sans modifier l'original ; UTF-8 et base64 canoniques avec bornes ; absence de clés ou contenus dans logs, erreurs et représentations. Un contrôle indépendant rejette aussi un identifiant de clé dupliqué via échappement Unicode et une substitution de contexte contenant des délimiteurs JSON. [observé] Intégration locale au backend 3c4dbde, sans bean, clé de repli, écriture de stockage ou activation de consommateur.
  - Raison : [mesure] Candidate : 77 tests ciblés et package réussis. Combinaison avec sty-090 : 162 tests dans 12 classes, zéro échec, erreur ou saut, puis package réussi ; rapports /tmp/agf-security-combined-tests/junit et summary.json, logs /tmp/agf-security-combined-tests.log et /tmp/agf-security-combined-build.log, vérification indépendante /tmp/agf-security-review/boundary-result.txt. Chaque vérification propre à la story est prouvée ; le ticket restera inchangé après done. Les consommateurs restent responsables des écritures atomiques et du retrait des anciennes clés après migration, sans prétendre couvrir seuls req-033.
  - Décidé par : reviewer
- **d4** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
