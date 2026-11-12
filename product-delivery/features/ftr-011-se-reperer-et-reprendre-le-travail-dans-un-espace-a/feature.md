---
id: ftr-011
type: feature
title: Se repérer et reprendre le travail dans un espace à trois panneaux
status: done
opportunity: null
budget_days: null
template_version: 8
slice: collaboration
outcomes: []
depends_on: [ftr-012, ftr-013]
---

# ftr-011 · Se repérer et reprendre le travail dans un espace à trois panneaux

## Pourquoi

Les product owners et business analysts se perdent entre l'arbre, l'artefact consulté et la conversation ; l'accumulation d'artefacts sous l'accueil ne les aide pas à reprendre leur travail [déclaré] (atelier du 2026-10-29, `experience#d19`, `experience#d20`, `experience#d21`). Cette évolution traduit la cible UX retenue en comportements à livrer ensemble, sans modifier les features déjà en cours.

## Résultat attendu

Depuis le panneau latéral, l’utilisateur échange avec le véritable agent Copilot Docker sur une branche d’évolution dédiée, relit le diff Git indexé avant de valider son commit, puis termine explicitement le workflow pour synchroniser main, fusionner et publier ; conflit et échec restent visibles.

L'effet attendu se vérifie par cette démonstration ; aucun objectif chiffré ni délai de livraison n'est établi.

## Solution

### Première version locale, amendement utilisateur prioritaire du 2026-10-29

Le périmètre courant est Docker local, conversations et exécution en mémoire, fichiers et Git sur disque ; la formalisation adr-009 est soumise à revue indépendante. Les paragraphes MongoDB et récupération durable décrivent la phase ultérieure, pas un prérequis de cette première version. Liaison explicite espace/vault, découverte `local-spaces`, aucune activation de ftr-004 ni d'authentification. Le choix utilisateur ne vaut ni validation technique ni résultat runtime ; les décisions de revue 40 portent sur le périmètre antérieur.

**Priorité de livraison**

Le raccordement conversation réel est prioritaire, puis sty-085 (req-088 : relecture indexée et approbation exacte), puis sty-081 (fin de workflow et publication). Les explications Méthode et le polissage historique suivent la tranche utilisable ; les travaux UI déjà lancés restent indépendants. Le premier nom de branche est feat/test ; une branche occupée n’est jamais réutilisée implicitement. Les ADR081/082 restent proposed, les anciens verdicts ne prouvent pas ce nouveau flux.

**Dans le périmètre**

- Intégration de la navigation livrée par ftr-012 avec la conversation, les invitations et le masquage des deux panneaux ; les quatre accès de req-078 et tous les critères de req-079 restent à livrer ici.
- Compréhension de la méthode : équipe des agents, types d'artefacts et transitions, personnalisation.
- Intégration de la reprise de ftr-013 à la conversation sans perdre contexte ni brouillon. Les six critères de req-082 passent ensemble à ftr-013 ; req-078 et req-080 restent ici avec tous leurs critères, dont l’accès depuis une invitation.
- Interaction : contexte de conversation affiché et stable, références cliquables vers les artefacts.
- Relecture : index natif avant approbation du commit, commits approuvés consultables et cumul avant « Terminer et publier ».

**Différé explicitement après cette version locale**

- MongoDB, chiffrement des conversations en base, rétention persistante, récupération de messages/événements après redémarrage, verrous durables et reprise d'une finalisation/fusion interrompue. sty-078#c2 et sty-081#c2 sont conservés comme critères de la phase persistante, non exécutés et non réussis ici ; leur dérogation de phase doit être relue avant toute clôture locale.
- Récupération durable des opérations seulement ; la publication est désormais demandée par la fin explicite du workflow selon adr-024. Pas de provisionnement ftr-004, de connexion utilisateur ni de récupération de conversations depuis les fichiers.

**Exclu**

- Recherche dans le corps des fichiers, éditeur manuel d'artefact ou de configuration, notifications non encore définies.
- Remplacement du moteur de commit ou de fusion, validation partielle par fichier ou commit.
- Généralisation du diff source à l'historique sc-006 : `req-025` reste inchangé.
- Activation automatique d'une capability après réponse à ses questions.

**Contraintes et pièges**

- Les choix retenus sont `experience#d19`, `experience#d20`, `experience#d21`, `experience#d22` et `design#d14`, `design#d15` [document].
- `req-015`, `req-016`, `req-018` et `req-030` restent applicables : la refonte ajoute des accès sans retirer la lecture, les comptes ou le filtre existants ; leur placement est fixé par sc-017 et la décision utilisateur de ftr-012 : repositories sous Méthode, journal par artefact, comptes et filtre conservés sans accès global Tous les artefacts.
- La conversation et son cycle de validation restent ceux de `ftr-002` et `ftr-008` ; pour le flux local courant, adr-024 remplace le commit automatique par tour : index relu, commit explicitement approuvé, puis fin explicite synchronisant main, fusionnant et poussant l’ensemble. La disponibilité de ces fonctions sera vérifiée au découpage, sans présumer les features terminées.
- La lecture courante de sc-004 reste rendue ; le diff source est réservé ici à sc-014.
- Les contraintes d'accessibilité existantes de `req-038` s'appliquent aux nouveaux contrôles.

## Évolutions d'interface

Contrats partiels compatibles établis sur agf-studio-back@00ede80. Les routes déclarées ne valent pas preuve de leurs handlers ; adr-021 à adr-017 sont acceptées après la revue indépendante de mission 30. Les corrections et confirmations d’interface de la phase persistante sont vérifiées en mission 40. La modification de phase locale et local-spaces exigent une nouvelle revue ciblée et des confirmations ; aucune acceptation de build du nouveau périmètre n’est déduite de cette ancienne acceptation.

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| vault-overview | ftr-013:vault-overview.yaml | compatible | sty-080 |
| evolution-workflow | evolution-workflow.yaml | compatible, ancien POST merges refusé dans le nouveau mode | sty-085, sty-081, sty-082 |
| local-spaces | local-spaces.yaml | compatible | sty-084, sty-077, sty-078 |
| method-help | method-help.yaml | compatible | sty-077 |
| conversations | conversations.yaml | compatible | sty-078, sty-079, sty-080, sty-083 |
| conversation-stream | conversation-stream.yaml | compatible | sty-078, sty-083 |
| conversation-review | conversation-review.yaml | compatible | sty-081, sty-082 |

