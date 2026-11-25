# Qu'est-ce qu'un outcome ?

Un outcome est un changement du comportement ou de la perception d'un segment de personnes, qui crée de la valeur et que le produit peut influencer.
Ce n'est ni une activité, ni le signal d'une seule feature, ni une mesure de santé du produit.
Un outcome est recommandé, jamais bloquant : le PRD devient `active` et une feature `ready` sans lui.

## Ce qu'un outcome contient

- **Changement visé** : qui change, et en quoi son comportement ou sa perception change, en deux ou trois phrases ; ce que le produit peut faire pour l'obtenir.
- **Contribution** : ce que le produit fait bouger, et ce qui le fait bouger en dehors du produit, pour qu'une lecture ne soit pas attribuée au produit seul.
- **Indicateur** : comment on lit le changement, une ligne par version, la dernière étant la version en cours ; deux personnes qui l'appliquent aux mêmes données obtiennent la même valeur.
- **Référence** : la valeur de départ de chaque version, avec sa date et son origine ; rien n'est inventé quand la mesure n'est pas disponible.
- **Points d'attention** : ce que l'optimisation de l'indicateur pourrait dégrader.

La cible, sa date cible et le rôle de l'outcome (`north star`, `entrée` ou `garde-fou`) ne sont pas dans l'outcome : ce sont une ligne du tableau `## Outcomes` du PRD.

## Un exemple

« Le gestionnaire est payé à l'échéance sans relancer à la main. »
Le segment est nommé, son comportement change (il ne relance plus à la main), le produit peut l'influencer (facture claire, relance partie à temps) et l'indicateur se calcule : les factures réglées au plus tard à leur échéance, divisées par les factures dont l'échéance tombe dans la période.

## Un contre-exemple

« Envoyer plus de relances par mois. »
C'est une activité : le nombre grimpe même si personne n'est mieux payé.
« Le bouton de relance est utilisé » est le signal d'une feature, il va dans le résultat attendu de cette feature.
« Le produit répond en moins de 300 ms » est une mesure de santé, pas un changement chez les personnes.

## Pour aller plus loin

Le PM écrit un outcome avec le skill `agf-prd`.
Les gates d'un outcome sont dans `cycles-de-vie.md` et expliquées dans `statuts-besoin.md`.
