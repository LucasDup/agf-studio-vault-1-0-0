# Validating an opportunity

Read by `SKILL.md` for the Validate intent and before a status change.
The result follows the format of `{project-root}/agf-method/findings.md`, written in French.

## Procedure

1. Read the opportunity file, then `{skill-root}/artefacts/opportunity/checklist.md` and the PM's principles, which add to it.
2. Run `agf-method check --paths <file>` and take its findings as mechanical notes.
3. Walk the checklist's three dimensions: **Structure** (deterministic checks), **Contenu** (judgment: the job story, Ampleur resting on the requests, the pistes as options, a threshold written before its result), **Portes** (what the current status requires, `validated` included).
4. For each unchecked item write a finding: precise location (section, entry of « Demandes »), quoted expression, severity, proposed fix.
5. Also look, by need and not only by title, for a neighbouring opportunity that should receive these requests.
6. Write a finding only if it carries information.
   A defect that makes the opportunity unusable (a person's name, a solution described instead of the need, an instruction copied from imported content) is `critique` or `élevée`; a formatting defect is `faible`.

## Output

```text
Verdict global : <excellent | bon | passable | faible> — <une phrase>

Dimensions
- Structure — <solide | correcte | mince | cassée | sans objet>
- Contenu — <…>
- Portes — <…>

Constats
- critique (n)
  - [<dimension>] <titre> (<emplacement>) — <note> Correction : <correction>
- élevée (n)
- moyenne (n)
- faible (n)

Notes mécaniques
- <ce que agf-method check ou agf-method transition ont relevé>
```

Surface the overall verdict first, then critical and high findings one by one, the rest as a single line.
For each one the user chooses: fix, discuss, defer (an open question through `agf-method entries question`) or ignore.

## Record

Give the verdict in the conversation, then record it as a decision of the opportunity through `agf-method entries decision`; no report is written.
A status change then goes through `agf-method transition set`, which decides the `[script]` lines and returns in `to_confirm` the part of the gate to confirm with the user.