## Terminé quand

Ces six démonstrations restent entières dans la vie du serveur. La recette locale doit vérifier les quatre critères de req-088, la fin explicite synchronisant/fusionnant/publiant et le refus de résolution automatique des conflits, en plus de vérifier le démarrage sans base, la liaison et découverte de sty-084, la perte annoncée des conversations au redémarrage et la conservation des fichiers/Git. Aucune recette locale ne passe les deux critères persistants différés.

1. Depuis les trois sections de ftr-012, l'utilisateur consulte les explications : `req-083#ac1` « Comprendre le rôle d'un agent », `req-083#ac2` « Comprendre le cycle d'un artefact », `req-083#ac3` « Comprendre la personnalisation ».
2. Il réutilise le même onglet depuis l'arbre, la recherche et l'invitation de l'aperçu ; un lien de conversation ouvre l'onglet distinct de sa version : `req-078#ac1` « Même ouverture depuis l'arbre, la recherche et l'aperçu ; onglet propre au lien de conversation », `req-078#ac4` « Artefact devenu introuvable ». L'arbre et la recherche sont livrés et contrôlés par ftr-012, sans retirer leurs critères.
3. Masquer et rouvrir conserve le travail : `req-079#ac1` « Retrouver les onglets et leur lecture », `req-079#ac2` « Retrouver la conversation et le brouillon », `req-079#ac3` « L'agent continue pendant le masquage », `req-079#ac4` « Utiliser l'espace libéré ».
4. Une invitation ouvre l'artefact avant l'échange, sans confondre résolution des questions et activation : `req-082#ac1` « Reprendre une question ouverte », `req-082#ac2` « Ouvrir avant d'interagir », `req-082#ac3` « Ne pas confondre questions et activation ».
5. Les liens de conversation ouvrent l'artefact et sa section sans changer silencieusement le sujet de travail : `req-081#ac1` « Suivre une référence », `req-081#ac2` « Suivre une référence à une question », `req-080#ac1` « Consulter sans déplacer le contexte », `req-080#ac2` « Changer explicitement de contexte ».
6. La relecture distingue le commit d'un tour et le cumul à intégrer, corrections comprises : `req-084#ac1` « Relire un tour modificateur », `req-084#ac2` « Choisir un commit antérieur », `req-085#ac1` « Relire tous les changements », `req-085#ac2` « Ne pas valider seulement le commit consulté », `req-085#ac3` « Relire une correction ».

## Décisions

- **d1** · 2026-10-29 · Le périmètre traduit experience#d19 à d22 et design#d14 à d15 dans une feature dédiée. Les nouveaux requirements complètent req-015, req-016, req-029, req-030, req-048, req-049 et req-050 ; aucun de leurs critères ni leur regroupement existant n'est modifié. La relecture source de sc-014 n'étend pas son choix à sc-006.
  - Raison : La demande autorise la formalisation de la refonte. Les comportements existants restent compatibles ; leurs emplacements et les contrats manquants sont des questions explicites. Le cycle commit puis OK reste celui d'adr-024.
  - Décidé par : product manager
- **d2** · 2026-10-29 · Examen des interfaces : les cinq noms de la table existent dans ARCHITECTURE.md. Les ajouts sont visés compatibles, mais leurs contrats restent à décrire ; cet examen ne vaut pas validation d'architecture.
  - Raison : La réutilisation d'adr-024 évite un nouveau cycle de commit. Il manque les choix de révisions et de cohérence de la relecture, le format des références et la source des explications Méthode. Ces points restent bloquants dans ftr-011#q3 et ftr-011#q4.
  - Décidé par : architecte
- **d3** · 2026-10-29 · Revue edge-case-hunter : verdict global passable, dimension cas limites mince tant que les décisions ouvertes ne sont pas tranchées. Trois constats corrigés : question résolue depuis l'invitation (req-082#ac4), artefact supprimé pendant le masquage (req-079#ac5), priorité à la section ciblée (req-079#ac6). Le changement de contexte avec un brouillon reste bloquant dans ftr-011#q7.
  - Raison : Revue indépendante sur la feature et ses dix requirements. Le risque de diriger vers B un message destiné à A est de gravité élevée ; le choix de conserver, séparer ou confirmer le brouillon appartient au produit. Les questions déjà ouvertes sur l'aperçu, les panneaux et les contrats empêchent aussi le découpage définitif. Les contrôles structurels ne valent pas validation fonctionnelle.
  - Décidé par : product manager
- **d4** · 2026-10-29 · [déclaré] La mission 01 sépare ftr-012 (navigation) de ftr-011 (collaboration). req-076 et req-077 passent entièrement à ftr-012 ; aucun critère n'est supprimé. req-078 à req-085 restent entièrement dans ftr-011. req-086 et req-087 décrivent le socle autonome sans conversation ; ils ne remplacent pas la preuve des quatre accès, des brouillons ou du cumul Git. ftr-011 dépend de ftr-012.
  - Raison : Livrer arbre, recherche, onglets et lecture sur les API existantes sans prétendre la conversation disponible. Le contrôleur de liste et le modèle front exposent déjà key, type, title, status, family et sourcePath : aucune évolution artifact-list nécessaire. La question q4 reste pertinente pour les autres interfaces.
  - Décidé par : product manager, délégation du product owner
- **d5** · 2026-10-29 · [déclaré] Les choix UX de mission 01 sont appliqués : recherche et onglets dans ftr-012 ; brouillons par conversation+contexte avec confirmation et annulation préservant A (req-080) ; trois invitations au plus selon req-082 ; Méthode issue des définitions installées selon req-083 ; restauration sans notifications selon req-079 ; diff source unifié, commit distinct du cumul et jamais de OK partiel. Les contrats de conversation, reprise et Méthode ainsi que la fraîcheur du cumul restent à préciser avant validation.
  - Raison : Les décisions réversibles sont déléguées. Les critères existants demeurent ; seul le socle navigation est séparé, sans déclarer la conversation implémentée.
  - Décidé par : UX et produit, délégation du product owner
