# Les statuts du besoin : opportunity, outcome, PRD, product glossary

Ces artefacts décrivent ce que le métier demande et ce que le produit vise.
Ils vivent dans `product-knowledge/` et le PM en est responsable.
Pour la liste complète des gates de chaque statut, voir `cycles-de-vie.md` ; pour les liens avec les autres artefacts, voir `liens-artefacts.md`.

## Opportunity

Une opportunity regroupe les demandes du métier autour d'un même besoin, sans nommer la personne qui les a faites.

| Statut | Ce que ça veut dire | Qui le fait passer et quand |
|---|---|---|
| `new` | La demande est notée, personne ne l'a encore regardée. | Création, par le PM. |
| `exploring` | L'équipe creuse le besoin : l'ampleur, les pistes, les hypothèses et les essais qui les vérifient. | Le PM, quand il décide de l'étudier. |
| `validated` | Le besoin est assez prouvé pour qu'une feature le livre : l'ampleur est écrite, une piste existe, un essai a son seuil fixé avant d'être lancé et son résultat. | Le PM, après confirmation des portes ; il peut revenir à `exploring` si les preuves changent. |
| `dropped` | Abandonnée, avec la raison. Statut final. | Le PM. |

```text
new ──► exploring ◄──► validated
new, exploring ou validated ──► dropped
```

- **`horizon`** n'est pas un statut mais un champ que le PM décide : `now`, `next`, `later`, ou `null` tant qu'il n'a pas décidé. « Pas maintenant » s'écrit `horizon: later`, sans changer le statut.

- **`promoted`, `committed` et `delivered` ne sont pas des statuts qu'on écrit** : ils sont calculés.
  `promoted` est vrai tant qu'un requirement qui n'est pas `retired` cite l'opportunity ; `committed`, quand une feature `ready` ou `in-progress` la nomme dans son champ `opportunity` ; `delivered`, quand toutes les features non `dropped` qui la nomment sont `done`.
  Une opportunity alimente des requirements `proposed` ou une capability `draft`, ou devient l'origine d'une feature qui la nomme dans `opportunity` ; elle doit alors être `validated` pour que la feature passe `ready`.
- Une opportunity `dropped` ne se rouvre pas : pour y revenir, on crée une nouvelle opportunity qui cite l'ancienne.
- Le classement de la next opportunity compte le nombre d'organisations distinctes qui demandent, les échéances et les requirements `proposed` ; l'urgence est calculée, jamais écrite.

## Outcome

Un outcome est un changement de comportement ou de perception d'un segment, que le produit peut influencer ; sa section `Indicateur` dit comment on le lit, version par version, et il n'a pas de cible : la cible et son échéance sont une ligne du tableau `## Outcomes` du PRD.
Il est recommandé et jamais bloquant : un PRD devient `active` et une feature `validated` sans outcome.
Son état de mesure (`measurement`) n'est pas un statut : `available` (on sait le lire aujourd'hui), `to-instrument` (l'indicateur est défini, les données ne sont pas encore collectées) ou `to-define` (l'indicateur reste à définir).

| Statut | Ce que ça veut dire | Qui le fait passer et quand |
|---|---|---|
| `draft` | L'outcome est en cours d'écriture. | Création, par le PM. |
| `active` | L'outcome est suivi : le changement est nommé, la version en cours de l'indicateur est sans ambiguïté, et la valeur de départ est écrite avec son origine quand on sait le mesurer. | Le PM, après confirmation. |
| `retired` | L'outcome n'est plus suivi. Statut final. | Le PM, une fois qu'aucune feature en cours ni aucune opportunity vivante ne le liste plus et que sa ligne du PRD est retirée ou changée. |

```text
draft ──► active ──► retired
draft ──► retired
```

## PRD et product glossary

Le PRD et le product glossary sont des documents vivants : un seul de chaque par produit, sans ID, mis à jour dans le temps.
Ce qui est mergé est en vigueur, donc il n'y a pas de statut `proposed` pour eux.

| Artefact | Statuts | Ce que doit être vrai pour qu'il soit `active` |
|---|---|---|
| PRD | `draft`, `active` | Plus aucun texte à remplacer ni commentaire de template ; aucune `[hypothèse]` hors des décisions et des questions ; finalité et utilisateurs renseignés, et une entrée dans le périmètre et une hors périmètre ; aucune question bloquante ouverte, vérifiées par le script ; checklist validée par une personne. |
| product glossary | `active` | Aucune gate : `agf-method check` avertit d'un glossaire sans terme, d'une définition de plus de deux phrases ou qui reprend son terme, d'un terme en double, d'un « Voir aussi » qui n'est pas un terme et de termes qui ne sont pas par ordre alphabétique. |

Un PRD reste `draft` pendant la documentation progressive d'un produit existant (`progressive-documentation.md`).
Un terme renommé dans le product glossary garde l'ancien mot dans « À éviter ».
