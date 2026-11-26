---
id: adr-008
type: adr
title: Limiter l’exception HTTP aux deux lectures locales de reprise
status: accepted
template_version: 1
kind: exception
supersedes: null
accepted_on: 2026-10-29
decided_by: "Architecte, proposition sur délégation explicite du product owner ; acceptation réservée à la revue indépendante."
review_before: 2026-11-15
---

# adr-008 · Limiter l’exception HTTP aux deux lectures locales de reprise

## Porte sur

ftr-013, req-082, vault-overview, artifact ; uniquement getVaultResumption et getArtifactQuestion en profil local.

## Empêche

Une dérogation implicite étendue à toute l’API ou l’ajout d’un registre UUID et d’un système de tâches asynchrones uniquement pour la reprise locale.

## Règle

Les deux lectures GET locales de ftr-013 conservent les identifiants fonctionnels du vault et de la méthode, et peuvent répondre de manière synchrone jusqu’à dix secondes, attente et nettoyage compris. Ce délai est une borne avec issue indisponible, pas une promesse de succès. Elles suivent la validation stricte d’adr-015 et la lecture bornée d’adr-015. Aucune mutation, conversation, opération partagée ni autre route n’entre dans cette exception.

La question se lit par `/api/v1/vaults/{vault}/questions/{questionId}?artifactKey={key}`. Cette nouvelle route non implémentée remplace la proposition à trois collections ; elle conserve deux niveaux. Le paramètre artifactKey est obligatoire et validé comme une clé d’artefact, séparément de questionId.

## Pourquoi

[déclaré] Mission 19 : le product owner délègue ce choix et retient la recommandation de la revue indépendante 17. [document] `ck:2-architecture#2-3-conception-d-api-rest@a02aa42` exige des UUID techniques dans les URI et une réponse en moins d’une seconde, avec traitement asynchrone pour les opérations longues. Le vault a des identités fonctionnelles ; l’incrément local ne justifie pas deux nouveaux sous-systèmes pour les convertir. La route aplatie respecte la limite de deux collections au lieu d’y déroger.

## Portée de l'exception

Uniquement GET `/api/v1/vaults/{vault}/overview/resumption` et GET `/api/v1/vaults/{vault}/questions/{questionId}?artifactKey={key}`, en profil local, pour les règles UUID et délai/asynchronisme de `ck:2-architecture#2-3-conception-d-api-rest@a02aa42`. L’exception ne certifie aucun autre écart de format, de nommage ou d’API existante. architecture#q19 reste ouverte pour la politique générale des identifiants.

Le cadre reste celui d’adr-015 (lecture par la méthode), adr-016 (types de la méthode), adr-015 (processus bornés et déploiement), adr-024 (écritures séparées) et adr-004 (contrat partiel). Les comportements de consultation de ftr-003, ftr-010 et ftr-012 sont préservés ; aucune exception d’écriture n’est introduite.

## Risque et parades

Attente perceptible et contention : progression honnête, comptes indépendants, plafond partagé de quatre processus, admission bornée, mutualisation par vault, échéance absolue et destruction/récolte des enfants selon adr-015. Un échec donne 503 avec Retry-After sans résultat partiel ni suggestion périmée. Identifiants fonctionnels visibles : validation contre les types installés, contrôle du vault configuré, arguments distincts sans shell, aucune interprétation comme option ou chemin ; aucun secret dans ces clés. Mesurer le parcours complet et la saturation avant livraison ; la mesure de 174 lectures en 5,418 s de la revue 17 n’est pas un engagement HTTP.

Responsable : architecte. Avant activation en profil partagé ou à la date ci-dessous, selon la première échéance, réexaminer exposition des identifiants, isolation entre utilisateurs et latence ; remplacer ou renouveler explicitement l’exception après revue. Le profil partagé ne peut pas activer ces opérations au titre de cette proposition.

## À revoir avant le

2026-11-15
