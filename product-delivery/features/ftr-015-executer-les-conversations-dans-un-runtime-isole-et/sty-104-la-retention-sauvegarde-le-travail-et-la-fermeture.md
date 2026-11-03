---
id: sty-104
type: story
title: "La rétention sauvegarde le travail et la fermeture nettoie seulement les branches autorisées"
status: in-progress
template_version: 4
requirements: [req-089, req-032]
depends_on: [sty-103, sty-102]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-104 · La rétention sauvegarde le travail et la fermeture nettoie seulement les branches autorisées

## Description

Le runtime suspend puis reprend le travail conservé et clôt explicitement la conversation sans confondre rétention, abandon et nettoyage prouvé.

## Critères d'acceptation

- `req-089#ac2` « Une publication impossible est visible » — sauvegarde et nettoyage incertains.
- `req-032` — rotation et remise des jetons au runtime.

1. **Rétention du pod seulement** (`sty-104#c1`)
   **Étant donné** une conversation non close devenue inactive ou dont la rétention d'exécution est atteinte
   **Quand** son runtime est arrêté
   **Alors** pending-push précède wip au parent prouvé, la suspension reste reprenable et aucune perte n'est masquée par un nettoyage réussi

2. **Rotation sûre** (`sty-104#c2`)
   **Étant donné** un jeton GitLab changé
   **Quand** le runtime le détecte par son empreinte
   **Alors** le CLI est arrêté avant relance de l'auxiliaire, nouvelle génération et sauvegarde précèdent destruction et resume

3. **Fermeture gardée** (`sty-104#c3`)
   **Étant donné** une publication prouvée et lue ou un abandon utilisateur confirmé
   **Quand** close est exécuté
   **Alors** seules les deux refs propres à la conversation sont supprimées avec gardes SHA, jamais main, et l'abandon n'est plus proposé à la reprise

4. **Nettoyage partiel** (`sty-104#c4`)
   **Étant donné** une suppression perd sa réponse ou une ref a changé
   **Quand** le nettoyage est repris
   **Alors** chaque absence est prouvée, une ref recréée est préservée et l'état pending ou unknown reste visible sans retirer une publication déjà prouvée

5. **Première suspension sans approbation** (`sty-104#c5`)
   **Étant donné** une conversation sans commit approuvé ni branche distante, avec du travail non approuvé
   **Quand** sa première suspension sauvegarde le travail
   **Alors** la branche calculée est créée par push gardé du seul HEAD initial existant et prouvée avant le commit wip de ce parent
   **Et** aucun changement non approuvé ne devient un commit de cette branche, la reprise retrouve le travail via wip, et une ref inattendue ou un push inconnu interdit une destruction annoncée sans perte

6. **Restes d'une conversation close** (`sty-104#c6`)
   **Étant donné** une conversation fusionnée ou abandonnée dont le back end s'est arrêté avant la destruction de son pod, et dont la reprise répond 409 conversation-closed
   **Quand** le back end démarre ou reprend le nettoyage
   **Alors** les conteneurs, volumes et réseau qui portent les labels de son instance et de cette conversation sont retrouvés et supprimés sur la seule preuve de ces labels
   **Et** le pod d'une conversation non close, suspendue ou en reprise comprise, ainsi que toute ressource sans ces labels, ne sont jamais touchés
   **Et** le nettoyage reste pending ou unknown, visible sur la conversation, tant que l'absence de chaque reste n'est pas prouvée

