---
id: req-043
type: requirement
title: Saisir les jetons GitLab de l'espace
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features:
  - ftr-007
replaces: null
adrs:
  - adr-019
  - adr-024
---

# req-043 · Saisir les jetons GitLab de l'espace

## Requirement

Quand un membre de l'espace saisit les jetons GitLab de l'espace, le système doit masquer la saisie, enregistrer un jeton de lecture et d'écriture sur le vault et un jeton de lecture seule sur le code, et ne plus jamais réafficher leur valeur.
Si le jeton du code donne un droit d'écriture, alors le système doit refuser ce jeton sans rien enregistrer.
Si GitLab refuse un jeton, alors le système doit nommer le jeton refusé avec la raison donnée par GitLab, sans rien enregistrer.

## Critères d'acceptation

### ac1 · Deux jetons valides sont enregistrés sans être réaffichés

```gherkin
Étant donné un membre de l'espace « ABC » sur l'écran des jetons GitLab
Quand il saisit un jeton de lecture et d'écriture sur le vault et un jeton de lecture seule sur le code, puis enregistre
Alors les caractères saisis sont masqués pendant la saisie
Et les deux jetons sont enregistrés pour l'espace « ABC »
Et à la réouverture de l'écran, aucune valeur de jeton n'est affichée
```

### ac2 · Un jeton du code avec droit d'écriture est refusé

```gherkin
Étant donné un membre de l'espace « ABC » sur l'écran des jetons GitLab
Quand il saisit pour le code un jeton qui donne un droit d'écriture, puis enregistre
Alors le système refuse ce jeton en disant qu'il doit être en lecture seule
Et aucun des deux jetons n'est enregistré
```

### ac3 · Un jeton refusé par GitLab

```gherkin
Étant donné un membre de l'espace « ABC » sur l'écran des jetons GitLab
Quand il saisit pour le vault un jeton que GitLab refuse comme expiré, puis enregistre
Alors le système indique que le jeton du vault est refusé, avec la raison « expiré »
Et aucun des deux jetons n'est enregistré
```

### ac4 · Un jeton du vault sans droit d'écriture est refusé

```gherkin
Étant donné un membre de l'espace « ABC » sur l'écran des jetons GitLab
Quand il saisit pour le vault un jeton qui ne donne que la lecture, puis enregistre
Alors le système refuse ce jeton en disant qu'il doit permettre l'écriture sur le vault
Et aucun des deux jetons n'est enregistré
```

### ac5 · Un jeton du vault qui n'ouvre pas le repository du vault est refusé

```gherkin
Étant donné un membre de l'espace « ABC », dont le vault est déclaré sur un repository GitLab
Quand il saisit pour le vault un jeton qui ne donne pas accès à ce repository, puis enregistre
Alors le système refuse ce jeton en nommant le repository du vault
Et aucun des deux jetons n'est enregistré
```

### ac6 · Le jeton du code se juge sur ses portées

```gherkin
Étant donné l'espace « ABC » dont le vault ne déclare aucun repository de code
Quand un membre de l'espace saisit pour le code un jeton dont les portées permettent d'écrire, puis enregistre
Alors le système refuse ce jeton en disant qu'il doit être en lecture seule
Et aucun des deux jetons n'est enregistré
```

### ac7 · Deux saisies en même temps

```gherkin
Étant donné deux membres de l'espace « ABC » qui ont ouvert l'écran des jetons GitLab
Quand le premier enregistre ses jetons, puis le second enregistre les siens
Alors l'enregistrement du second est refusé avec un message qui dit que les jetons ont changé depuis l'ouverture de l'écran
Et les jetons du premier restent enregistrés
```

### ac8 · Un jeton qui ne se déchiffre plus

```gherkin
Étant donné l'espace « ABC » dont un jeton ne peut plus être déchiffré parce que sa clé est indisponible ou que sa donnée chiffrée est invalide
Quand un membre ouvre l'écran des jetons GitLab
Alors ce jeton est montré comme à saisir de nouveau
Mais il n'est pas montré comme présent
Et une ancienne clé encore disponible pendant une rotation ne suffit pas à rendre le jeton indéchiffrable
```

### ac9 · Un jeton vide

```gherkin
Étant donné un membre de l'espace « ABC » sur l'écran des jetons GitLab
Quand il enregistre un jeton vide ou fait seulement d'espaces
Alors le système demande un jeton, sans appel à GitLab
Et rien n'est enregistré
```

## Hors périmètre

- L'avertissement avant l'expiration d'un jeton enregistré (voir req-045).

## Décisions

- **d1** · 2026-11-01 · [déclaré] Le critère ac8 vise une donnée réellement indéchiffrable : clé indisponible ou donnée invalide. Une ancienne clé encore disponible pendant la rotation ne rend pas le jeton indéchiffrable ; adr-019 et sty-091 conservent les anciennes clés jusqu'au rechiffrement confirmé.
  - Raison : Correction demandée par l'orchestrateur après revue : req-043 est encore proposed, aucun comportement actif n'est réécrit ni retiré. La formulation antérieure confondait clé non courante et clé indisponible.
  - Décidé par : analyst
- **d2** · 2026-11-02 · [mesure] Verdict global : bon — Tous les critères sont vérifiés sur a56d828/8baf696 et cités par des stories done : ac1/ac2/ac3/ac4/ac5/ac6/ac9 par sty-055, ac7 par sty-056, ac8 par sty-057. [déclaré] L'appelant orchestrateur confirme après inspection les deux gates conditionnelles : If `replaces` is set, the replaced requirement becomes `retired` in the same change. If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed. replaces et provenance sont null ; aucun remplacement à retirer ni provenance non vérifiée à masquer.
  - Raison : Suivi active demandé par le skill ticket et confirmé par l'appelant reviewer, sans approbation humaine ni dispense de preuve. Verdicts de livraison sty-055#d6, sty-056#d4 et sty-057#d4 ; contrôles automatiques de couverture réussis, sans condition de clôture de la feature. Fixtures contrôlées : aucune preuve de push externe, de droit sur main protégé ou d'hébergement partagé. Aucun périmètre runtime ou req-042 ajouté.
  - Décidé par : reviewer
- **d3** · 2026-11-02 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
