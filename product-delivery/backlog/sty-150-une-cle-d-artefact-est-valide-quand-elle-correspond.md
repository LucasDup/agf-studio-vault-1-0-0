---
id: sty-150
type: story
title: "Une clé d'artefact est valide quand elle correspond au motif d'un type de la méthode installée"
status: done
template_version: 4
requirements: [req-016, req-082]
depends_on: [sty-149]
role: builder
repositories: [agf-studio-back]
---

# sty-150 · Une clé d'artefact est valide quand elle correspond au motif d'un type de la méthode installée

## Description

Le back end valide une clé d'artefact contre les motifs des types de la méthode installée, en tout point où il la contrôle, après un contrôle lexical qui passe avant tout processus, sans plus porter d'expression écrite avec chaque préfixe (req-016, req-082, adr-031).

## Critères d'acceptation

- `req-016#ac1` « La page de l'artefact s'affiche »
  La page, les liens, le graphe, l'historique et le diff d'un artefact valide continuent de s'ouvrir.
- `req-016#ac3` « Un document vivant sans ID »
  Les clés de document vivant restent valides.
- `req-082#ac1` « Reprendre une question ouverte »
  Les clés de la reprise passent par le même contrôle.

1. **La même clé reçoit le même verdict partout** (`sty-150#c1`)
   **Étant donné** une méthode dont le registre a un type `outcome` de motif `^out-\d{3,}$`, et la clé `out-001`, que l'ancienne expression ne connaissait pas, puis la clé `zzz-001`, dont aucun motif du registre ne correspond
   **Quand** chaque clé passe par le détail, le graphe, l'historique, les liens, le diff, la reprise du travail, la conversation locale et le runtime
   **Alors** `out-001` est acceptée partout et la lecture continue : un artefact absent reste introuvable, une forme valide ne prouve pas l'existence
   **Et** `zzz-001` est refusée partout comme clé invalide, avec la réponse « Clé invalide » que les routes d'artefact donnent aujourd'hui
2. **Le contrôle lexical passe avant tout processus** (`sty-150#c2`)
   **Étant donné** une clé qui ne correspond pas à `[a-z][a-z0-9-]{0,127}` : une majuscule, une traversée de chemin, une option commençant par un tiret, ou 129 caractères
   **Quand** elle est contrôlée
   **Alors** elle est refusée comme clé invalide, la borne de 128 caractères comprise
   **Et** aucun processus de la méthode n'a été lancé, pas même pour lire le registre
3. **Un registre indisponible n'est ni accepté ni refusé** (`sty-150#c3`)
   **Étant donné** une clé lexicalement correcte et un registre indisponible (méthode plus ancienne que la 0.13.0 ou forme refusée)
   **Quand** elle est contrôlée
   **Alors** la réponse est « indisponible », avec l'indisponibilité qui existe déjà
   **Et** la clé n'est jamais jugée valide par un repli permissif, ni jugée invalide à cause de l'indisponibilité

## Limites

