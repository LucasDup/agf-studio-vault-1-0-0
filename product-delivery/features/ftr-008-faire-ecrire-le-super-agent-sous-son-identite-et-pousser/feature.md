---
id: ftr-008
type: feature
title: "Faire écrire le super agent sous son identité et pousser le vault au « OK », connexion allumée"
status: validated
template_version: 5
kpis: []
depends_on: [ftr-002, ftr-007]
---

# ftr-008 · Faire écrire le super agent sous son identité et pousser le vault au « OK », connexion allumée

## Pourquoi

Le product owner d'agf-studio veut que, sur le poste et la connexion allumée, les conversations tournent avec le jeton GitHub collé et que « OK » pousse le vault dans GitLab avec le jeton du vault (`prd#d41`, `adr-025`) `[déclaré]`.
Les product owners et les business analysts de l'équipe d'agf-studio sont concernés : avec `ftr-002` seule, le super agent signe ses commits de l'identité git du poste et la fusion reste dans le clone, sans push (`adr-025`, connexion éteinte).
La feature vient après `ftr-002`, qui livre les conversations, et `ftr-007`, qui livre la connexion et les jetons GitLab ; elle a été séparée de `ftr-007` pour que la factory découpe celle-ci sans attendre `ftr-002`.

## Résultat attendu

Dans l'espace démo, un membre connecté fait écrire le super agent, qui signe de son identité, et son « OK » pousse le vault dans GitLab, ou dit pourquoi il ne l'a pas fait, sans jamais laisser le clone diverger.

Aucun KPI : la feature prépare la tranche partagée sans déplacer elle-même `kpi-001` `[hypothèse]`.

## Périmètre

**Dans le périmètre**

- La conversation qui tourne avec le jeton de la session de son utilisateur, et le refus de Copilot dit avec sa cause (`cap-super-agent`, `req-059`).
- Les commits signés de l'identité GitHub de l'utilisateur, et le contrôle des secrets avant chaque commit (`req-059`).
- « OK » qui relit la branche distante, fusionne et pousse la branche principale, et ses échecs : relecture impossible, push refusé ou sans réponse, jeton du vault inutilisable, compte retiré de la liste (`req-059`).
- La fermeture d'une session pendant un tour, et la reprise avec le jeton de la nouvelle session (`req-059`).
- Connexion éteinte, le push au « OK » avec le jeton du vault donné par la configuration du poste, la lecture des trois variables de jetons et leur contrôle au démarrage (`req-059#ac12`, `adr-025`).

**Hors périmètre**

- La connexion, l'espace démo et la saisie des jetons GitLab : `ftr-007`.
- La conversation avec la connexion éteinte sans jeton du vault : `ftr-002`, qui fusionne sans push.
- Le push de la branche de conversation à chaque tour, que `adr-024` fait sur le serveur : sur le poste, seule la branche principale est poussée, au « OK ».

**Contraintes**

- Le jeton GitHub passe au conteneur de session par son entrée standard, jamais par sa configuration ; un conteneur ne porte que le jeton de la session qui l'a lancé (`adr-005`, `adr-024`, `req-032`).
- Le push suit `adr-025` : relecture de la branche distante, fusion selon `adr-024`, fusion dite faite seulement après le push.

## Évolutions d'interface

Aucune. Les issues de « OK » passent par les contrats `conversation-review` et `conversation-stream` de `ftr-002` ; un champ ou un code d'erreur qui leur manquerait est écrit par l'Architect au découpage `[hypothèse]`.

## Terminé quand

