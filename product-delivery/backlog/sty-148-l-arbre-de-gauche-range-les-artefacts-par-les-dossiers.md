---
id: sty-148
type: story
title: "L'arbre de gauche range les artefacts par les dossiers du chemin renvoyé par la liste"
status: done
template_version: 4
requirements: [req-109, req-110]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-148 · L'arbre de gauche range les artefacts par les dossiers du chemin renvoyé par la liste

## Description

L'arbre de gauche et la recherche écrivent les dossiers tels que la liste les renvoie : l'arbre imbrique les artefacts par les dossiers du chemin, avec le titre sur chaque ligne et l'ordre alphabétique à chaque niveau, et la recherche regroupe ses résultats sous le dossier racine tel qu'il est écrit, sans les règles d'affichage propres à agf-studio, et l'onglet d'un artefact porte le même libellé que sa ligne de l'arbre (req-109, req-110).

## Critères d'acceptation

- `req-109#ac1` « Les sections »
- `req-109#ac2` « Replier puis déplier une section »
- `req-109#ac3` « Ranger les artefacts par dossier du chemin »
- `req-109#ac4` « Distinguer attente, erreur et absence »
  Comportement repris de req-076#ac4, déjà livré ; cité pour que req-109 puisse devenir `active`.
- `req-109#ac5` « Placer les accès dans leur contexte »
  Comportement repris de req-076#ac5, déjà livré ; cité pour la même raison.
- `req-109#ac6` « Ranger les dossiers par ordre alphabétique à chaque niveau »
- `req-109#ac7` « Écrire le titre sur la ligne de chaque artefact »
- `req-110#ac1` « Trouver par fragment de titre »
- `req-110#ac2` « Trouver par fragment d'ID »
- `req-110#ac3` « Ne pas rechercher dans le corps »
  Comportement repris de req-077#ac3, déjà livré ; cité pour que req-110 puisse devenir `active`.
- `req-110#ac4` « Aucun résultat »
  Comportement repris de req-077#ac4, déjà livré ; cité pour la même raison.
- `req-110#ac5` « Recherche avec le panneau central masqué »
  Comportement repris de req-077#ac5, déjà livré ; cité pour la même raison.
- `req-110#ac6` « Normaliser et guider la saisie »
  Comportement repris de req-077#ac6, déjà livré ; cité pour la même raison.
- `req-110#ac7` « Classer les résultats »
- `req-110#ac8` « Attendre et réessayer »
  Comportement repris de req-077#ac8, déjà livré ; cité pour la même raison.

1. **L'arbre suit les dossiers du chemin** (`sty-148#c1`)
   **Étant donné** un artefact dont la liste renvoie le chemin `product-knowledge/capabilities/cap-consultation/req-015-lister-les-artefacts-d-un-vault-par-type-titre-et-statut.md`
   **Quand** l'arbre s'affiche
   **Alors** l'artefact est dans le dossier `cap-consultation`, lui-même dans `capabilities`, lui-même dans `product-knowledge`, chaque nom de dossier écrit comme dans le chemin
   **Et** deux artefacts de chemins qui partagent un dossier sont dans le même dossier de l'arbre
2. **Aucune règle d'affichage propre au front** (`sty-148#c2`)
   **Étant donné** la liste d'un espace qui contient les deux dossiers racine du vault, un document vivant et une feature sous `product-delivery/features/`
   **Quand** l'arbre s'affiche
   **Alors** les dossiers racine sont écrits `product-knowledge` et `product-delivery`, et aucun groupe « Autres artefacts » n'existe
   **Et** le dossier d'une feature est écrit par son nom de dossier seul, sans le titre de la feature
   **Et** le document vivant est rangé dans le dossier de son chemin comme tout autre artefact
3. **Un chemin hors des deux dossiers racine** (`sty-148#c3`)
   **Étant donné** un artefact dont le chemin renvoyé commence par un autre dossier
   **Quand** l'arbre s'affiche
   **Alors** il est sous ce dossier, écrit comme dans le chemin, et non dans un groupe de remplacement
