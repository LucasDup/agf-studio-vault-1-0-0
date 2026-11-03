---
id: req-058
type: requirement
title: Se connecter sur le poste en collant un jeton GitHub personnel
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features:
  - ftr-007
replaces: null
adrs:
  - adr-005
  - adr-025
---

# req-058 · Se connecter sur le poste en collant un jeton GitHub personnel

## Requirement

Quand l'utilisateur colle un jeton GitHub fine-grained de son compte sur l'écran de connexion du poste, le système doit l'identifier par ce jeton, garder le jeton le temps de la session sans jamais le réafficher, et l'oublier à la déconnexion.
Si le jeton n'est pas un jeton fine-grained, si GitHub le refuse ou si GitHub ne répond pas, alors le système doit refuser la connexion en disant laquelle de ces causes s'applique, sans montrer aucun espace.
Si la session dépasse sa durée maximale ou si GitHub ne reconnaît plus le jeton à une revérification, alors le système doit fermer la session et ramener à l'écran de connexion.

## Critères d'acceptation

### ac1 · Un jeton valide connecte l'utilisateur

```gherkin
Étant donné un jeton GitHub fine-grained valide du compte « dev-a »
Quand l'utilisateur le colle dans le champ du jeton et valide
Alors il est connecté sous l'identité « dev-a »
Et le champ du jeton est vidé et sa valeur n'est plus affichée nulle part
```

### ac2 · Un jeton refusé par GitHub

```gherkin
Étant donné un jeton GitHub fine-grained invalide, révoqué ou expiré
Quand l'utilisateur le colle et valide
Alors la connexion est refusée avec un message qui dit que GitHub a refusé le jeton
Et aucun espace n'est affiché
```

### ac3 · Un jeton classique est refusé

```gherkin
Étant donné un jeton GitHub classique, qui ne commence pas par « github_pat_ »
Quand l'utilisateur le colle et valide
Alors la connexion est refusée avec un message qui demande un jeton fine-grained
Et GitHub n'est pas appelé
```

### ac4 · GitHub injoignable, en erreur ou à sa limite de requêtes

```gherkin
Étant donné que GitHub ne répond pas dans le délai, répond par une erreur de serveur ou par sa limite de requêtes
Quand l'utilisateur colle un jeton et valide
Alors la connexion est refusée avec un message qui dit que GitHub est injoignable
Mais il ne dit pas que le jeton est refusé
```

### ac5 · La déconnexion oublie le jeton

```gherkin
Étant donné un utilisateur connecté par un jeton
Quand il se déconnecte
Alors l'écran de connexion s'affiche avec un champ du jeton vide
Et une requête faite avec l'ancienne session est refusée
```

### ac6 · L'arrêt du back end oublie le jeton

```gherkin
Étant donné un utilisateur connecté par un jeton
Quand le back end est arrêté puis relancé
Alors l'utilisateur doit coller de nouveau un jeton pour se connecter
```

### ac7 · Une session a une durée maximale

```gherkin
Étant donné un utilisateur connecté depuis plus de 8 heures
Quand il fait une action dans agf-studio
Alors l'écran de connexion s'affiche avec un message qui dit que la session a expiré
```

### ac8 · Un jeton révoqué pendant la session

```gherkin
Étant donné un utilisateur connecté dont le jeton a été révoqué sur GitHub, et dont la dernière vérification date de plus de 15 minutes
Quand il fait une action dans agf-studio
Alors l'écran de connexion s'affiche avec un message qui dit que la session a expiré
Et aucun contenu de l'espace n'est affiché
```

### ac9 · Un jeton vide ou entouré d'espaces

```gherkin
Étant donné un jeton valide collé avec des espaces ou un retour à la ligne autour
Quand l'utilisateur valide
Alors les espaces autour sont retirés et l'utilisateur est connecté
Mais un champ vide après ce retrait est refusé avec un message qui demande un jeton, sans appel à GitHub
```

### ac10 · Une nouvelle connexion remplace la précédente

```gherkin
Étant donné un utilisateur connecté sous « dev-a » dans ce navigateur
Quand il colle le jeton de « dev-b » sur l'écran de connexion et valide
Alors il est connecté sous « dev-b »
Et la session de « dev-a » et son jeton sont effacés
```

### ac11 · Une session perdue ramène à la connexion

```gherkin
Étant donné un onglet ouvert sur un espace, dont la session a été fermée dans un autre onglet
Quand l'utilisateur fait une action dans cet onglet
Alors l'écran de connexion s'affiche
Et le contenu de l'espace déjà affiché est retiré
```

### ac12 · La connexion désactivée

```gherkin
Étant donné un poste dont la configuration n'active pas la connexion
Quand l'utilisateur ouvre agf-studio
Alors l'espace déclaré s'ouvre sans écran de connexion, comme avant la connexion
Et ni l'écran de connexion ni la saisie des jetons GitLab ne sont proposés
```

### ac13 · GitHub injoignable à une revérification

```gherkin
Étant donné un utilisateur connecté dont la dernière vérification date de plus de 15 minutes, et GitHub injoignable
Quand il fait une action dans agf-studio
Alors l'action échoue avec un message qui dit que GitHub est injoignable
Mais la session reste ouverte
```

## Hors périmètre

- L'appartenance à l'organisation de l'entreprise : un jeton du compte ne la lit pas ; sur le poste, la liste de logins de la configuration en tient lieu, raccourci supposé pour démarrer (`adr-005`, `prd#d41`) ; elle reste à la tranche partagée (`req-041`, `ftr-001`).
- Les espaces que l'utilisateur connecté peut ouvrir : `req-042`.
- L'usage du jeton par les conversations : `req-059`, dans `ftr-008`.
- La connexion par le SSO de l'entreprise : tranche partagée (`ftr-001`, `adr-003`, `spk-002`).
