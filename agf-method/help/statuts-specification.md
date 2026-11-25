# Les statuts de ce que fait le produit : capability, requirement, journey

Ces artefacts décrivent précisément ce que fait le produit.
Ils vivent dans `product-knowledge/`.
Le Business Analyst est responsable des capabilities et des requirements, l'UX Designer des journeys.
Pour la liste complète des gates de chaque statut, voir `cycles-de-vie.md` ; pour les liens avec les autres artefacts, voir `liens-artefacts.md`.

## Capability

Une capability est un ensemble cohérent de comportements du produit (par exemple le paiement).
Son dossier contient ses requirements : il n'y a pas d'autre liste.

| Statut | Ce que ça veut dire | Qui le fait passer et quand |
|---|---|---|
| `draft` | La capability est un squelette : son intention et au moins une ligne dans le périmètre ou hors périmètre. | Création, par le Business Analyst. |
| `active` | Le squelette est approuvé. Les requirements s'y écrivent au fur et à mesure du travail. | Le Business Analyst, une fois que l'analyste a approuvé le squelette. L'onboarding d'un produit existant crée directement des capabilities `active`, une fois la liste approuvée. |
| `retired` | La capability n'existe plus dans le produit. Statut final. | Le Business Analyst, une fois que plus rien ne s'appuie dessus. |

```text
draft ──► active ──► retired
  └──────────────────►┘
```

Une capability ne peut être `retired` que si aucun de ses requirements n'est `proposed` ou `active`, qu'aucune feature en cours n'en touche un, et qu'aucun outcome `active` ni aucune opportunity en cours ne la nomme encore.
`cap-nfr`, qui porte les non-functional requirements de tout le produit, ne peut jamais être `retired`.

## Requirement

Un requirement est un comportement du produit : une phrase « Quand …, le système doit … » et des critères d'acceptation en Gherkin.
Il est fonctionnel (`functional`) ou non fonctionnel (`non-functional`, avec catégorie, seuil et méthode de vérification).

| Statut | Ce que ça veut dire | Qui le fait passer et quand |
|---|---|---|
| `proposed` | Le comportement est voulu mais pas encore livré. | Création, par le Business Analyst, depuis une opportunity ou pour répondre à un besoin d'une feature. |
| `active` | Le comportement existe : il est livré, ou il décrit le comportement actuel d'un produit existant (écrit alors `active` avec sa provenance). | **Calculé automatiquement, sans confirmation de personne** : quand chaque critère d'acceptation est cité par un ticket `done` ; ou, pour un comportement existant dont la provenance est vérifiée (`verified` à true, `direct-observation` ou `document`), quand une personne le confirme (`--confirm`), ce qui est enregistré comme une décision. |
| `retired` | Le comportement n'est plus voulu : il est remplacé, ou supprimé. Statut final, le fichier est conservé. | Le Business Analyst : le requirement qui le remplace le fait passer `retired` dans le même changement. |

```text
proposed ◄──► active
    │            │
    └──► retired ◄┘
```

- Un requirement `active` peut revenir à `proposed` tant qu'aucun ticket `done` ne le cite : cela concerne surtout un requirement écrit `active` d'emblée, pour décrire un comportement qui existe déjà.
- Une correction qui ne change le verdict d'aucun critère se fait sur place, avec une décision.
  Toute autre correction est un nouveau requirement qui en remplace un autre : il écrit `replaces`, et l'ancien devient `retired`.
- Un requirement `proposed` peut exister sans feature ; il en reçoit une quand on le choisit pour une livraison.
  La feature qui le livre est écrite dans le requirement (`features`), jamais l'inverse.
- Un requirement dont la provenance n'est pas vérifiée n'empêche pas une feature d'avancer, mais empêche un ticket qui le cite d'être `ready` : une personne confirme d'abord le comportement.
- Les non-functional requirements de `cap-nfr` valent pour tout le produit : ils deviennent `active` dès qu'ils sont mergés, comme une direction.

## Journey

Une journey raconte les étapes d'un utilisateur, un rôle dans une situation concrète, jamais une personne réelle.
Elle décrit le produit visé, en vigueur une fois mergée : elle s'appuie aussi sur des requirements `proposed`.

| Statut | Ce que ça veut dire | Qui le fait passer et quand |
|---|---|---|
| `draft` | La journey s'écrit. | Création, par l'UX Designer. |
| `active` | Chaque étape a son identifiant, son action et son résultat visible, et s'appuie sur une capability ou un requirement qui existe et n'est pas `retired` ; aucune question bloquante n'est ouverte. La journey a un Moment clé et un chemin d'échec ou une alternative. | L'UX Designer, après validation. |
| `retired` | La journey ne décrit plus le produit. Statut final. | L'UX Designer, quand aucun écran qui n'est pas `retired` ne la nomme et qu'une décision dit pourquoi. |

```text
draft ──► active ──► retired
  └──────────────────►┘
```

Une journey cite au moins une capability, et une étape peut ne citer qu'une capability tant qu'aucun requirement n'est écrit.
Elle sert de repère à l'experience, qui la cite par son ID sans reprendre ses flux.
