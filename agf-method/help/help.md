# agf-method en bref

Aide de la méthode, version 1.0.0.
Le Supervisor lit ce fichier en premier, puis ouvre le sujet dont la question a besoin.
Il décrit uniquement ce que la version 1.0.0 livre.

## La méthode en quelques lignes

agf-method aide une équipe produit à tenir, dans un vault versionné avec git, la description de son produit et de ses changements, en petits artefacts atomiques.
Le vault a deux dossiers : `product-knowledge/` décrit le produit (PRD, outcomes, product glossary, capabilities et requirements, journeys, design et experience, architecture, opportunities) et `product-delivery/` suit le travail en cours (features, stories, spikes, bugs) ; ces deux dossiers contiennent les artefacts, et `inbox/` est l'endroit où l'équipe dépose ce qu'elle a déjà.
Seuls les fichiers `.md` de `inbox/` sont versionnés, sauf dans `inbox/captures/`, où git garde aussi les captures d'écran, les exports et les PDF de 5 Mo au plus ; un fichier plus lourd reste hors du vault et se cite par un lien.
Chaque artefact a un seul agent responsable et n'est écrit que par son skill, sauf la cartographie des capabilities du PRD, générée par `agf-method links index --into-prd`.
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
3. Ensuite, suivre la recette de `path.md` : la fondation, puis le savoir, puis la livraison ; le Supervisor offre la prochaine étape à chaque session.
4. Ensuite, noter les demandes du métier comme opportunities, choisir la prochaine, la transformer en feature puis la découper en stories, et décrire les utilisateurs et l'architecture, au rythme de l'équipe.

« Je ne sais pas par où continuer sur mon produit » : le Supervisor regarde l'état du vault, propose l'étape suivante et oriente vers l'agent concerné.
Le chemin d'une demande jusqu'aux stories est dans `path.md`.

## Deux pistes : le savoir et la livraison

Une session travaille sur une seule piste, et sur un seul sujet.
Le test : « voulons-nous que le produit se comporte autrement ? »

- **Non : la piste du savoir.** On décrit le produit tel qu'il est ou tel qu'il est voulu : le PRD, le product glossary, les capabilities et leurs requirements, les journeys, le design et l'experience, l'architecture.
  Elle écrit dans `product-knowledge/`.
- **Oui : la piste de la livraison.** On change le produit : une opportunity devient une feature, puis des stories, des spikes et des bugs.
  Elle écrit dans `product-delivery/`.
- **Le pont.** Quand une feature est `done`, ses requirements deviennent `active` et ses décisions valables pour tout le produit sont reportées dans le PRD ou l'architecture : la livraison nourrit le savoir.

Le Supervisor oriente une demande par ce test.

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

### Pour les testeurs : `testeurs.md`

« à quoi correspond une règle, un CA, un cas de test ? », « que veulent dire SOURCE, IA, À CONFIRMER ? », « que sont Non couverte, Partielle, Attendue ? », « à quoi servent `provenance` et Sources ? ».

### La recette et d'une demande aux stories : `path.md`

« comment suivre la recette, étape par étape ? », « comment passer d'une demande à une feature ? », « quelle est la next opportunity ? » (`agf-next-opportunity`), « quand écrire un requirement ? », « quand découper ? », « comment sait-on qu'une feature est couverte ? ».

### Les agents et leurs menus : `agents.md`

« à qui je m'adresse pour… ? », « comment changer d'agent ? », « comment revenir au Supervisor ? », « comment faire relire un artefact ? ».

### Les types d'artefacts : `artefacts.md`

Les types d'artefacts, leurs ID, statuts et liens ; PRD, product glossary et architecture ; décisions et questions ouvertes.
« quelle différence entre opportunity et feature ? », « quels sont les statuts d'une story ? », « quand un ticket peut-il démarrer ? », « que veut dire `proposed` ? », « rédiger la DoR et la DoD ? », « qui valide une modification du PRD ? », « faut-il une merge request ? », « comment noter une décision ? », « comment remplacer une décision ? », « qu'est-ce qui bloque ma feature ? ».

