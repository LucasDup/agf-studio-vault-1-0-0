---
type: product-glossary
title: Product glossary — agf-studio
status: active
template_version: 1
---

# Product glossary — agf-studio

Ce glossaire donne les mots du domaine du produit, tels que le produit et ses utilisateurs les emploient.
Il ne décrit pas les données que le produit présente à ses utilisateurs : elles relèvent d'une capability du produit.
Les artefacts utilisent ces termes tels quels, sans synonyme.

### Agent de l'équipe

Agent de la méthode que l'équipe d'un espace configure pour elle-même et que ses membres voient comme l'un des leurs.
Il démarre générique, puis l'équipe lui donne de la connaissance, des instructions et sa façon de travailler.

- **Voir aussi :** Espace (dont la configuration le porte), Super agent (l'agent avec lequel on discute aujourd'hui)

### Conversation

Échange d'un utilisateur avec le super agent dans un espace, qui travaille sur sa propre branche du vault.
Elle se termine par un « OK », qui fusionne ses changements, ou par un abandon, qui ne fusionne rien.

- **À éviter :** chat (mot anglais)
- **Voir aussi :** OK (ce qui la termine), Super agent (avec qui elle a lieu)

### Diff en ligne

Présentation d'un changement de texte où les passages ajoutés et retirés se voient dans le texte même de l'artefact, sans syntaxe technique.
Elle se lit sans connaître git.

- **À éviter :** patch (nom technique), diff unifié (format de ligne de commande)
- **Voir aussi :** Historique d'un artefact (où elle s'affiche)

### Espace

Ce que l'utilisateur ouvre dans agf-studio pour travailler un produit.
Un espace donne accès aux agents de la méthode, aux skills et à leur personnalisation, à la connaissance produit et à la livraison du produit, et aux liens vers ses sources externes.
Dans la tranche locale, l'espace est déclaré dans la configuration du poste et ne demande aucune connexion ; dans la tranche partagée, on s'y connecte.

