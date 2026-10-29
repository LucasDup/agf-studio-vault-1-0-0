---
id: ftr-011
type: feature
title: Se repérer et reprendre le travail dans un espace à trois panneaux
status: draft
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
- `req-015`, `req-016`, `req-018` et `req-030` restent applicables : la refonte ajoute des accès sans retirer la lecture, les comptes ou le filtre existants ; leur placement reste à préciser.
- La conversation et son cycle de validation restent ceux de `ftr-002` et `ftr-008` ; un commit par tour modificateur selon `adr-048`, puis intégration de l'ensemble par OK. La disponibilité de ces fonctions sera vérifiée au découpage, sans présumer les features terminées.
- La lecture courante de sc-004 reste rendue ; le diff source est réservé ici à sc-014.
- Les contraintes d'accessibilité existantes de `req-038` s'appliquent aux nouveaux contrôles.

## Évolutions d'interface

Les noms ci-dessous sont ceux de l'architecture. Le besoin fonctionnel est établi ; les données et révisions à exposer restent à préciser avant de figer les contrats.

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| vault-overview | ftr-013:vault-overview.yaml | compatible | |
| conversations | à décrire | compatible | |
| conversation-stream | à décrire | compatible | |
| conversation-review | à décrire | compatible | |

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

## Questions ouvertes

- **q1** · 2026-10-29 · open · Quelle composition de l'aperçu et quelle sélection des invitations (ordre, nombre, absence de questions, données indisponibles), en conservant les comptes et le filtre de req-030 ? Décrire le guidage point par point après ouverture de l'artefact ; experience#d20 en fixe le but, sc-002#q1 et sc-010#q1 en portent les choix UX.
  - Posée par : product manager
  - Responsable : product owner et UX Designer
  - Bloquante : oui
  - Réponse partielle : ftr-011#d5, ftr-011#d6
- **q3** · 2026-10-29 · open · Comment présenter les rubriques Méthode et leurs interactions pédagogiques, avec quelle source de contenu correspondant à la méthode de l'espace ? Fixer le détail des explications et l'accès à la personnalisation sans présumer un éditeur de configuration ; experience#d19 et req-083 donnent la cible.
  - Posée par : product manager
  - Responsable : UX Designer et architecte
  - Bloquante : oui
  - Réponse partielle : ftr-011#d5
- **q4** · 2026-10-29 · open · Le contrat existant agf-studio-back:contracts/openapi.yaml et les contrôleurs de liste, détail, aperçu, liens et historique ont été lus lors de mission 01. artifact-list ne nécessite aucune évolution pour ftr-012. Restent à définir dans ftr-011 : données des invitations et des explications Méthode, contexte et références de conversation, identité de chaque commit et révisions du cumul, refus d'un OK devenu périmé, erreurs et fichiers créés, supprimés, renommés ou non textuels. Réconcilier les contrats de ftr-002 avec les contrôleurs réellement présents ; une déclaration YAML ne vaut pas implémentation.
  - Posée par : product manager
  - Responsable : architecte
  - Bloquante : oui
  - Réponse partielle : ftr-013#d1
- **q5** · 2026-10-29 · open · Choisir l'apparence de l'accès à la conversation en bas à droite et ses éventuels états de notification (sc-017#q2), ainsi que le composant existant de diff Git, sa disposition et ses états accessibles (design#q27).
  - Posée par : product manager
  - Responsable : UX Designer et développeur
  - Bloquante : non
  - À revoir le : 2026-11-05
  - Réponse partielle : ftr-011#d5
- **q6** · 2026-10-29 · open · Souhaite-t-on mesurer la reprise effective du travail après l'arrivée sur l'aperçu ? Aucun KPI spécifique, niveau de référence ni cible datée n'est fixé pour cette feature ; la démonstration du résultat reste le critère à ce stade.
  - Posée par : product manager
  - Responsable : product manager
  - Bloquante : non
  - À revoir le : 2026-11-05