- **d6** · 2026-10-29 · [déclaré] Mission 11 : req-082 et ses six critères passent entièrement à ftr-013, tranche reprise ; ftr-011 dépend désormais aussi de ftr-013. Les critères d’intégration de req-078 à req-081 et req-083 à req-085 restent tous ici. Le point 4 de Terminé quand reste une preuve de composition avec la reprise livrée ; il ne duplique pas sa construction. La demande libre et les raccourcis de sc-002 restent une cible de conversation, sans faux champ dans ftr-013.
  - Raison : Découpage minimal demandé : réutiliser ftr-012 et livrer un accueil utile sans dépendre de toute la collaboration. Aucun critère de req-082 ni décision antérieure n’est supprimé.
  - Décidé par : product manager, délégation du product owner
- **d7** · 2026-10-29 · L'aperçu conserve la composition acceptée de ftr-013 : question principale et au plus deux suivantes, ordre et indisponibilité selon son contrat. Après ouverture, Travailler sur cet artefact demande le changement de contexte explicite ; une question ciblée prépare un brouillon « Poursuivre la question qN de [titre] » sans envoi. L’agent traite cette question puis propose la suivante encore ouverte après relecture des entrées ; aucune résolution ni activation automatique. La demande libre de l’accueil ouvre ou restaure la conversation en préparant le texte, sans effacer un brouillon existant : proposer Ajouter ou Annuler. Les volumes et le filtre restent au centre.
  - Raison : Choix UX délégués ; conserve req-082 entier dans ftr-013 et les quatre accès dans ftr-011.
  - Décidé par : product manager, délégation du product owner
- **d8** · 2026-10-29 · Méthode affiche les agents réellement installés (catalogue agents, agents d’équipe compris), les types, statuts, transitions et gates de resolve --artefact lus sous values, puis l’aide installée de personnalisation. method-help.yaml fixe projection publique, sources nommées, cache par empreinte, limites et indisponibilité explicite. sc-017 fixe listes et détails au centre, sans éditeur de configuration.
  - Raison : Sources méthode 0.11 vérifiées, pas de contenu générique substitué.
  - Décidé par : product manager, délégation du product owner
- **d9** · 2026-10-29 · Les contrats conversations.yaml, conversation-stream.yaml et conversation-review.yaml complètent les routes de 00ede80 ; adr-021 fixe contexte CAS, messages/événements durables et références worktree, adr-024 fixe commits backend, double tête/génération et reprise idempotente. Les interfaces restent additives et les anciens champs sont conservés. Le prototype e76f2c4 fournit le moteur SDK/conteneur à réutiliser ; son store mémoire, sa finalisation et sa relecture vide restent à construire. Les règles MongoDB/chiffrement, OK global et credentials restent acceptées. adr-020 est le successeur proposé d’adr-020 pour la méthode 0.11, sans modifier les ADR acceptées.
  - Raison : Contrats réconciliés avec source réelle, pas de preuve runtime inventée.
  - Décidé par : product manager, délégation du product owner
- **d10** · 2026-10-29 · Le bouton fixe Ouvrir la conversation garde cp34 et sc-017#d2 : sans notification ni ouverture automatique, démarrage sans envoi si aucune conversation. Le diff unifié cp35 emploie diff2html 3.4.56 core selon adr-017, contrôles natifs, sanitisation Angular, manifeste complet et patch original. Retour à la lecture par l’onglet canonique sans changer le contexte ; sc-006 reste inchangé.
  - Raison : Choix du rapport 18 retenu, aucune dépendance installée.
  - Décidé par : product manager, délégation du product owner
- **d11** · 2026-10-29 · Aucun KPI nouveau dans cette tranche : la démonstration complète des six points Terminé quand reste la preuve du résultat. La mesure de reprise sera réexaminée lors d’une demande de mesure dédiée, sans bloquer ni réduire cette composition.
  - Raison : Choix produit courant délégué ; aucune cible chiffrée ou instrumentation inventée.
  - Décidé par : product manager, délégation du product owner
- **d12** · 2026-10-29 · Le découpage conserve intégralement req-078 à req-081 et req-083 à req-085 : aide, état/contexte, références, composition, finalisation et rendu source. Les six stories sont draft ; les quatre ADR sont proposed. Le contrôle auteur et la couverture ne constituent ni revue indépendante ni acceptation PM.
  - Raison : Mission 24 bornée ; préparer une relecture indépendante sur un paquet cohérent.
  - Décidé par : product manager, délégation du product owner
- **d13** · 2026-10-29 · Autocontrôle auteur de mission 24 : 30 critères sur 30 cités, aucune lacune retournée par uncovered pour ftr-011 et ftr-012, quatre contrats à références locales résolues et champs historiques conservés. Les règles de contexte, reprise, source Git et navigation ont été confrontées aux sources citées. Les avertissements de vocabulaire technique et de taille restent visibles dans le rapport ; aucune revue indépendante ni acceptation PM n’est enregistrée ici. Le check-only validated est refusé par les quatre ADR proposées non relues, comme attendu.
  - Raison : Checkpoint documentaire vérifiable pour relecture indépendante ; ne pas confondre contrôle auteur et passage de gate.
  - Décidé par : product manager et architecte, autocontrôle auteur
- **d14** · 2026-10-29 · Revue indépendante edge-case-hunter de mission 30 : verdict global passable. Structure et résultat corrects, critères et composition solides ; aucun critère supprimé, trente critères couverts par six stories. Les branches contexte/brouillon, concurrence/reprise, références historiques et source worktree, finalisation, cumul et publication sont traitées. Un constat moyen F1 subsiste dans conversations.yaml : la règle de getConversationArtifact annonce 413 artifact-limit au-delà de 2 Mio, mais sa table responses ne déclare pas 413. La confirmation de cette interface et l'acceptation PM pour le build restent différées ; corriger seulement cette réponse et recontrôler le contrat.
  - Raison : [document] Relecture distincte de l'auteur arrêté à 9bd24c0, règles et critères effectivement lus ; contrôles de références et compatibilité sur 00ede80. La checklist de la feature et les sept checklists des requirements sont satisfaites pour la validation de spécification. F1 concerne la confirmation d'interface exigée avant ready, pas une nouvelle décision d'architecture. Aucune acceptation fonctionnelle, aucun faux transport AgentStub, aucun résultat fournisseur ni preuve de navigation/homepage déduit.
  - Décidé par : reviewer
