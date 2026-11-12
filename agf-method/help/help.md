# agf-method en bref

Aide de la méthode, version 0.14.0.
Le Supervisor lit ce fichier en premier, puis ouvre le sujet dont la question a besoin.
Il décrit uniquement ce que la version 0.14.0 livre.

## La méthode en quelques lignes

agf-method aide une équipe produit à tenir, dans un vault versionné avec git, la description de son produit et de ses changements, en petits artefacts atomiques.
Le vault a deux dossiers : `product-knowledge/` décrit le produit (PRD, outcomes, product glossary, capabilities et requirements, journeys, design et experience, architecture, opportunities) et `product-delivery/` suit le travail en cours (features, stories, spikes, bugs) ; ces deux dossiers contiennent les artefacts, et `inbox/` est l'endroit où l'équipe dépose ce qu'elle a déjà.
Seuls les fichiers `.md` de `inbox/` sont versionnés, sauf dans `inbox/captures/`, où git garde aussi les captures d'écran, les exports et les PDF de 5 Mo au plus ; un fichier plus lourd reste hors du vault et se cite par un lien.
Chaque artefact a un seul agent responsable et n'est écrit que par son skill.
Tout est en français.
agf-method ne fait jamais de merge ni de push ; il sauvegarde votre travail dans git, sans rien vous demander, sur la branch principale (voir `git.md`).

## Qui fait quoi

| Agent | Rôle | Artefacts dont il est responsable |
|---|---|---|
| 🦸 Supervisor | Point d'entrée : explique la méthode, répond aux questions sur le produit en citant les artefacts, oriente vers le bon agent, fait le setup et personnalise | aucun |
| 📋 Product Manager (PM, PO) | Valeur et priorité : demandes du métier, choix de la next opportunity, PRD, outcomes, product glossary, features, onboarding d'un produit existant, brainstorming | opportunities, PRD, outcomes, product glossary, features |
| 📊 Business Analyst | Précision : capabilities, requirements et critères d'acceptation, découpage d'une feature en tickets | capabilities, requirements, tickets (story, spike, bug) |
| 🎨 UX Designer | Utilisateurs et interface : journeys, design, experience | journeys, design, experience |
| 🏗️ Architect | Architecture du produit, ADR, contraintes d'entreprise | architecture |
| 💻 Developer | Apporte le point de vue de l'implémentation dans les party modes et les revues ; la construction du code n'est pas dans cette version | aucun |

Le détail des menus est dans `agents.md`.

## Par où commencer

1. Installer agf-method (`install.md`).
   Une fois le setup fini, le Supervisor pose une seule question, avec trois réponses : « un nouveau produit », « un produit déjà existant » ou « en discuter d'abord ».
2. « Un nouveau produit » et « un produit déjà existant » commencent par « Démarrer un produit » avec le PM : le PRD d'abord, puis les capabilities avec le Business Analyst ; pour un produit existant, il lit aussi le code des repositories (`progressive-documentation.md`).
   « En discuter d'abord » garde le Supervisor en conversation, et il reproposera les trois réponses quand vous serez prêt.
3. Ensuite, noter les demandes du métier comme opportunities, choisir la prochaine, la transformer en feature puis la découper en stories, et décrire les utilisateurs et l'architecture, au rythme de l'équipe.

« Je ne sais pas par où continuer sur mon produit » : le Supervisor regarde l'état du vault, propose l'étape suivante et oriente vers l'agent concerné.
Le chemin d'une demande jusqu'aux stories est dans `path.md`.

## Quand ouvrir une nouvelle conversation

Une conversation longue remplit le contexte : chaque demande coûte plus cher et les réponses sont moins bonnes.
Ouvrez une nouvelle conversation quand vous changez de sujet, ou après une sauvegarde.
Rien n'est perdu : le travail est dans le vault et dans le session log, et le Supervisor reprend à partir du vault.

## Les sujets

Chaque sujet est un fichier de ce dossier, à ouvrir seulement quand la question le demande.

### La méthode en bref (ce fichier)

« c'est quoi agf-method ? », « qui fait quoi ? », « par où je commence ? », « je ne sais pas par où continuer sur mon produit ».

### Présentation de la méthode avec un exemple : le `README.md` à la racine du vault

