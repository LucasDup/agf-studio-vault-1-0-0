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
- **d5** · 2026-11-03 · Découpage formel créé : un enabler sty-108 (port des jetons GitLab, adapter du document espace) et huit stories de comportement sty-109 à sty-116, aucun spike, aucune story d'interface (« Évolutions d'interface » dit « Aucune. », sous réserve de ftr-008#q3). Tracer bullet : sty-109, la conversation d'un membre connecté qui tourne avec le jeton de sa session sous son identité GitHub (ac1, ac6) ; il dépend de sty-108 et des stories livrées sty-099 et sty-100. Ensuite en parallèle : sty-110 (refus Copilot, ac2), sty-113 (secret, ac11), sty-114 (session fermée et reprise, ac7, après sty-104 et sty-105), sty-115 (connexion éteinte : variables et contrôle au démarrage, ac12 en partie) et sty-111 (« OK » pousse, ac3, ac9). Puis sty-112 (les quatre refus de « OK », ac4, ac5, ac8, ac10, après sty-111 et sty-103) et enfin sty-116 (connexion éteinte : « OK » pousse sous l'identité du poste, ac12). Réutilisé de ftr-015 et ftr-007, non refait : le runtime à deux conteneurs, l'approbation exacte, la fin de conversation avec avance rapide gardée et preuve du remote, la fermeture d'une session et l'arrêt des écrivains, le détecteur de secrets de l'auxiliaire, la connexion et le document espace chiffré. Lacunes réelles relevées dans le code : aucune implémentation de production du port Vaults de l'accès connecté, donc le runtime v2 ne démarre pas connecté ; le nom du principal est le login et non le nom du compte ; aucun code d'erreur pour un jeton refusé par Copilot ; la cause push-rejected sans la raison de GitLab ; un secret rangé sous review-outdated ; la route de reprise du contrat v2 non écrite et la conversation liée à la session qui l'a ouverte ; aucun adaptateur d'environnement ni contrôle des jetons au démarrage connexion éteinte. Périmètre : rien n'entre ni ne sort ; le push de la branche de conversation à chaque tour reste hors périmètre. Rôles et repositories inférés du code lu, jamais le dépôt d'acceptation [hypothèse] ; le front n'a pas de story propre pour ac1 et ac6, la migration durable étant livrée par sty-105 [hypothèse]. Doutes consignés en questions ouvertes : ftr-008#q3 (contrat), ftr-008#q2 (workflow local et sa variable), sty-111#q1 (remote authentifié en CI), sty-112#q1 (relance de l'auxiliaire avec un jeton remplacé), sty-112#q2 (taille), sty-114#q1 (reprise) et sty-116#q1 (identité du poste). Toutes les stories restent draft : elles passent ready à l'acceptation de la feature. Lecteur indépendant en attente.
  - Raison : Reprise de ftr-008#d4 : la question de contrat ftr-008#q1, bloquante, est reposée non bloquante en ftr-008#q3 parce qu'une question bloquante sur une feature validated est une erreur de contrôle ; le reste du découpage ne change pas.
  - Remplace : ftr-008#d4
  - Décidé par : exécution headless
_1 décision remplacée, voir l'historique._

## Questions ouvertes

- **q2** · 2026-11-03 · open · Le texte de la feature et d'adr-025 dit que ftr-002 fusionne dans le clone sans push, mais le code du workflow local le contredit : agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/evolution/LocalEvolutionGit.java pousse la branche principale vers un remote http(s) avec AGF_STUDIO_GIT_TOKEN et refuse sans lui (credentials-required), alors qu'adr-025 fixe AGF_STUDIO_GITLAB_VAULT_TOKEN, lu par un seul port, et interdit tout repli sur les credentials git du poste. Que devient ce workflow local et sa variable quand le profil complet est activé : retiré avec sty-106, ou gardé tel quel pour le profil éphémère ? Les stories de cette feature livrent le « OK » du runtime d'adr-024 et ne touchent pas à ce workflow [hypothèse].
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
- **q3** · 2026-11-03 · open · Le contrat conversations-v2 et le flux d'événements ne portent pas de quoi dire quatre refus de req-059 : (1) un code d'erreur « Copilot refuse le jeton » avec la cause donnée par Copilot, masquée (ErrorCode du flux est une énumération fermée : org-policy, model-refused, cli-missing, session-failed, agent-failed) ; (2) la raison donnée par GitLab pour un push refusé ou une branche distante illisible, l'Operation n'ayant que la cause push-rejected et aucun champ de raison ; (3) un signal distinct pour un jeton du vault absent, expiré ou à saisir de nouveau, la cause secret-unavailable étant générique ; (4) un secret trouvé à la fin du tour, aujourd'hui rendu comme review-outdated. Quels champs et quels codes l'Architect ajoute-t-il, et la feature doit-elle alors lister ces évolutions dans « Évolutions d'interface » (aujourd'hui « Aucune. »), avec leurs stories d'interface ? Les stories sty-110, sty-112 et sty-113 en dépendent [hypothèse]. Cette question reprend ftr-008#q1, abandonnée parce que bloquante.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