4. **L'arbre ne lit que la liste** (`sty-148#c4`)
   **Étant donné** la liste d'un espace
   **Quand** l'arbre s'affiche
   **Alors** les dossiers et les artefacts viennent du seul `sourcePath` de chaque élément de la liste
   **Et** aucun appel supplémentaire n'est fait pour un titre ou un nom
5. **Une ligne sans titre écrit sa clé** (`sty-148#c5`)
   **Étant donné** un artefact que la liste renvoie avec un titre vide
   **Quand** l'arbre s'affiche
   **Alors** sa ligne écrit sa clé une seule fois, sans la répéter à côté d'elle-même
   **Et** aucun titre n'est deviné depuis le nom du fichier
6. **Aucun dossier n'est renommé** (`sty-148#c6`)
   **Étant donné** la liste d'un espace qui contient des artefacts sous `product-knowledge/journeys/`, `product-knowledge/architecture/decisions/` et `product-delivery/history/`
   **Quand** l'arbre s'affiche et quand la recherche en trouve
   **Alors** ces dossiers sont écrits `journeys`, `decisions` et `history`, dans l'arbre comme dans les titres de groupe de la recherche
   **Et** aucun nom d'affichage du front n'est écrit à leur place, ni « Parcours », ni « Décisions », ni « Historique », ni « Connaissance », ni « Livraison »
7. **Premier affichage et chemin à un segment** (`sty-148#c7`)
   **Étant donné** la liste d'un espace, au premier affichage de l'arbre
   **Alors** les dossiers racine sont dépliés, comme aujourd'hui
   **Et** un artefact dont le chemin n'a qu'un segment est une ligne au premier niveau
8. **L'onglet porte le libellé de la ligne** (`sty-148#c8`)
   **Étant donné** un document vivant dont la ligne de l'arbre écrit le titre
   **Quand** l'utilisateur l'ouvre
   **Alors** son onglet écrit ce titre, non le nom de son fichier
   **Et** l'onglet d'un artefact sans titre écrit sa clé, comme sa ligne

## Limites

- À ne pas modifier : l'ouverture d'une ligne de l'arbre, identique pour toutes ; la section Méthode et ses trois entrées ; la page d'un artefact, ses onglets hors de leur libellé (`sty-148#c8`) et ses liens ; le contrat de la liste et le champ `family`.
- Non spécifié ici : l'ouverture de la ligne d'un artefact illisible ; la page d'un artefact garde sa lecture actuelle.
- Non modifié dans cette vague : le fichier `artifact-list.yaml`, dont les descriptions de `key` et de `type` ne couvrent pas une ligne illisible.
- À ne pas modifier : le classement des résultats à l'intérieur d'un groupe de la recherche, ni les autres comportements de la recherche.

## Références

- sc-017 — la coque et l'arbre ; `sc-017#st20` (titre d'une feature illisible) ne s'applique plus avec `req-108#d3`
- sc-003 — la liste des artefacts
- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- `agf-studio-front:src/app/workspace/navigation.ts` — les règles d'affichage propres à agf-studio (racines, document vivant, titre d'une feature) et le rangement par dossiers
- `agf-studio-front:src/app/workspace/workspace.component.ts` (lignes 72 à 90, `branchLabels`) — les noms d'affichage des sous-dossiers et des deux racines à retirer
- `agf-studio-front:src/app/workspace/workspace.component.html` (lignes 39 et 69) — l'arbre et les titres de la recherche, qui lisent ces noms
- `agf-studio-front:src/app/workspace/workspace.component.ts` (lignes 1100 à 1106, `tabLabel`) — le libellé d'un onglet, qui écrit le nom de fichier d'un document vivant
- `agf-studio-front:src/app/artifacts/artifact-list.model.ts` — les champs de la liste, dont `sourcePath`
- sty-147 — le back end sert la liste à partir de `agf-method links artefacts` ; aucune dépendance : le contrat ne change pas

