---
id: sty-144
type: story
title: "L'étape des repositories liés propose Lier et Délier"
status: in-progress
template_version: 4
requirements: [req-066, req-046]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-144 · L'étape des repositories liés propose Lier et Délier

## Description

Le guide de premier usage liste les repositories déclarés dans son étape des repositories liés et laisse le membre les lier et les délier, avec l'état de chacun (req-066).

## Critères d'acceptation

- `req-066#ac1` « Un repository déclaré est cloné »
- `req-066#ac2` « L'utilisateur de l'espace lie un repository »
- `req-066#ac4` « Délier supprime le clone »
- `req-066#ac5` « Pas de jeton du code »
- `req-066#ac6` « Jeton du code refusé »
- `req-066#ac7` « Repository injoignable »
- `req-066#ac8` « Repository non déclaré »
- `req-066#ac11` « Jeton révoqué ou remote injoignable à la relecture »
- `req-066#ac13` « La branche déclarée n'existe pas »
- `req-066#ac14` « Deux « Lier » en même temps »
- `req-046#ac10` « Les repositories liés suivent le clone du poste »

1. **Liste des repositories déclarés dans l'étape** (`sty-144#c1`)
   **Étant donné** l'étape repositories liés ouverte dans le guide
   **Alors** elle liste les repositories déclarés (`setup-repository-list`, `setup-repository-item`), chacun avec son nom, son rôle quand il est connu et un bouton « Lier » (`setup-repository-link-button`)
   **Et** un repository `lie` porte la marque liée (`setup-repository-linked`) et un bouton « Délier » (`setup-repository-unlink-button`) à la place du bouton « Lier »
2. **Lier puis clonage** (`sty-144#c2`)
   **Étant donné** un repository non lié
   **Quand** le membre choisit « Lier »
   **Alors** `POST /api/v1/spaces/{trigramme}/code-repositories` est envoyé avec son `name`, la ligne dit « Clonage en cours… » (`setup-repository-cloning`) tant que l'état est `clonage`, l'étape reste à faire, et la liste est relue au plus toutes les 5 s `[hypothèse]` tant qu'un repository est en `clonage`
   **Et** une fois `lie`, la ligne porte la marque liée et l'étape passe faite au guide suivant
3. **Refus et échecs dits par ligne** (`sty-144#c3`)
   **Étant donné** un `POST` refusé 422 `code-token-missing` ou `code-repository-not-declared`, ou un repository en `echec`
   **Alors** la ligne dit « Il manque le jeton du code pour cloner ce repository. » avec un accès à l'étape des connexions, « GitLab refuse le jeton du code pour ce repository. », que le repository nommé ne répond pas sans parler du jeton, que la branche déclarée nommée n'existe pas sur le remote du repository nommé, ou que le vault ne déclare pas ce repository (`setup-repository-error-message`) `[hypothèse]` pour les phrases
4. **Délier** (`sty-144#c4`)
   **Étant donné** un repository lié
   **Quand** le membre choisit « Délier »
   **Alors** `DELETE /api/v1/spaces/{trigramme}/code-repositories/{name}` est envoyé, la ligne redevient non liée avec « Lier », et l'étape redevient à faire s'il était le seul lié
5. **Relecture en échec et back end occupé** (`sty-144#c5`)
   **Étant donné** un repository lié avec `lastReadError`
   **Alors** la ligne le dit (`setup-repository-reread-error`) et reste liée
   **Et** un 503 avec `Retry-After` sur « Lier » ou « Délier » affiche « Le serveur est occupé. Réessayez dans quelques instants. » (`setup-repository-busy-message`), rien ne change, et aucune nouvelle tentative ne part avant la durée de `Retry-After`
6. **Deux « Lier » sans erreur** (`sty-144#c6`)
   **Étant donné** deux membres qui lient le même repository
   **Alors** chacun reçoit 202 et voit le repository lié sans message d'erreur
   **Et** une seconde pression sur « Lier » pendant le clonage n'envoie rien
7. **Clavier et lecteur d'écran** (`sty-144#c7`)
   **Étant donné** la liste de l'étape
   **Alors** chaque ligne nomme son repository et son état pour un lecteur d'écran, les boutons sont atteignables au clavier, et les messages d'état sont annoncés (`role="status"`)

## Limites

- À ne pas modifier : la page « Connaissances reliées » (sty-139) ; le calcul des états, qui est celui du back (sty-142, sty-143) ; les branches principales (st33 : rien n'est montré).

## Références

- sc-012 (st15, st16, st17, st18, st19, st20, st22, st25, st26, st27, st29, st30, st33, st34), contrat `space-code-repositories` de ftr-004, design#d35, ftr-004#d37

## Décisions

- **d1** · 2026-11-06 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
