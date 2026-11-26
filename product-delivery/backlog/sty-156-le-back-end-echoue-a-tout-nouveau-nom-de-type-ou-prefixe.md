---
id: sty-156
type: story
title: "Le back end échoue à tout nouveau nom de type ou préfixe de la méthode écrit dans son code ou son contrat"
status: done
template_version: 1
requirements: []
depends_on: [sty-153, sty-154]
role: builder
repositories: [agf-studio-back]
---

# sty-156 · Le back end échoue à tout nouveau nom de type ou préfixe de la méthode écrit dans son code ou son contrat

## Description

Cette story de garde ne livre aucun comportement pour l'utilisateur, donc aucun requirement : un test du back end fait échouer tout nouveau nom de type ou préfixe d'identifiant de la méthode écrit dans le code ou le contrat, d'après une sortie enregistrée de la méthode cible (adr-031, prd#d54).

## Critères d'acceptation

1. **Le vocabulaire vient d'une sortie enregistrée de la méthode** (`sty-156#c1`)
   **Étant donné** la sortie enregistrée de `ids patterns` de la méthode cible, qui porte sa commande, sa version et le commit du vault dont elle vient
   **Quand** le test construit ce qu'il cherche
   **Alors** les noms de type et les préfixes viennent de cette sortie seule
   **Et** aucune liste de types ou de préfixes n'est écrite dans le test
2. **Un nouveau nom de type, un nouveau préfixe ou un nouveau nom d'ensemble dans le code fait échouer le test** (`sty-156#c2`)
   **Étant donné** le code principal du back end et un fichier où l'on ajoute une chaîne égale à un nom de type (par exemple `outcome`), une alternative de préfixe dans une expression (`out-`) ou le nom d'un des deux ensembles de types de la méthode
   **Quand** le test s'exécute
   **Alors** il échoue, en nommant le fichier et la chaîne
   **Et** la même ligne retirée, il repasse
3. **Un nouveau nom de type ou préfixe dans le contrat fait échouer le test** (`sty-156#c3`)
   **Étant donné** les fichiers de contrat du back end et un motif, une énumération ou une valeur par défaut où l'on ajoute un nom de type ou un préfixe
   **Quand** le test s'exécute
   **Alors** il échoue, en nommant le fichier et la valeur
4. **Les occurrences d'aujourd'hui sont un point de départ validé, qui ne fait que diminuer** (`sty-156#c4`)
   **Étant donné** les occurrences d'aujourd'hui, comptées par fichier dans un fichier commité que le test génère
   **Quand** un fichier en gagne une de plus, puis en perd une
   **Alors** le test échoue dans le premier cas et passe dans le second
   **Et** la régénération du fichier n'écrit jamais un compte supérieur à celui qui est commité
5. **Le point de départ dit ses faux positifs et le test tourne dans `ci/unit`** (`sty-156#c5`)
   **Étant donné** le fichier de départ généré après les stories du contrat et des lignes de progression
   **Quand** on lit sa note et qu'on lance `ci/unit`
   **Alors** la note dit que des noms de type sont des mots ordinaires (`design`, `story`, `source`, `bug`) dont les occurrences y figurent sans lien avec la méthode
   **Et** `ci/unit` passe, sans Docker ni réseau

## À préserver

- À ne pas modifier : les règles d'architecture gelées et leurs fichiers, que le test complète sans les changer.
- À ne pas modifier : le comportement du back end ; cette story n'écrit aucune ligne de code principal, elle ne fait qu'ajouter un test, son fichier de départ et la note qui les décrit.
- Non spécifié ici : le front (sty-157), les noms de dossiers et d'agents de la méthode, les identifiants du code, les modèles de texte et les gabarits : le test voit les chaînes entières et les alternatives d'expression, pas les noms de variables.

## Références

- adr-031 — aucun type, préfixe ni motif n'est écrit dans le back end
- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- sty-153 — le contrat ouvert : les occurrences du contrat disparaissent
- sty-154 — les lignes de progression : `outcome` y remplace `kpi`
- sty-149 — les sorties enregistrées de la méthode 0.14.0
- `agf-studio-back:src/test/resources/method-0.14-patterns.json` — la sortie enregistrée de `ids patterns`, avec sa source dans `method-0.14-patterns.json.source.txt`
- `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/architecture/ArchitectureRulesTest.java` — les règles gelées, dont le test se rapproche par son principe
- `agf-studio-back:docs/architecture-guards.md` — comment les violations existantes sont gelées

## Décisions

- **d1** · 2026-11-12 · [hypothèse] Le fichier de départ commence avec des occurrences sans rapport avec la méthode, parce que des noms de type sont des mots ordinaires (`design`, `story`, `experience`, `architecture`, `feature`, `source`, `bug`) ; la story le dit dans la note du fichier et ne cherche pas à les éliminer. Le product owner est à confirmer.
  - Raison : Réponse donnée d'avance par la coordination ; la garde voit des chaînes entières, non le sens.
  - Décidé par : coordination
- **d2** · 2026-11-12 · [hypothèse] « Ne fait que diminuer » veut dire : un compte qui grandit fait échouer le test, un compte qui baisse passe, et la régénération du fichier de départ n'écrit jamais un compte plus haut que celui qui est commité (même discipline que les règles d'architecture gelées). Le product owner est à confirmer.
  - Raison : Lecture la plus prudente de la demande « un fichier de départ qui ne fait que diminuer » ; elle empêche d'accepter une régression en régénérant le fichier.
  - Décidé par : coordination
