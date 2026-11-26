---
id: sty-159
type: story
title: "Les deux images de session se construisent sur la méthode 0.14.0 et passent les contrôles Docker"
status: done
template_version: 1
requirements: []
depends_on: [sty-158]
role: devops
repositories: [agf-studio-back]
---

# sty-159 · Les deux images de session se construisent sur la méthode 0.14.0 et passent les contrôles Docker

## Description

Cette seconde moitié de la livraison des images de session est une story de mise en place, donc sans requirement : l'image de session et l'image auxiliaire se construisent sur le commit du tag `v0.14.0` et passent sur une machine avec Docker les contrôles d'exécution qui les concernent (adr-020, adr-028).

## Critères d'acceptation

1. **Les deux images se construisent sur le commit du tag v0.14.0** (`sty-159#c1`)
   **Étant donné** une machine avec Docker et une copie de la méthode qui contient le commit `a3bfa4da97378992b62995277cf43db7aa2d0b88`
   **Quand** les deux scripts de construction s'exécutent
   **Alors** les deux images se construisent, sous les balises que nomme sty-158
   **Et** la méthode installée dans chacune annonce la version `0.14.0` et l'étiquette de l'image auxiliaire porte ce commit
2. **La méthode et ses dépendances s'installent depuis des roues du contexte de construction** (`sty-159#c2`)
   **Étant donné** la roue de la méthode construite à partir du commit épinglé et ses dépendances verrouillées, dont `pydantic`, produites par l'outillage de publication de la méthode et copiées dans le contexte de construction de chaque image
   **Quand** les images se construisent
   **Alors** l'étape qui installe la méthode l'installe, avec ses dépendances, depuis ces roues, sans index de paquets, et la méthode s'importe dans chaque image
   **Et** le reste de chaque image se construit comme aujourd'hui, sans accès réseau de plus que celui qu'il demande déjà
   **Et** si les dépendances verrouillées ne se produisent pas sans le réseau, le développeur s'arrête et le rapporte au lieu de construire autrement
3. **Le démarrage n'accepte que le manifeste de la version de l'image** (`sty-159#c3`)
   **Étant donné** l'image de session construite et un vault dont le manifeste annonce `0.14.0`, puis `0.13.0`, puis `0.12.0`
   **Quand** le démarrage vérifie les versions avant d'ouvrir le CLI
   **Alors** le démarrage réussit pour `0.14.0`
   **Et** il est refusé avec une erreur explicite pour `0.13.0` et pour `0.12.0`
4. **L'attestation accepte le catalogue réel de la 0.14.0** (`sty-159#c4`)
   **Étant donné** l'image de session construite, la compétence `agf-git` désactivée comme au démarrage d'une conversation
   **Quand** l'attestation lit le catalogue des agents que la méthode rapporte dans l'image
   **Alors** elle l'accepte
   **Et** elle refuse un problème de catalogue autre que le seul qu'elle connaît à propos de `agf-git`
5. **Les contrôles d'exécution des images passent** (`sty-159#c5`)
   **Étant donné** les deux images construites
   **Quand** les contrôles des images, de la fin d'une conversation et de la reprise après arrêt s'exécutent (`ci/runtime-images`, `ci/runtime-completion`, `ci/runtime-recovery`)
   **Alors** chacun se termine avec le code 0
   **Et** un moteur Docker absent rend l'indisponibilité, jamais un succès
6. **Les contrôles de bout en bout passent** (`sty-159#c6`)
   **Étant donné** les deux images construites et un vault de recette dont le manifeste annonce `0.14.0`
   **Quand** les contrôles de la conversation locale et du profil complet (`ci/local-chat-test`, `ci/local-full-test`) et les tests marqués `testcontainers` s'exécutent
   **Alors** chacun se termine avec le code 0

## À préserver

- À ne pas modifier : l'isolation des deux conteneurs, leurs identités, les secrets qu'ils reçoivent ou non et le réseau du pod (adr-028), et la façon dont le démarrage refuse un outil de version différente.
- À ne pas modifier : les images de session déjà construites sur la méthode 0.11.0, qui restent sur la machine tant que personne ne les retire.
- Cette story produit les roues du contexte de construction (la roue de la méthode et ses dépendances verrouillées) ; sty-158 ne change que les noms, les épingles et les balises des scripts de construction.
- Non spécifié ici : le réseau que les deux Dockerfiles demandent déjà pour leurs outils de base (paquets du système, CLI, Python), que cette story ne change pas ; le changement des commits, des balises et du code Java (sty-158) ; la migration du vault vers la 0.14.0 ; les versions de Copilot CLI, d'`uv` et de Python.

## Références

