---
id: sty-104
type: story
title: "La rétention sauvegarde le travail et la fermeture nettoie les branches autorisées et les restes du pod d'une conversation fusionnée"
status: in-progress
template_version: 4
requirements: [req-089, req-032]
depends_on: [sty-103, sty-102]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-104 · La rétention sauvegarde le travail et la fermeture nettoie les branches autorisées et les restes du pod d'une conversation fusionnée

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

6. **Restes d'une conversation fusionnée** (`sty-104#c6`)
   **Étant donné** une conversation fusionnée dont le back end s'est arrêté avant la destruction de son pod, et dont la reprise répond 409 conversation-closed
   **Quand** le back end démarre
   **Alors** les conteneurs, volumes et réseau du pod de chaque génération de cette conversation sont retrouvés par les labels de l'instance et de la conversation, puis supprimés
   **Et** une ressource n'est supprimée que si ses labels de propriétaire (back end et heure de démarrage) désignent un back end précédent de la même instance dont l'arrêt est prouvé
   **Et** le pod d'une conversation non fusionnée, celui d'une autre instance et toute ressource sans ces labels ne sont jamais touchés

7. **Nettoyage fusionné prouvé** (`sty-104#c7`)
   **Étant donné** le nettoyage d'une conversation fusionnée dont le pod, la branche de conversation ou la branche wip n'est pas encore prouvé supprimé
   **Quand** le nettoyage est repris
   **Alors** l'état du nettoyage de la conversation reste pending, ou unknown quand une preuve manque, et devient completed seulement quand l'absence des deux refs propres à la conversation puis celle de chaque reste du pod est prouvée
   **Et** il devient failed quand une suppression est refusée avec preuve du refus, sans retirer la publication déjà prouvée

## Limites

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.
- La destruction du pod d'une conversation abandonnée n'a pas de source (c3 supprime les refs seulement) et celle du pod d'une conversation perdue relève de la reprise de sty-103 : ni l'une ni l'autre n'entre dans c6 et c7.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — save-wip, close, resume et status
- interface conversations (`conversations-v2.json`) — fermeture et reprise
- adr-024, adr-025
- ftr-015#d29 — limites connues 2 et 7 : une conversation fusionnée dont le back end est mort avant la destruction du pod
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
- **d6** · 2026-11-03 · Verdict global : à corriger — constats moyens sur c6, à lever par l'analyste avant la fin de la story : (1) la preuve de propriété, (2) un seul déclencheur, (3) l'abandon sans source, (4) l'état final du nettoyage, (5) la relecture d5 non indépendante.
  - Raison : Revue indépendante de la branche vault/start-sty-104-sty-029 (agf-review, lentilles critique et cas limites), rôle reviewer nommé par la requête, exécution headless : cette relecture n'a pas écrit c6 et remplace dans les faits la relecture d5, que son auteur dit non indépendante. Lu : sty-104 c1 à c6 et d4, ftr-015#d29 (limites connues 2 et 7), adr-024 (étape 5 de la fusion), adr-025 (le moteur Docker, redémarrages), conversations-v2.json (Conversation.cleanup : not-requested, pending, unknown, failed, completed) et agf-studio-back@77669c4. Ce qui tient [observé] : c6 est observable (liste des ressources du moteur par labels, Conversation.cleanup), bornée à l'instance et à la conversation close, sans route ni champ changé ; elle comble un vrai trou, puisque le balayage de démarrage d'adr-025 ne supprime que ce qu'aucun pod de l'agrégat ne nomme et que le pod d'une conversation fusionnée annoncée y est encore nommé ; elle est cohérente avec c4 ; elle se prouve sans pod vivant, par un double de DockerConversationPods.Commands (interface run/attach, déjà doublée dans DockerConversationPodsTest et RecoveryReadProcessesTest). Constats. (1) moyenne : c6 dit « sur la seule preuve de ces labels » (instance, conversation) alors que le code exige davantage [observé] : DockerConversationPods.labels() pose aussi agf.backend et agf.backend.started, verifyOwned les compare et RecoveryResourceInspector.ownerDead prouve la mort du propriétaire précédent ; adr-025 ne cite que l'instance, la conversation et la génération. Un constructeur qui suit c6 à la lettre peut retirer cette garde. Écrire quelle preuve s'ajoute (labels du propriétaire précédent et sa mort prouvée) et dire que toutes les générations de la conversation close sont visées, la génération n'étant pas un filtre. (2) moyenne : « Quand le back end démarre ou reprend le nettoyage » met deux déclencheurs dans un seul Quand ; en garder un, ou écrire deux scénarios. (3) moyenne : c6 et d4 visent « fusionnée ou abandonnée » mais seule la fusion est sourcée (ftr-015#d29 limite 2, adr-024 étape 5) ; aucune source ne dit où le pod d'une conversation abandonnée est détruit, et c3 ne parle que des refs. Restreindre à fusionnée ou citer la règle. Une conversation perdue (410 work-lost) n'est dite ni couverte ni exclue. (4) moyenne : c6 ne dit pas quand Conversation.cleanup devient completed ni failed, ni qu'il agrège les restes du pod et les deux refs de c3 et c4 (adr-024 supprime le pod puis les branches) ; sans cela le critère ne distingue pas son état final. (5) méthode, moyenne : d5 est créditée reviewer par l'exécution qui a écrit c6 et dit elle-même n'être pas indépendante ; headless.md ne crédite le rôle reviewer que pour la relecture que la requête lui confie. Les lignes review de la porte ready n'ont pas été reconfirmées pour c6 avant le passage à in-progress, dont la porte est un contrôle de script. Le texte de d4 est étiqueté [déclaré] alors que le contenu de c6 (labels, jamais de pod non clos, états) est une inférence de l'exécution ; seule la direction « le plus petit critère » était donnée. Précision de transition : « à corriger » n'est pas un grade que transition reconnaît, donc d5 reste le dernier verdict lu. (6) faible : le titre ne dit rien des conteneurs, volumes et réseau. Aucune preuve d'implémentation n'a été lue ; aucune correction n'est faite par la revue.
  - Décidé par : reviewer