- **d15** · 2026-10-29 · Revue d'architecture indépendante de mission 30 : adr-021 à adr-017 acceptées après checklist, vérification des interfaces réelles et lentille adversaire ; adr-020 repointée mécaniquement vers adr-020. method-help, conversation-stream et conversation-review sont cohérents ; conversations conserve le constat F1 de réponse 413 à déclarer avant confirmation complète de cette interface.
  - Raison : [document] Les quatre contrats ont 52 références locales résolues, des schémas partagés identiques et Problem inchangé ; sept opérations historiques et leurs champs obligatoires sont préservés. SDK, méthode installée et paquet diff2html vérifiés. sty-020 reste bloquée et son ancien critère adr-020 doit être réconcilié avant reprise ; ses données historiques ne sont pas modifiées ici.
  - Décidé par : architecte
- **d16** · 2026-10-29 · The feature checklist passes.
  - Raison : [document] Porte de validation vérifiée indépendamment en mission 30, détails dans ftr-011#d14 et ftr-011#d15 et les décisions de revue des sept requirements. Le constat F1 maintient la confirmation de conversations et l'acceptation PM de build en attente ; cette porte ne les remplace pas.
  - Décidé par : reviewer
- **d17** · 2026-10-29 · Every requirement that names this feature in its `features` passes the requirement checklist.
  - Raison : [document] Porte de validation vérifiée indépendamment en mission 30, détails dans ftr-011#d14 et ftr-011#d15 et les décisions de revue des sept requirements. Le constat F1 maintient la confirmation de conversations et l'acceptation PM de build en attente ; cette porte ne les remplace pas.
  - Décidé par : reviewer
- **d18** · 2026-10-29 · The `edge-case-hunter` lens of `agf-review` has run on the feature and its requirements and its verdict is recorded in the decisions.
  - Raison : [document] Porte de validation vérifiée indépendamment en mission 30, détails dans ftr-011#d14 et ftr-011#d15 et les décisions de revue des sept requirements. Le constat F1 maintient la confirmation de conversations et l'acceptation PM de build en attente ; cette porte ne les remplace pas.
  - Décidé par : reviewer
- **d19** · 2026-10-29 · The architect has also reviewed the feature, because it touches the architecture (it changes an interface, or it or a requirement naming it cites an adr).
  - Raison : [document] Porte de validation vérifiée indépendamment en mission 30, détails dans ftr-011#d14 et ftr-011#d15 et les décisions de revue des sept requirements. Le constat F1 maintient la confirmation de conversations et l'acceptation PM de build en attente ; cette porte ne les remplace pas.
  - Décidé par : reviewer
- **d20** · 2026-10-29 · Passage au statut validated confirmé : La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions. ; L'Architect a aussi relu la feature, parce qu'elle touche l'architecture (elle change une interface, ou elle ou un requirement qui la nomme cite un adr).
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d21** · 2026-10-29 · The breakdown workflow has cut the feature's stories.
  - Raison : [document] Mission 30 : six stories relues, 30 critères uniques couverts ; le contrôle ready confirme la couverture sans lacune. req-083 : sty-077 ; req-080 : sty-078 ; req-081 : sty-079 ; req-078 et req-079 entiers : sty-080 ; req-085 : sty-081 et sty-082 ; req-084 : sty-082. La composition avec ftr-012 et ftr-013 demeure requise. Cette porte ne confirme ni les interfaces ni le verdict PM.
  - Décidé par : reviewer
- **d22** · 2026-10-29 · Mission 30, porte PM déléguée laissée en attente : aucune acceptation de build n'est prononcée tant que F1 n'est pas corrigé et que les confirmations d'interface requises ne sont pas enregistrées. ftr-011 reste validated ; sty-077 à sty-082 restent draft. Aucun acceptance_tests n'est attribué au dry-run des 283 scénarios.
  - Raison : [document] Le contrôle ready retourne feature-not-accepted et la confirmation des évolutions d'interface reste ouverte. La correction minimale est la déclaration de 413 artifact-limit, au format Problem existant, pour getConversationArtifact ; un recontrôle ciblé suffit ensuite avant les confirmations Developer/UX/PM/Architect et le verdict PM distinct. La revue documentaire ne clôt ni les dépendances de réalisation, ni l'essai fournisseur, ni la navigation ou la reprise.
  - Décidé par : product
- **d23** · 2026-10-29 · Complément des portes de mission 30 : la checklist de sty-080 ne peut pas être confirmée en l'état. Elle contient 14 critères cités et c1, soit 15, alors que la checklist story installée en demande 3 à 8 et une tranche réalisable en une session. Les 30 critères restent couverts ; cette couverture ne prouve pas le bon dimensionnement. La promotion de l'ensemble des stories attend la résolution de cette porte par le propriétaire du découpage, sans supprimer de critère ni perdre la composition des quatre accès et panneaux.
  - Raison : [document] Constat F3 de méthode, distinct du défaut d'interface F1 : contrôle réel de la checklist avant ready, pas nouveau besoin produit. Par ailleurs le complément navigation maintient les cinq living, leur casse, la largeur du corps et les liens/graphe, mais l'empilement sur largeur étroite demandé n'est pas réconcilié avec experience, Support, qui affirme encore aucune adaptation sous 1280 px : clarification ciblée par le propriétaire UX avant clôture de ftr-012 (F2), sans réouverture du contrat homepage.
  - Décidé par : reviewer
- **d24** · 2026-10-29 · F1 corrigé par l’auteur : GET conversation artifact déclare désormais 413 artifact-limit avec application/problem+json et le Problem existant. La limite de 2 Mio, les opérations existantes et tous les schémas sont conservés. Confirmation d’interface et acceptation PM toujours réservées au recontrôle indépendant.
  - Raison : Correction bornée de la table de réponses, aucune révision des ADR acceptées.
  - Décidé par : architecte, correction auteur de mission 36
- **d25** · 2026-10-29 · F3 corrigé par le propriétaire du découpage : sty-083 livre sept critères de panneaux, après sty-075 et sty-078 ; sty-080 conserve cinq critères de req-078, req-079#ac1/ac6 et son c1, et attend sty-083 pour la composition finale. Sept stories de comportement au total, trente critères uniques toujours à prouver. Les verdicts et décisions de revue 30 restent intacts ; ftr-011 reste validated et les stories draft. Aucun périmètre n’est différé ou retiré.
  - Raison : Découpage autorisé ; le traceur de conversation sty-078 et les autres stories restent inchangés. L’aide Méthode reste indépendante ; les travaux de lecture/contextes ne sont pas présentés comme des écritures parallèles sans coordination.
  - Décidé par : analyste, correction auteur de mission 36
