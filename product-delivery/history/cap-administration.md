# Historique : cap-administration

Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, corrigées ou jugées utiles à tous.
Ce fichier est écrit par les scripts, jamais à la main.

## Décisions

Origine : cap-administration · replaced · - · - · r1
- **d6** · 2026-10-20 · La progression de l'espace est simplifiée : la liste des types de la connaissance produit dans l'ordre de la méthode, fait ou à faire, qui affiche « Documentation complète » quand chaque type a un artefact ; elle guide et ne bloque rien, ni une conversation ni une feature ; l'état « en attente de nouvelles opportunités » et la question automatique du super agent sont retirés. Dans la tranche locale, l'espace est déclaré dans la configuration du poste, sans jeton ni connexion.
  - Raison : Revue du MVP par le coordinateur : la méthode dit de ne pas tout documenter avant de commencer et laisse une capability longtemps sans requirement (agf-method/help/progressive-documentation.md) ; le product owner d'agf-studio garde la progression parce que ses utilisateurs ont besoin d'être guidés, et accepte de la simplifier [déclaré] (2026-10-20) ; tranches : prd#d32.
  - Alternatives écartées : Retirer la progression : écarté par le product owner. Garder la question automatique à la fin : écartée, elle fait de la progression une porte.
  - Décidé par : product owner d'agf-studio
  - Remplacée par : cap-administration#d7

Origine : cap-administration · replaced · - · - · r1
- **d5** · 2026-10-20 · Le setup guidé de l'espace se fait en deux temps : le tech lead fait les connexions (jetons GitLab, repositories liés), puis le reste du setup est un travail collectif des membres de l'espace.
  - Raison : Précision du product owner d'agf-studio [déclaré] (2026-10-20) : « ce n'est pas qu'au TL de le faire, le TL doit setup les connexions puis c'est un travail collectif ». Complète cap-administration#d4 sans la remplacer.
  - Décidé par : product owner d'agf-studio
  - Remplacée par : cap-administration#d8

Origine : cap-administration · replaced · 2026-11-01 · product owner d'agf-studio · r1
- **d8** · 2026-10-22 · Tout membre de l'espace choisit les repositories de code liés et saisit, renouvelle ou supprime les jetons GitLab de l'espace, un seul droit au MVP (prd#d29) ; le setup guidé est un guide de premier usage propre à chaque membre, qui en fait les étapes dans l'ordre qu'il veut, connexions comprises (ftr-004#d15, ftr-004#d17, req-046). Les mentions du tech lead comme seul à choisir les repositories et à saisir les jetons GitLab, dans l'intention, les utilisateurs servis et la frontière, ne valent plus ; la capability étant active, son texte reste tel quel et cette décision porte le changement.
  - Raison : Choix du product owner d'agf-studio du 2026-10-22 [déclaré] : tout membre choisit les repositories et saisit les jetons GitLab (prd#d29) ; réponses ftr-004#d15 et ftr-004#d17.
  - Remplace : cap-administration#d5
  - Décidé par : business analyst (agf-capability, séance du product owner d'agf-studio)
  - Remplacée par : cap-administration#d9

## Questions ouvertes

Origine : cap-administration · dropped · - · - · r1
- **q1** · 2026-10-20 · dropped · À propos de req-009 : comment le profil actif est-il choisi ? Le code ne définit aucun profil Spring ni activation de profil (recherche sans résultat dans bmad-ihm:backend/src et bmad-ihm:docker-compose.yml) [observé] : « dev » et « test » sont les noms imposés par la demande, mais aucun déploiement ne les pose aujourd'hui. Le job e2e:playwright de la CI lance le back end sans profil et sans EVENT_LOG_WRITER_DB_PASSWORD (bmad-ihm:.gitlab-ci.yml) [observé] : il échouerait au démarrage avec ce requirement tant qu'il ne pose pas le profil « test ».
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question sur le profil de démarrage de l'ancienne direction (req-009, retiré par la réorientation en agf-studio, prd#d2) ; la capability est réécrite pour agf-studio.

Origine : cap-administration · dropped · - · - · r1
- **q2** · 2026-10-20 · dropped · À propos de req-009 : d'autres valeurs de développement par défaut doivent-elles aussi bloquer le démarrage ? Le mot de passe de la base principale a une valeur par défaut dans la configuration (bmad-ihm:backend/src/main/resources/application.yml, spring.datasource.password) [observé] ; seul le rôle d'écriture du journal est visé par la demande (opp-004).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question sur req-009, retiré par la réorientation en agf-studio (prd#d2) ; la capability est réécrite pour agf-studio.

Origine : cap-administration · dropped · - · - · r1
- **q3** · 2026-10-20 · dropped · À propos de req-010 : quelles lectures de contenu Git sont visées et avec quelles valeurs par défaut ? Le fetch JGit de la capture de snapshot n'a aucun délai d'attente explicite (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/git/GitContentFetcherAdapter.java) [observé] ; seul le client des API Git a un délai de 2 s en connexion et 5 s en lecture (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/git/GitClientConfig.java) [observé] ; le clone d'indexation n'a pas été lu et reste à confirmer. Le coupe-circuit existant (3 appels, 50 % d'échecs, 60 s d'ouverture) ne protège que les appels à l'annuaire (bmad-ihm:backend/src/main/resources/application.yml) [observé]. [hypothèse] ces valeurs servent de référence ; elles ne sont fixées par aucune source. L'architecture ne tranche pas la résilience des appels sortants hors annuaire : seule architecture#q10 touche l'exploitation.
  - Posée par : exécution headless
  - Responsable : architecte
  - Bloquante : non
  - Raison : Question sur req-010, retiré par la réorientation en agf-studio (prd#d2) ; la capability est réécrite pour agf-studio.

Origine : cap-administration · answered · - · - · r1
- **q4** · 2026-10-20 · answered · Qui configure les vaults que l'application ouvre, et comment un vault se désigne-t-il (chemin local, remote git) ? Le cadrage ne le dit pas ; le product owner est supposé [hypothèse] ; lié à prd#q9, qui demande quels vaults ouvrir en premier.
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : non
  - Réponse : cap-administration#d3
  - Texte de la réponse : La capability devient « Administration des espaces » : ouverture de l'espace d'un trigramme par son tech lead, choix des repositories de code liés (pas forcément tous), jetons GitLab de l'espace, et une configuration d'agf-method par espace, modifiable au départ par tout membre et modifiée par les agents et leurs skills.
