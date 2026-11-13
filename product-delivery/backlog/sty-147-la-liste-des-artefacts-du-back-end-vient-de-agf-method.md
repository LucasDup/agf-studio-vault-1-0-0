---
id: sty-147
type: story
title: "La liste des artefacts du back end vient de agf-method links artefacts"
status: done
template_version: 4
requirements: [req-015, req-019, req-028]
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-147 · La liste des artefacts du back end vient de agf-method links artefacts

## Description

Le back end sert la liste des artefacts d'un vault à partir de la commande `agf-method links artefacts`, lancée par le limiteur de processus, au lieu de parcourir lui-même les dossiers du vault et d'y lire les frontmatters, sans changer le contrat de la liste (req-015, req-019, req-028).

## Critères d'acceptation

- `req-015#ac1` « Chaque artefact est listé »
- `req-015#ac2` « Un document vivant sans ID est listé »
- `req-015#ac3` « Un vault sans artefact »
- `req-015#ac4` « Deux artefacts du même type »
- `req-019#ac1` « Dans la liste »
- `req-028#ac3` « Le dossier déclaré est introuvable »
  Comportement conservé tel quel pour la liste.
- `req-028#ac4` « Le dossier déclaré n'est pas un vault »
  Comportement conservé tel quel pour la liste.
- `req-028#ac5` « La lecture de la liste échoue ou dépasse le délai »
  La commande qui échoue ou qui dépasse le délai compte comme une lecture de la liste qui échoue.

1. **La liste est celle de la commande** (`sty-147#c1`)
   **Étant donné** un vault dont la commande `agf-method links artefacts` renvoie 3 artefacts
   **Quand** `GET /api/v1/vaults/{vault}/artifacts` est appelé
   **Alors** la réponse contient 3 éléments, un par artefact renvoyé, sans autre filtre que ceux de la requête ni ajout propre au back end
   **Et** la commande a été lancée une fois pour cet appel, pour ce vault, par le limiteur de processus des commandes `agf-method`
2. **Le contrat de la liste ne change pas** (`sty-147#c2`)
   **Étant donné** un artefact renvoyé par la commande avec son `key`, son `type`, son `title`, son `status` et son `path`
   **Quand** la liste est servie
   **Alors** l'élément porte `key`, `type`, `title`, `status`, `family` et `sourcePath`, les mêmes champs et les mêmes noms que le contrat `artifact-list`
   **Et** `sourcePath` est le `path` renvoyé par la commande, sans le réécrire
3. **La liste ne dépend d'aucun fichier d'artefact du vault** (`sty-147#c3`)
   **Étant donné** une commande simulée qui renvoie un artefact dont aucun fichier n'existe dans le dossier du vault
   **Quand** la liste est demandée
   **Alors** cet artefact est dans la liste, avec les valeurs que la commande renvoie
   **Et** aucun fichier d'artefact n'est lu pour construire la liste
   **Et** le dossier déclaré reste contrôlé comme `req-028#ac3` et `req-028#ac4` le disent
4. **Un artefact illisible est listé tel que la méthode le renvoie** (`sty-147#c4`)
   **Étant donné** un artefact que la commande renvoie avec un `error` non vide
   **Quand** la liste est demandée
   **Alors** la liste contient un élément pour cet artefact, avec la `key` que la méthode renvoie (son chemin, quand elle ne lit aucun ID), `sourcePath` égal à son chemin, `type`, `title` et `status` en chaînes vides et `family` nul
   **Et** le back end ne devine aucune de ces valeurs, ni depuis le nom du fichier ni depuis son contenu

5. **Un titre vide reste vide** (`sty-147#c5`)
   **Étant donné** un artefact lisible que la commande renvoie avec un titre vide
   **Quand** la liste est demandée
   **Alors** l'élément porte ce titre vide, sans qu'une clé ou un nom de fichier le remplace
   **Et** le back end ne devine rien, comme pour un artefact illisible

## Limites

- À ne pas modifier : le contrat de la liste et le champ `family` ; le tri par type puis par titre et le filtre par type et par statut (req-015) ; la lecture d'un artefact, ses liens sortants et son graphe, qui gardent leur lecture actuelle ; la validation de la clé du vault avant toute lecture ; le délai et le limiteur eux-mêmes.
- À ne pas modifier : le choix des dossiers que la commande lit, qui est celui de la méthode installée.
- Non spécifié ici : l'ouverture de la ligne d'un artefact illisible ; la page d'un artefact garde sa lecture actuelle.
- Non modifié dans cette vague : le fichier `artifact-list.yaml`, dont les descriptions de `key` et de `type` ne couvrent pas une ligne illisible.

## Références

