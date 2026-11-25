---
id: adr-010
type: adr
title: "Un remote de repository ne sort jamais avec un credential, ni dans une réponse ni dans un journal"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-11-01
decided_by: "product owner d'agf-studio"
review_before: null
---

# adr-010 · Un remote de repository ne sort jamais avec un credential, ni dans une réponse ni dans un journal

## Porte sur

agf-studio-back, agf-studio-front, `all` ce qui expose, journalise ou copie le remote d'un repository lié ou la sortie de `resolve.py --config` (ftr-005#d20, ftr-005#d21, req-027).

## Empêche

Qu'un jeton ou un mot de passe déclaré dans l'adresse d'un remote du vault atteigne un client, un journal, un message d'erreur ou une trace, parce qu'une route ou une story de plus relit la configuration sans connaître la règle.

## Règle

- Tout remote rendu par le back end (route `repositories`, messages d'erreur, événements, journaux, traces) passe par un seul retrait de credential : pour une adresse http ou https, tout ce qui précède l'hôte (identifiant et mot de passe, identifiant seul, jeton seul), les paramètres d'adresse et le fragment sont retirés ; pour une autre adresse à schéma (`ssh://git@hôte/…`), seul le mot de passe est retiré ; une adresse qui ne se lit pas comme une adresse à schéma (`git@example.org:produit/api.git`, chemin local) est rendue telle que le vault la déclare.
- En cas de doute, l'adresse n'est jamais rendue telle quelle : une adresse à schéma (http, https, ssh ou autre) dont l'autorité ne contient pas de `@` alors que le reste de l'adresse en contient un (un credential dont un caractère réservé `/`, `?` ou `#` n'est pas encodé, donc non séparable de l'hôte) est rendue « adresse masquée ».
- La sortie brute de `resolve.py --config` n'est écrite dans aucun journal, brute ou après retrait ; elle n'est rendue que par la route `repositories`, après retrait.
- Un relecteur refuse toute story ou tout code qui rend un remote sans passer par ce retrait, ou qui journalise la sortie de la configuration. Un test par forme d'adresse ci-dessus fige le retrait.

## Pourquoi

Le vault déclare des remotes que des équipes écrivent parfois avec un jeton dans l'adresse : le back end n'a aucun moyen de le savoir à l'avance, et chaque nouvelle lecture de la configuration serait un nouvel endroit où le jeton fuit. Un point de sortie unique est vérifiable ; la règle dispersée dans les stories ne l'est pas. Écarté : refuser les remotes qui portent un credential, car le vault est la source de vérité de la méthode et agf-studio le lit sans le corriger. Conséquence : la phrase de journalisation de « Conventions » dans ARCHITECTURE.md renvoie à cet adr au lieu de se limiter aux jetons GitLab et aux conversations (adr-019). Cette règle prolonge ck:7-securite (pas de secret dans les journaux) sans y déroger. [déclaré] Le produit n'utilise que des remotes https classiques : ce sont les jetons qui portent les droits, jamais une adresse avec identifiant et mot de passe (product owner, 2026-11-01). La règle reste un garde-fou : elle protège le jour où un vault déclare tout de même un credential dans son adresse.
