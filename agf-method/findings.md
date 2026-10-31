# Format des constats

Format commun de toute validation et de toute revue : la vérification de la checklist d'un artefact, les revues de `agf-review`, la revue contradictoire.
Forké du format de sortie de `bmad-prd/references/validate.md`, sans rapport imprimable ni template de rapport.
Un skill qui valide ou revoit écrit son résultat ainsi, dans sa réponse ; il n'écrit aucun fichier de rapport.

## Principes

- Un verdict par dimension, puis un constat par ligne, puis un verdict global.
- N'écrire un constat que s'il apporte une information.
- Citer l'emplacement précis (section, ID, entrée comme `req-245#ac2`) et quoter l'expression en cause.
- La gravité mesure l'impact sur l'utilité de l'artefact, pas la facilité de la correction.
- Un constat sans emplacement ni correction proposée n'est pas un constat.

## Verdicts par dimension

| Verdict | Sens |
|---|---|
| `solide` | La dimension tient sans réserve |
| `correcte` | Elle tient, avec des réserves mineures |
| `mince` | Elle est incomplète ou superficielle ; l'artefact reste utilisable avec risque |
| `cassée` | Elle est fausse, absente ou contradictoire ; l'artefact ne peut pas servir en l'état |
| `sans objet` | La dimension ne s'applique pas à cet artefact (à dire en une ligne) |

Les dimensions sont celles de la checklist du type (`artefacts/<type>/checklist.md`) ou de la revue.

## Gravité

`critique`, `élevée`, `moyenne`, `faible`.

## Forme d'un constat

Une ligne par constat :

```text
[<dimension ou revue>] <gravité> · <titre> (<emplacement>) — <note> Correction : <correction proposée>
```

## Verdict global

Une phrase en tête, puis une note :

| Verdict | Condition |
|---|---|
| `excellent` | Toutes les dimensions `solide` ou `correcte`, aucun constat de gravité `élevée` ou `critique`, et au plus 3 constats `moyenne` |
| `bon` | Au plus une dimension `mince` et aucun constat `critique`, ou toutes les dimensions `solide` ou `correcte` avec plus de 3 constats `moyenne` |
| `passable` | Plusieurs dimensions `minces` ou un constat de gravité `élevée` |
| `faible` | Une dimension `cassée` ou un constat `critique` |

## Sortie d'une validation

```markdown
Verdict global : <excellent | bon | passable | faible> — <une phrase>

Dimensions
- <dimension> — <solide | correcte | mince | cassée | sans objet>

Constats
- critique (n)
  - [<dimension>] <titre> (<emplacement>) — <note> Correction : <correction>
- élevée (n)
- moyenne (n)
- faible (n)

Notes mécaniques
- <ce que `agf-method check` ou `agf-method transition` ont relevé, le cas échéant>
```

Un sous-agent revu en parallèle ne renvoie que le résumé compact : verdict global, verdicts par dimension, nombre de constats par gravité, et ses 2 à 5 constats principaux.
Quand les sous-agents ne sont pas disponibles, les revues se font l'une après l'autre, et chacune est consignée dans le session log (`agf-method memlog append`) avant la suivante.
Une revue contradictoire garde sa voix : ses constats ne sont pas adoucis.

## Que faire de chaque constat

On présente d'abord le verdict global, puis les constats de gravité critique ou élevée un par un ; les constats moyens et faibles tiennent en une ligne de fin (« et N autres »).
Pour chacun, l'utilisateur choisit :

| Action | Effet |
|---|---|
| corriger | Le skill de l'artefact applique la correction, puis revalide ce qui a changé |
| discuter | On en parle avec l'utilisateur avant de décider |
| reporter | On l'inscrit comme question ouverte de l'artefact (`agf-method entries question`), avec un responsable et une date de revue |
| ignorer | On ne fait rien ; si le constat portait sur une règle, on le consigne comme décision |

## Consigner le verdict

Le verdict est donné dans la conversation, puis consigné comme une décision de l'artefact validé, par `agf-method entries decision` : le verdict global, les constats corrigés, reportés ou ignorés, et la raison.
Le rapport lui-même est jetable : il n'est ni écrit dans le vault ni commité.
