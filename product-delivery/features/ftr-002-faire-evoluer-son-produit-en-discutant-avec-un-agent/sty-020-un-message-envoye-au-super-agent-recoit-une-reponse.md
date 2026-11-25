---
id: sty-020
type: story
title: "Un message envoyé au super agent reçoit une réponse d'un Copilot CLI lancé dans un conteneur de session"
status: done
template_version: 4
requirements: [req-029, req-056]
depends_on: [sty-017, sty-018]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-020 · Un message envoyé au super agent reçoit une réponse d'un Copilot CLI lancé dans un conteneur de session

## Description

Un product owner ou un business analyst ouvre une conversation, envoie un message et voit la réponse du super agent arriver au fil de l'eau ; c'est la tranche traceur, qui traverse l'écran de conversation, l'API, le flux et le conteneur de session piloté par le Copilot SDK, vers `req-029` et `req-056`.

## Critères d'acceptation

- `req-029#ac2` — un message simple reçoit une réponse ; l'écran peut rester minimal, la mise en page à côté de l'artefact est livrée par sty-027
- `req-056` — les points (1), (2) et (4) du seuil ; le point (3), l'écriture par un skill, est livré par sty-022, et l'échec d'ouverture de session par sty-021

1. **Chaque session d'une conversation a son propre conteneur, avec le seul worktree de cette conversation** (`sty-020#c1`)
   **Étant donné** deux conversations de l'espace dont un tour tourne dans chacune
   **Quand** les deux sessions tournent
   **Alors** chaque session est un Copilot CLI dans un conteneur distinct
   **Et** chaque conteneur ne monte que le worktree de sa conversation
2. **Le conteneur ne reçoit aucun secret du back end** (`sty-020#c2`)
   **Étant donné** une session ouverte
   **Quand** l'environnement du conteneur est lu
   **Alors** il ne contient ni la clé de chiffrement du back end ni un jeton GitLab
3. **La session démarre sur le super agent du vault** (`sty-020#c3`)
   **Étant donné** un vault de test qui contient les agents et les skills d'agf-method
   **Quand** une conversation s'ouvre
   **Alors** la session est ouverte avec le seul agent super agent, sans sélecteur d'agent dans l'écran
4. **La réponse s'affiche au fil de l'eau** (`sty-020#c4`)
   **Étant donné** une conversation ouverte
   **Quand** le super agent répond
   **Alors** les fragments de la réponse apparaissent dans la conversation avant la fin de la réponse

## Limites

