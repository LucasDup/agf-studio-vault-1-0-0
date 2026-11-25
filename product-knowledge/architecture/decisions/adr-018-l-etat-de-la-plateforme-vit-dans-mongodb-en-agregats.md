---
id: adr-018
type: adr
title: "L'état de la plateforme vit dans MongoDB en agrégats qui ont chacun un seul écrivain ; aucun artefact n'y est copié ; l'espace se désigne par son trigramme ; le pseudonyme est un HMAC stable de l'identifiant GitHub"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-11-01
decided_by: "Architect, avec le product owner d'agf-studio"
review_before: null
---

# adr-018 · L'état de la plateforme vit dans MongoDB en agrégats qui ont chacun un seul écrivain ; aucun artefact n'y est copié ; l'espace se désigne par son trigramme ; le pseudonyme est un HMAC stable de l'identifiant GitHub

## Porte sur

cap-acces, cap-administration, cap-super-agent, cap-mesure-usage, req-044, req-061

## Empêche

Un état réparti entre fichiers, mémoire et base ; un artefact recopié en base qui divergerait du vault ; deux composants qui écrivent la même donnée (une conversation, la liste des repositories liés, un verrou) ; un pseudonyme qui ne permet pas de compter des personnes distinctes ; un token Neurones rangé par une unité dans l'espace et lu par une autre dans le document du membre, ou qui survit au retrait de son login.

## Règle

**Agrégats.** L'état de la plateforme vit dans MongoDB, en agrégats dont chacun est un document, une frontière transactionnelle et a un seul écrivain :
- l'**espace** : trigramme, vault, repositories liés, jetons GitLab chiffrés, saut du guide de premier usage de chaque membre ; la progression et l'état des étapes du guide se calculent à la lecture et ne sont jamais stockés ;
- la **conversation** : espace, utilisateur pseudonymisé, messages, branche, état ; seul le service de conversation l'écrit ;
- le **membre** : voir plus bas ;
- l'**événement d'usage** : seul UsageEventPort l'écrit, et il porte le pseudonyme et le rôle de l'utilisateur ;
- les **verrous d'espace**, collection `space-locks` d'`adr-024`, écrite par le seul service de conversation.

Aucun artefact du vault n'est copié en base : il se lit dans le vault par la méthode (`adr-015`) ; agf-studio ne copie pas non plus les journaux d'agf-method. L'agrégat espace s'écrit par un seul service du back end, distinct du service de conversation : création au démarrage, jetons, repositories liés et saut du guide passent tous par lui. Tant que dure la phase locale d'`adr-009`, les conversations restent en mémoire et il n'y a ni MongoDB ni document espace ; avec le profil local d'`adr-025`, MongoDB tourne en conteneur dont aucun port n'est publié.

**Hébergement.** MongoDB Atlas sur AWS en profil partagé ; connexion en TLS avec vérification du certificat, par un compte applicatif sans droit d'administration.

**Repositories liés.** La liste de l'agrégat espace fait foi pour les clones et les jetons ; la déclaration des repositories du vault (`config.toml`) n'est que le catalogue dans lequel l'utilisateur de l'espace choisit, avec deux rôles, utilisateur et viewer, seul l'utilisateur lie (`req-044`, `ftr-001#d4`, `prd#d51`).

**Espace et pseudonyme.** L'API désigne l'espace par son trigramme, vérifié contre MongoDB (pendant la phase locale d'`adr-009`, contre la liaison `agf-studio.local-spaces` de la configuration), et non par la clé `{vault}` du catalogue. Le pseudonyme est un HMAC, à clé secrète, de l'identifiant GitHub, stable d'une session à l'autre.

**Membre.** Son document est clé par l'identifiant GitHub du compte, stable quand le login change ; il porte le dernier login connu et le token Neurones du membre, chiffré (`adr-019`), et rien d'autre `[hypothèse]`. Seul le service du membre du back end l'écrit : le document naît au premier enregistrement d'un token (`req-061`), retirer le token efface le champ (`req-061#ac4`), et il est supprimé, token compris, quand la configuration relue (`adr-025`) ne liste plus son login dans aucun espace `[hypothèse]` (`ftr-009`, pas encore livrée). Connexion éteinte, aucun document du membre n'existe.

## Pourquoi

Le produit garde un état (`prd#d25`, `prd#d30`, `prd#d31`) ; choix du product owner d'agf-studio [déclaré] (2026-10-20) : MongoDB, accès facile et le plus simple ; Atlas est au catalogue de l'entreprise, sous réserve de l'accord de l'équipe ABD [document] (`ck:4-bases-de-donnees-offre-de-service@3988ff9`, `architecture#q29`). Écartés : PostgreSQL (aussi au catalogue, moins naturel pour des conversations), tout garder dans git ou des fichiers (fragile pour les conversations et l'usage), le token Neurones dans l'espace (à saisir de nouveau dans chaque espace).

Un seul écrivain par donnée vient de la revue du 2026-10-20 (deux propriétaires des conversations, deux des repositories liés, clé `{vault}` contre MongoDB) et de `out-001`, qui compte des personnes distinctes par semaine. Le product owner a décidé le 2026-10-22 [déclaré] que tout membre choisit les repositories liés, et que le token Neurones est propre à chaque membre et vaut pour tous ses espaces (`req-061`, `ftr-001#d4`) ; la progression et le guide se calculent à la lecture (`ftr-004#d16`, `ftr-004#d18`). Le 2026-10-31, il a retiré la copie des journaux d'agf-method [déclaré] (`architecture#d56`) : la méthode les collecte elle-même.
