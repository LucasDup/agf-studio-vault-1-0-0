---
id: sty-020
type: story
title: "Un message envoyé au super agent reçoit une réponse d'un Copilot CLI lancé dans un conteneur de session"
status: blocked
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

1. **Chaque conversation a son propre conteneur, avec son seul worktree** (`sty-020#c1`)
   **Étant donné** deux conversations ouvertes dans l'espace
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
5. **Le jeton Copilot n'est lisible ni dans le worktree, ni dans le journal** (`sty-020#c5`)
   **Étant donné** une session ouverte à connexion éteinte, avec le jeton Copilot dans la variable `COPILOT_GITHUB_TOKEN` du back end
   **Quand** le conteneur de session se lance et que le CLI répond à un message
   **Alors** le CLI du conteneur s'authentifie auprès de Copilot
   **Et** le jeton n'apparaît ni dans le worktree ni dans le journal
6. **Le CLI en conteneur est piloté à distance par le SDK** (`sty-020#c6`)
   **Étant donné** un Copilot CLI lancé en serveur dans un conteneur de session
   **Quand** le back end le pilote par setCliUrl
   **Alors** le SDK Java envoie le message à ce CLI, et la réponse revient par le flux de la conversation
7. **La politique headless est effective dans la session** (`sty-020#c7`)
   **Étant donné** une session ouverte sur le super agent avec la configuration d’adr-079
   **Quand** les outils natifs et les commandes de la méthode sont demandés à la frontière SDK
   **Alors** les lectures natives restent dans le worktree ou les montages de code en lecture seule et les écritures natives dans le seul worktree
   **Et** seules les invocations des exécutables exacts agf-method ou uv épinglés sont permises, avec entrée standard littérale citée autorisée
   **Et** préfixes trompeurs, commandes composées, substitutions, shell imbriqué et redirections vers un fichier sont refusés avec une raison lisible, sans approbation interactive ni allow-all
   **Et** agf-git est désactivé dans la configuration effective, absent des skills chargeables et ses commandes de sauvegarde refusées ; une instruction de prompt seule ne suffit pas
8. **Le fichier écrit et la méthode installée sont contrôlés** (`sty-020#c8`)
   **Étant donné** une image contenant réellement agf-method 0.11.0 et les versions épinglées par adr-079, vérifiées au démarrage, puis un skill qui écrit un artefact dans la session
   **Quand** la réponse du super agent est terminée
   **Alors** le contenu du fichier écrit est lu et `agf-method check --paths` appliqué à ce fichier ne rend aucune erreur
   **Et** une version absente ou divergente refuse explicitement le démarrage, sans installation flottante
9. **L'entrypoint reçoit le jeton Copilot par l'entrée standard et ne l'exporte que dans le processus du CLI** (`sty-020#c9`)
   **Étant donné** l'entrypoint du conteneur de session, lancé avec le jeton Copilot écrit sur son entrée standard
   **Quand** l'entrypoint démarre le CLI
   **Alors** le jeton est lu depuis l'entrée standard, sans argument ni variable posée avant le lancement
   **Et** le jeton n'est exporté que dans l'environnement du processus du CLI, pas dans celui de l'entrypoint ni d'un autre processus du conteneur

## Limites

La story reste blocked par q2. Le prototype e76f2c4 est une base de réutilisation, pas une intégration acceptée. Les fixtures déterministes doivent exercer la frontière du SDK réel ; un aller-retour auprès du fournisseur authentique est une preuve séparée. Le transport /agent-script de l’ancien harnais reste non confirmé et ne justifie aucun adaptateur factice en production. Les observations historiques de q2 sont conservées, mais son hypothèse de transport ne prescrit pas une nouvelle route de production.

- À ne pas modifier : les fichiers du vault, que le code d'agf-studio n'écrit jamais.

## Références

