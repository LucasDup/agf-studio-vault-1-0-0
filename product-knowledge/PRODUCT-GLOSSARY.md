---
type: product-glossary
title: Product glossary — BMAD-IHM
status: active
template_version: 3
---

# Product glossary — BMAD-IHM

Ce glossaire donne les mots du domaine du produit, tels que le produit et ses utilisateurs les emploient.
Il ne décrit pas les données que le produit présente à ses utilisateurs : elles relèvent d'une capability du produit.
Les artefacts utilisent ces termes tels quels, sans synonyme.

### Admin

Rôle qui raccorde un dépôt Git à la plateforme, rattache les autres rôles aux groupes de l'annuaire de la banque et exploite le produit.
Il ne lit jamais le contenu des artefacts, pour que la configuration reste séparée de l'exploitation.

- **Voir aussi :** Projet (ce qu'il raccorde)

### Approbation

Décision d'un Validateur qui accepte le contenu d'un artefact, enregistrée dans le journal avec son type et l'identité de son auteur.
Elle vaut enregistrement d'audit horodaté et non signature électronique qualifiée.

- **À éviter :** signature (sens juridique distinct : la signature qualifiée est hors périmètre)
- **Voir aussi :** Journal d'approbations (où elle est consignée), Type d'approbation (sa nature), Validateur (qui la donne)

### Auditeur

Rôle de contrôle qui retrouve qui a validé quoi, consulte le journal du système et produit l'export forensique.
Il ne modifie rien, et ne peut pas être aussi Validateur.

- **Voir aussi :** Export forensique (ce qu'il produit), Validateur (rôle exclusif de celui-ci)

### Demande de modification

Objet de suivi, propre au produit, qu'un Validateur ou un Lecteur ouvre sur un artefact déjà terminé pour en proposer l'évolution.
Il garde un lien vers l'artefact d'origine, passe lui-même par une validation à quatre yeux et ne crée rien dans le dépôt Git.

- **À éviter :** change-proposal (nom technique), change (trop vague), Pull Request de modification (ce mécanisme a été écarté)
- **Voir aussi :** Validation à quatre yeux (qui la clôt)

### Export forensique

Archive signée qui rassemble le journal d'approbations, le journal du système, les références de commit et la preuve d'intégrité d'un projet.
Un auditeur externe peut la vérifier avec des outils courants, sans accès au produit.

- **À éviter :** export auditeur (même objet, nommé d'après son demandeur)
- **Voir aussi :** Auditeur (qui l'obtient), Journal d'approbations (son contenu principal)

### Journal d'approbations

Suite ordonnée des décisions de gouvernance où chaque entrée engage par hash la précédente, de sorte que toute altération soit détectable.
Il est archivé hors de la base du produit, et c'est lui qui fait foi de la décision, pas le dépôt Git.

- **Voir aussi :** Approbation (ce qu'il consigne), Export forensique (ce qui l'emporte hors du produit)

### Lecteur

Rôle de consultation : il lit les artefacts, leur historique et leurs métadonnées.
Il peut commenter uniquement pour répondre sur un artefact dont il est l'auteur du commit, et ouvrir une demande de modification.

- **À éviter :** viewer
- **Voir aussi :** Demande de modification (ce qu'il peut ouvrir)

### Projet

Dépôt Git d'artefacts BMad-Method raccordé à la plateforme par un Admin, avec ses accès et la correspondance entre rôles et groupes de l'annuaire.

- **Voir aussi :** Admin (qui le raccorde)

### Revue de gouvernance

Validation du contenu d'un artefact par des Validateurs dans le produit, une fois l'artefact fusionné dans la branche par défaut du dépôt.
Elle se distingue de la relecture technique que les développeurs font sur une Pull Request selon leurs règles habituelles.

- **Voir aussi :** Validation à quatre yeux (sa règle), Approbation (son résultat)

### Scénario d'acceptation réglementaire

Test que le produit doit réussir devant la Direction des Risques et de la Conformité : refus de l'auto-approbation, journal intact après suppression du dépôt, export vérifiable hors du système, traçabilité des demandes de modification.

- **À éviter :** ACR (sigle interne des sources)
- **Voir aussi :** Séparation des tâches (premier scénario), Export forensique (troisième scénario)

### Séparation des tâches

Règle qui interdit à un utilisateur d'approuver un artefact dont il est l'auteur du commit, et qui empêche un même utilisateur de cumuler des rôles opposés.
Le produit la fait respecter avant tout appel vers le dépôt Git, et trace chaque tentative refusée.

- **À éviter :** SoD (sigle anglais)
- **Voir aussi :** Validation à quatre yeux (règle qu'elle garantit)

### Statut de validation

Signal propre au produit qui dit si un artefact a atteint le seuil d'approbations requis pour que le développement puisse commencer.
Il repasse à non validé si le contenu de l'artefact change, et reste distinct du statut du cycle de vie écrit dans l'artefact et de l'état de la validation à quatre yeux.

- **À éviter :** statut dev-ready (nom de travail)
- **Voir aussi :** Validation à quatre yeux (dont il reprend le seuil)

### Type d'approbation

Nature de l'approbation donnée : Design, Compliance ou Architecture.
Sans lui, « approuvé » ne dit pas à quel titre l'artefact a été validé.

- **Voir aussi :** Approbation (dont il est un attribut)

### Validateur

Rôle qui commente, approuve ou rejette les artefacts qu'il n'a pas rédigés, et ouvre des demandes de modification.
Il ne peut pas être aussi Auditeur.

- **À éviter :** approbateur, reviewer (désigne aussi le relecteur d'une Pull Request)
- **Voir aussi :** Approbation (ce qu'il donne), Séparation des tâches (ce qui le borne)

### Validation à quatre yeux

Exigence qu'au moins deux personnes distinctes valident un contenu avant qu'il soit considéré comme validé, appliquée dès la conception et non aux seules transactions.

- **À éviter :** maker-checker (terme des transactions bancaires)
- **Voir aussi :** Séparation des tâches (sa garantie), Revue de gouvernance (où elle s'applique)
