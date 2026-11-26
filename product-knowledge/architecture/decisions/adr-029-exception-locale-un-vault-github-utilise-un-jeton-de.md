---
id: adr-029
type: adr
title: "Exception locale : un vault GitHub utilise un jeton de repository distinct du jeton de connexion Copilot"
status: accepted
template_version: 1
kind: exception
supersedes: null
accepted_on: 2026-11-03
decided_by: "Product owner d’agf-studio pour le fournisseur et la séparation des jetons ; proposition de formalisation par l’architect, soumise à revue."
review_before: 2027-02-03
---

# adr-029 · Exception locale : un vault GitHub utilise un jeton de repository distinct du jeton de connexion Copilot

## Porte sur

cap-administration, cap-acces, cap-super-agent ; profil local complet, espace `demo` ; agf-studio-back et agf-studio-front. Extension prospective liée à ftr-007 et ftr-015, sans modifier leurs contrats déjà gelés.

## Empêche

Un client qui transmet le jeton de connexion à Git comme si l’accès Copilot donnait accès au vault ; deux composants qui utilisent des credentials ou des remotes différents pour le clone de lecture et la conversation ; une validation GitHub qui remplace un jeton GitLab ou élargit les droits du code lié.

## Règle

[déclaré] Sur le poste, le fournisseur du repository est choisi explicitement. L’option GitHub concerne uniquement le vault HTTPS configuré par l’administrateur pour `demo`. Le jeton de repository est saisi séparément du jeton de connexion d’adr-005 ; aucun repli sur ce dernier, sur le credential du poste ou sur le magasin GitLab n’est permis. Cette formalisation reste proposée ; le choix du fournisseur et l’implémentation ne valent pas acceptation de l’ADR ni recette complète du runtime.

Le back end valide le repository exact par GitHub REST, version `2022-11-28`, puis par la découverte Git HTTPS `git-receive-pack`, sans écrire de référence. La permission du compte, la découverte du service et une publication effective sont trois preuves distinctes : la saisie ne prouve pas qu’un futur push sur une branche protégée réussira. Une expiration absente de la réponse du fournisseur reste inconnue, jamais illimitée.

Un seul service écrit le credential du repository dans un agrégat distinct. SecretCipherPort conserve AES-256-GCM et ses clés ; les données authentifiées lient espace, vault, fournisseur, remote et expiration. La révision compare-and-swap augmente exactement de un sur succès. L’appartenance actuelle est revérifiée après l’appel fournisseur et avant l’écriture. Une réponse perdue conduit à une relecture de l’état ; aucune répétition automatique de la saisie n’est autorisée.

Les membres lisent uniquement les métadonnées ; seul le rôle utilisateur remplace le jeton. Les contrôles de session et d’Origin restent ceux du profil local. Le même credential chiffré alimente, par consommation temporaire effacée, le clone de lecture et l’auxiliaire de la conversation. Il n’est jamais remis au CLI Copilot. Les repositories de code liés nécessitent leur credential distinct en lecture seule ; sans ce support pour le fournisseur choisi, l’ouverture refuse plutôt que réutiliser le jeton du vault en écriture.

L’activation du runtime exige la composition réelle, les images présentes, un clone de lecture utilisable et les credentials requis. Elle ne dépend ni d’une identité synthétique ni de l’objet de disponibilité du harnais pour autoriser les outils ou limiter les tours. Cette disponibilité technique ne vaut pas réussite de la matrice de recette de sty-106.

## Pourquoi

[déclaré] Le product owner a choisi le vault GitHub existant pour le jalon de conversation réelle du 2026-11-03, puis la saisie du jeton distinct dans l’application. La réutilisation automatique du jeton Copilot est écartée : elle confond deux autorisations et deux propriétaires de ressources. Les frontières de chiffrement et d’isolation existantes restent applicables.

## Portée de l'exception

Extension locale de la référence exclusive à GitLab dans adr-019, adr-023, adr-024 et adr-025. adr-005 continue de régir uniquement connexion et Copilot. Le magasin GitLab, son API et le profil éphémère sont conservés. Aucun accord GitHub d’entreprise, hébergement partagé, nouveau SSO ou droit de publication n’est déduit de ce choix.

La validation synchrone du nouveau credential est bornée à dix secondes, comme le contrôle de connexion existant, et déroge donc à la seconde de `ck:2-architecture#2-3-conception-d-api-rest@a02aa42`. Ce choix évite de créer une tâche durable portant un secret avant validation ; une saisie incertaine est relue par révision. Les conventions d’erreur et de chemin héritées du produit restent distinctes de cette exception.

## Risque et parades

Une clé peut être révoquée après validation : chaque opération garde ses refus et ses issues incertaines, sans succès de publication anticipé. Le fournisseur et le remote sont configurés côté serveur ; aucun URL de saisie ni redirect fournisseur n’est suivi. Les réponses sont bornées et assainies ; aucun secret n’est renvoyé dans les réponses de l’API ni inscrit dans les journaux ou les arguments du moteur Docker. Les standards de chiffrement et de gestion des secrets ont été relus : `ck:7-securite#7-2-cryptographie@6e987c9`, `ck:7-securite#7-4-securite-backend-java/gestion-des-secrets@9a26e31`.

[hypothèse] Date de revue à trois mois, ou avant toute extension au profil partagé ou aux credentials GitHub des repositories de code.

## À revoir avant le

2027-02-03