- adr-015 — le vault se lit par la commande `agf-method`, lancée par le limiteur
- adr-016 — ce que le back end montre du vault vient des sorties de la méthode
- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- sc-003 — la liste des artefacts
- contrat artifact-list (`artifact-list.yaml`, feature ftr-003) — liste des artefacts d'un vault
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/FileSystemArtifactReaderAdapter.java` — le parcours du vault et l'analyse du frontmatter à remplacer pour la liste
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/AgfMethodVaultGraphAdapter.java` — un lancement existant de `links artefacts` par le limiteur
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/ListArtifactsService.java` — le tri, le filtre et le délai de la liste

## Décisions

- **d1** · 2026-11-11 · [déclaré] Un artefact que la méthode renvoie illisible (champ `error` non vide) est listé tel que la méthode le renvoie (product owner d'agf-studio, 2026-11-11, option « As the method returns it ») : sous son chemin, sans type, sans titre ni statut, rien n'étant deviné par studio.
  - Raison : Réponse du product owner à sty-147#q1 : agf-studio n'ajoute aucune logique propre (prd#d54).
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-11 · Verdict global : bon — relecture indépendante R01 du 2026-11-11 de sty-147, à contexte neuf et en lecture seule, après correction de F1, F2 et F3 (commit 429ba45) : aucun constat critique ni élevé ne reste ; les six lignes de revue du passage à ready tiennent. Constats mineurs acceptés ou reportés : F4 (écart ci-dessus), F8 et F9 (consignés dans les Limites des stories, objectif suivant), F11 et F12 (laissés tels quels). Verdict du reviewer, consigné par l'exécution headless depuis la revue R01.
  - Raison : Revue R01 : aucun constat de gravité critique ni élevée ; les constats mineurs sont acceptés ou reportés (findings.md, verdict « bon » : au plus une dimension mince et aucun constat critique, ou toutes les dimensions solide ou correcte avec plus de 3 constats moyenne).
  - Décidé par : reviewer
- **d3** · 2026-11-11 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d4** · 2026-11-11 · Preuve de sty-147 : fusion back `6a64986` (« Merge build/sty-147-list-from-method: list served from the method »), commits `695be8d`, `db169d0`, `42b36a4`, `4b8a3a8`. La liste sort de `ArtifactListPort` et `AgfMethodArtifactListAdapter` (commande `links artefacts`, une seule exécution par la limite, bail de lecture, présence de `agf-method/`). Critères et tests (back, `src/test/java/fr/bpifrance/agfstudio/`) : req-015#ac1 à ac4, req-019#ac1, req-028#ac3 à ac5 et sty-147#c1 à c5 ont chacun un test nommé, dont `AgfMethodArtifactListAdapterTest` (`should_list_what_the_command_returns_with_one_launch_through_the_limiter`, `should_list_an_unreadable_artifact_as_the_method_returns_it`, `should_keep_an_empty_title_empty`), `ArtifactListApiTest` et `ListArtifactsServiceTest` ; garde ArchUnit `vault_readers_do_not_traverse_directories`, qui échoue sans son correctif ; comparaison de l'ancien lecteur et de la commande sur le vrai vault : 426 artefacts de part et d'autre, aucune différence. [observé] Exception acceptée, non verte : la vérification `ci/unit` de `main` après la fusion donne « Tests run: 2017, Failures: 2, Errors: 0, Skipped: 23 ». Les deux échecs sont `LocalEvolutionGitTest.theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse` (ne peut pas passer sous macOS, référence de construction acceptée le 2026-11-11) et `AuxiliaryResolutionTest.aHundredConflictingFilesAreReadInPagesWellInsideTheThreeSecondBudget`, qui échoue 3 fois sur 3 sur `6a64986` et 3 fois sur 3 sur `d0a854a`, avant la fusion : la story ne le cause pas ; il avait passé dans la course complète de la revue avant la fusion (2017 tests, un seul échec connu). Le product owner a décidé le 2026-11-11 de garder la fusion malgré ce second échec et de faire consigner le test comme défaut (retour du umbrella `delivery/inbox/feedback.md`). La vérification n'est donc pas verte. Détail par critère : rapport de construction 02-back-list, « Criteria and their tests ».
  - Raison : Les critères sont vérifiés par les tests nommés, la revue R02 et la comparaison sur le vrai vault ; l'écart des deux tests en échec est une exception acceptée par le product owner.
  - Décidé par : exécution headless
- **d5** · 2026-11-11 · Verdict global : bon — relecture indépendante R02 du 2026-11-11 de la branche `build/sty-147-list-from-method` à `4b8a3a8`, à contexte neuf et en lecture seule : verdict de la revue « merge », chaque critère tient avec un test nommé, aucun constat critique ni élevé. Constats mineurs acceptés : une page qui exige `agf-method/` et d'autres qui acceptent un dossier de vault seul (alignement quand les autres appelants quittent l'ancien lecteur), la branche d'une ligne sans `path` sans test propre, deux imports hors ordre alphabétique. La course `ci/unit` du relecteur : « Tests run: 2017, Failures: 1, Errors: 0, Skipped: 23 », l'échec étant `LocalEvolutionGitTest.theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse`. Verdict du reviewer, consigné par l'exécution headless depuis la revue R02 ; le niveau « bon » est celui que findings.md donne à ces constats, la revue ne le nommant pas elle-même.
  - Raison : Revue R02 : aucun constat de gravité critique ni élevée ; les constats mineurs sont acceptés (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d6** · 2026-11-11 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Questions ouvertes
