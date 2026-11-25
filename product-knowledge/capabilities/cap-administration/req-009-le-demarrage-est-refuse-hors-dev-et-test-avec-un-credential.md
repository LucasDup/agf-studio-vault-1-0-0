---
id: req-009
type: requirement
title: Le démarrage est refusé hors dev et test avec un credential de développement
status: retired
template_version: 1
kind: functional
provenance: null
slice: null
opportunities:
  - opp-004
features: []
replaces: null
adrs:
  - adr-013
---

# req-009 · Le démarrage est refusé hors dev et test avec un credential de développement

## Requirement

Si le profil actif n'est ni `dev` ni `test` et que le mot de passe du rôle d'écriture du journal d'approbations garde sa valeur de développement, alors le système doit refuser de démarrer en nommant la variable `EVENT_LOG_WRITER_DB_PASSWORD`.

## Critères d'acceptation

### ac1 · Variable absente hors dev et test

```gherkin
Étant donné le profil actif « prod »
Et la variable EVENT_LOG_WRITER_DB_PASSWORD non positionnée
Quand le back end démarre
Alors le démarrage échoue avec un code de sortie non nul
Et le message d'erreur nomme EVENT_LOG_WRITER_DB_PASSWORD
Et le message d'erreur ne contient pas la valeur de développement du mot de passe
Et aucun port HTTP n'est ouvert
```

### ac2 · Valeur de développement positionnée explicitement

```gherkin
Étant donné le profil actif « prod »
Et la variable EVENT_LOG_WRITER_DB_PASSWORD positionnée à la valeur de développement
Quand le back end démarre
Alors le démarrage échoue avec un code de sortie non nul
Et le message d'erreur nomme EVENT_LOG_WRITER_DB_PASSWORD
```

### ac3 · Valeur propre à l'environnement

```gherkin
Étant donné le profil actif « prod »
Et la variable EVENT_LOG_WRITER_DB_PASSWORD positionnée à une valeur différente de celle de développement
Quand le back end démarre
Alors le back end démarre
Et le point de santé du back end répond « UP »
```

### ac4 · Profils dev et test

```gherkin
Étant donné le profil actif « dev »
Et la variable EVENT_LOG_WRITER_DB_PASSWORD non positionnée
Quand le back end démarre
Alors le back end démarre
```

## Hors périmètre

- Les autres valeurs de développement par défaut de la configuration (mot de passe de la base principale, jeton Vault) ne sont pas couvertes ici.

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