### Qu'est-ce qu'une capability ? : `capabilities.md`

Ce qu'est une capability, un exemple et un contre-exemple.
« c'est quoi une capability ? », « une capability, est-ce une feature ? ».

### Voir la roadmap et l'avancement

Ces réponses viennent des commandes, pas d'un fichier d'aide : `agf-method links roadmap` pour « montre-moi la roadmap », `agf-method links progress` pour « où en est mon vault ? » et `agf-method links delivered` pour ce qui est livré.

### Qu'est-ce qu'un outcome ? : `outcome.md`

Ce qu'est un outcome et ce qu'il contient, un exemple et un contre-exemple.
« c'est quoi un outcome ? », « quelle différence entre un outcome et un indicateur ? », « mon indicateur est-il un outcome ? ».

### Les origines des preuves : `origines.md`

Les cinq étiquettes d'origine, un exemple de chacune et quand la choisir, la règle d'une hypothèse, la façon de citer une source.
« que veut dire [hypothèse] ? », « quelle étiquette choisir ? », « comment garder une hypothèse ? », « comment citer une source ? ».

### Les cycles de vie des artefacts : `cycles-de-vie.md`

Les statuts, les passages permis et les gates de chaque statut, type par type.
« quelles sont les gates pour qu'une feature soit `ready` ? », « que faut-il pour qu'un ticket soit `done` ? », « quelle est la DoR ? », « quelle est la DoD ? ».

### Les statuts expliqués, famille par famille : `statuts-besoin.md`, `statuts-specification.md`, `statuts-conception.md`, `statuts-livraison.md`

Ce que veut dire chaque statut en mots simples, qui le fait passer et ce qui le déclenche, pour le besoin (opportunity, outcome, PRD, product glossary), ce que fait le produit (capability, requirement, journey), la conception (design, experience, screen, architecture, ADR) et la livraison (feature, story, spike, bug).
« que veut dire `proposed` ? », « quand un requirement devient-il `active` ? », « qui fait passer une feature en `validated` ? », « pourquoi mon ticket ne peut-il pas être `ready` ? », « quelle différence entre `validated` et `dropped` ? », « pourquoi cet ADR est-il `superseded` ? ».

### Comment les artefacts sont reliés : `liens-artefacts.md`

Le schéma des liens, qui écrit chaque lien, et pourquoi on l'écrit d'un seul côté.
« comment une opportunity arrive-t-elle jusqu'aux stories ? », « qu'est-ce qui est relié à ce requirement ? », « comment remplacer un requirement ou un ADR ? », « qu'est-ce qu'une source ? ».

### Documenter un produit existant petit à petit : `progressive-documentation.md`

« faut-il tout documenter avant de commencer ? », « comment reprendre notre application en production ? », « on démarre sur une application en production, que dois-je faire ? », « où déposer mes documents ? ».

### Setup, update, prérequis : `install.md`

« comment installer agf-method ? », « comment faire une update ? », « un collègue arrive, que doit-il faire ? ».

### Sauvegarde dans git et git conflicts : `git.md`

« agf-method fait-il les commits ? », « j'ai un git conflict dans un artefact », « un collègue a fusionné sa branch, que faire ? ».

### Personnaliser la méthode et ajouter ses skills : `customization.md`

« peut-on changer le template d'un artefact ? », « comment ajouter notre propre agent ou skill ? ».

### Les références de code et la lecture du code : `code.md`

« comment l'agent lit-il le code ? », « que veut dire repo:chemin ? », « y a-t-il un code graph ? ».

### Lire Neurones, créer son token d'accès : `neurones.md`

« comment lire une page de Neurones ? », « où trouver mon token ? », « la lecture de Neurones échoue ».

### Usage log, feedbacks et pseudonymisation : `privacy.md`

« qu'est-ce qui est enregistré sur moi ? », « comment donner un feedback ? ».

### Régler VS Code et Copilot CLI : `copilot.md`

« comment ne plus valider chaque modification ? », « comment autoriser les commandes ? », « Copilot CLI me demande une validation à chaque commande ».