La story est restreinte à c1 à c4 : les anciens c5 à c9 (preuves avec le vrai CLI, le vrai SDK et l'entrypoint) sont dans sty-086, la démonstration réelle. La question q2 est en partie périmée (la route de relecture existe). Le prototype e76f2c4 est une base de réutilisation, pas une intégration acceptée. Les fixtures déterministes doivent exercer la frontière du SDK réel ; un aller-retour auprès du fournisseur authentique est une preuve séparée. Le transport /agent-script de l’ancien harnais reste non confirmé et ne justifie aucun adaptateur factice en production. Les observations historiques de q2 sont conservées, mais son hypothèse de transport ne prescrit pas une nouvelle route de production.

- À ne pas modifier : les fichiers du vault, que le code d'agf-studio n'écrit jamais.

## Références

- adr-024 — un conteneur par session d'agent (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- adr-021 — la réponse arrive en flux
- adr-020 — la session démarre sur le super agent
- adr-025 — le profil local, connexion éteinte : le jeton Copilot passe par l'entrée standard du conteneur, le diff est contrôlé contre les secrets (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- contrat conversations (`conversations.yaml`) — création d'une conversation et envoi d'un message
- contrat conversation-stream (`conversations.yaml`) — flux des événements
- `sc-010`
- spk-001 — preuve historique partielle, sans transport AgentStub confirmé
- adr-020 — politique effective et runtime méthode 0.11 acceptés
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/agent/SessionConfigFactory.java — prototype e76f2c4 à réconcilier, pas preuve de configuration effective

## Décisions

- **d1** · 2026-10-21 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d3** · 2026-10-21 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d4** · 2026-10-21 · Each assumption is an open question offered to the user; no blocking question is open; every reference resolves.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d5** · 2026-10-23 · Verdict global : faible — revue de spécification de ftr-002 (ftr-002#d23) : aucun critère ne fait passer le jeton Copilot, lu dans COPILOT_GITHUB_TOKEN, au conteneur de session par son entrée standard, exigé avant la construction par ftr-002#d18 (critique) ; les conséquences de ftr-002#d17 manquent : setCliUrl vers un CLI serveur en conteneur, règle headless en instruction de session, contrôle du fichier écrit et de check.py (élevé) ; le partage des points de req-056 avec sty-022 ne suit pas la numérotation de ftr-002#d17 (moyen) ; adr-025 est cité d'avant le regroupement (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d6** · 2026-10-23 · [déclaré] Les critères sty-020#c5 à sty-020#c8 sont ajoutés, et adr-025 est cité en Références : sty-020#c5 fait passer le jeton Copilot au conteneur par son entrée standard (ftr-002#d18, adr-005, adr-025) ; sty-020#c6 exerce setCliUrl vers un CLI serveur en conteneur ; sty-020#c7 porte la règle headless en instruction de session ; sty-020#c8 contrôle le fichier écrit et check.py (ftr-002#d17). Réponse aux constats élevés de la revue de spécification ftr-002#d23.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d23) : le jeton Copilot n'a aucun critère qui le fait passer par l'entrée standard, et les conséquences de ftr-002#d17 manquent dans sty-020.
  - Décidé par : exécution headless
- **d7** · 2026-10-23 · Verdict global : bon — revue de spécification de ftr-002 (ftr-002#d25) : sty-020#c5 fait passer le jeton Copilot par l'entrée standard du conteneur (ftr-002#d18, adr-025) et sty-020#c6 à sty-020#c8 portent les conséquences de ftr-002#d17, constats critique et élevé de ftr-002#d23 corrigés ; le partage des points de req-056 avec sty-022 suit le seuil de req-056. Restent : la story grossit à huit critères, et sty-020#c8 exerce l'écriture d'un artefact par un skill, livrée par sty-022 qui dépend d'elle (moyen) ; adr-025 est encore cité à côté d'adr-025 (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d8** · 2026-10-23 · [déclaré] Le critère sty-020#c5 est scindé : il garde la part observable de l'extérieur (le CLI du conteneur s'authentifie, et le jeton n'apparaît ni dans l'environnement et les étiquettes de la configuration du conteneur, ni dans un montage du dossier de `gh`, ni dans le worktree), et le nouveau critère sty-020#c9 porte le mécanisme (le jeton arrive par l'entrée standard de l'entrypoint, qui ne l'exporte que dans le processus du CLI), prouvé au niveau du code de l'entrypoint et non par un essai d'acceptation. Sources inchangées : ftr-002#d18, adr-005, adr-025, sty-020#d6.
  - Raison : Le jugement d'essai a rendu sty-020#c5 to-clarify : « seule l'absence du jeton dans le worktree et le journal est démontrée ; le passage du jeton par l'entrée standard, son export limité au processus du CLI et son absence de la configuration du conteneur et du montage du dossier de gh ne se lisent que par le moteur de conteneurs ; faire trancher s'il faut scinder le critère (part observable testée, part moteur déclarée en boîte blanche) ou fournir un moyen d'observation, en conservant le scénario actuel ». La méthode n'a pas de marque de boîte blanche à poser dans une story : le jugement d'essai la déduit du critère, qui doit seulement porter un comportement à la fois.
  - Décidé par : analyst
- **d9** · 2026-10-23 · Verdict global : bon — revue de spécification de ftr-002 (sixième passe), après sty-020#d8 : sty-020#c5 garde la part observable (le CLI s'authentifie, le jeton absent de l'environnement et des étiquettes du conteneur, du montage du dossier de gh et du worktree) et sty-020#c9 porte le passage par l'entrée standard et l'export limité au processus du CLI (ftr-002#d18, adr-005, adr-025). Restent : la story porte neuf critères, et sty-020#c8 exerce l'écriture d'un artefact par un skill, livrée par sty-022 qui dépend d'elle (moyen) ; sty-020#c5 ne lit pas les arguments de la commande du conteneur, laissés à sty-020#c9, et adr-025 est encore cité à côté d'adr-025 (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d10** · 2026-10-23 · [déclaré] Le critère sty-020#c5 est reformulé : son titre et sa dernière ligne ne portent plus que le worktree et le journal, où le jeton n'apparaît pas une fois que le CLI répond ; la part que seul le moteur de conteneurs laisse lire (environnement, étiquettes, montage du dossier de gh) n'est plus dans ce critère et reste à scinder dans le vault.
  - Raison : Le jugement d'essai a rendu sty-020#c5 to-clarify : la déclaration ajoutée dans coverage/white-box.md n'est pas valable, elle ne parle pas du worktree que la pile montre et s'appuie sur le test d'un autre critère pour la réponse du CLI ; il faut retirer la déclaration, remettre sous la règle du critère le scénario qui montre la réponse du CLI à un message et l'absence du jeton dans le worktree et le journal, et scinder dans le vault la partie que seul le moteur de conteneurs laisse lire.
  - Décidé par : analyst
- **d11** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-002 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d12** · 2026-10-23 · Verdict global : bon — septième revue de spécification de ftr-002 (ftr-002#d32), après le passage des références à adr-024 et adr-025 : les références se résolvent sur des adr accepted ; sty-020 porte neuf critères et sty-020#c8 exerce l'écriture livrée par sty-022 (moyen, accepté par ftr-002#d30) ; la référence à adr-025 ne vaut pour l'entrée standard du jeton Copilot et le contrôle des secrets que par son renvoi à un ADR regroupé depuis (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d13** · 2026-10-29 · Suivi de revue 30 et d’adr-020 : c7 vérifie maintenant la politique effective (exécutables exacts, stdin littéral cité, outils natifs bornés, exclusion effective d’agf-git), c8 le CLI agf-method 0.11.0 installé et sa commande check. Les IDs c7/c8, les autres critères, le blocage q2, les verdicts et la trace existante sont conservés. Les fixtures à la frontière SDK et un véritable aller-retour fournisseur restent deux preuves distinctes ; aucun transport /agent-script de production n’est prescrit.
  - Raison : Reconciliation documentaire seulement. Le statut reste blocked ; aucune reprise d’implémentation, levée du blocage ou validation d’exécution. Le dimensionnement historique et le chevauchement d’écriture avec sty-022 ne sont pas réouverts dans ce correctif borné.
  - Décidé par : analyste, correction auteur de mission 36
- **d14** · 2026-11-01 · sty-020 est rouverte et restreinte à c1 à c4 le 2026-11-01 sur décision du product owner (rapport 50) : c1 est reformulé (chaque session d'une conversation a son propre conteneur avec le seul worktree de sa conversation : le code ouvre un conteneur par tour, la vie du conteneur sur toute la conversation relève de la tranche plateforme, adr-024 et adr-025) ; c2, c3 et c4 sont inchangés et prouvés (DockerContainerEngineTest, SessionConfigFactoryTest, RuntimeSdkBoundaryTest). Les anciens c5 à c9, qui demandent la preuve avec le vrai CLI, le vrai SDK, la politique effective et l'entrypoint, sont déplacés dans sty-086, la démonstration réelle (sty-020#c5 devient sty-086#c1, c6 devient c2, c7 devient c3, c8 devient c4, c9 devient c5). Le contrôle du fichier écrit à chaque réponse (ancien c8) relève de la tranche plateforme ; en local il se fait à la fin de workflow. Écart à signaler à l'architecte : le conteneur par tour s'écarte d'adr-024 telle qu'écrite et ARCHITECTURE.md ne le liste pas dans Écarts [hypothèse].
  - Raison : Le code prouve c1 à c4 ; c5 à c9 ne se prouvent que sur un poste avec Docker, l'image de session et un jeton Copilot.
  - Décidé par : analyst
- **d15** · 2026-11-01 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (mandat du product owner, story restreinte à c1 à c4)
  - Décidé par : analyst (mandat du product owner, story restreinte à c1 à c4)
- **d16** · 2026-11-01 · Preuves et exceptions pour le passage à done (c1 à c4 reformulés ou conservés). [observé] c1 : DockerContainerEngineTest#should_run_one_container_per_conversation_mounting_only_its_own_worktree ; c2 : deux tests d'argv de ProcessStarter (la commande de lancement ne passe ni la clé de chiffrement ni un jeton GitLab) ; c3 : SessionConfigFactoryTest#should_open_the_session_on_the_super_agent_alone et RuntimeSdkBoundaryTest ; c4 : le flux des fragments, RuntimeSdkBoundaryTest et l'adaptateur du SDK ; back main 35c10fd, 688 tests verts. Exceptions acceptées [déclaré] : la preuve de c2 porte sur la commande de lancement, pas sur l'environnement lu dans un conteneur en marche ; la réponse réelle du vrai CLI (req-029#ac2 en conditions réelles, req-056 point 1) et la preuve de bout en bout du conteneur par conversation sont celles de sty-086, la démonstration réelle, porte de recette de la tranche locale. Le contrôle du fichier écrit (ancien c8) relève de la tranche plateforme.
  - Raison : Enregistre les preuves et les exceptions demandées pour confirmer le passage à done.
  - Décidé par : analyst
- **d17** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (mandat du product owner, c1 à c4 et exceptions sty-020#d15)
  - Décidé par : analyst (mandat du product owner, c1 à c4 et exceptions sty-020#d15)

## Questions ouvertes

## Trace

- 2026-10-23 · sandbox-product-20261023t140533z-ftr-002-build-sty-020/build-13 · agf-studio-acceptance@4600795b42b9fc1affe3f73f34b7650f01ecd7a6, agf-studio-back@9e6c0517b3bd1178784bb05a3e72490fa497b89c, agf-studio-front@1a8ec490639117141b4ae1b9b691d41d2f70460e · build passed, unit passed, contract passed, accessibility passed, acceptance failed