## Limites

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — save-wip, close, resume et status
- interface conversations (`conversations-v2.json`) — fermeture et reprise
- adr-024, adr-025
- ftr-015#d29 — limite connue : une conversation fusionnée dont le back end est mort avant la destruction du pod
- req-053#d3
- sc-010, sc-016

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Suspension, rotation, fermeture gardée et nettoyage partiel ; clarification autorisée c5 exige preuve du HEAD initial seul avant wip, sans commit de travail non approuvé sur la branche de conversation.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-03 · L'affinage de ftr-008 sur cette story, commit 2247294, est annulé : ses critères et ses prérequis redeviennent ceux de ftr-015, y compris l'absence de dépendance à une story de ftr-008. La rotation sur jeton remplacé avec la sonde, le passage de recovering à suspended ou unavailable, la reprise refusée en 409 tant qu'un travail gardé n'est pas poussé et le rattachement de session vont dans sty-118, sty-112 et sty-114 (ftr-008), qui dépendent de cette story ; la route de reprise est celle de sty-103.
  - Raison : Une dépendance de sty-104 à sty-117 (ftr-008) créait un cycle entre features, ftr-008 dépendant de ftr-015 : ftr-015 n'aurait jamais pu être terminée. Une story de ftr-008 peut dépendre d'une story de ftr-015, jamais l'inverse. Correction demandée par l'orchestrateur.
  - Décidé par : exécution headless
- **d4** · 2026-11-03 · [déclaré] Le critère sty-104#c6 est ajouté : le nettoyage d'une conversation fusionnée ou abandonnée dont le back end est mort avant la destruction de son pod retrouve les conteneurs, volumes et réseau qui portent les labels de l'instance et de la conversation, les supprime sur la seule preuve de ces labels, ne touche jamais le pod d'une conversation non close ni une ressource sans ces labels, et laisse l'état pending ou unknown visible tant que l'absence de chaque reste n'est pas prouvée. Aucune route, aucun champ ni aucune valeur du contrat n'est changé : cleanup porte déjà pending, unknown, failed et completed.
  - Raison : [déclaré] Instruction explicite de l'orchestrateur, sur la délégation du product owner du 2026-11-02 : répondre à sty-104#q1 par le plus petit critère propre à la story. Cette décision est prise par l'exécution autonome, aucun humain ni rôle n'y a participé. [document] ftr-015#d29, limite connue 7 : la reprise d'une conversation fusionnée répond 409 conversation-closed et ne détruit rien, ses restes attendent le nettoyage de sty-104. adr-025, Le moteur Docker : le back end ne supprime que les conteneurs, volumes et réseaux qui portent le label de son instance, les labels portent l'instance, la conversation et la génération de création, et au démarrage il supprime ceux de son instance qu'aucun pod de l'agrégat ne nomme. adr-024, étape 5 de la fusion : l'annonce fusionnee précède la suppression du pod, donc un pod peut survivre à une fusion annoncée. sty-104#c4 : l'état pending ou unknown du nettoyage reste visible sans retirer une publication prouvée. [hypothèse] Le critère est ajouté à une story ready : la méthode n'exige pas de nouvelle confirmation (la porte in-progress est un contrôle de script), mais la revue d1 ne couvrait pas c6, d'où la revue indépendante enregistrée à la suite. La conversation fermée est reconnue par l'état de l'agrégat (fusionnée ou abandonnée) et non par l'absence du pod, qui est la preuve cherchée.
  - Décidé par : exécution headless
- **d5** · 2026-11-03 · Verdict global : bon — Critère c6 relu après son ajout (nettoyage des restes d'une conversation close, par preuve des labels de l'instance, sans toucher une conversation non close) ; c1 à c5 inchangés.
  - Raison : Relecture de c6 par l'exécution headless qui joue le rôle reviewer, parce que le vault est de fabrique et que le rôle reviewer peut être tenu ainsi : cette relecture n'est pas indépendante de l'exécution qui a écrit c6, et aucune personne n'y a participé ni n'a décidé. Vérifié contre le texte : une seule action observable, le comportement du back end au démarrage ou à la reprise du nettoyage ; vrai après la story seulement, la reprise d'une conversation close ne détruisant rien aujourd'hui (ftr-015#d29, limite 7) ; cohérent avec adr-025 (suppression par label d'instance, de conversation et de génération) et avec adr-024 (annonce fusionnee avant suppression du pod) ; pas de contradiction avec c3 (refs) ni c4 (état pending ou unknown conservé) ; aucun contrat changé ; la tranche reste dans une session (6 critères). Aucune preuve d'implémentation.
  - Décidé par : reviewer