- À ne pas modifier : les formes de clé que adr-015 donne en exemple (`cap-administration`, `sc-002`, `req-082`, `architecture`), qui restent valides avec la méthode 0.14.0 ; une forme valide ne prouve pas l'existence.
- À ne pas modifier : le contrat de l'API, ses schémas de clé et les listes de types qu'il porte (type de connaissance d'une conversation, lignes de progression) : ils relèvent de la vague du contrat. L'égalité entre les motifs de clé du contrat et l'ancienne expression, affirmée par un test aujourd'hui, disparaît ici ; la story du contrat rétablit une assertion sur le motif lexical quand elle change le fichier.
- À ne pas modifier : la validation de la clé d'une question de la reprise, la version acceptée de la méthode et le registre (sty-149), les échéances et le limiteur.

## Références

- adr-031 — la règle des clés et le contrôle lexical ; la story ne démarre qu'avec adr-031 `accepted`
- adr-015 — validation des arguments avant tout processus, un seul validateur
- adr-016 — une clé valide d'un type sans questions donne `question-not-found`, sans appel à la méthode
- adr-012 — le domaine ne dépend d'aucun framework
- sty-149 — le registre de la méthode par vault, dont cette story lit les motifs
- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/model/ArtifactKey.java` — l'expression avec chaque préfixe et ses dix appelants
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/MethodQuestionReader.java` — l'un des dix appelants de la clé
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/runtime/journal/Journal.java` — le contrôle lexical `[a-z][a-z0-9-]{0,127}` déjà employé
- `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/contract/OpenApiContractTest.java` — les deux assertions de motif de clé du contrat (lignes 782 et 835)

## Décisions

- **d1** · 2026-11-11 · [déclaré] Les listes propres au contrat, dont le motif de clé, deviennent des chaînes ouvertes validées contre la méthode (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Des chaînes ouvertes, validées contre la méthode »).
  - Raison : Décision D10 du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; le texte est dans adr-031.
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-11 · [déclaré] La spécification vit dans des stories du backlog, les fichiers de changement de contrat s'ajoutant sous les features qui les possèdent (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Des stories du backlog, des fichiers de changement ajoutés sous les features propriétaires »).
  - Raison : Décision Q14 du product owner, prise en session le 2026-11-11 (« go » sur la recommandation).
  - Décidé par : product owner d'agf-studio
- **d3** · 2026-11-11 · L'assertion d'égalité de `OpenApiContractTest` avec la constante supprimée disparaît dans sty-150 ; le fichier de contrat n'est pas changé par cette story. La story du contrat rétablit une assertion sur le motif lexical quand elle change le fichier.
  - Raison : Réponse de la coordination à sty-150#q1.
  - Décidé par : coordination
- **d4** · 2026-11-11 · Le contrôle de la clé passe par un port du domaine, comme adr-012 l'exige ; le développeur le nomme. Aucun critère.
  - Raison : Réponse de la coordination à sty-150#q2.
  - Décidé par : coordination
- **d5** · 2026-11-11 · [hypothèse] La borne lexicale reste de 128 caractères, contrôlée avant tout processus : une clé plus longue est refusée à cet endroit. C'est la borne propre à studio, non une valeur de la méthode.
  - Raison : Réponse de la coordination à sty-150#q3.
  - Décidé par : coordination
- **d6** · 2026-11-11 · Appliqué ici : une clé est valide quand elle correspond au motif d'un type de la méthode installée ; cette story ne change pas le contrat, la story du contrat le fait.
  - Raison : Application de la décision sur les chaînes ouvertes (sty-150#d1) à cette story, par la coordination.
  - Décidé par : coordination
- **d7** · 2026-11-11 · Verdict global : bon — relecture indépendante R03a du 2026-11-11 de sty-150, à contexte neuf et en lecture seule, second tour à c0b1c7e après « fix first » à 250c72f : aucun constat critique ni élevé ne reste ; les six lignes de revue du passage à ready tiennent. Verdict du reviewer, consigné par l'exécution headless depuis la revue R03a ; le niveau « bon » est celui que findings.md donne à ces constats, la revue ne nommant pas le niveau de la story.
  - Raison : Revue R03a : aucun constat de gravité critique ni élevée ; les constats mineurs sont acceptés (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d8** · 2026-11-11 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d9** · 2026-11-12 · Preuve de sty-150 : fusion back `37c9d9e` (« Merge build/sty-150-keys-by-registry: keys by the method's types ») sur `main` d'agf-studio-back, commits `2161789`, `45d7582` et `fa79c9e`. Porte sur `main` après la fusion : `ci/unit` sortie 1, « Tests run: 2099, Failures: 1, Errors: 0, Skipped: 23 » ; ce n'est pas un vert : le seul échec est `LocalEvolutionGitTest.theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse`, accepté par le product owner le 2026-11-11 (« Keep it, file the test », macOS n'a pas de `/proc`). Critères et tests, par référence au rapport de construction 07a-back-keys, « Criteria and their tests » : sty-150#c1 (RegisteredArtifactKeysTest, ArtifactKeyValidationTest, HomeReadCoordinatorTest, LocalChatTest, ConfiguredRuntimeVaultsTest), sty-150#c2 (RegisteredArtifactKeysTest, vérification lexicale avant tout processus, borne de 128 caractères comprise) et sty-150#c3 (registre indisponible ni accepté ni refusé, un test par site) ont chacun un test nommé ; req-016#ac1, req-016#ac3 et req-082#ac1 sont tenus par les tests d'API existants des cinq routes et de la question, restés verts. Régression : avec l'ancien motif fixe remis, `Tests run: 1, Failures: 1` (`out-001` refusée) ; rétabli, `Failures: 0`. Contrat inchangé (`git diff main --stat -- contracts/` vide). [observé] Limites déclarées par le constructeur : le runtime de production exigeait encore la méthode 0.11.0 (histoire des images, sty-158), sous le plancher 0.13.0 ; une clé de la liste n'interroge jamais le registre (adr-031), corrigé par `fa79c9e` après la revue.
  - Raison : Les critères sont vérifiés par les tests nommés, la porte de la fusion et la revue R07a ; les limites déclarées sont celles du rapport de construction.
  - Décidé par : exécution headless
- **d10** · 2026-11-12 · Verdict global : bon — relecture indépendante R07a du 2026-11-11 de la branche `build/sty-150-keys-by-registry` à `45d7582`, à contexte neuf et en lecture seule : verdict « fix first », un seul constat élevé (P1) : le lecteur ancien de la liste interrogeait le registre, contre adr-031 ; corrigé par `fa79c9e`, puis, du même reviewer sur le delta, verdict « merge » ; quatre constats P2 acceptés. Verdict du reviewer, consigné par l'exécution headless depuis la revue R07a ; le niveau « bon » est celui que findings.md donne à ce résultat, la revue ne le nommant pas elle-même.
  - Raison : Revue R07a : plus aucun constat critique ni élevé après `fa79c9e` ; les constats P2 sont acceptés (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d11** · 2026-11-12 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Questions ouvertes