- **d26** · 2026-10-29 · F2 de revue 30 est corrigé dans EXPERIENCE Support, DESIGN cp4/cp9 et les écrans : composition lecture/navigation compacte explicite, contexte de liens à gauche, footer courant et espacements 24/16 selon les tokens existants. design#q16 a une réponse propriétaire. Le modèle futur d’historique reste une proposition non bloquante dans sc-006, sans changement de req-024 à req-026.
  - Raison : Réconciliation UX bornée de mission 36 ; les verdicts indépendants de mission 30 restent inchangés. Cette correction auteur appelle un recontrôle, pas une acceptation PM automatique.
  - Décidé par : UX designer, correction auteur de mission 36
- **d27** · 2026-10-29 · Recontrôle indépendant de mission 40 : F1, F2 et F3 de revue 30 corrigés, verdict global bon. F1 : retirer la seule nouvelle réponse 413 de getConversationArtifact rend le contrat identique au précédent. F2 : Support, DESIGN et écrans concordent sur le contexte à gauche, la navigation compacte à 700 px et les espacements réels 24/16 à 800 px ; sc-006#q1 reste une proposition non adoptée. F3 : sty-080 garde huit contrôles et la composition finale, sty-083 porte les sept contrôles de panneaux ; les trente critères restent couverts et les dépendances sont sans cycle. La réconciliation c7/c8 de sty-020 est conforme à adr-020, sans lever q2 ni changer sa Trace ou son statut blocked.
  - Raison : [document] Revue indépendante du delta exact eac57b9..246a709 après arrêt auteur ; 53 références locales résolues, schémas partagés inchangés, contrôle méthode 0 erreur, lints architecture/ADR sans constat. Les preuves acceptées de mission 30 restent en vigueur ; aucune correction de conception par le reviewer. Les suites UI de frontend42, la préférence de chronologie et le blocage transport de backend39 restent séparés et ne sont pas déclarés terminés.
  - Décidé par : reviewer
- **d28** · 2026-10-29 · Mission 40 — confirmation Developer des évolutions compatibles de vault-overview (ftr-013:vault-overview.yaml, sty-080), method-help (method-help.yaml, sty-077), conversations (conversations.yaml, sty-078/079/080/083), conversation-stream (conversation-stream.yaml, sty-078/083) et conversation-review (conversation-review.yaml, sty-081/082).
  - Raison : [document] Les contrats sont implémentables à partir des décisions déjà vérifiées en mission 30 : ajout compatible du seul 413, 53 références résolues, frontières SDK réelles et méthode installée conservées. La source figée 00ede80 reste la référence de compatibilité ; aucun handler ni test fournisseur n'est prétendu exécuté. Le découpage identifie les producteurs/consommateurs ; sty-083 consomme conversations et conversation-stream sans nouveau comportement backend. Examen de ce rôle exécuté séquentiellement par le reviewer indépendant, sous délégation explicite ; aucune approbation externe inventée.
  - Décidé par : Developer
- **d29** · 2026-10-29 · Mission 40 — confirmation UX designer des évolutions compatibles de vault-overview (ftr-013:vault-overview.yaml, sty-080), method-help (method-help.yaml, sty-077), conversations (conversations.yaml, sty-078/079/080/083), conversation-stream (conversation-stream.yaml, sty-078/083) et conversation-review (conversation-review.yaml, sty-081/082).
  - Raison : [document] Les cinq interfaces couvrent invitation avant interaction, contexte explicite, références ciblées, continuité de panneau, explications installées et relecture du cumul distincte d'un commit. Les erreurs et indisponibilités restent visibles. F2 est réconcilié ; la chronologie unifiée reste non adoptée. Le retour utilisateur ultérieur sur les commandes d'onglets relève de frontend42 et de sa réconciliation UX, sans modifier les contrats ni supprimer les critères de panneaux. Examen de ce rôle exécuté séquentiellement par le reviewer indépendant, sous délégation explicite ; aucune approbation externe inventée.
  - Décidé par : UX designer
- **d30** · 2026-10-29 · Mission 40 — confirmation PM des évolutions compatibles de vault-overview (ftr-013:vault-overview.yaml, sty-080), method-help (method-help.yaml, sty-077), conversations (conversations.yaml, sty-078/079/080/083), conversation-stream (conversation-stream.yaml, sty-078/083) et conversation-review (conversation-review.yaml, sty-081/082).
  - Raison : [document] La confirmation porte sur le périmètre déjà validé : trente critères, quatre accès, sept stories cohérentes et composition complète. req-082 reste dans ftr-013 ; aucune réduction du résultat attendu ni nouvelle fonction d'historique. Il s'agit de la confirmation des interfaces avant le verdict distinct d'acceptation pour construire, pas de l'acceptation fonctionnelle du produit. Examen de ce rôle exécuté séquentiellement par le reviewer indépendant, sous délégation explicite ; aucune approbation externe inventée.
  - Décidé par : PM
- **d31** · 2026-10-29 · Mission 40 — confirmation Architect des évolutions compatibles de vault-overview (ftr-013:vault-overview.yaml, sty-080), method-help (method-help.yaml, sty-077), conversations (conversations.yaml, sty-078/079/080/083), conversation-stream (conversation-stream.yaml, sty-078/083) et conversation-review (conversation-review.yaml, sty-081/082).
  - Raison : [document] Le delta de conversations ne modifie aucune règle acceptée : 413 artifact-limit reprend Problem et la borne de 2 Mio. method-help, conversation-stream, conversation-review et vault-overview restent ceux des revues 30 et 21. Les limites, la source worktree, la révision à deux têtes, le commit backend et le confinement SDK restent contraignants. ADR077–080 et ADR063 sont inchangées ; aucun contournement du blocage transport n'est adopté. Examen de ce rôle exécuté séquentiellement par le reviewer indépendant, sous délégation explicite ; aucune approbation externe inventée.
  - Décidé par : Architect
- **d33** · 2026-10-29 · The breakdown workflow has cut the feature's stories.
  - Raison : [document] Mission 40 : recontrôle d27, confirmations Developer/UX/PM/Architect d28 à d31 et verdict PM d32. Sept stories, trente critères, aucun cycle. La porte ne remplace aucune preuve d'exécution ni condition de démarrage.
  - Décidé par : reviewer