- **À éviter :** workspace (mot anglais)
- **Voir aussi :** Super agent (l'agent avec lequel on y discute), Membre de l'espace (qui y entre), Tranche locale (où il est déclaré dans la configuration du poste)

### Garde-fou de la méthode

Règle d'agf-method que le serveur d'agf-studio applique à la place de l'utilisateur : le contrôle de cohérence avant toute fusion, l'écriture des artefacts par les seuls skills, l'identité de l'utilisateur sur chaque commit.
Il n'a pas à être connu du profil fonctionnel pour s'appliquer.

- **À éviter :** règle de sécurité (plus large ; le contrôle de cohérence est l'un des garde-fous, pas un synonyme)
- **Voir aussi :** OK (le moment où il s'applique), Profil fonctionnel (qui en est déchargé)

### Graphe global

Vue de tous les artefacts d'un vault comme un réseau, un point par artefact et un trait par lien.
Elle sert à parcourir le vault plus qu'à répondre à une question précise.

- **À éviter :** cartographie
- **Voir aussi :** Graphe local (sa version centrée sur un artefact)

### Graphe local

Vue des artefacts reliés à l'artefact qu'on lit, dans les deux sens, affichée à côté de lui.
Elle répond à « d'où vient cet artefact, et qu'est-ce qui en dépend ? ».

- **Voir aussi :** Graphe global (sa version qui couvre tout le vault)

### Harnais

Outil d'agent existant dans lequel tournent les agents de la méthode.
agf-studio le réutilise sans le construire : il n'en abstrait que le terminal pour l'utilisateur.

- **Voir aussi :** Super agent (l'agent qui y tourne)

### Historique d'un artefact

Suite des modifications d'un artefact au fil du temps, avec qui l'a modifié et quand, tirée de l'historique git du vault.
Elle ne se confond pas avec les fichiers d'historique de la méthode, qui gardent les décisions remplacées et les questions closes.

- **Voir aussi :** Diff en ligne (comment ses changements se lisent), Journal des décisions (ce que gardent les fichiers d'historique de la méthode)

### Journal des décisions

Vue, du plus récent au plus ancien, des décisions remplacées et des questions closes d'un produit, tirée de `product-delivery/history/`.
Elle dit ce qui a été décidé, quand, pourquoi et par quel rôle, et ce que cette décision remplace.

- **À éviter :** journal d'audit (renvoie à la chaîne de preuve de BMAD-IHM, hors périmètre)
- **Voir aussi :** Historique d'un artefact (autre suite de changements, tirée de git)

### MCP

Protocole par lequel un autre outil ou un autre agent lit ce qu'agf-studio montre.
Le product owner veut que tout ce que l'utilisateur voit dans le front soit disponible ainsi, partout où il travaille.

- **Voir aussi :** Espace (dont il donne le contenu)

### Membre de l'espace

Personne qui entre dans l'espace d'un trigramme : celle qui a l'habilitation « agf-studio » de ce trigramme, avec l'un des deux rôles, utilisateur de l'espace ou viewer de l'espace.
agf-studio ne tient pas sa propre liste d'utilisateurs.

- **Voir aussi :** Espace (ce qu'elle ouvre), Trigramme (dont elle a l'habilitation), Utilisateur de l'espace, Viewer de l'espace (ses deux rôles)

### Mode question

Usage d'agf-studio où l'on lit le produit et où l'on interroge le vault par le super agent, sans rien écrire ni valider.
C'est l'usage prévu pour le sponsor métier et le chef de produit.

- **À éviter :** consultation seule (dit ce qu'on ne peut pas faire, pas ce qu'on fait ; « lecture seule » garde son sens git pour un repository)
- **Voir aussi :** Profil fonctionnel (qui l'utilise), Super agent (à qui l'on pose les questions)

### OK

Clic unique par lequel l'utilisateur valide les changements qu'un agent propose à l'issue d'une conversation.
Il déclenche leur fusion dans la branche principale du vault.

- **Voir aussi :** Conversation (ce qu'il termine)

### Pastille de statut

Étiquette colorée qui montre d'un coup d'œil le statut d'un artefact, par exemple `active` ou `in-progress`.
Le code couleur est le même pour tous les types d'artefacts.

### Profil fonctionnel

Personne du métier qui travaille le produit sans outil de développeur : product owner, business analyst ou product manager, qui écrivent avec le super agent ; sponsor métier ou chef de produit, en mode question.
agf-studio existe pour lui porter git, la configuration de la méthode et les connexions.

- **À éviter :** utilisateur métier, fonctionnel (seul)
- **Voir aussi :** Mode question (l'usage du sponsor et du chef de produit), Garde-fou de la méthode (ce que le serveur applique à sa place)

### Progression de l'espace

Liste des types de la connaissance produit dans l'ordre que la méthode conseille, chacun fait ou à faire, visible des membres de l'espace.
Elle affiche « Documentation complète » quand chaque type a au moins un artefact ; elle guide et ne bloque ni une conversation ni une feature.

- **Voir aussi :** Espace (dont elle dit l'avancement), Setup guidé (qui mène l'espace jusque-là)

### Pseudonyme

Identifiant stable qui remplace le nom d'un utilisateur dans les données d'usage et dans les conversations gardées pour l'analyse.
Il peut se rapprocher de l'identité de l'utilisateur par les commits de sa conversation : la pseudonymisation peut donc se lever.

- **Voir aussi :** Conversation (dont il marque les messages)

### Repository lié

Repository de code que le vault déclare pour le produit et qu'agf-studio montre dans l'affichage des repositories du produit.

- **À éviter :** dépôt lié

### Setup guidé

Mise en route de l'espace pas à pas, comme un tutoriel qui explique chaque point au moment de le faire.
L'utilisateur de l'espace fait les connexions (jetons GitLab, repositories liés) comme les autres étapes, dans l'ordre qu'il veut.

- **Voir aussi :** Progression de l'espace (qui suit son avancement), Repository lié (choisi pendant les connexions), Tranche partagée (dont il fait partie)

### Super agent

Seul agent avec lequel l'utilisateur discute dans son espace, y compris à côté d'un artefact.
Il prend la voix des autres agents de la méthode selon la demande et écrit les artefacts de l'espace ; ce n'est pas le Supervisor de la méthode, qui n'écrit aucun artefact.

- **À éviter :** assistant, chatbot
- **Voir aussi :** Conversation (où il agit), Harnais (où il tourne)

### Tranche locale

Première partie livrée du produit : un seul espace, celui d'agf-studio, sur le poste, sans connexion, avec l'équipe pour utilisateurs.
On y lit le vault et on y fait écrire le super agent, avec relecture et « OK ».

- **Voir aussi :** Tranche partagée (la suite), Espace (celui-ci est déclaré dans la configuration du poste)

### Tranche partagée

Seconde partie du produit, sur serveur : connexion et habilitation, administration des jetons GitLab, chiffrement, mesure d'usage complète, journal des décisions, graphes, setup guidé et invitations.

- **Voir aussi :** Tranche locale (celle qui la précède)

### Trigramme

Code de trois lettres qui désigne un produit dans l'entreprise.
Dans agf-studio, un trigramme a un espace, un vault, et des utilisateurs de l'espace qui l'ouvrent.

- **Voir aussi :** Espace (ce que le trigramme ouvre dans agf-studio)

### Utilisateur de l'espace

Membre de l'espace qui fait tout : il saisit les deux jetons GitLab, lie et délie les repositories de code, suit le guide de premier usage, converse avec le super agent et approuve par « OK ».
C'est l'un des deux rôles de l'espace, avec le viewer ; il n'y a pas de rôle de tech lead dans le produit.

- **Voir aussi :** Membre de l'espace (le mot générique), Viewer de l'espace (l'autre rôle), Super agent, OK

### Viewer de l'espace

Membre de l'espace en lecture seule `[hypothèse]` : il lit la connaissance de l'espace, la progression et le résultat des conversations ; il ne saisit pas de jeton, ne lie pas de repository, ne démarre pas de conversation qui écrit et n'appuie pas sur « OK ».
Son périmètre exact n'est pas décidé (`prd#q25`).

- **Voir aussi :** Membre de l'espace (le mot générique), Utilisateur de l'espace (l'autre rôle), Progression de l'espace

## Décisions

- **d1** · 2026-10-20 · Les termes de l'ancienne direction (Admin, Approbation, Auditeur, Demande de modification, Export forensique, Journal d'approbations, Lecteur, Projet, Revue de gouvernance, Scénario d'acceptation réglementaire, Séparation des tâches, Statut de validation, Type d'approbation, Validateur, Validation à quatre yeux) sont retirés, et les termes d'agf-studio sont ajoutés.
  - Raison : Réorientation vers agf-studio (prd#d2), décision 1 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20) : le nouveau PRD n'emploie plus aucun de ces termes, et un terme ne reste que si le PRD l'emploie.
  - Décidé par : exécution headless
- **d2** · 2026-10-21 · Neuf termes sont ajoutés au glossaire : Conversation, Harnais, Membre de l'espace, OK, Progression de l'espace, Pseudonyme, Setup guidé, Tranche locale et Tranche partagée. Deux définitions sont corrigées : Super agent (le seul agent avec lequel l'utilisateur discute, qui prend la voix des autres agents et écrit les artefacts de l'espace, et n'est pas le Supervisor de la méthode, prd#d34) et Espace (dans la tranche locale, il est déclaré dans la configuration du poste et ne demande aucune connexion, prd#d32). [déclaré] (product owner d'agf-studio, 2026-10-21)
  - Raison : Les décisions prd#d30, prd#d31, prd#d32, prd#d13, prd#d28, prd#d34 et cap-administration#d4 à d6 emploient ces mots sans que le glossaire les définisse ; un lecteur pourrait les employer à tort ou prendre un synonyme. Chaque définition vient de ces décisions, rien n'est inventé.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d3** · 2026-10-21 · Deux termes sont ajoutés au glossaire : Agent de l'équipe (agent de la méthode configuré par et pour l'équipe d'un espace, visible comme un membre) et MCP (protocole par lequel un autre outil ou un autre agent lit ce qu'agf-studio montre). Le mot « insight » n'est pas ajouté : les textes français disent « demande du métier » et « opportunity », termes de la méthode. [déclaré] (product owner d'agf-studio, 2026-10-21, src-002)
  - Raison : Le PRD (prd#d38) et les opportunities opp-025 à opp-028 emploient ces deux mots, que le glossaire ne définissait pas ; un lecteur pourrait les prendre pour un autre sens ou employer un synonyme. Chaque définition vient de la déclaration du product owner, rien n'est inventé.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d4** · 2026-10-31 · Trois termes sont ajoutés au glossaire : Garde-fou de la méthode (règle d'agf-method que le serveur applique à la place de l'utilisateur), Mode question (lire le produit et interroger le vault par le super agent sans écrire) et Profil fonctionnel (product owner, business analyst, product manager, qui écrivent avec le super agent ; sponsor métier et chef de produit, en mode question).
  - Raison : La finalité réécrite du PRD (prd#d45) et ses utilisateurs (prd#d46) emploient ces trois mots, qu'un lecteur pourrait prendre pour des synonymes de contrôle, de lecture seule ou d'utilisateur métier ; définitions confirmées par le product owner d'agf-studio [déclaré] (2026-10-31).
  - Décidé par : PM
- **d5** · 2026-11-01 · Les termes « Utilisateur de l'espace » et « Viewer de l'espace » sont ajoutés, « Membre de l'espace » devient le mot générique pour les deux rôles, et « Setup guidé » et « Trigramme » ne parlent plus d'un tech lead.
  - Raison : Décision du product owner d'agf-studio [déclaré] (2026-11-01) : deux rôles, utilisateur de l'espace et viewer de l'espace (prd#d51).
  - Décidé par : product owner d'agf-studio