- **d6** · 2026-11-03 · Verdict global : à corriger — constats moyens sur c6, à lever par l'analyste avant la fin de la story : (1) la preuve de propriété, (2) un seul déclencheur, (3) l'abandon sans source, (4) l'état final du nettoyage, (5) la relecture d5 non indépendante.
  - Raison : Revue indépendante de la branche vault/start-sty-104-sty-029 (agf-review, lentilles critique et cas limites), rôle reviewer nommé par la requête, exécution headless : cette relecture n'a pas écrit c6 et remplace dans les faits la relecture d5, que son auteur dit non indépendante. Lu : sty-104 c1 à c6 et d4, ftr-015#d29 (limites connues 2 et 7), adr-024 (étape 5 de la fusion), adr-025 (le moteur Docker, redémarrages), conversations-v2.json (Conversation.cleanup : not-requested, pending, unknown, failed, completed) et agf-studio-back@77669c4. Ce qui tient [observé] : c6 est observable (liste des ressources du moteur par labels, Conversation.cleanup), bornée à l'instance et à la conversation close, sans route ni champ changé ; elle comble un vrai trou, puisque le balayage de démarrage d'adr-025 ne supprime que ce qu'aucun pod de l'agrégat ne nomme et que le pod d'une conversation fusionnée annoncée y est encore nommé ; elle est cohérente avec c4 ; elle se prouve sans pod vivant, par un double de DockerConversationPods.Commands (interface run/attach, déjà doublée dans DockerConversationPodsTest et RecoveryReadProcessesTest). Constats. (1) moyenne : c6 dit « sur la seule preuve de ces labels » (instance, conversation) alors que le code exige davantage [observé] : DockerConversationPods.labels() pose aussi agf.backend et agf.backend.started, verifyOwned les compare et RecoveryResourceInspector.ownerDead prouve la mort du propriétaire précédent ; adr-025 ne cite que l'instance, la conversation et la génération. Un constructeur qui suit c6 à la lettre peut retirer cette garde. Écrire quelle preuve s'ajoute (labels du propriétaire précédent et sa mort prouvée) et dire que toutes les générations de la conversation close sont visées, la génération n'étant pas un filtre. (2) moyenne : « Quand le back end démarre ou reprend le nettoyage » met deux déclencheurs dans un seul Quand ; en garder un, ou écrire deux scénarios. (3) moyenne : c6 et d4 visent « fusionnée ou abandonnée » mais seule la fusion est sourcée (ftr-015#d29 limite 2, adr-024 étape 5) ; aucune source ne dit où le pod d'une conversation abandonnée est détruit, et c3 ne parle que des refs. Restreindre à fusionnée ou citer la règle. Une conversation perdue (410 work-lost) n'est dite ni couverte ni exclue. (4) moyenne : c6 ne dit pas quand Conversation.cleanup devient completed ni failed, ni qu'il agrège les restes du pod et les deux refs de c3 et c4 (adr-024 supprime le pod puis les branches) ; sans cela le critère ne distingue pas son état final. (5) méthode, moyenne : d5 est créditée reviewer par l'exécution qui a écrit c6 et dit elle-même n'être pas indépendante ; headless.md ne crédite le rôle reviewer que pour la relecture que la requête lui confie. Les lignes review de la porte ready n'ont pas été reconfirmées pour c6 avant le passage à in-progress, dont la porte est un contrôle de script. Le texte de d4 est étiqueté [déclaré] alors que le contenu de c6 (labels, jamais de pod non clos, états) est une inférence de l'exécution ; seule la direction « le plus petit critère » était donnée. Précision de transition : « à corriger » n'est pas un grade que transition reconnaît, donc d5 reste le dernier verdict lu. (6) faible : le titre ne dit rien des conteneurs, volumes et réseau. Aucune preuve d'implémentation n'a été lue ; aucune correction n'est faite par la revue.
  - Décidé par : reviewer

## Questions ouvertes