- adr-020 — l'image épingle les versions, le démarrage les vérifie et refuse une divergence
- adr-028 — le pod à deux conteneurs, dont l'image auxiliaire est étiquetée par la version de la méthode qu'elle épingle
- sty-158 — les épingles, les balises et le code Java passés à la 0.14.0, préalable de cette construction
- sty-149 — la règle d'acceptation de la méthode
- `agf-studio-back:container/build-image.sh`, `agf-studio-back:container/auxiliary/build-image.sh` — la construction des deux images
- `agf-studio-back:container/Dockerfile`, `agf-studio-back:container/auxiliary/Dockerfile` — l'installation de la roue de la méthode
- `agf-studio-back:container/attest.py` — l'attestation du démarrage et le catalogue
- `agf-studio-back:ci/runtime-images`, `agf-studio-back:ci/runtime-completion`, `agf-studio-back:ci/runtime-recovery`, `agf-studio-back:ci/local-chat-test`, `agf-studio-back:ci/local-full-test` — les contrôles qui demandent Docker

## Décisions

- **d1** · 2026-11-12 · [déclaré] Les images de session entrent dans ce travail, comme dernier jalon avant la fusion du vault (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Include them as the last milestone before the vault merge »).
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation).
  - Décidé par : product owner d'agf-studio
- **d3** · 2026-11-12 · [hypothèse] Le vault dont les contrôles de bout en bout se servent est un vault de recette dont le manifeste annonce la 0.14.0 ; la migration du vault d'agf-studio vers la 0.14.0 n'est pas une story et n'est donc pas un `depends_on`. Le démarrage de l'image refuse tout manifeste d'une autre version que celle de l'image, `0.13.0` compris, comme adr-020 le dit (« annonce la version d'agf-method de l'image »). Le product owner est à confirmer.
  - Raison : Lecture la plus prudente d'adr-020, qui exige l'égalité des versions, et de la règle d'adr-031, qui accepte une plage pour la lecture seulement.
  - Décidé par : coordination
- **d4** · 2026-11-12 · [hypothèse] La méthode et ses dépendances (dont `pydantic`) s'installent depuis des roues copiées dans le contexte de construction de chaque image, sans index de paquets pour cette étape : la roue de la méthode est construite du commit épinglé, ses dépendances verrouillées sont produites par l'outillage de publication de la méthode. Le reste de chaque image se construit comme aujourd'hui (les deux Dockerfiles demandent déjà le réseau pour leurs paquets système, le CLI et Python), donc la mise à niveau n'ajoute aucun accès réseau. La story sty-159 produit ces roues ; sty-158 ne change que les noms, les épingles et les balises. Si les dépendances verrouillées ne se produisent pas sans le réseau, le développeur s'arrête et le rapporte. À confirmer par le product owner.
  - Raison : La construction sans réseau de toute l'image ne peut pas réussir : les Dockerfiles demandent déjà le réseau et aucune story ne le change (revue de 085cec7).
  - Remplace : sty-159#d2
  - Décidé par : coordination
_1 décision remplacée, voir l'historique._