## Décisions

- **d1** · 2026-11-11 · [déclaré] La ligne d'un artefact dans l'arbre porte son titre, pour tous les artefacts (product owner d'agf-studio, 2026-11-11, option « Its title, for every artefact ») : le titre que la liste de la méthode renvoie, sans libellé par nom de fichier pour les documents vivants.
  - Raison : Réponse du product owner à sty-148#q1.
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-11 · [déclaré] La recherche regroupe ses résultats sous le dossier racine tel qu'il est écrit (product owner d'agf-studio, 2026-11-11, option « Root folder as written ») : mêmes groupes qu'aujourd'hui sous les noms de dossier écrits, groupes en ordre alphabétique, classement à l'intérieur d'un groupe inchangé.
  - Raison : Réponse du product owner à sty-148#q2.
  - Décidé par : product owner d'agf-studio
- **d3** · 2026-11-11 · [déclaré] L'arbre range ses dossiers par ordre alphabétique de leur nom tel qu'il est écrit, à chaque niveau (product owner d'agf-studio, 2026-11-11, option « Alphabetical, every level ») : avec la collation française actuelle, dossiers racine compris, donc `product-delivery` précède `product-knowledge`, après Méthode. Les lignes d'artefact d'un dossier gardent l'ordre actuel (nom de fichier du chemin, puis clé) et restent placées avant les sous-dossiers.
  - Raison : Réponse du product owner à sty-148#q3.
  - Décidé par : product owner d'agf-studio
- **d4** · 2026-11-11 · [déclaré] Les noms d'affichage des sous-dossiers du front sont retirés aussi (product owner d'agf-studio, 2026-11-11, option « Drop them too ») : chaque dossier est écrit par son nom tel que la liste le renvoie, comme les dossiers racine, dans l'arbre et dans les titres de groupe de la recherche. Sont retirés les 16 noms de sous-dossier (par exemple `journeys` écrit « Parcours », `adrs` « Décisions », `history` « Historique », `kpis` « KPI ») et les deux noms de racine.
  - Raison : Règle d'affichage propre à agf-studio non recensée au premier passage : `branchLabels` dans `agf-studio-front:src/app/workspace/workspace.component.ts`, lignes 72 à 90 à ac423ba, lu par l'arbre (`workspace.component.html`, ligne 39) et par les titres de la recherche (ligne 69). Même principe que prd#d54.
  - Décidé par : product owner d'agf-studio
- **d5** · 2026-11-11 · [déclaré] Le product owner confirme la lecture de sty-148#d3 (product owner d'agf-studio, 2026-11-11, option « Folders A-Z, rows as today ») : les dossiers par ordre alphabétique de leur nom à chaque niveau, racines comprises ; les lignes d'artefact d'un dossier gardent leur ordre actuel (par nom de fichier, qui est l'ordre des ID) et restent au-dessus des sous-dossiers.
  - Raison : Précision de l'option « Alphabetical, every level » demandée au product owner, qui choisit cette lecture.
  - Décidé par : product owner d'agf-studio
- **d6** · 2026-11-11 · [déclaré] L'onglet d'un artefact ouvert porte le même libellé que sa ligne de l'arbre (product owner d'agf-studio, 2026-11-11, option « Same as the tree row ») : son titre, pour tous les artefacts ; l'onglet d'un document vivant n'écrit plus le nom de son fichier.
  - Raison : `tabLabel` (`agf-studio-front:src/app/workspace/workspace.component.ts`, lignes 1100 à 1106) écrit aujourd'hui le nom de fichier d'un document vivant ; la ligne de l'arbre écrit son titre (sty-148#d1). Aucun requirement actif ne dit le libellé d'un onglet de document vivant : la décision reste portée par la story.
  - Décidé par : product owner d'agf-studio
