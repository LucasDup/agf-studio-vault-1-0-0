---
name: agf-scaffold
description: "Crée un nouveau skill ou un nouvel agent de l'équipe à partir des templates de la méthode, en demandant ce qu'il fait, puis le valide. Utiliser quand l'utilisateur dit « crée un skill », « crée un agent », « ajoute notre propre agent », « fais un nouveau workflow pour l'équipe »."
---

# Scaffold a team skill or agent

## Overview

This skill creates a team skill in `.github/skills/<name>/SKILL.md` or a team agent in `.github/agents/<name>.agent.md`, from the templates in `{skill-root}/assets/`, then validates it.
It owns no artefact: a team skill or agent is not an artefact, and the artefact types are fixed by the package.
Team agents are written by hand and never generated: `agents.py` does not touch them.
It writes only the files it creates and never commits.
Everything the user reads is French and follows `{project-root}/agf-method/glossary.md`; these instructions are English because only the model reads them.

## Activation

1. Run `resolve.py --skill agf-scaffold` and treat `persistent_facts` as context (entries prefixed `file:` are read).
2. Voice: read the Persona section of `.github/agents/agf-super-agent.agent.md` and take its voice until the skill ends; the return to the previous agent is not announced.
   Each message starts with the active agent's icon.
3. Run `uv run {project-root}/agf-method/scripts/catalogue.py skills` and `uv run {project-root}/agf-method/scripts/catalogue.py agents`: the names already taken come out of them.
   If a script answers with an error (key `error`), tell the user in French and stop.

## Flow

### 1. What the user wants

1. Ask whether they want a skill (a procedure Copilot follows when asked) or an agent (a persona with a menu of skills); when unsure, explain the difference in two sentences.
2. Ask what it does, in their own words, and when it is used: the phrases people would say.
   For an agent, also ask for its display name, title, icon, communication style, principles and the skills it runs.

### 2. The name

1. Propose a lowercase name without accents, words separated by hyphens (`notes-de-release`).
2. Refuse any name that starts with `agf-`: that prefix is reserved for shipped skills and agents, the only ones replaced on update.
   Propose the same name without the prefix.
3. Refuse a name already taken: one found in the catalogue (skills or agents), or an existing folder or file.
   Never overwrite an existing file; propose another name.

### 3. Writing

1. Read the template: `{skill-root}/assets/skill.template.md` for a skill, `{skill-root}/assets/agent.template.md` for an agent.
2. Replace each bracketed field with what the user said, written in French with the terms of the method's glossary (`{project-root}/agf-method/glossary.md`); instructions the model alone reads stay in English, as in the template.
3. Write a skill's description in the shape « … Utiliser quand … », with the user's own words in French quotation marks.
4. For an agent, each menu entry points to a skill that exists (shipped or team); list no skill that does not exist.
   A team agent owns no artefact.
5. Write the file, touching nothing else.

### 4. Validation

1. Run `catalogue.py skills` or `catalogue.py agents` again; the new item must appear, with an empty `problems` for an agent and no entry of `problems` under its name.
2. If a problem remains, tell the user in French, fix the file and run again; after two attempts, show the problem to the user.
3. Finish by telling the user, in French: the file created, that it is saved with the product vault (`référentiel produit`) the next time the work is saved, and how to use it (a skill is triggered by its phrases, an agent is chosen in Copilot's picker).
   For a team skill to enter a shipped agent's menu, a `menu` entry with a new code is needed in `agf-method/custom/agf-<agent>.toml` (skill `agf-customize`).

## Outcome

At the end, record the outcome with `uv run {project-root}/agf-method/scripts/logs.py event --input -`: `{"type": "outcome", "skill": "agf-scaffold", "agent": "<agent>", "outcome": "finished|abandoned", "detail": "<court>"}`; on friction (script error, refusal), `{"type": "friction", "skill": "agf-scaffold", "detail": "<court>"}`.
Never record the user's text, a document's content or a path.