- **d34** · 2026-10-29 · Each interface change in « Évolutions d'interface » is confirmed by the developer, the UX designer, the PM and the architect, and each confirmation is recorded in the decisions.
  - Raison : [document] Mission 40 : recontrôle d27, confirmations Developer/UX/PM/Architect d28 à d31 et verdict PM d32. Sept stories, trente critères, aucun cycle. La porte ne remplace aucune preuve d'exécution ni condition de démarrage.
  - Décidé par : reviewer
- **d35** · 2026-10-29 · Every decision recorded since the feature became `validated`, the breakdown's scope changes included, is reviewed in the acceptance verdict.
  - Raison : [document] Mission 40 : recontrôle d27, confirmations Developer/UX/PM/Architect d28 à d31 et verdict PM d32. Sept stories, trente critères, aucun cycle. La porte ne remplace aucune preuve d'exécution ni condition de démarrage.
  - Décidé par : reviewer
- **d36** · 2026-10-29 · Passage au statut ready confirmé : Le skill breakdown a découpé les stories de la feature. ; Chaque évolution d'interface de « Évolutions d'interface » est confirmée par le Developer, le UX designer, le PM et l'Architect, et chaque confirmation est enregistrée dans les décisions. ; Chaque décision enregistrée depuis que la feature est `validated`, y compris les changements de périmètre du découpage, est relue dans le verdict d'acceptation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d37** · 2026-10-29 · Point de passage de mission 40 : ftr-011 et sty-077 à sty-083 sont ready après leurs portes réelles. Le contrôle in-progress sans écriture autorise sty-077 et sty-078 ; leur démarrage appartient à l'implémenteur désigné. Celui de la feature reste refusé : ftr-012 n'est pas done, ftr-013 n'est pas done et aucun ticket n'est encore commencé. Les autres stories attendent leurs prérequis selon les résultats du contrôle ; aucun démarrage ni done n'est écrit ici.
  - Raison : [mesure] transition --check-only et tickets next exécutés après promotion. Les tickets acceptent un prédécesseur done ou in-progress, alors que les dépendances de la feature doivent être done. Ces règles distinctes sont conservées. Les preuves runtime, la frontière SDK réelle, le vrai aller-retour fournisseur, le blocage transport et les suites UI ne sont pas levés par ready.
  - Décidé par : reviewer
- **d38** · 2026-10-29 · Retour de ftr-011 au statut draft : Changement explicite de périmètre utilisateur en mission 44 : Docker local sans base, garantie de durée modifiée et interface local-spaces additive. Les revues et acceptation de mission 40 restent l’historique exact du périmètre persistant ; le delta exige sa propre relecture et ne reprend pas automatiquement cette acceptation.
  - Raison : Changement explicite de périmètre utilisateur en mission 44 : Docker local sans base, garantie de durée modifiée et interface local-spaces additive. Les revues et acceptation de mission 40 restent l’historique exact du périmètre persistant ; le delta exige sa propre relecture et ne reprend pas automatiquement cette acceptation.
  - Décidé par : product manager, propriétaire du périmètre
- **d39** · 2026-10-29 · Mission 44 — périmètre utilisateur adopté pour la première version : Docker local sans base ; conversations, exécution et rejeu en mémoire du serveur, fichiers et Git persistants. La liaison déclarée agf vers agf-studio et local-spaces remplacent toute déduction de trigramme. Aucun ftr-004 ni profil authentifié/partagé activé. Les trente critères de requirements restent entiers ; seuls sty-078#c2 et sty-081#c2 de reprise inter-processus sont explicitement différés et non vérifiés, pas réussis. La publication de cette phase est locale après OK explicite du cumul ; publication distante et récupération durable restent différées.
  - Raison : [déclaré] Choix utilisateur Docker local puis abandon de persistance. Les invariants SDK réel/adr-020, worktree isolé, contexte versionné, streaming, commit backend par tour et diff source restent requis. adr-009 formalise la frontière ; elle attend la revue indépendante. Aucun résultat de code ou fournisseur n’est revendiqué.
  - Décidé par : product manager, propriétaire mission 44
- **d40** · 2026-10-29 · Découpage de la phase locale : sty-084 applique la découverte et le lien explicite sans base ; sty-077 et sty-078 en dépendent. sty-078 conserve le contexte et le flux dans le processus ; sty-081 conserve la finalisation et la fusion locale, sans reprise inventée après arrêt ; sty-079/080/082/083 gardent leurs critères et dépendances. Sept stories de comportement et une story de livraison/interface, aucune réduction des requirements. Retour à draft du périmètre modifié par la commande de méthode ; celle-ci a réinitialisé mécaniquement les stories ready. Les décisions et acceptation de mission 40 restent intactes pour leur ancien périmètre et ne constituent pas une acceptation du delta.
  - Raison : Relecture ciblée requise sur adr-009, garanties par mode et local-spaces, puis confirmations d’interface et nouvelle acceptation PM. Le défaut TCP backend39, sty-020 blocked et les dépendances ftr-012/ftr-013 restent ouverts. Backend45 peut poursuivre son runtime épinglé et sa vraie preuve fournisseur indépendamment, sans déclarer une story livrée.
  - Décidé par : analyste et product manager, auteurs mission 44
- **d41** · 2026-10-29 · Point de passage auteur mission 44 : les contrôles de validation refusent adr-009 proposed sans verdict reviewer ; tickets next ne propose aucun démarrage. Aucune confirmation ready ni acceptation nouvelle n’est écrite. Après relecture ciblée de l’exception et de local-spaces puis acceptation PM, sty-084 est la première tranche de raccordement ; sty-077 et sty-078 la suivent selon leurs gates, les autres dépendances restent inchangées.
  - Raison : [mesure] Contrôles réels après retour draft mécanique ; le verdict accepted encore lisible par entries verdict est celui de mission 40 et ne vaut pas acceptation du périmètre amendé. Le runtime épinglé backend45 est indépendant de ce raccordement documentaire.
  - Décidé par : product manager, point auteur sans acceptation indépendante