- **d7** · 2026-11-11 · Verdict global : bon — relecture indépendante R01 du 2026-11-11 de sty-148, à contexte neuf et en lecture seule, après correction de F1, F2 et F3 (commit 429ba45) : aucun constat critique ni élevé ne reste ; les six lignes de revue du passage à ready tiennent. La ligne « La checklist est validée » tient avec un écart accepté : 23 critères pour « 3 à 8 » de la checklist, conséquence de la règle de remplacement (F4). Constats mineurs acceptés ou reportés : F4 (écart ci-dessus), F8 et F9 (consignés dans les Limites des stories, objectif suivant), F11 et F12 (laissés tels quels). Verdict du reviewer, consigné par l'exécution headless depuis la revue R01.
  - Raison : Revue R01 : aucun constat de gravité critique ni élevée ; les constats mineurs sont acceptés ou reportés (findings.md, verdict « bon » : au plus une dimension mince et aucun constat critique, ou toutes les dimensions solide ou correcte avec plus de 3 constats moyenne).
  - Décidé par : reviewer
- **d8** · 2026-11-11 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d9** · 2026-11-11 · Preuve de sty-148 : fusion front `108e390` (« Merge build/sty-148-tree-by-path: tree and search follow the path »), commits `5d11ed8` et `4c51376`. Portes sur `main` après la fusion : `ci/unit` sortie 0, « TOTAL: 1621 SUCCESS » puis « TOTAL: 13 SUCCESS » ; `ci/lint` sortie 0, « lint: no new violations ». Critères et specs (front, `src/app/workspace/workspace.component.spec.ts` et `navigation.spec.ts`) : sty-148#c1 à c8, req-109#ac1 à ac7 et req-110#ac1 à ac8 ont chacun une spec nommée ; les critères repris et déjà livrés (req-109#ac5, req-110#ac3 à ac6 et ac8) sont tenus par les specs existantes, inchangées. req-109#ac4 (le vault vide) : la spec « req-109#ac4 tells the empty vault in the tree… » échoue sans la ligne de gabarit et passe avec, corrigée par `4c51376` après la revue R03. Garde de lint sur le vocabulaire des dossiers racine : une sonde `'product-knowledge'` dans `navigation.ts` fait sortir `ci/lint` en 1, et sans elle en 0. [observé] Exceptions acceptées : un chemin d'un seul segment forme un groupe de recherche sans titre, que la story ne précise pas et qu'aucune spec ne vérifie dans le DOM ; les scripts `.cjs` de bureau sous `src/app/workspace/` décrivent encore l'ancien arbre et ne sont lancés ni par `ci/unit` ni par `ci/lint`. Aucune vérification contre un vrai back end. Détail par critère : rapport de construction 03-front-tree, « Criteria and their specs ».
  - Raison : Les critères sont vérifiés par les specs nommées, les portes de la fusion et la revue R03 ; les écarts ci-dessus sont des exceptions acceptées par la revue.
  - Décidé par : exécution headless
- **d10** · 2026-11-11 · Verdict global : bon — relecture indépendante R03 du 2026-11-11 de la branche `build/sty-148-tree-by-path` à `5d11ed8`, à contexte neuf et en lecture seule : verdict « fix first » sur req-109#ac4 (aucune indication pour une liste vide), corrigé par `4c51376`, puis verdict « merge » sur le delta ; aucun constat critique ni élevé ne reste. Constat mineur laissé tel quel : un chemin d'un seul segment forme un groupe de recherche sans titre, non spécifié par la story et sans spec dans le DOM. Les deux autres constats mineurs (règle CSS laissée pour l'identifiant retiré, garde de lint qui manquait les gabarits littéraux) sont corrigés par `4c51376`. Verdict du reviewer, consigné par l'exécution headless depuis la revue R03 ; le niveau « bon » est celui que findings.md donne à ces constats, la revue ne le nommant pas elle-même.
  - Raison : Revue R03 : plus aucun constat de gravité critique ni élevée après `4c51376` ; le constat mineur restant est accepté (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d11** · 2026-11-11 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Questions ouvertes
