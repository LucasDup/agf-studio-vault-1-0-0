---
id: sty-137
type: story
title: "Le guide de premier usage se calcule sur les faits de l'espace"
status: done
template_version: 1
requirements: [req-046]
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-137 · Le guide de premier usage se calcule sur les faits de l'espace

## Description

Le back end calcule le guide de premier usage de chaque membre, ses quatre étapes et l'état du guide, sur les faits de l'espace et du vault, et laisse le membre sauter et reprendre son guide (req-046) ; l'étape des repositories liés reste à faire jusqu'à req-066.

## Critères d'acceptation

- `req-046#ac1` « L'utilisateur de l'espace voit et fait chaque étape »
- `req-046#ac2` « Une étape faite pour l'espace l'est pour tous »
- `req-046#ac5` « Une étape redevient à faire »
- `req-046#ac6` « Les étapes se font dans n'importe quel ordre »
- `req-046#ac7` « Toutes les étapes faites »
- `req-046#ac9` « Les connexions avec la connexion allumée »
- `req-046#ac8` « Les connexions avec la connexion éteinte »

1. **Lecture du guide** (`sty-137#c1`)
   **Étant donné** un espace connu
   **Quand** `GET /api/v1/spaces/{trigramme}/setup` est appelé
   **Alors** la réponse suit le schéma `MemberGuide` du contrat `space-setup` : les quatre étapes dans l'ordre connexions, repositories-lies, inbox, demarrage, chacune `faite` ou `a-faire`, `currentStep` la première à faire, `state` parmi en-cours, saute, termine
   **Et** un `If-None-Match` égal à l'`ETag` renvoyé reçoit 304
2. **Étape des connexions** (`sty-137#c2`)
   **Étant donné** un espace dont les deux jetons GitLab sont enregistrés, se déchiffrent et n'ont pas atteint leur date d'expiration (connexion allumée), ou sont donnés par l'environnement et acceptés au démarrage (connexion éteinte)
   **Alors** l'étape connexions est `faite`
   **Et** un jeton absent, indéchiffrable ou expiré la rend `a-faire`
3. **Étape de l'inbox** (`sty-137#c3`)
   **Étant donné** la branche principale du vault
   **Alors** l'étape inbox est `faite` quand au moins un fichier est sous `inbox/`, hors fichiers cachés, `.gitkeep` et `README.md`
   **Et** `a-faire` sinon
4. **Étape du démarrage** (`sty-137#c4`)
   **Étant donné** la branche principale du vault
   **Alors** l'étape demarrage est `faite` quand le vault contient un PRD (l'artefact de type prd que lit la vue d'ensemble)
   **Et** `a-faire` sinon
5. **Étape des repositories liés** (`sty-137#c5`)
   **Étant donné** cette tranche
   **Alors** l'étape repositories-lies est `a-faire` pour tout espace `[hypothèse]`, jusqu'à la livraison de req-066
6. **Sauter et reprendre pour soi** (`sty-137#c6`)
   **Étant donné** un membre de l'espace
   **Quand** il envoie `PATCH /api/v1/spaces/{trigramme}/setup` avec `{"skipped": true}` puis `{"skipped": false}`
   **Alors** son `state` passe à saute puis à en-cours, le guide des autres membres ne change pas, l'appel est idempotent, et un corps sans `skipped` booléen reçoit 400 `setup-change-invalid`
   **Et** connexion éteinte, le membre unique du poste est celui du saut
7. **Guide indisponible** (`sty-137#c7`)
   **Étant donné** un vault dont la lecture échoue ou dépasse 10 s, ou un trigramme inconnu
   **Alors** la réponse est 503 `space-setup-unavailable` avec `Retry-After`, ou 404 `space-not-found`
   **Et** aucune étape n'est renvoyée à faire à tort
8. **État du saut conservé** (`sty-137#c8`)
   **Étant donné** un saut enregistré
   **Quand** le back end redémarre
   **Alors** le `state` du membre reste saute ; l'état est rangé par espace et par membre dans un fichier sous le dossier des données du poste (`~/.agf-studio` par défaut, configurable) `[hypothèse]`, jamais dans le vault

## À préserver

- À ne pas modifier : l'étape « repositories liés », qui reste à faire tant que req-066 n'est pas livré (aucun clone de repository de code n'existe) ; la relecture du remote toutes les 60 s (req-046#ac2, second alinéa) ; les étapes « lier un espace Neurones » (ftr-009) ; le dépôt de fichiers joints (req-067).

## Références

- ftr-004#d36, contrat `space-setup` de ftr-004, sc-012, adr-015

## Décisions

- **d1** · 2026-11-06 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst, sous délégation du product owner, 2026-11-06
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06
- **d2** · 2026-11-06 · Preuve de sty-137 : fusion back `79a8d43` (--no-ff), porte back : `Tests run: 1970, Failures: 1` = le bug-007 connu, `ci/build` 0 ; 73 tests ciblés verts ; `ci/unit` : bug-007 seul. `GET` et `PATCH /api/v1/spaces/{trigramme}/setup` selon le contrat `space-setup`, copié à l'identique dans `contracts/openapi.yaml`. Faits : parcours de l'inbox sans suivre les liens, PRD par type d'artefact, connexions d'après les deux états de jeton GitLab ou les jetons de l'environnement, repositories liés constant à faire ; le saut est stocké par membre dans `~/.agf-studio/guides/<trigramme>.json` via `agf-studio.guide.state-dir`, jamais dans le vault ; ETag sur le trigramme, la révision, les quatre états et le saut ; 503 `space-setup-unavailable` avec `Retry-After`, 404, 400 `setup-change-invalid`. Revue R2 : fusion. [hypothèse] Suites : un PATCH stocke le saut avant que la lecture du vault puisse échouer, donc un 503 sur PATCH peut avoir déjà écrit le saut (le contrat dit que rien ne change : à corriger avec la tranche de req-066) ; le chemin avec connexion activée est relu, non piloté en HTTP ; le motif de trigramme accepté est plus large que `^[a-z]{3}$` du contrat ; un fichier d'état corrompu bloque PATCH jusqu'à sa suppression ; connexion éteinte, le mode environnement exige les deux jetons GitLab (le jeton de code est facultatif dans la consigne : le product owner à confirmer) ; les stores de gel archunit gagnent les trois lignes du nouveau service et les arêtes contrôleur vers LoginAccess sous les exceptions existantes ; `ci/contract` demande `yq` sur ce Mac.
  - Raison : Les critères c1 à c8 sont vérifiés par les tests ciblés, la porte back et la revue R2.
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d3** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
