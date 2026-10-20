---
type: product-glossary
title: Product glossary — agf-studio
status: active
template_version: 3
---

# Product glossary — agf-studio

Ce glossaire donne les mots du domaine du produit, tels que le produit et ses utilisateurs les emploient.
Il ne décrit pas les données que le produit présente à ses utilisateurs : elles relèvent d'une capability du produit.
Les artefacts utilisent ces termes tels quels, sans synonyme.

### Diff en ligne

Présentation d'un changement de texte où les passages ajoutés et retirés se voient dans le texte même de l'artefact, sans syntaxe technique.
Elle se lit sans connaître git.

- **À éviter :** patch (nom technique), diff unifié (format de ligne de commande)
- **Voir aussi :** Historique d'un artefact (où elle s'affiche)

### Espace

Ce sur quoi un utilisateur se connecte dans agf-studio pour travailler un produit.
Un espace donne accès aux agents de la méthode, aux skills et à leur personnalisation, à la connaissance produit et à la livraison du produit, et aux liens vers ses sources externes.

- **À éviter :** workspace (mot anglais)
- **Voir aussi :** Super agent (l'agent d'accueil de l'espace)

### Graphe global

Vue de tous les artefacts d'un vault comme un réseau, un point par artefact et un trait par lien.
Elle sert à parcourir le vault plus qu'à répondre à une question précise.

- **À éviter :** cartographie
- **Voir aussi :** Graphe local (sa version centrée sur un artefact)

### Graphe local

Vue des artefacts reliés à l'artefact qu'on lit, dans les deux sens, affichée à côté de lui.
Elle répond à « d'où vient cet artefact, et qu'est-ce qui en dépend ? ».

- **Voir aussi :** Graphe global (sa version qui couvre tout le vault)

### Historique d'un artefact

Suite des modifications d'un artefact au fil du temps, avec qui l'a modifié et quand, tirée de l'historique git du vault.
Elle ne se confond pas avec les fichiers d'historique de la méthode, qui gardent les décisions remplacées et les questions closes.

- **Voir aussi :** Diff en ligne (comment ses changements se lisent), Journal des décisions (ce que gardent les fichiers d'historique de la méthode)

### Journal des décisions

Vue, du plus récent au plus ancien, des décisions remplacées et des questions closes d'un produit, tirée de `product-delivery/history/`.
Elle dit ce qui a été décidé, quand, pourquoi et par quel rôle, et ce que cette décision remplace.

- **À éviter :** journal d'audit (renvoie à la chaîne de preuve de BMAD-IHM, hors périmètre)
- **Voir aussi :** Historique d'un artefact (autre suite de changements, tirée de git)

### Pastille de statut

Étiquette colorée qui montre d'un coup d'œil le statut d'un artefact, par exemple `active` ou `in-progress`.
Le code couleur est le même pour tous les types d'artefacts.

### Repository lié

Repository de code que le vault déclare pour le produit et qu'agf-studio montre dans l'affichage des repositories du produit.

- **À éviter :** dépôt lié

### Super agent

Agent d'accueil de la méthode, le Supervisor, avec lequel un utilisateur discute dans son espace, y compris à côté d'un artefact, pour agir sur cet artefact.

- **À éviter :** assistant, chatbot

### Trigramme

Code de trois lettres qui désigne un produit dans l'entreprise.
Dans agf-studio, un trigramme a un espace, un vault et un tech lead qui ouvre cet espace.

- **Voir aussi :** Espace (ce que le trigramme ouvre dans agf-studio)

## Décisions

- **d1** · 2026-10-20 · Les termes de l'ancienne direction (Admin, Approbation, Auditeur, Demande de modification, Export forensique, Journal d'approbations, Lecteur, Projet, Revue de gouvernance, Scénario d'acceptation réglementaire, Séparation des tâches, Statut de validation, Type d'approbation, Validateur, Validation à quatre yeux) sont retirés, et les termes d'agf-studio sont ajoutés.
  - Raison : Réorientation vers agf-studio (prd#d2), décision 1 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20) : le nouveau PRD n'emploie plus aucun de ces termes, et un terme ne reste que si le PRD l'emploie.
  - Décidé par : exécution headless