« présente-moi la méthode », « donne-moi un exemple », « comment ça marche ? ».

### D'une demande aux stories : `path.md`

« comment passer d'une demande à une feature ? », « quelle est la next opportunity ? » (`agf-next-opportunity`), « quand écrire un requirement ? », « quand découper ? », « comment sait-on qu'une feature est couverte ? ».

### Les agents et leurs menus : `agents.md`

« à qui je m'adresse pour… ? », « comment changer d'agent ? », « comment revenir au Supervisor ? », « comment faire relire un artefact ? ».

### Les types d'artefacts : `artefacts.md`

Les types d'artefacts, leurs ID, statuts et liens ; PRD, product glossary et architecture ; décisions et questions ouvertes ; preuves et origines.
« c'est quoi une capability ? », « quelle différence entre opportunity et feature ? », « quels sont les statuts d'une story ? », « quand un ticket peut-il démarrer ? », « que veut dire `proposed` ? », « rédiger la DoR et la DoD ? », « qui valide une modification du PRD ? », « faut-il une merge request ? », « comment noter une décision ? », « comment remplacer une décision ? », « qu'est-ce qui bloque ma feature ? », « que veut dire [hypothèse] ? », « comment citer une source ? ».

### Les cycles de vie des artefacts : `cycles-de-vie.md`

Les statuts, les passages permis et les gates de chaque statut, type par type.
« quelles sont les gates pour qu'une feature soit `ready` ? », « que faut-il pour qu'un ticket soit `done` ? », « quelle est la DoR ? », « quelle est la DoD ? ».

### Les statuts expliqués, famille par famille : `statuts-besoin.md`, `statuts-specification.md`, `statuts-conception.md`, `statuts-livraison.md`

Ce que veut dire chaque statut en mots simples, qui le fait passer et ce qui le déclenche, pour le besoin (opportunity, outcome, source, PRD, product glossary), ce que fait le produit (capability, requirement, journey), la conception (design, experience, screen, architecture, ADR) et la livraison (feature, story, spike, bug).
« que veut dire `proposed` ? », « quand un requirement devient-il `active` ? », « qui fait passer une feature en `validated` ? », « pourquoi mon ticket ne peut-il pas être `ready` ? », « quelle différence entre `validated` et `dropped` ? », « pourquoi cet ADR est-il `superseded` ? ».

### Comment les artefacts sont reliés : `liens-artefacts.md`

Le schéma des liens, qui écrit chaque lien, et pourquoi on l'écrit d'un seul côté.
« comment une opportunity arrive-t-elle jusqu'aux stories ? », « qu'est-ce qui est relié à ce requirement ? », « comment remplacer un requirement ou un ADR ? », « qu'est-ce qu'une source ? ».

### Documenter un produit existant petit à petit : `progressive-documentation.md`

« faut-il tout documenter avant de commencer ? », « comment reprendre notre application en production ? », « on démarre sur une application en production, que dois-je faire ? », « où déposer mes documents ? ».

### Setup, update, prérequis : `install.md`

« comment installer agf-method ? », « comment faire une update ? », « un collègue arrive, que doit-il faire ? ».

### Sauvegarde dans git et git conflicts : `git.md`

« agf-method fait-il les commits ? », « j'ai un git conflict dans un artefact ».

### Personnaliser la méthode et ajouter ses skills : `customization.md`

« peut-on changer le template d'un artefact ? », « comment ajouter notre propre agent ou skill ? ».

### Les références de code et la lecture du code : `code.md`

« comment l'agent lit-il le code ? », « que veut dire repo:chemin ? », « y a-t-il un code graph ? ».

### Lire Neurones, créer son token d'accès : `neurones.md`

« comment lire une page de Neurones ? », « où trouver mon token ? », « la lecture de Neurones échoue ».

### Usage log, feedbacks et pseudonymisation : `privacy.md`

« qu'est-ce qui est enregistré sur moi ? », « comment donner un feedback ? ».

### Choisir un LLM, régler VS Code et Copilot CLI : `copilot.md`

« quel LLM choisir ? », « comment ne plus valider chaque modification ? », « comment autoriser les commandes ? », « Copilot CLI me demande une validation à chaque commande ».
