---
id: ftr-011
type: feature
title: Se repérer et reprendre le travail dans un espace à trois panneaux
status: validated
template_version: 7
slice: collaboration
kpis: []
depends_on: [ftr-012, ftr-013]
---

# ftr-011 · Se repérer et reprendre le travail dans un espace à trois panneaux

## Pourquoi

Les product owners et business analysts se perdent entre l'arbre, l'artefact consulté et la conversation ; l'accumulation d'artefacts sous l'accueil ne les aide pas à reprendre leur travail [déclaré] (atelier du 2026-10-29, `experience#d19`, `experience#d20`, `experience#d21`). Cette évolution traduit la cible UX retenue en comportements à livrer ensemble, sans modifier les features déjà en cours.

## Résultat attendu

Depuis l'aperçu de son produit, l'utilisateur retrouve un point à poursuivre, ouvre l'artefact concerné, échange avec l'agent sans perdre son contexte de travail et relit les changements dans un diff Git avant OK.

L'effet attendu se vérifie par cette démonstration ; aucun objectif chiffré ni délai de livraison n'est établi.

## Périmètre

**Dans le périmètre**

- Intégration de la navigation livrée par ftr-012 avec la conversation, les invitations et le masquage des deux panneaux ; les quatre accès de req-078 et tous les critères de req-079 restent à livrer ici.
- Compréhension de la méthode : équipe des agents, types d'artefacts et transitions, personnalisation.
- Intégration de la reprise de ftr-013 à la conversation sans perdre contexte ni brouillon. Les six critères de req-082 passent ensemble à ftr-013 ; req-078 et req-080 restent ici avec tous leurs critères, dont l’accès depuis une invitation.
- Interaction : contexte de conversation affiché et stable, références cliquables vers les artefacts.
- Relecture : diff source d'un commit depuis la conversation et diff cumulé avant OK.

**Hors périmètre**

- Recherche dans le corps des fichiers, éditeur manuel d'artefact ou de configuration, notifications non encore définies.
- Remplacement du moteur de commit ou de fusion, validation partielle par fichier ou commit.
- Généralisation du diff source à l'historique sc-006 : `req-025` reste inchangé.
- Activation automatique d'une capability après réponse à ses questions.

**Contraintes**

- Les choix retenus sont `experience#d19`, `experience#d20`, `experience#d21`, `experience#d22` et `design#d14`, `design#d15` [document].
- `req-015`, `req-016`, `req-018` et `req-030` restent applicables : la refonte ajoute des accès sans retirer la lecture, les comptes ou le filtre existants ; leur placement est fixé par sc-017 et la décision utilisateur de ftr-012 : repositories sous Méthode, journal par artefact, comptes et filtre conservés sans accès global Tous les artefacts.
- La conversation et son cycle de validation restent ceux de `ftr-002` et `ftr-008` ; un commit par tour modificateur selon `adr-048`, puis intégration de l'ensemble par OK. La disponibilité de ces fonctions sera vérifiée au découpage, sans présumer les features terminées.
- La lecture courante de sc-004 reste rendue ; le diff source est réservé ici à sc-014.
- Les contraintes d'accessibilité existantes de `req-038` s'appliquent aux nouveaux contrôles.

## Évolutions d'interface

Contrats partiels compatibles établis sur agf-studio-back@00ede80. Les routes déclarées ne valent pas preuve de leurs handlers ; adr-077 à adr-080 sont acceptées après la revue indépendante de mission 30. La confirmation de conversations et l'acceptation PM de build restent en attente des corrections et portes consignées ci-dessous.

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| vault-overview | ftr-013:vault-overview.yaml | compatible | sty-080 |
| method-help | method-help.yaml | compatible | sty-077 |
| conversations | conversations.yaml | compatible | sty-078, sty-079, sty-080, sty-083 |
| conversation-stream | conversation-stream.yaml | compatible | sty-078, sty-083 |
| conversation-review | conversation-review.yaml | compatible | sty-081, sty-082 |

## Terminé quand

