---
name: agf-feedback
description: "Enregistre un feedback sur agf-method (ce qui aide, ce qui gêne, une idée), avec son contexte et un auteur pseudonymisé, sans le contenu des documents. Utiliser quand l'utilisateur dit « j'ai un retour sur la méthode », « la méthode ne m'aide pas ici », « suggestion d'amélioration pour agf-method », « feedback ». Ne pas utiliser pour un bug du produit (agf-ticket)."
---

# Retour sur la méthode

This skill records free feedback on agf-method, at any time, in one answer from the user.
It owns no artefact and writes only to `agf-method/logs/feedback/`.
Everything the user reads is French and follows `{project-root}/agf-method/glossary.md`; these instructions are English because only the model reads them.

## Activation

1. Read the Persona section of `.github/agents/agf-super-agent.agent.md` and take its voice until the skill ends; the return to the previous agent is not announced.
2. Say in one French sentence what will be recorded: the date, a pseudonymised author (a hash of the git identity, never the name), the skill and agent concerned, the package version, the artefact concerned and the text of the feedback; never the content of documents, nor the conversation's messages.

## Flow

1. Ask for the feedback if it has not been given yet: what helps, what gets in the way, or an idea.
2. Keep the user's own words in `comment`, without rewording them or mixing in document content; if the feedback names people or product data, remove them and say so.
3. Ask the two fixed questions of `{skill-root}/references/question.md` (is the method useful, and did it save time), as their fixed choices; the user may skip either, and the comment stays optional when one is answered.
4. Always pass the skill (`skill`) and the agent (`agent`) the feedback is about: the skill last run and the active agent, `agf-super-agent` when none; infer the ID of the artefact (`artefact`) concerned, and leave it empty when unclear.
5. Record the feedback:

   ```bash
   uv run {project-root}/agf-method/scripts/logs.py feedback --input -
   ```

   with a JSON object on standard input `{"skill": "…", "agent": "…", "artefact": "…", "utile": "…", "temps": "…", "comment": "…"}` (`utile` and `temps` as in the question's reference).
6. Tell the user the file written (the result's `file` key), remind them it is kept on this machine like the other logs, then return to the previous agent.

If the script answers with an error (`error` key), say it in French and offer to retry; never write the file by hand.

## End-of-workflow question

The question asked at the end of the key workflows is described in `{skill-root}/references/question.md`, read by each skill concerned.