- **d42** · 2026-10-29 · Mission 46, revue indépendante ciblée : verdict global passable, structure correcte, contenu local cohérent, porte technique non passée. F1 élevé dans adr-009 : promesse absolue sans transcript en cache/fichier/journal non conciliée avec l’état de session du CLI épinglé ; formaliser l’exception technique volatile et ses contrôles, sans transcript persistant ni secrets dans les logs. La liaison local-spaces, les six interfaces déclarées, le découpage de huit stories et les garanties conservées dans le processus sont cohérents. sty-078#c2 et sty-081#c2 restent différés, non exécutés et non réussis. Aucun verdict PM de build du nouveau périmètre ni promotion ready n’est émis tant que F1 n’est pas corrigé et revu.
  - Raison : [document/mesure] Auteur44 arrêté à 4f86bc4, chemins propres avant écriture. Contrats parsés : 55 références locales, Problem commun, anciens paths/components/rules identiques ; lints architecture/ADR sans constat, check 0 erreur/12 avertissements. Les confirmations et acceptation de mission40 sont préservées pour leur périmètre historique, pas réutilisées comme acceptation actuelle. Après correction : gate ADR réel, validation feature, confirmations des quatre rôles incluant local-spaces, acceptation PM distincte et gates ready ; sty-084 sera le premier raccordement, sous contrôle réel. Runtime45, preuve fournisseur, transport backend39, sty-020 et dépendances ftr-012/013 restent ouverts.
  - Décidé par : reviewer
- **d43** · 2026-10-29 · Mission 47 — le but utilisateur courant remplace les deux choix antérieurs commit par tour et publication local-only. La première tranche utile est conversation réelle, relecture indexée, commit exact approuvé puis fin de workflow explicite synchronisant main, fusionnant et poussant. Conflit : arrêt sans résolution automatique et point produit réel par le propriétaire. ADR081 corrigée et ADR082 proposed portent ce delta ; identité/local-spaces, mémoire/rejeu et ADR079 sont conservés. Les décisions30/40/46 restent historiques, sans nouvelle acceptation.
  - Raison : [déclaré] Amendement du brief47 et priorities-current-goal, priorité sur les consignes de publication anciennes. Le vrai probe fournisseur existant de backend ce6431f n’est ni répété ni transformé en validation UI/HTTP/publication.
  - Décidé par : product manager, auteur mission 47
- **d44** · 2026-10-29 · Découpage borné : ajout de sty-085 pour les quatre critères req-088 et deux contrôles locaux, après sty-078 ; sty-081 dépend désormais de sty-085 et porte la fin explicite publiée, sty-082 conserve la lecture des commits approuvés/cumul. Huit stories de comportement plus sty-084 de livraison/interface. Aucune reconstruction durable ni critère persistant passé ; les anciens c2 de sty-078/081 restent différés. Méthode et polissage historique suivent le raccordement conversation prioritaire.
  - Raison : Le changement demandé exige un accord de commit distinct de l’intégration ; six contrôles dans la nouvelle tranche. Les anciens tests conditionnés à des commits désormais approuvés gardent leur objet ; références et portée sont réconciliées. Tous les statuts restent draft, aucune gate forcée.
  - Décidé par : analyste et product manager, auteurs mission 47
- **d45** · 2026-10-29 · Contrôle auteur mission47 : critères conservés et complétés, 34 critères de requirements couverts ; nouveaux contrats à références locales résolues. F1 CLI corrigé en rédaction, preuve de confinement encore due. Le contrôle validated refuse ADR081/082 proposed sans verdict reviewer positif, tickets next reste vide. Aucun statut ni verdict de revue modifié ; aucun résultat runtime/UI/publication inventé.
  - Raison : La relecture ciblée doit couvrir la correction CLI et le nouveau cycle index/commit/completion. Le probe fournisseur existant est réutilisable ; le défaut TCP reste ouvert. Documentation directement exploitable par les auteurs après le recontrôle ciblé, pas une permission de contourner les gates.
  - Décidé par : product manager et architecte, autocontrôle auteur mission47
- **d46** · 2026-10-29 · Mission53 : verdict indépendant global bon ; Structure correcte, Contenu solide, Portes de spécification vérifiées. Lentille edge-case-hunter exécutée sur le delta et ses requirements : branches occupées, agent actif, secret, snapshot périmé, répétitions, absence/incomplétude, conflit, push refusé/inconnu et restart traités. Revue architecte positive ADR081/082 ; F1 de46 fermé. Checklist feature et requirements satisfaite sur le nouveau périmètre, fondations30/40 inchangées réutilisées.
  - Raison : [document/mesure] 21 chemins aa2f6cb, 86 refs, 34 critères mappés, lints sans constat, check 0 erreur/13 avertissements. Huit stories de comportement plus livraison084 ; 078c2/081c2 toujours différés/non passés. Cet avis ne vaut pas verdict PM de build ni preuve de code.
  - Décidé par : reviewer
- **d47** · 2026-10-29 · Passage au statut validated confirmé : La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions. ; L'Architect a aussi relu la feature, parce qu'elle touche l'architecture (elle change une interface, ou elle ou un requirement qui la nomme cite un adr).
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d48** · 2026-10-29 · Mission53 : confirmation developer des interfaces vault-overview, local-spaces, method-help, conversations, conversation-stream, conversation-review et evolution-workflow pour le périmètre local amendé et leurs fichiers/stories de la table Évolutions d’interface.
  - Raison : Contrats composables : HEAD de création/détail requis par annotation locale, cinq opérations avec champs attendus, verrou partagé, exact tree et retries, refus ancien merges. Aucune route fournisseur factice. Confirmation sous délégation explicite, lentille séparée ; spécification seulement, pas validation de handlers ni de livraison.
  - Décidé par : developer
- **d49** · 2026-10-29 · Mission53 : confirmation ux designer des interfaces vault-overview, local-spaces, method-help, conversations, conversation-stream, conversation-review et evolution-workflow pour le périmètre local amendé et leurs fichiers/stories de la table Évolutions d’interface.
  - Raison : Diff indexé avant Valider et enregistrer le commit ; Terminer et publier distinct, périmé/vide/incomplet et conflit/point/échec publication visibles. Onglets/contexte/graph gauche conservés ; aucune preuve UI ajoutée. Confirmation sous délégation explicite, lentille séparée ; spécification seulement, pas validation de handlers ni de livraison.
  - Décidé par : ux designer
