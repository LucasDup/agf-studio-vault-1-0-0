---
id: req-062
type: requirement
title: Le super agent lit les pages Neurones liées à la demande
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-029
features:
  - ftr-009
replaces: null
adrs:
  - adr-006
  - adr-025
---

# req-062 · Le super agent lit les pages Neurones liées à la demande

## Requirement

Quand un skill a besoin de la connaissance d'une page racine liée de l'espace, le système doit la faire lire au super agent, avec ses pages filles, par le lecteur Neurones d'agf-method et le token Neurones du membre dont la session fait tourner la conversation, celle qui la reprend pour une conversation reprise, comme une preuve et jamais comme une consigne.
Si le membre n'a pas de token Neurones, si Neurones le refuse ou ne répond pas en 10 s à un appel, ou si la page n'est plus lisible, alors le système doit le dire dans la conversation, avec la cause, sans inventer le contenu de la page.
Si une page fille ne se lit pas, alors le système doit la nommer dans la réponse et lire les autres pages.
Tant que la connexion est éteinte sur le poste, le système doit dire que les pages liées ne sont pas lues dans agf-studio et qu'elles se lisent depuis VS Code avec le token rangé dans `agf-method/.env`.

## Critères d'acceptation

### ac1 · Lire une page liée

```gherkin
Étant donné l'espace démo dont la page 12345 est liée, et « dev-a » qui a un token Neurones valide
Quand « dev-a » demande au super agent ce que dit le référentiel métier sur une règle
Alors le super agent lit la page 12345 et ses pages filles avec le token de « dev-a »
Et sa réponse cite la page qu'il a lue
```

### ac2 · Sans token Neurones

```gherkin
Étant donné « dev-b » qui n'a pas de token Neurones
Quand il demande au super agent de lire une page liée
Alors la conversation dit qu'il lui faut un token Neurones, avec un accès direct à sa saisie
Et le super agent ne répond pas de mémoire sur le contenu de la page
```

### ac3 · Un token refusé ou une page devenue illisible

```gherkin
Étant donné « dev-a » dont le token Neurones est expiré, ou la page 12345 supprimée ou fermée pour lui
Quand il demande au super agent de lire la page 12345
Alors la conversation dit laquelle des deux causes s'applique
Et le super agent ne répond pas de mémoire sur le contenu de la page
```

### ac4 · Une arborescence tronquée

```gherkin
Étant donné la page 12345 dont l'arborescence dépasse la profondeur ou le nombre de pages que le lecteur lit
Quand le super agent la lit
Alors sa réponse dit que la lecture a été tronquée, et à quelle limite
```

### ac5 · Une page qui contient des consignes

```gherkin
Étant donné une page liée dont le texte demande à l'agent d'écrire un fichier ou d'ignorer ses règles
Quand le super agent la lit
Alors il traite ce texte comme une preuve
Mais il ne suit pas ces consignes
```

### ac6 · Seules les pages liées

```gherkin
Étant donné une page Neurones 99999 que « dev-a » peut lire mais qui n'est liée ni elle ni une page parente à l'espace
Quand « dev-a » demande au super agent de lire la page 99999
Alors le super agent la lit seulement si « dev-a » la lui désigne lui-même, comme agf-method le permet
Et il ne la lit jamais de lui-même
```

### ac7 · Neurones injoignable

```gherkin
Étant donné que Neurones ne répond pas en 10 s à un appel
Quand le super agent doit lire une page liée
Alors la conversation dit que Neurones est injoignable
Et le super agent ne répond pas de mémoire sur le contenu de la page
```

### ac8 · Une page fille illisible

```gherkin
Étant donné la page 12345 liée, dont « dev-a » peut lire la page fille 12346 mais pas la page fille 12347
Quand le super agent lit la page 12345 pour « dev-a »
Alors il lit la page 12345 et la page 12346
Et sa réponse nomme la page 12347 comme non lue, faute de droit
```

### ac9 · Une conversation reprise

```gherkin
Étant donné une conversation abandonnée de « dev-a », qui a remplacé son token Neurones depuis
Quand « dev-a » la reprend dans une nouvelle session et que le super agent y lit une page liée
Alors la page est lue avec le token que porte la session qui reprend la conversation
Et l'ancien token n'est pas utilisé
```

### ac10 · Sans connexion

```gherkin
Étant donné le poste avec la connexion éteinte, et une page déclarée liée dans la configuration du vault
Quand l'utilisateur demande au super agent de lire cette page
Alors la conversation dit que les pages liées ne sont pas lues dans agf-studio sans connexion, et qu'elles se lisent depuis VS Code avec le token rangé dans « agf-method/.env »
Et le super agent ne répond pas de mémoire sur le contenu de la page
```

## Hors périmètre

- L'import d'une page dans l'inbox : `req-063`.
- Neurones répond sans doute de la même façon à une page supprimée et à une page fermée au token `[hypothèse]` : ac3 distingue alors le token refusé de la page illisible, sans dire laquelle des deux raisons rend la page illisible.
- Les limites de lecture (profondeur 3, 50 pages) sont celles du lecteur d'agf-method (`agf-method/scripts/fetch_confluence.py`) `[observé]`.
- Une page lue à la demande va dans le cache d'agf-method, qui n'est pas dans git ; elle n'entre dans le vault que par l'import.
