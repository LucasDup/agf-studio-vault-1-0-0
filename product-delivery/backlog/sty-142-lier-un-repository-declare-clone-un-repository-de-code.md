---
id: sty-142
type: story
title: "Lier un repository déclaré clone un repository de code en lecture seule"
status: in-progress
template_version: 4
requirements: [req-066, req-046]
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-142 · Lier un repository déclaré clone un repository de code en lecture seule

## Description

Le back end liste les repositories que le vault déclare, clone en lecture seule celui que l'utilisateur lie, le supprime quand il est délié, et fait suivre l'étape des repositories liés du guide (req-066).

## Critères d'acceptation

- `req-066#ac1` « Un repository déclaré est cloné »
- `req-066#ac2` « L'utilisateur de l'espace lie un repository »
- `req-066#ac4` « Délier supprime le clone »
- `req-066#ac5` « Pas de jeton du code »
- `req-066#ac6` « Jeton du code refusé »
- `req-066#ac7` « Repository injoignable »
- `req-066#ac8` « Repository non déclaré »
- `req-066#ac9` « Rien n'est écrit dans le repository »
- `req-066#ac13` « La branche déclarée n'existe pas »
- `req-066#ac14` « Deux « Lier » en même temps »
- `req-046#ac10` « Les repositories liés suivent le clone du poste »

1. **Liste des repositories déclarés et de leurs états** (`sty-142#c1`)
   **Étant donné** un espace connu
   **Quand** `GET /api/v1/spaces/{trigramme}/code-repositories` est appelé
   **Alors** la réponse suit le schéma `CodeRepository` du contrat `space-code-repositories` : un élément par repository déclaré, dans l'ordre de la déclaration, avec `name`, `branch`, `kind`, `state` parmi non-lie, clonage, lie, echec, `revision`, `cloneError`, `lastReadError`, `lastReadAt`
   **Et** un trigramme inconnu reçoit 404 `space-not-found`, un vault illisible ou un délai de 10 s dépassé 503 `space-code-repositories-unavailable` avec `Retry-After`
2. **Lier clone en lecture seule** (`sty-142#c2`)
   **Étant donné** un repository déclaré par le vault et un jeton du code donné
   **Quand** `POST /api/v1/spaces/{trigramme}/code-repositories` est appelé avec son `name`
   **Alors** la réponse est 202 avec `Location` et le repository en `clonage`, le back end le clone avec le jeton du code, sur la branche déclarée, dans `code/{trigramme}/{name}/` du dossier des données du poste, hors du vault, et `GET /api/v1/spaces/{trigramme}/code-repositories/{name}` le montre `lie` avec sa `revision` une fois le clone complet
   **Et** le jeton n'est écrit nulle part dans le clone, ni dans `.git/config` ni dans un autre fichier
3. **Refus avant le clone** (`sty-142#c3`)
   **Étant donné** un repository que le vault ne déclare pas, ou aucun jeton du code
   **Quand** on le lie
   **Alors** la réponse est 422 `code-repository-not-declared` ou 422 `code-token-missing` et rien n'est écrit dans le dossier des données
   **Et** un corps illisible ou sans `name` reçoit 400 `code-repository-link-invalid`
4. **Échec du clone sans clone partiel** (`sty-142#c4`)
   **Étant donné** un jeton du code refusé par le remote, un remote qui ne répond pas, ou une branche déclarée absente du remote
   **Quand** le clone est lancé
   **Alors** le repository passe en `echec` avec `cloneError` code-token-refused, remote-unreachable ou branch-not-found, chaque cause distinguée des deux autres, et aucun clone, même partiel, ne reste sous `code/{trigramme}/{name}/`
5. **Délier supprime le clone** (`sty-142#c5`)
   **Étant donné** un repository lié
   **Quand** `DELETE /api/v1/spaces/{trigramme}/code-repositories/{name}` est appelé
   **Alors** la réponse est 204, le repository est `non-lie` et son clone n'est plus dans le dossier des données
   **Et** délier un repository non lié répond 204 sans rien changer, et le clone du même repository dans un autre espace n'est pas touché
6. **Rien n'est écrit sur le remote** (`sty-142#c6`)
   **Étant donné** un repository lié puis délié
   **Alors** aucun commit, aucune branche et aucun push ne sont faits sur le remote : les commandes git lancées pour ce repository se limitent à clone et fetch, prouvé par un test
7. **Un seul clone pour deux « Lier »** (`sty-142#c7`)
   **Étant donné** deux appels `POST` simultanés pour le même repository
   **Alors** un seul clone est fait, sous le verrou de (espace, repository), et les deux appels reçoivent 202 sans erreur
8. **La liste liée est la vérité** (`sty-142#c8`)
   **Étant donné** la liste des repositories liés d'un espace
   **Alors** connexion allumée elle est le champ `linkedRepositoryNames` de l'agrégat espace, gardé par sa révision, et connexion éteinte un fichier JSON par espace sous le dossier des données du poste, jamais dans le vault `[hypothèse]`
   **Et** après un redémarrage du back end un repository lié reste dans la liste
9. **L'étape des repositories liés du guide** (`sty-142#c9`)
   **Étant donné** le guide de sty-137
   **Alors** l'étape repositories-lies est `faite` quand au moins un repository déclaré est `lie` dans l'espace, et `a-faire` sinon
   **Et** le guide peut atteindre `termine`
10. **Jeton du code sur le profil local** (`sty-142#c10`)
    **Étant donné** le profil local, connexion éteinte
    **Alors** le jeton du code est la variable `AGF_STUDIO_GITLAB_CODE_TOKEN` du poste, lue sans la tranche runtime `[hypothèse]`, et `ci/local-dev` et le README disent comment la donner
    **Et** connexion allumée, le jeton est celui de l'espace (ftr-007)

## Limites

- À ne pas modifier : la relecture périodique du remote et l'avance du clone (req-066#ac3, ac11), le nettoyage au démarrage (ac10) et le retrait d'un repository que le vault ne déclare plus (ac12), portés par sty-143 ; les branches principales (ftr-004#d30 : `mainBranches` reste absent) ; l'étape « connexions » du guide (sty-137, inchangée) ; l'interface (sty-144) ; le volume du profil partagé (architecture#q45).

## Références

- contrat `space-code-repositories` de ftr-004, adr-022, adr-023, adr-025, ftr-004#d37

## Décisions

- **d1** · 2026-11-06 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
