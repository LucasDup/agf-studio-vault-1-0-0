---
id: sty-157
type: story
title: "Le lint du front échoue à tout nouveau nom de type ou préfixe de la méthode écrit dans son code"
status: done
template_version: 1
requirements: []
depends_on: [sty-155]
role: builder
repositories: [agf-studio-front]
---

# sty-157 · Le lint du front échoue à tout nouveau nom de type ou préfixe de la méthode écrit dans son code

## Description

Cette story de garde ne livre aucun comportement pour l'utilisateur, donc aucun requirement : le lint du front fait échouer tout nouveau nom de type ou préfixe d'identifiant de la méthode écrit dans le code, d'après une sortie enregistrée de la méthode cible (adr-031, prd#d54).

## Critères d'acceptation

1. **Le vocabulaire vient d'une sortie enregistrée de la méthode** (`sty-157#c1`)
   **Étant donné** une sortie enregistrée de `ids patterns` de la méthode cible, gardée dans le front avec sa commande, sa version et le commit du vault dont elle vient
   **Quand** la configuration du lint construit ses sélecteurs
   **Alors** les noms de type et les préfixes viennent de cette sortie seule
   **Et** aucune liste de types ou de préfixes n'est écrite dans la configuration
2. **Un nouveau nom de type ou préfixe dans le code fait échouer le lint** (`sty-157#c2`)
   **Étant donné** le code du front hors spécifications et un fichier où l'on ajoute une chaîne égale à un nom de type (par exemple `outcome`), un gabarit de chaîne qui en contient un, ou un préfixe suivi d'un tiret (`out-`)
   **Quand** le lint s'exécute
   **Alors** il signale la règle, le fichier et la chaîne
   **Et** la même ligne retirée, il ne signale plus rien de nouveau
3. **Les occurrences d'aujourd'hui entrent une fois dans le point de départ, et un compte qui grandit échoue** (`sty-157#c3`)
   **Étant donné** les occurrences d'aujourd'hui, comptées par fichier dans le fichier de départ du lint
   **Quand** `ci/lint` s'exécute sur le code tel quel, puis avec une occurrence de plus dans un fichier
   **Alors** il passe dans le premier cas et sort en erreur dans le second
   **Et** il passe quand un compte diminue
4. **Ce que le lint ne voit pas est écrit près de sa règle** (`sty-157#c4`)
   **Étant donné** la configuration du lint
   **Quand** on lit le commentaire de la règle
   **Alors** il dit que la règle voit les chaînes entières et les gabarits, ni les identifiants, ni les gabarits de page, ni les scripts de vérification
   **Et** il dit que des noms de type sont des mots ordinaires (`design`, `story`, `source`, `bug`) dont les occurrences du point de départ n'ont aucun lien avec la méthode
5. **La garde des dossiers du vault fonctionne toujours** (`sty-157#c5`)
   **Étant donné** une chaîne `product-knowledge` ajoutée au code du front
   **Quand** le lint s'exécute
   **Alors** il échoue avec le message de la garde des dossiers du vault, inchangé

## À préserver

- À ne pas modifier : le comportement du front ; cette story n'écrit aucune ligne de code de l'application, elle ne fait que changer la configuration du lint, le fichier de départ et la sortie enregistrée.
- À ne pas modifier : les autres règles du lint et leurs comptes dans le fichier de départ.
- Non spécifié ici : le back end (sty-156), les gabarits de page, les scripts de vérification hors build, les noms d'agents et de familles de statut, et les libellés de la méthode.

## Références

- adr-031 — aucun type, préfixe ni motif n'est écrit dans le studio
- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- sty-155 — le front suit le contrat : les occurrences d'aujourd'hui diminuent d'autant
- sty-156 — la garde du back end, dont celle-ci reprend le principe
- sty-148 — modèle de garde par le lint pour le vocabulaire de la méthode dans le front
- `agf-studio-front:eslint.config.js` — la règle qui garde déjà les noms de dossiers du vault
- `agf-studio-front:ci/lint-baseline.mjs` — la comparaison des comptes au point de départ
- `agf-studio-front:lint-baseline.json` — le point de départ des violations par règle et par fichier

## Décisions

- **d1** · 2026-11-12 · [hypothèse] Le fichier de départ du lint commence avec des occurrences sans rapport avec la méthode, parce que des noms de type sont des mots ordinaires (`design`, `story`, `experience`, `architecture`, `feature`, `source`, `bug`) ; le commentaire de la règle le dit. Le product owner est à confirmer.
  - Raison : Réponse donnée d'avance par la coordination ; la règle voit des chaînes entières, non le sens.
  - Décidé par : coordination
