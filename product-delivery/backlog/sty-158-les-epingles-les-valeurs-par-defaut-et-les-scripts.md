---
id: sty-158
type: story
title: "Les épingles, les valeurs par défaut et les scripts du back end nomment la méthode 0.14.0 et la version configurée suit la règle d'adr-031"
status: done
template_version: 1
requirements: []
depends_on: [sty-149]
role: builder
repositories: [agf-studio-back]
---

# sty-158 · Les épingles, les valeurs par défaut et les scripts du back end nomment la méthode 0.14.0 et la version configurée suit la règle d'adr-031

## Description

Cette première moitié de la livraison des images de session est une story de mise en place, donc sans requirement : le commit épinglé, les versions par défaut, les balises, les scripts et les tests unitaires du back end passent à la méthode 0.14.0 sans Docker, et le runtime accepte la version configurée par la règle d'adr-031 (adr-020, adr-031).

## Critères d'acceptation

1. **Le commit épinglé est celui du tag v0.14.0** (`sty-158#c1`)
   **Étant donné** les fichiers du back end qui épinglent le commit de la méthode (scripts de construction, versions des images, vérifications, documentation)
   **Quand** on cherche l'ancien commit `bf50c2883eee6ca5c5a11f94f7136c26a390fb41`
   **Alors** il n'apparaît plus, hors des preuves datées
   **Et** le commit `a3bfa4da97378992b62995277cf43db7aa2d0b88`, celui du tag `v0.14.0`, est écrit partout où l'ancien l'était
2. **Aucune version 0.11.0 de la méthode ne reste dans les fichiers de livraison** (`sty-158#c2`)
   **Étant donné** les fichiers de conteneur, les balises et étiquettes d'image, les valeurs par défaut du code Java, les scripts de `ci/` et la documentation
   **Quand** on cherche `0.11.0` là où il nomme la version de la méthode
   **Alors** chaque occurrence est `0.14.0`, hors des preuves datées et des tests qui affirment le refus d'une version plus ancienne
   **Et** le nom de la roue de la méthode dans les deux fichiers de construction porte `0.14.0`
3. **Les balises des images sont les mêmes dans les scripts et dans le code** (`sty-158#c3`)
   **Étant donné** les balises que les scripts de construction donnent à l'image de session et à l'image auxiliaire, et celles que le code Java et les scripts de `ci/` emploient par défaut
   **Quand** on les compare
   **Alors** elles sont identiques et nomment la méthode `0.14.0`
   **Et** l'étiquette de version de l'image auxiliaire vaut `0.14.0`
4. **Le runtime accepte la version configurée par la règle d'adr-031** (`sty-158#c4`)
   **Étant donné** une version de méthode configurée pour le runtime
   **Quand** le runtime la contrôle au démarrage
   **Alors** il l'accepte quand elle se lit `X.Y.Z` et vaut `0.13.0` ou plus (`0.13.0`, `0.14.0`, une version plus récente)
   **Et** il la refuse quand elle vaut `0.12.0` ou ne se lit pas `X.Y.Z`, sans comparer à aucune version écrite dans le code
5. **L'attestation de démarrage accepte ce que le catalogue de la 0.14.0 rapporte** (`sty-158#c5`)
   **Étant donné** la sortie enregistrée du catalogue des agents de la méthode 0.14.0, sans aucun problème et avec la compétence `agf-git` présente
   **Quand** l'attestation de démarrage la lit
   **Alors** elle l'accepte
   **Et** elle refuse un problème autre que le seul qu'elle connaît à propos de `agf-git`
6. **Les tests unitaires suivent la version cible** (`sty-158#c6`)
   **Étant donné** les tests du back end qui portent la version de la méthode comme donnée
   **Quand** `ci/unit` s'exécute
   **Alors** il passe, sans Docker ni réseau
   **Et** aucun test ne nomme `0.11.0` hors de ceux qui affirment le refus d'une version plus ancienne que `0.13.0`

## À préserver

- À ne pas modifier : le démarrage refuse toujours un vault dont le manifeste annonce une autre version que celle de l'image, et refuse une version d'outil qui diffère de la version épinglée (adr-020).
- À ne pas modifier : les preuves datées déjà enregistrées, qui restent ce qu'elles ont mesuré.
- Non spécifié ici : la construction des deux images et les contrôles qui demandent Docker (sty-159), la migration du vault vers la 0.14.0, les versions de Copilot CLI, d'`uv` et de Python.

## Références