1. Dans l'espace démo, une conversation de « dev-a » tourne avec le jeton de sa session et aucun autre, ses commits ont pour auteur son nom ou son login avec son adresse noreply, et un jeton refusé par Copilot est dit avec sa cause (`req-059#ac1`, `req-059#ac2`, `req-059#ac6`).
2. « OK » relit la branche distante, fusionne et pousse la branche principale, et la fusion n'est dite faite qu'après le push ; un push sans réponse est tranché en relisant la branche distante (`req-059#ac3`, `req-059#ac9`).
3. Une relecture impossible, un push refusé, un jeton du vault absent, expiré ou à saisir de nouveau, et un compte retiré de la liste ne laissent aucune fusion dans le clone, chacun avec son message, les changements restant à relire (`req-059#ac4`, `req-059#ac5`, `req-059#ac8`, `req-059#ac10`).
4. Un secret dans les changements empêche le commit sans être montré, et une session fermée pendant un tour l'interrompt sans commit partiel, la reprise tournant avec le jeton de la nouvelle session (`req-059#ac7`, `req-059#ac11`).
5. Connexion éteinte, avec les trois variables de jetons données, le back end démarre après les avoir fait accepter par GitLab, refuse de démarrer en nommant la variable d'un jeton refusé, et « OK » pousse la branche principale comme connexion allumée ; un jeton du vault devenu inutilisable refuse « OK » (`req-059#ac12`, `adr-025`).

## Hypothèses

- Sur le poste, seule la branche principale est poussée, au « OK » [hypothèse].

## Décisions