- **d2** · 2026-11-12 · [hypothèse] La sortie enregistrée de `ids patterns` est un fichier propre au front, enregistré de la même manière que celle du back end (commande, version de la méthode, commit du vault) : le front n'en a pas aujourd'hui, et il ne lit pas le fichier du back end, qui est dans un autre repository. Le product owner est à confirmer.
  - Raison : Les deux repositories se construisent séparément ; la lecture la plus prudente ne crée aucun lien entre eux.
  - Décidé par : coordination
- **d3** · 2026-11-12 · [déclaré] Une garde fait échouer tout nouveau littéral de type ou d'identifiant de la méthode dans le code principal, au back et au front (product owner d'agf-studio, 2026-11-11, critère de fin de l'objectif accepté : « a guard fails on a new method type or ID literal in main code, back and front »).
  - Raison : Critère de fin de l'objectif, accepté par le product owner en session le 2026-11-11 ; il fonde cette story et sty-156. La forme de la garde (sélecteurs construits sur une sortie enregistrée, point de départ du lint) est celle de la coordination, étiquetée [hypothèse] dans sty-157#d1 et sty-157#d2.
  - Décidé par : product owner d'agf-studio
- **d4** · 2026-11-12 · [hypothèse] La forme de la garde du front est celle de la coordination : la configuration du lint construit ses sélecteurs (chaînes et gabarits de chaîne) sur une sortie enregistrée de la méthode cible, jamais sur une liste écrite à la main ; le fichier de départ du lint prend une fois les occurrences d'aujourd'hui, puis un compte qui grandit échoue. À confirmer par le product owner.
  - Raison : Application du critère de fin accepté (sty-157#d3) ; même mécanisme que la règle qui garde déjà les noms de dossiers du vault.
  - Décidé par : coordination
- **d5** · 2026-11-12 · Verdict global : bon — relecture indépendante R08 du 2026-11-12 de sty-157, à contexte neuf et en lecture seule, premier tour à 085cec7 (« fix first »), second tour à d0f3992 : aucun constat critique ni élevé ne reste ; les six lignes de revue du passage à ready tiennent. Verdict du reviewer, consigné par l'exécution headless depuis la revue R08 ; le niveau « bon » est celui que findings.md donne à « aucun constat critique ou élevé, constats mineurs acceptés ».
  - Raison : Revue R08 : aucun constat de gravité critique ni élevée (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d6** · 2026-11-12 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d7** · 2026-11-12 · Preuve de sty-157 : fusion front `0c0bbd7` (« Merge build/sty-157-vocabulary-guard: lint guard on the vocabulary »), commit `7b58a77`. Critères et vérifications : sty-157#c1 à c5 ont chacun une preuve nommée dans le rapport de construction 13b-front-guard, section « Criteria and their proofs » : c1, la liste enregistrée `ci/method-vocabulary/ids-patterns.json`, sortie brute de `agf-method ids patterns` en 0.14.0, d'où la règle de lint tire les noms de type et les préfixes sans liste écrite dans la configuration ; c2, trois littéraux d'essai (un nom de type, un gabarit contenant un préfixe, une clé complète) font échouer `ci/lint` avec exit 1, puis retirés, exit 0 ; c3, le fichier de départ du lint, dont la croissance échoue et la réduction passe ; c4, le commentaire de la règle et `docs/lint.md` nomment `prd#d54` et ce que la garde ne voit pas ; c5, un littéral de dossier racine ajouté dans un fichier à zéro occurrence garde son message et échoue. [observé] Vérification de l'arbre fusionné, qui est celui qu'a relu le reviewer : `ci/unit` exit 0, « TOTAL: 1650 SUCCESS » puis « TOTAL: 13 SUCCESS » ; `ci/lint` exit 0, « lint: no new violations ». Limite du rapport (section « Limitations ») : la règle partage son identifiant avec la règle du dossier racine, de sorte que, dans les six fichiers qui portent des entrées de départ, un nouveau littéral de dossier racine peut passer si un littéral compté est retiré dans le même fichier ; la revue l'a retenu comme premier constat mineur accepté.
  - Raison : Les critères sont vérifiés par les preuves nommées du rapport de construction et la revue R13b ; les vérifications `ci/unit` et `ci/lint` sont vertes.
  - Décidé par : exécution headless
- **d8** · 2026-11-12 · Verdict global : bon — relecture indépendante R13b du 2026-11-12 de la branche `build/sty-157-vocabulary-guard`, à contexte neuf et en lecture seule : verdict de la revue « merge » au premier tour, aucun constat critique ni élevé. Quatre constats mineurs acceptés. Verdict du reviewer, consigné par l'exécution headless depuis la revue R13b ; le niveau « bon » est celui que findings.md donne à « aucun constat critique ou élevé, constats mineurs acceptés », la revue ne le nommant pas elle-même.
  - Raison : Revue R13b : aucun constat de gravité critique ni élevée ; les constats mineurs sont acceptés (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d9** · 2026-11-12 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