- adr-031 — la règle d'acceptation d'une version : `X.Y.Z` et `0.13.0` ou plus, sans liste
- adr-020 — l'image épingle les versions et le démarrage les vérifie, dont le manifeste du vault
- sty-149 — la règle d'acceptation que le runtime applique à la version configurée
- sty-159 — la seconde moitié : construire les images et lancer les contrôles Docker
- `agf-studio-back:container/build-image.sh` — le commit épinglé et la balise de l'image de session
- `agf-studio-back:container/auxiliary/build-image.sh`, `agf-studio-back:container/auxiliary/versions.json` — le commit épinglé et les versions de l'image auxiliaire
- `agf-studio-back:container/attest.py` — l'attestation de démarrage, qui n'accepte qu'un problème connu du catalogue
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/ConfiguredRuntimeVaults.java` — la comparaison de la version configurée à une valeur écrite
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeSliceConfiguration.java` — les valeurs par défaut de l'image et de la version
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/auxiliary/runtime/AuxiliaryMain.java` — la version de la méthode écrite dans l'auxiliaire (ligne 23)
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeProductionConfiguration.java` — la version de la méthode par défaut du runtime (ligne 70)
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/agent/SessionProperties.java` — l'image de session par défaut (ligne 12)

## Décisions

- **d1** · 2026-11-12 · [déclaré] Les images de session entrent dans ce travail, comme dernier jalon avant la fusion du vault (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Include them as the last milestone before the vault merge »).
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; la story ne démarre qu'après les stories du contrat.
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-12 · [hypothèse] Le rang « dernier jalon avant la fusion du vault » est tenu par l'ordre des vagues de la coordination, non par `depends_on`, qui ne nomme que sty-149 ; la raison de sty-158#d1 (« ne démarre qu'après les stories du contrat ») est à lire comme cet ordre. Le product owner est à confirmer.
  - Raison : Un `depends_on` plus large lierait les images à des stories dont elles ne dépendent pas pour leur contenu.
  - Décidé par : coordination
- **d3** · 2026-11-12 · [hypothèse] La livraison des images est coupée en deux stories, sty-158 (épingles, valeurs par défaut, scripts, documentation, tests unitaires, sans Docker) et sty-159 (construction et contrôles Docker), parce que près de soixante-dix fichiers de livraison, la règle Java et deux constructions d'images dépassent une session. Cette moitié a le rôle `builder` parce que son code et ses tests unitaires portent la preuve ; l'autre a le rôle `devops`. Le product owner est à confirmer.
  - Raison : Le brief demande de couper une story qui ne tient pas dans une session (« split, never shrink »).
  - Décidé par : coordination
- **d4** · 2026-11-12 · Verdict global : bon — relecture indépendante R08 du 2026-11-12 de sty-158, à contexte neuf et en lecture seule, premier tour à 085cec7 (« fix first »), second tour à d0f3992 : aucun constat critique ni élevé ne reste ; les six lignes de revue du passage à ready tiennent. Constats mineurs acceptés : la story est grande pour une session ; la ligne de raison de sty-158#d1 n'a pu être corrigée (sty-158#d2 la précise). Verdict du reviewer, consigné par l'exécution headless depuis la revue R08 ; le niveau « bon » est celui que findings.md donne à « aucun constat critique ou élevé, constats mineurs acceptés ».
  - Raison : Revue R08 : aucun constat de gravité critique ni élevée ; les constats mineurs sont acceptés (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d5** · 2026-11-12 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d6** · 2026-11-12 · Preuve de sty-158 : fusion back `99bde35` (« Merge build/sty-158-image-pins: session images pinned to 0.14.0 ») sur `main` d'agf-studio-back, commits `df748ef`, `86e89c4`, `449382a`, `84ddfce` et `482a656`. Porte : l'arbre fusionné est celui qui a été relu, donc la run du reviewer vaut : `ci/unit` « Tests run: 2100, Failures: 1, Errors: 0, Skipped: 23 » ; ce n'est pas un vert : le seul échec est `LocalEvolutionGitTest.theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse`, accepté par le product owner le 2026-11-11 (macOS n'a pas de `/proc`). Critères et tests, par référence au rapport de construction 10-back-image-pins, « Criteria and their proofs » : sty-158#c1 à c6 ont chacun une preuve nommée (grep des épingles, `ConfiguredRuntimeVaultsTest#the_configured_method_version_follows_the_acceptance_rule` pour sty-158#c4, `container/test_attest.py` pour sty-158#c5, les 33 classes de tests modifiées pour sty-158#c6 : « Tests run: 391, Failures: 0, Errors: 0, Skipped: 1 »). Régression : avec le littéral `0.11.0` remis, `ConfiguredRuntimeVaultsTest` « Tests run: 13, Failures: 0, Errors: 13 » ; rétabli, « Errors: 0 ». [observé] Limites déclarées par le constructeur : rien n'a tourné dans Docker, aucune image n'a été construite ; la balise de base `agf-studio-auxiliary:method0.14.0` n'est produite par aucun script du dépôt (à décider avec sty-159) ; `container/test_attest.py` n'est pas lancé par `ci/unit`. Contrat inchangé.
  - Raison : Les critères sont vérifiés par les preuves nommées, la porte de la fusion et la revue R10 ; les limites déclarées sont celles du rapport de construction.
  - Décidé par : exécution headless
- **d7** · 2026-11-12 · Verdict global : bon — relecture indépendante R10 du 2026-11-12 de la branche `build/sty-158-image-pins`, à contexte neuf et en lecture seule : verdict « merge » dès le premier tour, ni P0 ni P1 ; quatre constats P2 acceptés. Verdict du reviewer, consigné par l'exécution headless depuis la revue R10 ; le niveau « bon » est celui que findings.md donne à ces constats, la revue ne le nommant pas elle-même.
  - Raison : Revue R10 : aucun constat critique ni élevé ; les constats P2 sont acceptés (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d8** · 2026-11-12 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