- **d50** · 2026-10-29 · Mission53 : confirmation product des interfaces vault-overview, local-spaces, method-help, conversations, conversation-stream, conversation-review et evolution-workflow pour le périmètre local amendé et leurs fichiers/stories de la table Évolutions d’interface.
  - Raison : Périmètre explicitement demandé : conversation réelle prioritaire, branche dédiée, accord exact puis synchronisation/fusion/push à la fin ; Mongo/reprise durable différés et aucun test persistant déclaré passé. Confirmation sous délégation explicite, lentille séparée ; spécification seulement, pas validation de handlers ni de livraison.
  - Décidé par : product
- **d51** · 2026-10-29 · Mission53 : confirmation architect des interfaces vault-overview, local-spaces, method-help, conversations, conversation-stream, conversation-review et evolution-workflow pour le périmètre local amendé et leurs fichiers/stories de la table Évolutions d’interface.
  - Raison : ADR081/082 acceptées après revue indépendante ; annotations de phase préservent identités/contextes/stream, remplacent exactement commit par tour/local-only, frontière du propre secret clarifiée sans prétendre isoler uv de son CLI. Confirmation sous délégation explicite, lentille séparée ; spécification seulement, pas validation de handlers ni de livraison.
  - Décidé par : architect
- **d52** · 2026-10-29 · Mission53 — Verdict : acceptée pour le build du périmètre local demandé. Structure correcte, Contenu solide, Portes de spécification satisfaites. ADR081/082, correction F1 de46, clarification47a, requirements084/085/088, découpage et toutes décisions depuis validated examinés ; sept interfaces confirmées séparément.
  - Raison : Acceptation PM distincte de la revue technique, sous délégation utilisateur. Historique40 préservé par remplacement tracé ; cette acceptation porte sur stage/diff avant commit exact et fin explicite sync/merge/push. Aucun commit de tests accepté inventé : code/runtime/UI et publication jetable à prouver, transport39 reste ouvert. 078c2/081c2 différés/non passés ; aucune feature dépendante done ni réalisation déclarée.
  - Remplace : ftr-011#d32
  - Décidé par : product
  - Verdict : acceptée
_1 décision remplacée, voir l'historique._

- **d53** · 2026-10-29 · Passage au statut ready confirmé : Le skill breakdown a découpé les stories de la feature. ; Chaque évolution d'interface de « Évolutions d'interface » est confirmée par le Developer, le UX designer, le PM et l'Architect, et chaque confirmation est enregistrée dans les décisions. ; Chaque décision enregistrée depuis que la feature est `validated`, y compris les changements de périmètre du découpage, est relue dans le verdict d'acceptation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d54** · 2026-10-29 · Mission53 — point de passage après portes réelles : ADR081/082 accepted, ADR048 superseded automatiquement ; ftr-011 et neuf stories077–085 ready. Le seul start check admissible est sty-084. Aucun démarrage effectué. ftr-011 in-progress reste refusé : ftr-012 in-progress et ftr-013 ready doivent être done, aucun enfant commencé. Les autres starts attendent leurs dépendances ; après démarrage/livraison par le writer, relancer la porte réelle plutôt que présumer son résultat.
  - Raison : [mesure] transition --check-only et tickets next après acceptation. La priorité reste084 puis conversation078, index085 et completion081 ; Méthode et polissage après la tranche utile. Ready est préparation seulement. Code50/52, image effective, UI-provider, exact tree/stale/conflict/push/restart et défaut TCP39 restent hors acceptation ; critères persistants078c2/081c2 toujours différés/non passés.
  - Décidé par : reviewer
- **d55** · 2026-10-29 · Mission53 — résultat final qui précise d54 : le contrôle après promotion détecte ticket-cites-replaced-adr dans les Références courantes de sty-081, ligne83 (adr-024 désormais superseded par082). Ready de sty-081 retiré vers draft par la méthode ; les huit autres stories et la feature restent ready. Réparation propriétaire minimale : retirer la ligne courante adr-024 de sty-081, adr-024 étant déjà citée ; garder les décisions historiques. Ensuite check ciblé et vraie porte ready de081, sans nouvelle revue générale ni changement d’API.
  - Raison : [mesure] Les transitions ready avaient passé leurs propres gates ; le check final distinct a trouvé une erreur après supersession. Elle est conservée dans les preuves, non masquée. Ce défaut de référence ne contredit pas ADR082 ni les cinq opérations gelées et ne retire pas leur acceptation technique/PM. sty-084 reste la première tranche dont le start check passe ; aucun code accepté.
  - Décidé par : reviewer
- **d56** · 2026-11-01 · Les trois écarts du contrat conversation-review.yaml sont actés tels quels, la référence restant agf-studio-back:contracts/openapi.yaml : (1) SourceDiff.incompleteReason admet patch-encoding (diff en ligne qui n'est pas de l'UTF-8 valide, manifeste entier) à côté de patch-limit ; (2) l'opération GET /conversations/{id}/commits (listConversationCommits) : commits approuvés connus de ce processus, du plus ancien au plus récent, liste vide après redémarrage, Cache-Control no-store, 404 conversation-not-found, le parent du premier élément est la base de la conversation ; (3) GET …/commits/{commit}/diff n'est servi que pour un commit de cette liste ou pour la tête courante quand elle dépasse la base, sinon 404 commit-not-found. Tous compatibles avec les clients existants, testés et relus (revue 03h). Approuvé par le product owner le 2026-11-01 [déclaré].
  - Raison : Le fichier de contrat de la feature n'est plus édité (feature ready) : l'écart est consigné ici et l'API du back fait foi.
  - Décidé par : architect
- **d57** · 2026-11-01 · Passage au statut done confirmé : Chaque décision qui vaut pour tout le produit a été reportée dans les décisions permanentes du PRD ou dans l'architecture comme ADR, en citant cette feature.
  - Raison : confirmé par product owner d'agf-studio (d8 portée par prd#d48 ; d9, d10, d38, d39, d43, d48, d51, d54 par adr-021, adr-020, adr-017, adr-009, adr-024 ; contrat par ftr-011#d56 ; clôture confirmée le 2026-11-01)
  - Décidé par : product owner d'agf-studio (d8 portée par prd#d48 ; d9, d10, d38, d39, d43, d48, d51, d54 par adr-021, adr-020, adr-017, adr-009, adr-024 ; contrat par ftr-011#d56 ; clôture confirmée le 2026-11-01)

## Questions ouvertes