- **d7** · 2026-11-03 · [hypothèse] Les critères sty-104#c6 et sty-104#c7 portent le nettoyage des restes du pod d'une conversation fusionnée dont le back end est mort avant sa destruction. c6, au démarrage du back end : les conteneurs, volumes et réseau de chaque génération de la conversation sont retrouvés par les labels de l'instance et de la conversation, et supprimés seulement quand les labels de propriétaire (back end et heure de démarrage) désignent un back end précédent de la même instance dont l'arrêt est prouvé ; le pod d'une conversation non fusionnée, d'une autre instance ou sans ces labels n'est jamais touché. c7, à la reprise du nettoyage : l'état du nettoyage de la conversation reste pending, ou unknown quand une preuve manque, devient completed seulement quand l'absence de chaque reste du pod puis des deux refs propres à la conversation est prouvée (ordre d'adr-024 : le pod, puis les branches), et devient failed quand une suppression est refusée avec preuve du refus. La conversation abandonnée et la conversation perdue sont hors c6 et c7 et le disent dans les Limites. Le titre de la story le dit. Aucune route, aucun champ ni aucune valeur du contrat n'est changé. Ce texte remplace sty-104#d4, dont le contenu étiqueté [déclaré] était une inférence de l'exécution.
  - Raison : [déclaré] La direction seule vient de l'orchestrateur, sur la délégation du product owner du 2026-11-02 : répondre à sty-104#q1 par le plus petit critère propre à la story, puis lever les constats de la revue indépendante sty-104#d6. Le contenu des critères est l'inférence de l'exécution autonome, aucun humain ni rôle n'y a participé. [document] ftr-015#d29, limites connues 2 et 7 ; adr-024, étape 5 de la fusion (annonce fusionnee, puis suppression du pod, puis des branches) ; adr-025, Le moteur Docker (suppression par label d'instance, de conversation et de génération). Le contrat de fermeture (closeDurableConversation) ne parle que de la suppression gardée des refs et aucun document ne dit où le pod d'une conversation abandonnée est détruit : c6 est donc restreint à la fusion. [observé] agf-studio-back@77669c4 : DockerConversationPods pose aussi agf.backend et agf.backend.started, RecoveryResourceInspector.ownerDead exige que le conteneur du propriétaire précédent soit arrêté ou absent, et la génération n'est pas un filtre. [hypothèse] failed, quand une suppression est refusée avec preuve du refus, n'est défini ni par adr-024 ni par le contrat, qui ne listent que les valeurs de Conversation.cleanup ; c7 en donne la lecture la plus étroite. [hypothèse] La reprise du nettoyage de c7 est celle de c4 étendue au pod ; le déclencheur du démarrage est celui de c6.
  - Remplace : sty-104#d4
  - Décidé par : exécution headless
