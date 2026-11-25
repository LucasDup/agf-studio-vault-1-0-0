# Les statuts de la conception : design, experience, screen, architecture, ADR

Ces artefacts décrivent comment le produit se présente, se comporte et se construit.
Ils vivent dans `product-knowledge/`.
L'UX Designer est responsable du design, de l'experience et des screens, l'Architect de l'architecture et des ADR.
Pour la liste complète des gates de chaque statut, voir `cycles-de-vie.md` ; pour les liens avec les autres artefacts, voir `liens-artefacts.md`.

## Design, experience et architecture : les documents vivants

Chacun existe en un seul exemplaire par produit, sans ID, et se met à jour dans le temps.
Ce qui est mergé est en vigueur : il n'y a pas de statut `proposed`.
Les types de l'UX (journey, screen, design, experience) décrivent le produit visé, en vigueur une fois mergés : ce qui est déjà livré n'y est pas écrit.

| Artefact | Statuts | Ce qui fait passer à `active` |
|---|---|---|
| design | `draft`, `active` | Le socle (le système d'interface, la bibliothèque de composants sur laquelle s'appuie le produit) est nommé (un design system de l'entreprise, une bibliothèque, ou aucun), un écart au design system obligatoire cite son adr `exception`, et le design n'énonce que ce qui diffère du socle ; chaque token (une valeur de design nommée, comme une couleur) cité est défini ; chaque paire de couleurs qui porte du texte indique son objectif de contraste ; aucune question bloquante ouverte. |
| experience | `draft`, `active` | Le Support et le système d'interface sont énoncés ; chaque écran de l'index est atteint (son « Accès depuis » est rempli) ; chaque journey qui n'est pas `retired` est nommée par un écran ; chaque composant nommé a une règle de comportement et une description visuelle, ou est repris du système ; le niveau d'accessibilité visé est écrit ; aucune question bloquante ouverte. |
| architecture | `draft`, `active` | Le paradigme (le style d'architecture, par exemple en couches) est nommé et relié au code ; au moins un ADR est `accepted` ; chaque dimension dont l'architecture est responsable est décidée, reportée ou posée en question ouverte ; chaque technologie nommée a une version vérifiée ; la revue a eu lieu. |

```text
draft ──► active
```

`draft` veut dire que le document s'écrit, `active` qu'il est en vigueur.
L'UX Designer passe le design et l'experience `active`, l'Architect l'architecture, après validation.
Une fois `active`, un document vivant le reste : on le fait évoluer, on ne le retire pas.
Une merge request qui en touche un est approuvée par quelqu'un qui tient le rôle du responsable (convention d'équipe).

## Screen

Un screen est un écran de l'experience : son rôle, d'où l'on y arrive, ses états (`st1`, `st2`…) et les identifiants de test de ses éléments (les noms que les tests automatiques utilisent pour retrouver un bouton ou un champ).

| Statut | Ce que ça veut dire | Qui le fait passer et quand |
|---|---|---|
| `draft` | L'écran s'écrit. | Création, par l'UX Designer. |
| `active` | L'écran dit comment l'utilisateur y arrive, liste chaque état (vide, chargement, erreur, sans accès…) avec son traitement, et chaque état et élément testable a un identifiant unique. | L'UX Designer, après validation. |
| `retired` | L'écran ne fait plus partie du produit visé. Statut final. | L'UX Designer, une fois qu'aucune story qui n'est ni `done` ni `dropped` ne le cite, lui ou l'un de ses états. |

```text
draft ──► active ──► retired
  └──────────────────►┘
```

Un écran qu'aucune journey n'atteint est signalé, pas refusé.
Une story cite un écran par son ID (`sc-006`) et un de ses états par `sc-006#st4`.

## ADR

Un ADR enregistre un choix d'architecture : ce qu'il porte, ce qu'elle empêche, la règle, le pourquoi, depuis quand et qui l'a décidée.
Une exception à une contrainte d'entreprise est aussi un ADR, avec sa portée, son risque et la date avant laquelle la revoir.

| Statut | Ce que ça veut dire | Qui le fait passer et quand |
|---|---|---|
| `proposed` | La décision est proposée, relue, pas encore en vigueur. | Création, par l'Architect. |
| `accepted` | La décision est en vigueur : sa règle est vérifiable, ses champs sont remplis, les technologies nommées ont une version vérifiée, et la revue a eu lieu. | L'Architect, après validation. |
| `superseded` | Une décision plus récente la remplace ; elle reste lisible. Statut final. | **Automatiquement**, sans personne à confirmer, quand l'ADR qui la remplace devient `accepted`. |

```text
proposed ──► accepted ──► superseded
```

- Un ADR `accepted` n'est **jamais modifié** : pour changer, on écrit un nouvel ADR qui indique celui qu'il remplace (`supersedes`).
- L'écart entre le code et une décision se note dans le tableau « Écarts du code » de l'architecture.
- Une feature `validated` ne cite que des ADR `accepted`, ou `proposed` avec le verdict de la revue ; le contrôle du vault prévient quand elle en cite un qui a été remplacé.
- Un ticket peut citer un ADR remplacé depuis dans une décision, avec un simple avertissement ; dans ses critères ou ses références, un ticket `ready`, `in-progress` ou `blocked` ne peut pas en citer un remplacé.
