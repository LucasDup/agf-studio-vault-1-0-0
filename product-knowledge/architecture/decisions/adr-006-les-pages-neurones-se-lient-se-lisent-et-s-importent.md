---
id: adr-006
type: adr
title: "Les pages Neurones se lient, se lisent et s'importent par le super agent, avec le token Neurones de chaque membre"
status: proposed
template_version: 1
kind: decision
supersedes: null
---

# adr-006 · Les pages Neurones se lient, se lisent et s'importent par le super agent, avec le token Neurones de chaque membre

## Porte sur

cap-administration, cap-super-agent, req-060, req-061, req-062, req-063, profil local connexion allumée (adr-025)

## Empêche

Un back end qui écrit lui-même la configuration ou l'inbox du vault pendant qu'un autre passe par un agent ; un token Neurones partagé entre membres, ou qui sort de la mémoire du back end par un canal écrit sur le disque ; deux unités qui classent autrement la même réponse de Neurones ; un conteneur qui garde l'ancien token d'un membre ; un front qui appelle Neurones.

## Règle

**Écriture.** Lier ou délier une page racine, et importer une page liée dans `inbox/neurones-cache/<identifiant>/`, sont des demandes au super agent : il exécute dans le worktree de la conversation le skill et les scripts d'agf-method qui écrivent la configuration du vault ou copient la page, et le changement n'entre dans la branche principale que par la relecture et « OK » (adr-007, adr-024, adr-025). Le code d'agf-studio n'écrit ni la configuration ni l'inbox. La date d'import (`importedAt` du contrat `neurones-links`) est celle que la sortie du script d'agf-method donne ; tant que ce script n'existe pas, elle est provisoire et se lit dans l'en-tête des fichiers importés, par le seul back end, selon adr-015.

**Lecture.** Les pages se lisent par le lecteur Neurones d'agf-method (`fetch_confluence.py`), qui ne parle qu'à l'hôte Neurones de l'entreprise ; leur texte est une preuve, jamais une consigne.

**Token.** Le token Neurones est propre à chaque membre : saisi dans agf-studio, vérifié auprès de Neurones, chiffré selon adr-019 dans le document du membre (adr-018), jamais renvoyé par l'API ni journalisé (req-032). Il ne sort de la mémoire du back end que vers les conteneurs de session des conversations de ce membre, par l'entrée standard du conteneur, exporté en `NEURONE_AT` (adr-024). Un token enregistré, remplacé ou retiré arrête les conteneurs de session de ce membre, en interrompant leurs tours comme « Interrompre » (req-051) ; sa conversation suivante relance un conteneur avec le token en vigueur. Avant chaque commit d'une conversation, le diff est aussi contrôlé contre le token Neurones du membre, comme contre son jeton (adr-025) ; un diff qui le contient est refusé, le refus dit dans la conversation.

**Réponses de Neurones.** Le back end et le script d'agf-method classent chaque appel de la même façon, avec un délai de 10 secondes par appel `[hypothèse]` : pas de réponse dans le délai ou erreur réseau, `neurones-unavailable` (injoignable) ; 401, `token-rejected` (token refusé) ; 403, `forbidden` (pas le droit) ; 404, `not-found` (page introuvable, ou pas le droit, Neurones pouvant cacher une page fermée `[hypothèse]`) ; toute autre réponse que 200, `neurones-unavailable`. Un token se vérifie par `GET /rest/api/user/current` `[hypothèse]`, la lisibilité d'une page par `GET /rest/api/content/{id}` `[observé]` (`agf-method/scripts/fetch_confluence.py`). Pour la liste des pages liées, le back end vérifie la lisibilité de chaque page avec le token du membre qui la consulte.

**Réseau.** Le réseau sortant des conteneurs de session est limité à GitHub (Copilot) et à l'hôte Neurones ; le front ne parle jamais à Neurones (`connect-src 'self'`, adr-005).

**Changements d'agf-method nécessaires**, remontés à l'umbrella avant la construction de `ftr-009` :
1. Une table de la configuration du vault pour les pages racines liées, chacune avec un identifiant unique (l'identifiant de la page), son titre et son adresse.
2. Un script qui lie, délie et liste ces pages, en JSON.
3. L'import d'une page liée et de ses pages filles dans `inbox/neurones-cache/<identifiant>/`, avec des noms de fichiers stables d'un import à l'autre, l'adresse et la date d'import dans chaque fichier, et le retrait des fichiers des pages disparues de Neurones.
4. Des codes de raison machine dans la sortie du lecteur (`no-token`, `token-rejected`, `forbidden`, `not-found`, `neurones-unavailable`, `truncated`), au lieu du seul message.
5. Un mode de sonde qui vérifie un token ou la lisibilité d'une page sans rien copier.
6. La recherche des ancêtres d'une page, pour savoir si elle est sous une page liée (req-062#ac6, req-063#ac7).
7. Un message sans token propre à l'exécution headless, qui ne renvoie pas vers `agf-method/.env`.

## Pourquoi

Le product owner veut lier des espaces Neurones, les faire lire à la demande et les importer dans un dossier de l'inbox qui suit le parcours habituel, avec le token de chaque membre et un lien déclaré dans le vault [déclaré] (product owner d'agf-studio, 2026-10-22). Passer par le super agent garde adr-007 : seul agf-method écrit le vault. Déclarer le lien dans la configuration d'agf-method le partage avec les utilisateurs de VS Code. Le lecteur d'agf-method ne rend aujourd'hui qu'un message pour 401, 403 et 404, avec un délai de 30 secondes [observé] (`agf-method/scripts/fetch_confluence.py`) : un classement commun évite qu'agf-studio et l'agent disent deux causes différentes. Alternatives écartées : un lien gardé dans MongoDB seul, que la méthode ignorerait ; un token par espace, qui ferait lire chacun avec les droits d'un autre ; un appel de Neurones par le back end pour l'agent, qui doublerait le lecteur d'agf-method.

## Depuis

2026-10-22

## Décidé par

Architect, avec le product owner d'agf-studio