- **d5** · 2026-11-12 · Verdict global : bon — relecture indépendante R08 du 2026-11-12 de sty-159, à contexte neuf et en lecture seule, premier tour à 085cec7 (« fix first »), second tour à d0f3992 : aucun constat critique ni élevé ne reste ; les six lignes de revue du passage à ready tiennent. Verdict du reviewer, consigné par l'exécution headless depuis la revue R08 ; le niveau « bon » est celui que findings.md donne à « aucun constat critique ou élevé, constats mineurs acceptés ».
  - Raison : Revue R08 : aucun constat de gravité critique ni élevée (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d6** · 2026-11-12 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d7** · 2026-11-12 · Preuve de sty-159 : fusion back `1b9fb85` (« Merge build/sty-159-images: session images built on method 0.14.0 ») sur `main` d'agf-studio-back, commits `35c109b`, `6228f22`, `5231c00` et `6e04883` ; correctif d'empaquetage dont le contrôle de reprise avait besoin : fusion `7c19c30` (« Merge fix/auxiliary-runtime-package: the auxiliary image starts its service »), commit `6981867` (sty-159) ; changement ultérieur des scripts de contrôle : fusion `79dcba6`, commit `5180453` (les scripts de contrôle retirent leur conteneur MongoDB avec ses volumes). Critères c1 à c4, par référence au rapport de construction 12-back-images (section « Criteria and their proofs » et table des preuves) et à la revue R12, qui a reconstruit les deux images depuis les scripts de la branche : sty-159#c1, c2, c3 et c4 tiennent. Pour c1, les deux images ont été reconstruites par les scripts du dépôt le 2026-11-12 depuis `main` `79dcba6` : session `agf-studio-session:cli1.0.102-method0.14.0-continuity1`, id `5907da9a3de4` ; auxiliaire `agf-studio-auxiliary:conversation099`, id `10a953dcdc15` ; `agf-method --version` affiche `0.14.0` dans les deux. Contrôles exécutés par la coordination le 2026-11-12 sur `main` `79dcba6` : `ci/runtime-images` sur ce Mac (Docker Desktop), code 0, « Ran 12 tests … OK » ; `ci/runtime-completion` sur ce Mac, code 0, « Tests run: 120, Failures: 0, Errors: 0, Skipped: 0 » ; `ci/runtime-recovery` sur un hôte Docker Linux (un conteneur `docker:dind` sur ce Mac, le contrôle non modifié), code 0, « Tests run: 147, Failures: 0, Errors: 0, Skipped: 0 », `RetainedRelaunchLiveTest` : 2 tests, sans erreur ; les trois contrôles sans moteur Docker joignable, sur ce Mac, se terminent chacun avec le code 2, jamais 0 ; `ci/local-chat-test` sur ce Mac, code 0, « local-chat launcher offline regression passed. » ; `ci/local-full-test` sur ce Mac, code 0, « Ran 21 tests … OK » ; les tests marqués `testcontainers` ont tous tourné au vert dans l'un de : `ci/runtime-completion` (120), `ci/mongo` (code 0, 55 tests), `ci/runtime-mongo` (code 0, 38 tests), `ci/runtime-recovery` sur l'hôte Linux (147), et une exécution des cinq classes marquées qu'aucun script de contrôle ne sélectionne (`RuntimeApprovalTest` 17, `RuntimeResolutionTest` 16, `TurnLeaseRenewalTest` 5, `RuntimeRecordsCleanupTest` 2, `RuntimeSignedReadTest` 1 : 41 tests, code 0) ; `ci/unit`, code 0, « Tests run: 1980, Failures: 0, Errors: 0, Skipped: 24 ». Limite dite sans détour pour sty-159#c5 : `ci/runtime-recovery` passe sur un hôte Docker Linux et ne passe pas sur le Docker Desktop de ce Mac (code 1, « Tests run: 147, Failures: 0, Errors: 1 ») ; l'erreur est celle de `RetainedRelaunchLiveTest`, qui joint l'auxiliaire par l'adresse IP de son conteneur depuis l'hôte, ce que Docker Desktop sous macOS n'achemine pas (revues R18 et 07f). Le product owner a accepté le 2026-11-12 de clore sur cette preuve : à la question de la coordination « If my run is green too, `sty-159` can be closed in the vault on that evidence. Do you want me to close it then, along with recording your confirmation of the six defaults? », il a répondu « Yes if your run is green » ; l'exécution sur l'hôte Linux est verte. Non exécutés par personne : un vrai tour d'agent, une vraie étape GitLab, l'exécution de continuité payante (elles demandent des identifiants) ; le contrôle à blanc de `ci/runtime-continuity-native` est rouge sur `main` pour une cause non diagnostiquée, et aucun critère de sty-159 ne le nomme.
  - Raison : Les critères c1 à c4 sont montrés par le constructeur et par la revue R12 ; c5 et c6 par les contrôles exécutés par la coordination le 2026-11-12 sur main 79dcba6, avec la limite de c5 dite et l'accord du product owner.
  - Décidé par : exécution headless
- **d8** · 2026-11-12 · Verdict global : bon — relectures indépendantes, à contexte neuf, consignées ici comme celles des reviewers par l'exécution headless. R12, en lecture seule, sur la branche `build/sty-159-images` à `6e04883` : « merge », aucun P0 ni P1 ; il a reconstruit les deux images depuis les scripts de la branche et lancé `ci/runtime-images` (12 tests) et `ci/runtime-completion`, verts ; il a trouvé `ci/runtime-recovery` rouge sur la branche comme sur `main`. R18, sur le correctif d'empaquetage de l'image auxiliaire (fusion `7c19c30`, commit `6981867`) : « merge ». Les revues disent « merge » et ne nomment pas de niveau ; « bon » est le niveau que findings.md donne à l'absence de constat critique ou élevé, retenu par l'exécution headless.
  - Raison : Revues R12 et R18 : « merge », aucun P0 ni P1 pour R12 (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d9** · 2026-11-12 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d10** · 2026-11-12 · Confirmation de sty-159#d4 par le product owner, le 2026-11-12 : la coordination lui a listé six choix pris en son nom pendant la montée de méthode, dont « the images install the method from wheels in the build context » ; il a répondu « 6. ok for all ». sty-159#d4 (la méthode et ses dépendances s'installent depuis des roues du contexte de construction) est donc confirmée par lui ; l'étiquette [hypothèse] de d4 n'est pas modifiée.
  - Raison : Réponse du product owner en session le 2026-11-12 : « 6. ok for all », rapportée par la coordination.
  - Décidé par : product owner d'agf-studio
- **d11** · 2026-11-12 · Précision sur sty-159#d7 pour sty-159#c6 : `ci/local-chat-test` et `ci/local-full-test` sont des régressions hors ligne du lanceur (la sortie de la première le dit : « local-chat launcher offline regression passed. »). Aucun vrai tour d'agent, aucune vraie étape GitLab et aucune exécution de continuité payante n'a été faite, sur un vault de recette en 0.14.0 ou ailleurs, parce qu'ils demandent des identifiants ; les contrôles du critère se sont chacun terminés avec le code 0, comme la coordination les rapporte.
  - Raison : La preuve sty-159#d7 ne disait pas ce que ces deux contrôles ne montrent pas.
  - Décidé par : coordination