- **d1** · 2026-10-22 · La feature porte req-059, séparé de ftr-007 ; ses revues sont celles de ftr-007 : la porte des adr-005 et adr-025 et la revue cas limites de req-059, en contexte neuf, consignées en ftr-007#d6, toutes les corrections faites. Revue d'architecture : conforme à adr-025 et adr-005 ; aucune évolution de contrat propre, les issues de « OK » passent par conversation-review et conversation-stream de ftr-002.
  - Raison : Choix du product owner le 2026-10-22 (ftr-007#d7) ; req-059 n'a pas changé depuis sa revue.
  - Décidé par : Architect (agf-architecture, séance du product owner d'agf-studio)
- **d2** · 2026-10-22 · Passage au statut validated confirmé : 3 à 6 contrôles « terminé quand » sont écrits, chacun observable sans ouvrir une story. ; Le périmètre a au moins une entrée sous « hors périmètre ». ; La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions ; l'architecte l'a aussi relue si elle touche l'architecture. ; Aucune question ouverte ne bloque le découpage en stories.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d3** · 2026-10-22 · req-059 gagne ac12 : connexion éteinte, avec un jeton du vault configuré sur le poste, « OK » pousse comme connexion allumée (adr-025, prd#d44).
  - Raison : Réponse du product owner le 2026-10-22.
  - Décidé par : product owner d'agf-studio
_2 décisions remplacées, voir l'historique._

- **d6** · 2026-11-03 · Verdict global : passable — lecture indépendante du découpage de ftr-008 (sty-108 à sty-116), faite sur les fichiers seuls, avec le code de agf-studio-back et agf-studio-front relu pour vérifier les lacunes annoncées. Dimensions : couverture solide (12 critères de req-059 cités, `transition set ftr-008 ready --check-only` ne signale aucun écart de couverture) ; tranches correcte ; prérequis mince ; vérification correcte ; périmètre correcte. Les lacunes de code annoncées sont exactes (port Vaults de LoginRuntimeAccess sans implémentation, principal = login alors que GitHubIdentity porte le nom, ErrorCode fermé, secret-detected rangé sous review-outdated, resumptions contractée et non écrite, RuntimeRecords.requireSession lié au hachage de la session, aucun adaptateur d'environnement des trois variables, LocalEvolutionGit sur AGF_STUDIO_GIT_TOKEN). `agf-method tickets status` : aucun problème, graphe acyclique ; `agf-method check` : 0 erreur. Constats élevés : (1) sty-109, balle traçante, ne porte aucun critère ni description pour le fournisseur de production du port Vaults (openPayload : remote, version de la méthode, identité, dépôts de code ; artifactPath ; credentials), cité seulement en Références, alors que sans lui le runtime connecté ne démarre pas ; sty-108 ne livre que la lecture des jetons. Correction : nommer ce fournisseur dans la description et un critère de sty-109, ou le couper en enabler, et poser à l'Architect la question de qui écrit artifactPath. (2) ftr-008#q3 (contrat) est sur la feature, non bloquante, alors que sty-110, sty-112 et sty-113 ne peuvent pas être terminées sans sa réponse : l'Accept les passerait ready avec un contrat non décidé, et un tableau « Évolutions d'interface » rempli après coup obligerait à recouper. Correction : une question bloquante, responsable Architect, sur chacune des trois stories qui renvoie à ftr-008#q3, ou l'écriture du contrat par l'Architect avant l'Accept. (3) sty-112#c3 (« OK » repart avec le jeton remplacé) recoupe sty-104#c2 (rotation sûre d'un jeton GitLab changé, détecté par empreinte) de ftr-015, et sty-112 ne dépend pas de sty-104 mais de sty-103. Correction : ajouter sty-104 aux prérequis de sty-112, redire sty-112#c3 comme la détection par la saisie seule, et rendre sty-112#q1 bloquante. Constats moyens : sty-114 ne dit dans aucun critère local que le CLI relancé reçoit le jeton de la nouvelle session ni que l'ancien n'est plus dans aucun conteneur (ac7 est cité en entier, mais c1 à c3 ne le vérifient pas), et aucun critère de sty-104 ne livre la route resumptions, donc sty-114#q1 est bien bloquante et doit se résoudre en ajoutant la route à sty-104 ou en coupant une story ; sty-115 et sty-116 ne disent pas quel interrupteur active le démarrage connexion éteinte (tranche d'intégration ou activation de sty-106) ; sty-110 et sty-113, en parallèle, modifient les mêmes zones (ErrorCode, RuntimeConversations.failed, le rendu du front). Constats faibles : sty-108#c5 (clone de lecture) dépasse ce dont la balle traçante a besoin et irait mieux avec sty-111 ; sty-116#c1 (refus d'ouverture sans identité git) crée un comportement sans source, à étiqueter [hypothèse] ; sty-115#c1 fait rendre le jeton GitHub par un port nommé GitLab ; sty-109 n'a pas de story front, la démonstration par le navigateur attendant sty-105. Citer ac3 sans son titre dans sty-111 est acceptable : la règle 3 demande le titre, mais `agf-method check` ne compare pas une citation sans titre et le titre « « OK » pousse la branche principale » avec ses guillemets imbriqués produit un faux `criterion-text-changed` (essai fait sur une copie) ; de nombreuses stories livrées citent sans titre ; à dire dans sty-111 et à signaler comme friction de la méthode. Les sept questions ouvertes sont posées avec un responsable, dont deux bloquantes justifiées (sty-114#q1, sty-116#q1).
  - Raison : Lecture indépendante demandée en validate par l'orchestrateur (agf-breakdown, règle « Une exécution qui vérifie les fichiers d'une autre », headless.md) ; le rôle reviewer est celui que la requête nomme dans un vault factory. Aucun fichier de ticket n'est modifié : les corrections sont à faire par l'auteur du découpage.
  - Décidé par : reviewer
- **d7** · 2026-11-03 · Corrections du découpage après la lecture indépendante ftr-008#d6 (verdict passable) : sty-109 porte maintenant le fournisseur de production du port Vaults (description et sty-109#c3, question bloquante sty-109#q1 sur artifactPath) ; sty-110, sty-112 et sty-113 portent chacune une question bloquante sur le contrat attendu de ftr-008#q3 ; sty-112 dépend aussi de sty-104, son critère c3 se limite à la détection d'un jeton remplacé à l'entrée de « OK » et sa question sur la relance de l'auxiliaire est bloquante (sty-112#q4) ; sty-114 gagne les critères c4 et c5 (jeton de la nouvelle session au CLI relancé, ancien jeton absent) ; sty-113 dépend de sty-110 pour ne pas toucher en parallèle les mêmes zones ; sty-115 et sty-116 disent qu'elles s'exécutent dans l'intégration explicite du runtime, l'activation restant celle de sty-106 [hypothèse] ; le critère du clone de lecture passe de sty-108 à sty-111 ; sty-115 ne lit plus COPILOT_GITHUB_TOKEN par le port GitLab ; sty-109 n'a pas de story de front, le parcours dans le navigateur attendant sty-105 [hypothèse]. Le reste du découpage de ftr-008#d5 ne change pas.
  - Raison : Corrections demandées par la lecture indépendante ftr-008#d6, appliquées par l'auteur du découpage ; les constats élevés 1 à 3 et moyens 4 à 6 sont traités, les constats faibles aussi.
  - Remplace : ftr-008#d5
  - Décidé par : exécution headless
- **d8** · 2026-11-03 · Verdict global : bon — seconde lecture indépendante du découpage de ftr-008 après les corrections de la ftr-008#d7 (commit 4f415dd), qui lève les trois constats élevés de ftr-008#d6. Vérifié sur les fichiers : sty-109 porte le fournisseur de production du port Vaults (description, sty-109#c3, question bloquante sty-109#q1 sur artifactPath) ; sty-110#q1, sty-112#q3 et sty-113#q1 sont bloquantes, responsable Architect, et renvoient à ftr-008#q3, donc l'Accept ne les passe pas ready ; sty-112 dépend de sty-104 et son critère c3 se limite à la détection à l'entrée de « OK », avec la question bloquante sty-112#q4 ; sty-114 gagne c4 et c5 ; sty-115 et sty-116 disent qu'elles s'exécutent dans l'intégration explicite (`agf-studio.runtime-slice.enabled`), l'activation restant celle de sty-106 [hypothèse] ; le clone de lecture passe de sty-108 à sty-111, qui dépend de sty-108 ; l'explication de la citation d'ac3 sans titre est dans sty-111. `agf-method tickets status` : aucun problème, graphe acyclique ; `agf-method check` : 0 erreur ; la couverture reste complète. Reste, en moyen : sty-109 est maintenant la plus lourde des tranches (fournisseur, remise des jetons, identité, isolation) et sa question bloquante sty-109#q1 retient la balle traçante, donc toute la feature, jusqu'à la réponse de l'Architect ; envisager de couper le fournisseur en enabler si une session ne finit pas la tranche. En faible : la raison de l'abandon de sty-112#q1 (historique) cite sty-112#q3 au lieu de sty-112#q4 ; sty-115#c3 parle encore d'un jeton GitHub absent alors que le port ne rend plus que des jetons GitLab ; sty-113 dépend de sty-110 pour l'ordre des modifications plus que pour un résultat.
  - Raison : Relecture demandée par l'orchestrateur après les corrections de l'auteur (agf-breakdown, validate) ; le rôle reviewer est celui que la requête nomme dans un vault factory. Aucun ticket n'est modifié.
  - Décidé par : reviewer

## Questions ouvertes

- **q2** · 2026-11-03 · open · Le texte de la feature et d'adr-025 dit que ftr-002 fusionne dans le clone sans push, mais le code du workflow local le contredit : agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/evolution/LocalEvolutionGit.java pousse la branche principale vers un remote http(s) avec AGF_STUDIO_GIT_TOKEN et refuse sans lui (credentials-required), alors qu'adr-025 fixe AGF_STUDIO_GITLAB_VAULT_TOKEN, lu par un seul port, et interdit tout repli sur les credentials git du poste. Que devient ce workflow local et sa variable quand le profil complet est activé : retiré avec sty-106, ou gardé tel quel pour le profil éphémère ? Les stories de cette feature livrent le « OK » du runtime d'adr-024 et ne touchent pas à ce workflow [hypothèse].
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
- **q3** · 2026-11-03 · open · Le contrat conversations-v2 et le flux d'événements ne portent pas de quoi dire quatre refus de req-059 : (1) un code d'erreur « Copilot refuse le jeton » avec la cause donnée par Copilot, masquée (ErrorCode du flux est une énumération fermée : org-policy, model-refused, cli-missing, session-failed, agent-failed) ; (2) la raison donnée par GitLab pour un push refusé ou une branche distante illisible, l'Operation n'ayant que la cause push-rejected et aucun champ de raison ; (3) un signal distinct pour un jeton du vault absent, expiré ou à saisir de nouveau, la cause secret-unavailable étant générique ; (4) un secret trouvé à la fin du tour, aujourd'hui rendu comme review-outdated. Quels champs et quels codes l'Architect ajoute-t-il, et la feature doit-elle alors lister ces évolutions dans « Évolutions d'interface » (aujourd'hui « Aucune. »), avec leurs stories d'interface ? Les stories sty-110, sty-112 et sty-113 en dépendent [hypothèse]. Cette question reprend ftr-008#q1, abandonnée parce que bloquante.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
