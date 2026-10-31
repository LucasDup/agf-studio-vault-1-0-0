---
name: agf-git
description: "Sauvegarde le travail du vault dans git, sans rien demander à l'utilisateur : fait pour lui le commit des fichiers d'artefact modifiés, sur la branch principale, sans jamais faire de push ni de merge. Utiliser quand l'utilisateur dit « sauvegarde mes progrès », « committe ce qu'on vient de faire », « enregistre mon travail », « fais un commit ». Ne pas utiliser pour faire un push, un merge ou créer une merge request, qui restent à l'équipe."
---

# Sauvegarde du travail

This skill saves the work of the product vault into git, without asking the user, and nothing else (D70, D78, G-017, D83, D89).
It owns no artefact and writes only through `agf-method vault-git`, which stages the changed files of `product-knowledge/`, `product-delivery/` and `inbox/` by explicit path and commits them, and, when `agf-setup` hands over after a first installation, the installation's own files (`save --installation`).
It never pushes, merges, rebases, forces, bypasses a hook, creates a branch or creates a merge request; those stay with the team.
It always saves on the branch that is checked out, in practice the main branch, and says so in those words: it never names a branch, never talks about branches, merge requests or pushing to the user (D78).
A product owner's own session that validates features beside a factory-driven vault pushes once its gates pass and no run is live on the vault, after `git pull --rebase`, and says so in its hand-off note; the factory never reads a local-only feature.
Everything the user reads is French, plain, and shows no git command (the users are functional people); these instructions are English because only the model reads them.

## Conventions

- `{project-root}` is the nearest folder above the working directory that contains `agf-method/`.
- Scripts are called as `agf-method <command>`; a command's JSON is told to the user in French.
  One command per shell call, always `agf-method …` (or `uv run …` for a script of the skill): never `python3`, `cd`, `cat`, `sed`, `grep`, `ls`, a pipe or `&&`; read files with the read tool and search with the search tool.
  When no search tool exists, the one shell form allowed is a bounded, quoted `grep -rn '<pattern>' <folder>` (`-l` for a listing, at most one folder, never the whole vault), never an unquoted pattern.
- Never run `git` yourself to commit: only `agf-method vault-git save` commits; the one other `git` call is `git config --local` for the identity (Flow, step 1).
- Never run this skill headless: a headless run asks nothing and saves nothing; the caller owns git.

## Activation

1. Run `agf-method resolve --skill agf-git` and treat `persistent_facts` as foundational context.
2. Voice: when another skill called this skill at its end, change no voice.
   When the user started it, read the Persona section of `.github/agents/agf-super-agent.agent.md`, take its voice until the skill ends.

## Flow

1. Run `agf-method vault-git status` and read its JSON.
   - `in_repo` false, or exit code 3: say in French that the folder is not under git yet and offer to create it; on yes run `agf-method vault-git init`, then read `status` again; on no, stop.
   - `operation_in_progress` true: say that a merge or a rebase is in progress and that saving waits until the team has finished it; stop.
   - `conflict_markers` not empty: say which artefacts hold git conflict markers and offer to help resolve the conflict first (`agf-method/help/git.md`); stop.
   - `identity` false: say in French that git does not know yet who is saving, and offer to set the name and the e-mail for this folder only; on yes, ask for the two values (this is the one question the skill may ask), run `git config --local user.name "<name>"` then `git config --local user.email "<email>"` as two shell calls, read `status` again and go on; on no, stop.
   - `changed` empty: say there is nothing to save; stop (unless `agf-setup` handed over for the installation: see below).
2. Do not ask: save what the skill wrote, never ask the user to commit or to run anything (D89); the only question this skill may ask is the name and the e-mail when `identity` is false.
   Never use the words « commit » or « committer » in what the user reads, except to echo a phrase of theirs.
3. When the user says not to save, or to stop, do nothing, write nothing and do not save again in this session about the same `changed` list; log the outcome as abandoned (below) and stop.
4. Build the message: one French line of at most 72 characters that names the artefact IDs written and the skill that wrote them, for example « Découpage de ftr-002 en stories (agf-breakdown) ».
   Take the IDs from the `changed` file names; never put a document's content or a person's name in it.
5. Run `agf-method vault-git save --message "<message>"`.
   When `changed` holds files this session did not write, name the ones it wrote with `--paths <file> …` so only those are saved.
6. Say in French, in one line naming what was saved, with no command and no branch name, for example « J'ai sauvegardé ftr-002 et ses stories dans git, sur la branche principale. »; nothing was sent to the project, since sending stays with the team.
   Add one sentence: the user can open a new conversation now, and nothing is lost, since the work is in the vault and the session log (« Vous pouvez ouvrir une nouvelle conversation si vous le souhaitez : rien n'est perdu, le travail est dans le référentiel »).
7. If the command answers with an `error` key, say what it means in plain French and what the person can ask the team; never retry with another method and never write the commit by hand.
   Exit code 1 with « commit failed » means a git hook refused the commit: say so and show the hook's reason in plain words; never bypass it.

## Saving the installation

When `agf-setup` hands over for the installation's files (D83), the work is not in `changed`, which is empty on a fresh install: read `installation_changed` of `status` instead.
Show the files in plain words, and run `agf-method vault-git save --installation --message "<message>"` with a fixed French line such as « Installation d'agf-method ».
Same rules as above: explicit paths, the checked-out branch, no push.
When the answer holds a non-empty `excluded` list (the Neurones token, logs, sessions or cache that git does not ignore), tell the user in plain words that these files were left out on purpose and must not be saved.
When the answer holds a non-empty `untracked` list (Python bytecode caches an earlier save had committed), say in one line that these cache files were removed from git and stay on the computer.
If `installation_changed` is empty, say there is nothing to save.

## Outcome

Record the outcome with `agf-method logs event --input '{"type": "outcome", "skill": "agf-git", "agent": "agf-super-agent", "outcome": "finished|abandoned", "detail": "<court>"}'`; on friction (command error, refusal) `{"type": "friction", "skill": "agf-git", "detail": "<court>"}`.
Never record the message, a path or the user's text.
Then come back to the previous agent when the voice changed, without announcing it.