_2 décisions remplacées, voir l'historique._

- **d8** · 2026-11-03 · La relecture sty-104#d5 est retirée : elle n'est pas un verdict de reviewer. Elle avait été écrite sous le crédit reviewer par l'exécution qui avait écrit le critère c6, ce que headless.md ne permet que pour la relecture que la requête confie au rôle reviewer. Le dernier verdict en vigueur de cette story redevient sty-104#d1, qui ne couvre ni c6 ni c7 ; la revue indépendante sty-104#d6 (à corriger) a relevé ces constats, que sty-104#d7 lève, et c6 comme c7 attendent une nouvelle revue indépendante.
  - Raison : [déclaré] Demande de l'orchestrateur après la revue indépendante sty-104#d6, constat 5 : défaire la relecture d5 selon la méthode. [document] agf-method/headless.md, Gate lines : un verdict est celui du rôle reviewer seulement quand la requête le confie à ce rôle. Cette décision est prise par l'exécution autonome, aucun humain ni rôle n'y a participé.
  - Remplace : sty-104#d5
  - Décidé par : exécution headless
- **d9** · 2026-11-03 · Verdict global : bon — seconde revue indépendante de c6 et c7 après les corrections de la première (sty-104#d6) : les cinq constats moyens et le constat faible sont levés ; il reste deux remarques faibles pour le constructeur.
  - Raison : Revue indépendante, rôle reviewer nommé par la requête, exécution headless ; je n'ai écrit ni c6 ni c7. Relu : sty-104 c1 à c7, Limites, d7 et d8, l'historique, adr-024 (étape 5), adr-025 (le moteur Docker), ftr-015#d29 (limites connues 2 et 7), conversations-v2.json (Conversation.cleanup) et agf-studio-back@77669c4. Constats d6 : (1) preuve de propriété levée, le deuxième Et de c6 exige les labels du back end et de son heure de démarrage et l'arrêt prouvé du back end précédent, ce que fait RecoveryResourceInspector.ownerDead (conteneur du propriétaire absent ou arrêté, ou même conteneur avec une autre heure de démarrage) ; chaque génération est visée. (2) un seul déclencheur, le démarrage du back end. (3) l'abandon et la perte sont retirés de c6 et c7 et dits dans les Limites, ce qui est légitime : aucun document ne source la destruction du pod d'une conversation abandonnée et c3 ne supprime que les refs. (4) c7 donne l'état final : pending, unknown quand une preuve manque, completed seulement après le pod puis les deux refs (ordre d'adr-024), failed sur refus prouvé ; il s'ajoute à c4 sans le contredire. (5) la relecture d5 est retirée par d8 (elle n'est plus en vigueur) ; d4 est remplacée par d7, dont le contenu est étiqueté [hypothèse] et la seule direction [déclaré] ; le dernier verdict en vigueur avant celui-ci était d1. (6) le titre dit les restes du pod. Titre modifié à la main : le titre n'est pas un champ que transition ou entries écrivent ; la méthode ne l'interdit pas pour une story in-progress et agf-method check ne signale aucun écart entre le titre et le titre de la page. Remarques faibles. (a) failed n'est défini ni par adr-024 ni par le contrat ; d7 le dit [hypothèse], mais c7 ne dit pas si failed se rouvre à la reprise du nettoyage de c4 : le constructeur doit le trancher et l'écrire dans la décision. (b) c7 demande « une suppression refusée avec preuve du refus » sans dire ce qui prouve un refus du moteur face à une réponse perdue ; c4 couvre la réponse perdue (unknown). Aucune preuve d'implémentation lue.
  - Décidé par : reviewer
- **d10** · 2026-11-03 · [déclaré] Fermeture et état du nettoyage d'une conversation close. (a) Ordre de fermeture : les deux refs d'abord, puis le pod. CLOSE est une opération auxiliaire dans le pod, qui tient seul le jeton d'écriture ; le nettoyage n'est completed que lorsque l'absence des deux refs puis celle de chaque reste du pod sont prouvées (c7 en lit la condition de preuve, non un ordre d'exécution). (b) Un abandon supprime les refs seulement : ses écrivains sont arrêtés et le pod n'est pas détruit, ce que disent déjà les Limites. (c) Le runtime lit « closed » pour une conversation fusionnée comme pour une conversation abandonnée. (h) Une fusion est désormais suivie de son nettoyage : l'Operation de fin passe completed avec un nettoyage pending, puis rend son état final (completed, unknown ou failed) ; la fusion n'est jamais présentée comme nettoyée avant la preuve.
  - Raison : [déclaré] Direction donnée par l'orchestrateur, sur la délégation du product owner du 2026-11-03, exécutée sans humain dans la boucle : aucun rôle n'a participé à cette décision. Les faits du constructeur sur lesquels elle s'appuie (CLOSE tourne dans le pod, qui tient le seul jeton d'écriture ; l'abandon n'a pas de destruction de pod) sont rapportés par l'orchestrateur et n'ont pas été relus dans agf-studio-back par cette exécution [hypothèse]. [document] adr-024, étape 5 de la fusion, amendée par architecture#d102 (annonce fusionnée, CLOSE des deux refs par l'auxiliaire, puis suppression du pod) ; sty-104#c3, c6, c7 et Limites ; ftr-015#d29, limites connues 2 et 7.
  - Décidé par : exécution headless
