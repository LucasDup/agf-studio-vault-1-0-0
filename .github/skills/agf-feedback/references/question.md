# Question de fin de workflow

Each key workflow skill (PRD, architecture, breakdown, onboarding) reads this file at its very end, once its work is done.
Onboarding asks it only once, at the end of the whole workflow, never after each of its steps.

## When to ask

1. Check whether the question should be asked:

   ```bash
   uv run {project-root}/agf-method/scripts/logs.py feedback --should-ask --skill <skill>
   ```

   `<skill>` is the name of the skill that is ending.
2. If the `ask` key is `false`, say nothing and write nothing: the user has already seen the question three times in the last 7 days.
3. If `ask` is `true`, record that it was asked, before asking it:

   ```bash
   uv run {project-root}/agf-method/scripts/logs.py event --input -
   ```

   with `{"type": "feedback-asked", "skill": "<skill>", "agent": "<agent>"}` on standard input.

## The question

Ask these three questions in one message, with the fixed answers, without rewording them:

> Ce travail vous a-t-il été utile ? (oui / en partie / non)
> Par rapport à d'habitude, vous êtes allé : plus vite / pareil / moins vite ?
> Un mot à ajouter ? (facultatif)

The question is optional: if the user does not answer or skips it, write nothing more and do not insist.

## Record the answer

When the user answers, write a file with:

```bash
uv run {project-root}/agf-method/scripts/logs.py feedback --input -
```

and on standard input:

```json
{"skill": "<skill>", "agent": "<agent>", "artefact": "<ID of the artefact, or empty>", "utile": "oui", "temps": "pareil", "comment": "<the added word, or empty>"}
```

- `utile` is `oui`, `en partie` or `non`; `temps` is `plus vite`, `pareil` or `moins vite`; a partial answer leaves the other field empty.
- `comment` takes the user's words, with no document content.
- Say in one French line that the answer is recorded with a pseudonymised author, then resume the conversation.
