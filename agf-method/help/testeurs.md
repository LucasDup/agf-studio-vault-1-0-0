# Pour les testeurs

Cette page relie les mots d'une équipe de test à ceux de la méthode.
Un requirement décrit un comportement ; ses critères d'acceptation en sont les scénarios, et chaque critère porte un identifiant `ac1`, `ac2`…, cité par les tickets sous la forme `req-014#ac2`.

## Les mots de la méthode

| Mot d'une équipe de test | Mot de la méthode | Où le lire |
|---|---|---|
| règle | requirement | un fichier `req-<nnn>-<nom>.md` dans le dossier de sa capability, phrase de la section `Énoncé` |
| CA (critère d'acceptation) | critère | un titre `### ac<n> · <cas>` de la section `Critères d'acceptation` |
| cas de test | scénario d'acceptation | le scénario Gherkin sous le critère (`Soit`, `Quand`, `Alors`, `Et`, `Mais`) |
| SOURCE | `[document]`, `[déclaré]`, `[mesure]` ou `[observé]` | l'étiquette d'origine, voir `origines.md` |
| IA | `[hypothèse]` | une hypothèse déduite sans source, écrite comme une décision étiquetée |
| À CONFIRMER | question ouverte | la section `Questions ouvertes` du requirement, ou `provenance.verified` à false |

Un critère peut porter sa propre étiquette d'origine dans son titre.

## La couverture d'un requirement

Un requirement `proposed` est dit :

- Non couverte : aucun de ses critères n'est cité par un ticket ;
- Partielle : certains critères le sont, pas tous ;
- Attendue : tous les critères sont cités par des tickets, qui ne sont pas encore tous `done`.

Ce mot se lit dans le résultat de `links requirements` et dans les constats de couverture d'une feature.
Un requirement `active` n'a plus de couverture à lire : ses critères sont livrés, ou son comportement existe déjà.

## `provenance` et « Sources »

- `provenance` dit où un comportement existant a été lu : son origine, sa référence (`<dépôt>:<chemin>`, un document, ou un rôle) et s'il a été confirmé (`verified`).
  Elle ne concerne que le requirement écrit à partir du comportement actuel.
- « Sources » liste les documents dont un requirement `proposed` a été écrit, chacun avec son titre, sa date, son emplacement et son étiquette d'origine.
  Le numéro qu'une source donne à sa règle (« FR-12 ») s'y écrit, jamais dans le titre.
