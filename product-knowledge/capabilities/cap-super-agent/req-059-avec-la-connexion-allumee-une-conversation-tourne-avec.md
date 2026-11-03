---
id: req-059
type: requirement
title: "Avec la connexion allumée, une conversation tourne avec le jeton de son utilisateur et « OK » pousse le vault"
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features:
  - ftr-008
replaces: null
adrs:
  - adr-005
  - adr-025
---

# req-059 · Avec la connexion allumée, une conversation tourne avec le jeton de son utilisateur et « OK » pousse le vault

## Requirement

Tant que la connexion du poste est allumée, le système doit faire tourner chaque conversation avec le jeton GitHub de l'utilisateur qui l'a ouverte, écrire ses commits sous l'identité de cet utilisateur et, au « OK », pousser la branche principale du vault avec le jeton du vault avant de déclarer la fusion faite.
Si la branche distante ne se relit pas, si le push est refusé ou si l'espace n'a pas de jeton du vault utilisable, alors le système ne doit laisser aucune fusion dans le clone du poste et doit le dire dans la conversation, les changements restant à relire.

## Critères d'acceptation

### ac1 · La conversation tourne avec le jeton de son utilisateur

```gherkin
Étant donné « dev-a » connecté par son jeton, qui ouvre une conversation dans l'espace démo
Quand le super agent répond
Alors la session de l'agent tourne avec le jeton de la session de « dev-a » qui l'a lancée
Et avec aucun autre jeton GitHub
```

### ac2 · Un jeton que Copilot refuse

```gherkin
Étant donné « dev-a » connecté par un jeton que Copilot refuse, faute de la permission « Copilot Requests », parce que le jeton appartient à une organisation, ou parce que le compte n'a pas de licence Copilot
Quand il envoie un message au super agent
Alors la conversation dit que Copilot refuse le jeton, avec la cause donnée par Copilot
Et rien n'est écrit dans le vault
```

### ac3 · « OK » pousse la branche principale

```gherkin
Étant donné une conversation de l'espace démo dont l'espace a un jeton du vault valide
Quand l'utilisateur clique sur « OK »
Alors la branche principale distante est relue, les changements y sont fusionnés et la branche principale est poussée
Et la fusion n'est dite faite qu'une fois le push accepté
```

### ac4 · Un push refusé annule la fusion

```gherkin
Étant donné une conversation dont le push de la branche principale est refusé par GitLab
Quand l'utilisateur clique sur « OK »
Alors la fusion est annulée dans le clone du poste
Et la conversation dit que le vault n'a pas été poussé, avec la raison donnée par GitLab
Et les changements restent à relire
```

### ac5 · Un espace sans jeton du vault utilisable

```gherkin
Étant donné l'espace démo dont le jeton du vault est absent, expiré ou à saisir de nouveau
Quand l'utilisateur clique sur « OK »
Alors rien n'est fusionné
Et la conversation demande de saisir le jeton du vault, avec un accès direct à sa saisie
Et les changements restent à relire
```

### ac6 · L'auteur des commits

```gherkin
Étant donné « dev-a », d'identifiant GitHub 1234, connecté par son jeton
Quand la conversation produit un commit
Alors l'auteur du commit est le nom du compte, ou « dev-a » à défaut, avec l'adresse « 1234+dev-a@users.noreply.github.com »
```

### ac7 · Une session fermée pendant un tour

```gherkin
Étant donné un tour du super agent en cours dans une conversation de « dev-a »
Quand la session de « dev-a » se ferme, par déconnexion, expiration ou nouvelle connexion
Alors le tour est interrompu comme par « Interrompre », sans commit partiel
Et seul « dev-a », reconnecté, peut reprendre cette conversation, qui tourne alors avec le jeton de sa nouvelle session
Et l'ancien jeton n'est plus dans aucun conteneur
```

### ac8 · La branche distante ne se relit pas

```gherkin
Étant donné une conversation de l'espace démo, et GitLab injoignable ou qui refuse le jeton du vault à la relecture
Quand l'utilisateur clique sur « OK »
Alors rien n'est fusionné
Et la conversation donne la raison
Et les changements restent à relire
```

### ac9 · Un push sans réponse

```gherkin
Étant donné un push de la branche principale qui ne reçoit pas de réponse dans le délai
Quand le délai est dépassé
Alors la branche distante est relue
Et la fusion est dite faite si la branche distante la contient, annulée sinon
```

### ac10 · Un compte retiré de la liste

```gherkin
Étant donné « dev-a », retiré de la liste du trigramme démo pendant une conversation
Quand il clique sur « OK »
Alors rien n'est fusionné
Et un message dit qu'il faut demander l'accès à l'espace
```

### ac11 · Un secret dans les changements

```gherkin
Étant donné un tour du super agent dont les changements contiennent le jeton de la session ou un secret reconnu
Quand le tour se termine
Alors aucun commit n'est fait
Et la conversation dit qu'un secret a été trouvé dans les changements, sans le montrer
```

### ac12 · Connexion éteinte avec un jeton du vault configuré

```gherkin
Étant donné le poste avec la connexion éteinte, dont la configuration donne un jeton du vault valide
Quand l'utilisateur clique sur « OK » dans une conversation
Alors la branche principale distante est relue, les changements y sont fusionnés et la branche principale est poussée, comme connexion allumée
Et l'auteur du commit est celui de la configuration git du poste
```

## Hors périmètre

- La conversation avec la connexion éteinte sans jeton du vault : `ftr-002`, qui fusionne dans le clone sans push et prend le jeton Copilot du poste ; avec un jeton du vault configuré, « OK » pousse comme ici (ac12, `adr-025`, `prd#d44`).
- Le push de la branche de conversation à chaque tour, que `adr-024` fait sur le serveur : sur le poste, seule la branche principale est poussée, au « OK » `[hypothèse]`.