1. Depuis les trois sections de ftr-012, l'utilisateur consulte les explications : `req-083#ac1` « Comprendre le rôle d'un agent », `req-083#ac2` « Comprendre le cycle d'un artefact », `req-083#ac3` « Comprendre la personnalisation ».
2. Il réutilise le même onglet depuis les quatre accès, dont la conversation et l'invitation : `req-078#ac1` « Même ouverture depuis quatre accès », `req-078#ac4` « Artefact devenu introuvable ». L'arbre et la recherche sont livrés et contrôlés par ftr-012, sans retirer leurs critères.
3. Masquer et rouvrir conserve le travail : `req-079#ac1` « Retrouver les onglets et leur lecture », `req-079#ac2` « Retrouver la conversation et le brouillon », `req-079#ac3` « L'agent continue pendant le masquage », `req-079#ac4` « Utiliser l'espace libéré ».
4. Une invitation ouvre l'artefact avant l'échange, sans confondre résolution des questions et activation : `req-082#ac1` « Reprendre une question ouverte », `req-082#ac2` « Ouvrir avant d'interagir », `req-082#ac3` « Ne pas confondre questions et activation ».
5. Les liens de conversation ouvrent l'artefact et sa section sans changer silencieusement le sujet de travail : `req-081#ac1` « Suivre une référence », `req-081#ac2` « Suivre une référence à une question », `req-080#ac1` « Consulter sans déplacer le contexte », `req-080#ac2` « Changer explicitement de contexte ».
6. La relecture distingue le commit d'un tour et le cumul à intégrer, corrections comprises : `req-084#ac1` « Relire un tour modificateur », `req-084#ac2` « Choisir un commit antérieur », `req-085#ac1` « Relire tous les changements », `req-085#ac2` « Ne pas valider seulement le commit consulté », `req-085#ac3` « Relire une correction ».

## Décisions

- **d1** · 2026-10-29 · Le périmètre traduit experience#d19 à d22 et design#d14 à d15 dans une feature dédiée. Les nouveaux requirements complètent req-015, req-016, req-029, req-030, req-048, req-049 et req-050 ; aucun de leurs critères ni leur regroupement existant n'est modifié. La relecture source de sc-014 n'étend pas son choix à sc-006.
  - Raison : La demande autorise la formalisation de la refonte. Les comportements existants restent compatibles ; leurs emplacements et les contrats manquants sont des questions explicites. Le cycle commit puis OK reste celui d'adr-048.
  - Décidé par : product manager
- **d2** · 2026-10-29 · Examen des interfaces : les cinq noms de la table existent dans ARCHITECTURE.md. Les ajouts sont visés compatibles, mais leurs contrats restent à décrire ; cet examen ne vaut pas validation d'architecture.
  - Raison : La réutilisation d'adr-048 évite un nouveau cycle de commit. Il manque les choix de révisions et de cohérence de la relecture, le format des références et la source des explications Méthode. Ces points restent bloquants dans ftr-011#q3 et ftr-011#q4.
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
- **d9** · 2026-10-29 · Les contrats conversations.yaml, conversation-stream.yaml et conversation-review.yaml complètent les routes de 00ede80 ; adr-077 fixe contexte CAS, messages/événements durables et références worktree, adr-078 fixe commits backend, double tête/génération et reprise idempotente. Les interfaces restent additives et les anciens champs sont conservés. Le prototype e76f2c4 fournit le moteur SDK/conteneur à réutiliser ; son store mémoire, sa finalisation et sa relecture vide restent à construire. Les règles MongoDB/chiffrement, OK global et credentials restent acceptées. adr-079 est le successeur proposé d’adr-063 pour la méthode 0.11, sans modifier les ADR acceptées.
  - Raison : Contrats réconciliés avec source réelle, pas de preuve runtime inventée.
  - Décidé par : product manager, délégation du product owner
- **d10** · 2026-10-29 · Le bouton fixe Ouvrir la conversation garde cp34 et sc-017#d2 : sans notification ni ouverture automatique, démarrage sans envoi si aucune conversation. Le diff unifié cp35 emploie diff2html 3.4.56 core selon adr-080, contrôles natifs, sanitisation Angular, manifeste complet et patch original. Retour à la lecture par l’onglet canonique sans changer le contexte ; sc-006 reste inchangé.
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
- **d15** · 2026-10-29 · Revue d'architecture indépendante de mission 30 : adr-077 à adr-080 acceptées après checklist, vérification des interfaces réelles et lentille adversaire ; adr-063 remplacée mécaniquement par adr-079. method-help, conversation-stream et conversation-review sont cohérents ; conversations conserve le constat F1 de réponse 413 à déclarer avant confirmation complète de cette interface.
  - Raison : [document] Les quatre contrats ont 52 références locales résolues, des schémas partagés identiques et Problem inchangé ; sept opérations historiques et leurs champs obligatoires sont préservés. SDK, méthode installée et paquet diff2html vérifiés. sty-020 reste bloquée et son ancien critère adr-063 doit être réconcilié avant reprise ; ses données historiques ne sont pas modifiées ici.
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

## Questions ouvertes
