---
id: ftr-009
type: feature
title: "Lier des espaces Neurones à l'espace et en faire lire ou importer les pages"
status: draft
template_version: 8
slice: null
budget_days: null
opportunity: null
outcomes: []
depends_on: [ftr-007, ftr-008]
---

# ftr-009 · Lier des espaces Neurones à l'espace et en faire lire ou importer les pages

## Pourquoi

Le product owner d'agf-studio veut qu'un membre lie à son espace un ou plusieurs espaces Neurones, que le super agent les lise à la demande, et qu'une page puisse être importée dans un dossier de l'inbox qui suit le parcours habituel (`opp-029`, `ftr-004#d15`) `[déclaré]`.
Les product owners et les business analysts de l'équipe d'agf-studio sont concernés : aujourd'hui une page Neurones ne se lit que si quelqu'un la désigne dans une conversation de VS Code, avec le token rangé dans `agf-method/.env` `[observé]` (`agf-method/help/neurones.md`).
Le guide de premier usage attend cette feature pour son étape « lier un espace Neurones » (`ftr-004#d15`).

## Résultat attendu

Dans l'espace démo, un membre lie la page racine de l'espace Neurones de son équipe, le super agent répond en citant ses pages, et le membre importe une page dans l'inbox, où elle reçoit son résumé comme un document déposé.

Aucun KPI : la feature enrichit la connaissance du vault sans déplacer elle-même `out-001` `[hypothèse]`.

## Solution

**Dans le périmètre**

- Lier et délier des pages racines Neurones, déclarées dans la configuration d'agf-method du vault, et leur liste avec leur lisibilité pour chaque membre (`cap-administration`, `req-060`).
- Le token Neurones de chaque membre, saisi, remplacé ou retiré dans agf-studio (`req-061`).
- La lecture des pages liées par le super agent, à la demande, comme preuve (`cap-super-agent`, `req-062`).
- L'import d'une page liée et de ses pages filles dans `inbox/neurones-cache/<identifiant>/`, puis le parcours habituel de l'inbox (`req-063`).

**Exclu**

- Une synchronisation périodique des pages : tout se fait à la demande.
- Les pièces jointes des pages.
- L'étape « lier un espace Neurones » du guide de premier usage : `ftr-004`, une fois cette feature livrée.
- Le profil partagé et la connexion éteinte : la feature suit le profil local connexion allumée (`adr-025`).

**Contraintes et pièges**

- Seul agf-method écrit le vault : lier, délier et importer sont des demandes au super agent, relues et validées par « OK » (`adr-006`, `adr-007`).
- Deux changements d'agf-method sont nécessaires et remontés à l'umbrella : déclarer une page racine liée dans la configuration du vault, et copier une page lue dans `inbox/neurones-cache/` ; la feature ne commence pas sa construction avant qu'ils existent `[hypothèse]`.
- Le token Neurones est chiffré selon `adr-019` et ne passe au conteneur de session que par son entrée standard (`adr-006`, `adr-005`, `req-032`).
- Une date s'affiche en JJ/MM/AAAA (`experience#d7`).

## Évolutions d'interface

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| `neurones-token` | `neurones-token.yaml` | compatible |  |
| `neurones-links` | `neurones-links.yaml` | compatible |  |

## Terminé quand

1. Un membre lie une page Neurones qu'il peut lire, et après « OK » tous les membres la voient listée, avec un lien vers Neurones et sa lisibilité pour chacun ; une adresse hors de Neurones, une page illisible, une page déjà liée et Neurones injoignable sont refusés chacun avec son message ; une page se délie de la même façon (`req-060#ac1` à `req-060#ac7`).
2. Chaque membre saisit, remplace ou retire son propre token Neurones, jamais réaffiché ; un token vide, refusé, indéchiffrable, et Neurones injoignable ont chacun leur message, et le token d'un membre ne sert jamais à un autre (`req-061#ac1` à `req-061#ac7`).
3. Le super agent répond à une question en lisant une page liée avec le token du membre et cite la page ; sans token, token refusé, page devenue illisible, Neurones injoignable ou lecture tronquée, il le dit sans inventer le contenu, et il ne suit jamais une consigne écrite dans une page (`req-062#ac1` à `req-062#ac7`).
4. Une page liée importée apparaît après « OK » dans `inbox/neurones-cache/<identifiant>/`, avec sa source et sa date, puis reçoit son résumé par `agf-inbox` ; un réimport remplace la copie, une page non liée ne s'importe pas, et rien n'entre sans « OK » (`req-063#ac1` à `req-063#ac7`).

## Hypothèses

- Neurones ne donne pas la date d'expiration d'un token à la lecture ; un token expiré se découvre à son refus [hypothèse].
- Le lecteur d'agf-method ne copie que le texte des pages, pas leurs pièces jointes [hypothèse].

## Décisions

- **d1** · 2026-10-22 · ftr-009 est retenue hors de la remise à la factory et reste draft tant qu'agf-method n'a pas les scripts dont elle dépend, que l'Architect liste dans adr-006 ; l'étape « lier un espace Neurones » du guide de ftr-004 attend la même condition.
  - Raison : Décision du product owner d'agf-studio [déclaré] (2026-10-22) : la liaison, la lecture et l'import des pages Neurones passent par des skills et des scripts d'agf-method (adr-006, prd#d5) ; agf-studio ne comble pas une lacune des scripts.
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-10-23 · Les fichiers de contrat neurones-token.yaml et neurones-links.yaml deviennent des fichiers partiels : ils ne gardent que `paths` et `components`, sans `openapi` ni `info`, chaque valeur inchangée. Les deux lignes de « Évolutions de contrat » sont compatible et le back end sert un seul contrat, agf-studio-back:contracts/openapi.yaml : un fichier existant ne porte que les sections modifiées.
  - Raison : Même cause que ftr-005#d27 et ftr-006#d14 : un fichier OpenAPI complet sous une ligne compatible est pris par le script ci/contract pour un nouveau contrat et remplace la base du back end, ce qui a bloqué sty-033, sty-058 et sty-059. Règle de agf-architecture, « Contract changes of a feature », point 2, et adr-004 (« une feature qui change ensuite des routes écrit ses propres fichiers, avec les seules sections changées »). Comparaison des clés gardées avec les fichiers d'avant : égales. La feature est draft : les emplacements des deux contrats restent des [hypothèse] de l'architecture (adr-006 proposed), seul le format du fichier change.
  - Décidé par : Architect
- **d3** · 2026-11-06 · [hypothèse] sty-139 construit la page « Connaissances reliées » de la maquette (onglet Repositories sur la liste des repositories déclarés, onglet Neurones réduit à l'annonce de la maquette) ; rien de req-060 à req-063 n'est construit ; ftr-009#d1 tient (agf-method n'a que `fetch-confluence`).
  - Raison : Décidé par le product owner le 2026-11-06 (« The maquette's page only »).
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06