- **d3** · 2026-11-12 · [déclaré] Une garde fait échouer tout nouveau littéral de type ou d'identifiant de la méthode dans le code principal, au back et au front (product owner d'agf-studio, 2026-11-11, critère de fin de l'objectif accepté : « a guard fails on a new method type or ID literal in main code, back and front »).
  - Raison : Critère de fin de l'objectif, accepté par le product owner en session le 2026-11-11 ; il fonde cette story et sty-157. La forme de la garde (vocabulaire enregistré, point de départ qui ne fait que diminuer) est celle de la coordination, étiquetée [hypothèse] dans sty-156#d1 et sty-156#d2.
  - Décidé par : product owner d'agf-studio
- **d4** · 2026-11-12 · [hypothèse] La forme de la garde du back end est celle de la coordination : le vocabulaire (noms de type et préfixes) vient d'une sortie enregistrée de la méthode cible et jamais d'une liste écrite à la main ; le test cherche des chaînes entières, des alternatives d'expression et les noms des deux ensembles de types dans le code principal et dans le contrat ; les occurrences d'aujourd'hui forment un point de départ commité, généré par le test. À confirmer par le product owner.
  - Raison : Application du critère de fin accepté (sty-156#d3) ; même discipline que les règles d'architecture gelées du back end.
  - Décidé par : coordination
- **d5** · 2026-11-12 · Verdict global : bon — relecture indépendante R08 du 2026-11-12 de sty-156, à contexte neuf et en lecture seule, premier tour à 085cec7 (« fix first »), second tour à d0f3992 : aucun constat critique ni élevé ne reste ; les six lignes de revue du passage à ready tiennent. Verdict du reviewer, consigné par l'exécution headless depuis la revue R08 ; le niveau « bon » est celui que findings.md donne à « aucun constat critique ou élevé, constats mineurs acceptés ».
  - Raison : Revue R08 : aucun constat de gravité critique ni élevée (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d6** · 2026-11-12 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d7** · 2026-11-12 · Preuve de sty-156 : fusion back `7843686` (« Merge build/sty-156-vocabulary-guard: guard on the method vocabulary »), commits `d4f4419`, `6e48380`, `601605b`. Critères et preuves : sty-156#c1 à c5 ont chacun une preuve nommée dans le rapport de construction 13a-back-guard, section « Criteria and their proofs » : c1, `MethodVocabularyGuardTest` lit les sorties enregistrées de la méthode 0.14.0 et ne porte aucune liste de types ni de préfixes ; c2, des littéraux d'essai (un nom de type, une alternative de préfixe, un nom d'ensemble) dans le code principal font échouer le test en nommant le fichier et le mot ; c3, un préfixe dans un motif du contrat l'en fait échouer aussi ; c4, un compte qui grandit échoue et un compte qui baisse passe, la régénération n'écrivant que le minimum du fichier de départ et de l'état actuel ; c5, la note du fichier de départ dit que beaucoup de noms de type sont des mots ordinaires, et la garde est documentée dans `docs/architecture-guards.md` avec ses limites. Le commit `601605b` ferme deux constats mineurs de la revue : un fichier de départ absent fait maintenant échouer le test, et des sorties enregistrées vides aussi. Le code principal et le contrat ne changent pas (`git diff main -- src/main contracts` vide dans le rapport). [observé] Vérification `ci/unit` de `main` après la fusion, jouée seule sous Maven le 2026-11-12 de 02:11 à 02:21 (rapportée par la coordination) : exit 1, « Tests run: 2124, Failures: 1, Errors: 0, Skipped: 23 », l'unique échec étant `LocalEvolutionGitTest.theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse`, accepté par le product owner le 2026-11-11 ; `AuxiliaryResolutionTest.aHundredConflictingFilesAreReadInPagesWellInsideTheThreeSecondBudget` a passé cette fois ; `MethodVocabularyGuardTest` figure parmi les 2124 tests et a passé ; `git diff 43e9089..7843686 -- src/main contracts` est vide. La vérification n'est donc pas verte. Limites du rapport : seuls les littéraux Java de `src/main/java` et les champs `pattern`, `patternProperties`, `enum` et `default` du contrat sont vus ; les cas d'échec pour `enum` et `default` du contrat n'ont pas été joués ; une réduction passe sans être consignée tant que le fichier de départ n'est pas régénéré.
  - Raison : Les critères sont vérifiés par les preuves nommées du rapport de construction et la revue R13a ; l'écart du test `/proc` est une exception acceptée par le product owner le 2026-11-11.
  - Décidé par : exécution headless
- **d8** · 2026-11-12 · Verdict global : bon — relecture indépendante R13a du 2026-11-12 de la branche `build/sty-156-vocabulary-guard` à `6e48380`, à contexte neuf et en lecture seule : verdict de la revue « merge », aucun constat critique ni élevé ; deux de ses constats mineurs ont été fermés quand même par `601605b` (un fichier de départ absent échoue ; des sorties enregistrées vides échouent), et le même reviewer, sur ce delta : « merge ». Verdict du reviewer, consigné par l'exécution headless depuis la revue R13a ; le niveau « bon » est celui que findings.md donne à « aucun constat critique ou élevé, constats mineurs acceptés », la revue ne le nommant pas elle-même.
  - Raison : Revue R13a : aucun constat de gravité critique ni élevée ; les constats mineurs sont acceptés ou fermés (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d9** · 2026-11-12 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