- adr-083 — un conteneur par session d'agent (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- adr-055 — la réponse arrive en flux
- adr-056 — la session démarre sur le super agent
- adr-087 — le profil local, connexion éteinte : le jeton Copilot passe par l'entrée standard du conteneur, le diff est contrôlé contre les secrets (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- contrat conversations (`conversations.yaml`) — création d'une conversation et envoi d'un message
- contrat conversation-stream (`conversations.yaml`) — flux des événements
- `sc-010`
- spk-001 — preuve historique partielle, sans transport AgentStub confirmé
- adr-079 — politique effective et runtime méthode 0.11 acceptés
- agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/agent/SessionConfigFactory.java — prototype e76f2c4 à réconcilier, pas preuve de configuration effective

## Questions ouvertes

- **q2** · 2026-10-23 · open · return 1 to design ended blocked: l'étape tester est partielle : Seuls les deux scénarios fautifs de sty-020 étaient à réécrire: TC-sty-020-01 (@req-029-ac2) et TC-sty-020-04 (@sty-020-c3, écran). Les critères et les autres stories n'ont pas changé. `ci/dry-run` passe (283 scénarios). Rien n'a tourné sur la pile en marche. Les autres échecs viennent du back end (route review absente) ou de la pile (conteneur de session, worktrees); ils sont signalés plus bas, sans changement de scénario. | TC-sty-020-01 (@req-029-ac2): le scénario ouvre maintenant la zone de conversation de l'espace par `/vaults/<vault>/conversation` («la zone de conversation ouverte avant le premier message»), sans conversation créée à l'avance. Le script de l'agent est publié sous `/agent-script/[^/]+/0` (nouvelle méthode `AgentStub.publishForNextConversation`), puisque l'id de la conversation est inconnu avant l'envoi. Après l'envoi, le step adopte la conversation créée par l'écran. Le scénario n'a pas été exécuté sur la pile, pas plus que le chemin de script par motif. [À CONFIRMER] Ce chemin reste une hypothèse tant que le spike spk-001 n'a pas fixé l'interface entre la session et le modèle simulé. Le design doit confirmer que la session lit bien `/agent-script/{conversation}/{tour}`. | TC-sty-020-04 (@sty-020-c3, écran): l'assertion «aucun sélecteur d'agent» n'a pas changé. Le step d'ouverture n'adopte plus de conversation que si l'écran en a déjà créé une (`ConversationWorld.newestConversationIdOrNull`). Cette correction avait disparu du dépôt, je l'ai donc refaite. | `ConversationScreenSteps.userSends` gère maintenant la création paresseuse de la conversation pour tous les scénarios d'écran, pas seulement TC-sty-020-01. Il note le message envoyé (`recordSent`), ce que l'envoi par l'écran ne faisait pas jusque-là, et adopte la conversation créée. Le chemin existant, avec une conversation déjà ouverte, est inchangé. | Défaut du code, à renvoyer au builder sans toucher aux scénarios TC-sty-020-08 (@sty-020-c5) et TC-sty-020-11 (@sty-020-c8): `GET /api/v1/conversations/{id}/review` répond 404 alors que le contrat exige 200 avec une liste vide quand rien n'est écrit. Il en va de même pour le GET de la liste des conversations de l'espace. Rejouer en créant une conversation puis en appelant son /review. | DEVOPS: compose.yaml doit donner au back end un moteur docker utilisable pour lancer un conteneur de session par conversation (CLI docker et socket, ou équivalent). Il doit fournir ou construire l'image de session à partir de `container/Dockerfile` du back end et poser `AGF_STUDIO_SESSION_IMAGE` (et l'utilisateur de session si besoin). Sans cela, aucune session ne démarre et les scénarios TC-sty-020-02, 03, 05, 06, 07, 08, 09, 10 et 11 échouent. | DEVOPS: compose.yaml doit offrir une route réseau du conteneur de session vers WireMock, le modèle simulé et l'endpoint `/agent-script/...`. Le CLI doit pouvoir y appeler le modèle, et `AGF_WIREMOCK_URL` doit être joignable depuis la session comme depuis le test. | DEVOPS: le dossier des worktrees du back end (`/data/worktrees/<id>`, aujourd'hui un tmpfs interne au conteneur back) doit être partagé avec le test runner, au même chemin ou par un équivalent exposé par une variable `AGF_*`. TC-sty-020-07 lit les worktrees listés par `git worktree list` dans le vault partagé et ne peut pas lire ce chemin.
  - Posée par : exécution headless
  - Responsable : pilote métier
  - Bloquante : oui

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
- **d5** · 2026-10-23 · Verdict global : faible — revue de spécification de ftr-002 (ftr-002#d23) : aucun critère ne fait passer le jeton Copilot, lu dans COPILOT_GITHUB_TOKEN, au conteneur de session par son entrée standard, exigé avant la construction par ftr-002#d18 (critique) ; les conséquences de ftr-002#d17 manquent : setCliUrl vers un CLI serveur en conteneur, règle headless en instruction de session, contrôle du fichier écrit et de check.py (élevé) ; le partage des points de req-056 avec sty-022 ne suit pas la numérotation de ftr-002#d17 (moyen) ; adr-053 est cité au lieu d'adr-065 (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d6** · 2026-10-23 · [déclaré] Les critères sty-020#c5 à sty-020#c8 sont ajoutés, et adr-065 est cité en Références : sty-020#c5 fait passer le jeton Copilot au conteneur par son entrée standard (ftr-002#d18, adr-064, adr-065) ; sty-020#c6 exerce setCliUrl vers un CLI serveur en conteneur ; sty-020#c7 porte la règle headless en instruction de session ; sty-020#c8 contrôle le fichier écrit et check.py (ftr-002#d17). Réponse aux constats élevés de la revue de spécification ftr-002#d23.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d23) : le jeton Copilot n'a aucun critère qui le fait passer par l'entrée standard, et les conséquences de ftr-002#d17 manquent dans sty-020.
  - Décidé par : exécution headless
- **d7** · 2026-10-23 · Verdict global : bon — revue de spécification de ftr-002 (ftr-002#d25) : sty-020#c5 fait passer le jeton Copilot par l'entrée standard du conteneur (ftr-002#d18, adr-065) et sty-020#c6 à sty-020#c8 portent les conséquences de ftr-002#d17, constats critique et élevé de ftr-002#d23 corrigés ; le partage des points de req-056 avec sty-022 suit le seuil de req-056. Restent : la story grossit à huit critères, et sty-020#c8 exerce l'écriture d'un artefact par un skill, livrée par sty-022 qui dépend d'elle (moyen) ; adr-053 est encore cité à côté d'adr-065 (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d8** · 2026-10-23 · [déclaré] Le critère sty-020#c5 est scindé : il garde la part observable de l'extérieur (le CLI du conteneur s'authentifie, et le jeton n'apparaît ni dans l'environnement et les étiquettes de la configuration du conteneur, ni dans un montage du dossier de `gh`, ni dans le worktree), et le nouveau critère sty-020#c9 porte le mécanisme (le jeton arrive par l'entrée standard de l'entrypoint, qui ne l'exporte que dans le processus du CLI), prouvé au niveau du code de l'entrypoint et non par un essai d'acceptation. Sources inchangées : ftr-002#d18, adr-064, adr-065, sty-020#d6.
  - Raison : Le jugement d'essai a rendu sty-020#c5 to-clarify : « seule l'absence du jeton dans le worktree et le journal est démontrée ; le passage du jeton par l'entrée standard, son export limité au processus du CLI et son absence de la configuration du conteneur et du montage du dossier de gh ne se lisent que par le moteur de conteneurs ; faire trancher s'il faut scinder le critère (part observable testée, part moteur déclarée en boîte blanche) ou fournir un moyen d'observation, en conservant le scénario actuel ». La méthode n'a pas de marque de boîte blanche à poser dans une story : le jugement d'essai la déduit du critère, qui doit seulement porter un comportement à la fois.
  - Décidé par : analyst
- **d9** · 2026-10-23 · Verdict global : bon — revue de spécification de ftr-002 (sixième passe), après sty-020#d8 : sty-020#c5 garde la part observable (le CLI s'authentifie, le jeton absent de l'environnement et des étiquettes du conteneur, du montage du dossier de gh et du worktree) et sty-020#c9 porte le passage par l'entrée standard et l'export limité au processus du CLI (ftr-002#d18, adr-064, adr-065). Restent : la story porte neuf critères, et sty-020#c8 exerce l'écriture d'un artefact par un skill, livrée par sty-022 qui dépend d'elle (moyen) ; sty-020#c5 ne lit pas les arguments de la commande du conteneur, laissés à sty-020#c9, et adr-053 est encore cité à côté d'adr-065 (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d10** · 2026-10-23 · [déclaré] Le critère sty-020#c5 est reformulé : son titre et sa dernière ligne ne portent plus que le worktree et le journal, où le jeton n'apparaît pas une fois que le CLI répond ; la part que seul le moteur de conteneurs laisse lire (environnement, étiquettes, montage du dossier de gh) n'est plus dans ce critère et reste à scinder dans le vault.
  - Raison : Le jugement d'essai a rendu sty-020#c5 to-clarify : la déclaration ajoutée dans coverage/white-box.md n'est pas valable, elle ne parle pas du worktree que la pile montre et s'appuie sur le test d'un autre critère pour la réponse du CLI ; il faut retirer la déclaration, remettre sous la règle du critère le scénario qui montre la réponse du CLI à un message et l'absence du jeton dans le worktree et le journal, et scinder dans le vault la partie que seul le moteur de conteneurs laisse lire.
  - Décidé par : analyst
- **d11** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-002 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d12** · 2026-10-23 · Verdict global : bon — septième revue de spécification de ftr-002 (ftr-002#d32), après le passage des références à adr-067 et adr-072 : les références se résolvent sur des adr accepted ; sty-020 porte neuf critères et sty-020#c8 exerce l'écriture livrée par sty-022 (moyen, accepté par ftr-002#d30) ; la référence à adr-072 ne vaut pour l'entrée standard du jeton Copilot et le contrôle des secrets que par « reprend adr-070 en entier » (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d13** · 2026-10-29 · Suivi de revue 30 et d’adr-079 : c7 vérifie maintenant la politique effective (exécutables exacts, stdin littéral cité, outils natifs bornés, exclusion effective d’agf-git), c8 le CLI agf-method 0.11.0 installé et sa commande check. Les IDs c7/c8, les autres critères, le blocage q2, les verdicts et la trace existante sont conservés. Les fixtures à la frontière SDK et un véritable aller-retour fournisseur restent deux preuves distinctes ; aucun transport /agent-script de production n’est prescrit.
  - Raison : Reconciliation documentaire seulement. Le statut reste blocked ; aucune reprise d’implémentation, levée du blocage ou validation d’exécution. Le dimensionnement historique et le chevauchement d’écriture avec sty-022 ne sont pas réouverts dans ce correctif borné.
  - Décidé par : analyste, correction auteur de mission 36

## Trace

- 2026-10-23 · sandbox-product-20261023t140533z-ftr-002-build-sty-020/build-13 · agf-studio-acceptance@4600795b42b9fc1affe3f73f34b7650f01ecd7a6, agf-studio-back@9e6c0517b3bd1178784bb05a3e72490fa497b89c, agf-studio-front@1a8ec490639117141b4ae1b9b691d41d2f70460e · build passed, unit passed, contract passed, accessibility passed, acceptance failed