- **d11** · 2026-11-03 · [déclaré] Règle d'inactivité et rétention du pod. (d) Un pod inactif qui ne porte que du travail non approuvé est sauvé dans wip puis détruit. Un pod inactif qui détient une approbation en attente de push (pending-push) n'est pas touché jusqu'à la fin de la rétention. (e) Valeurs par défaut acceptées : agf-studio.runtime-slice.idle-timeout PT30M, agf-studio.runtime-slice.pod-retention PT12H (comptée depuis le démarrage du pod) et agf-studio.runtime-slice.retention-sweep PT1M.
  - Raison : [déclaré] Direction donnée par l'orchestrateur, sur la délégation du product owner du 2026-11-03, exécutée sans humain dans la boucle : aucun rôle n'a participé à cette décision. Les valeurs par défaut viennent du constructeur, rapportées par l'orchestrateur et non relues dans le code par cette exécution [hypothèse]. [document] sty-104#c1 (pending-push précède wip, la suspension reste reprenable) et adr-024, expiration de la rétention du pod ; adr-027 (une approbation en cours ou pending-push refuse tout écrivain).
  - Décidé par : exécution headless
- **d12** · 2026-11-03 · [déclaré] Limite acceptée et état failed. (f) Si le back end meurt avant l'envoi de CLOSE, le démarrage supprime les restes du pod (c6) mais les deux refs peuvent subsister sans que rien puisse les supprimer : le nettoyage reste unknown, jamais completed. Cette limite est acceptée maintenant ; sty-122 (brouillon, back end) la lève en relançant un auxiliaire fermé qui exécute CLOSE, et elle est requise avant la production. (g) failed n'est pas terminal : il est repris depuis pending, au plus une fois par heure par le balayage périodique. failed n'est déclaré que sur un refus explicite (git rejette la suppression gardée, ref protégée, SHA différent, erreur du moteur Docker sur une suppression étiquetée) ; un délai dépassé, une réponse perdue ou illisible vaut unknown. Cela répond à la remarque faible (a) de sty-104#d9 (failed se rouvre) et fixe ce qui prouve un refus (remarque faible b).
  - Raison : [déclaré] Direction donnée par l'orchestrateur, sur la délégation du product owner du 2026-11-03, exécutée sans humain dans la boucle : aucun rôle n'a participé à cette décision. Les faits du constructeur (restes du pod supprimés au démarrage, refs sans autre suppresseur) sont rapportés par l'orchestrateur [hypothèse]. [document] sty-104#d7 (failed n'est défini ni par adr-024 ni par le contrat, lecture la plus étroite), sty-104#d9 remarques a et b, sty-104#c4, c6 et c7 ; conversations-v2.json, Conversation.cleanup (not-requested, pending, unknown, failed, completed) ; sty-122.
  - Décidé par : exécution headless

## Questions ouvertes
