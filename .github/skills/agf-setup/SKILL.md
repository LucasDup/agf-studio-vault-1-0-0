---
name: agf-setup
description: "Termine le setup d'agf-method dans le vault : applique le plan (après accord seulement s'il retire des fichiers) et enregistre les fichiers du setup ; donne aussi l'état du setup et guide les updates. Utiliser quand l'utilisateur dit « installe agf-method », « configure le référentiel », « où en est l'installation ? », « ajoute un repository », « mets à jour la méthode », « il manque des clones »."
---
# Setup and state of the method

## Overview

This skill asks no repository question and asks the mode only when the folder holds a codebase (D82); it shows the plan and applies it once the user agrees.
The setup command never asks a question: this skill writes the answers and passes them to it in a file.
It owns no artefact, never commits itself (the save of the installation's files goes through `agf-git`) and writes only through `agf-method setup` and `agf-method install`.
Everything the user reads is French and follows `{project-root}/agf-method/glossary.md`; these instructions are English because only the model reads them.

## Activation

1. Load the skill's customization (`customize.toml` and the team's override) and apply `persistent_facts`.
2. Read the Persona section of `.github/agents/agf-super-agent.agent.md` and take its voice until the skill ends; the return to the previous agent is not announced.
3. If `uv` cannot run, say so, give the install command and stop: never work around the script.

## Flow

### 1. Status

Run `agf-method setup status`; it writes nothing and prints a JSON object.
Answer in French, in this order: the installed version and the package's, the prerequisites at level `error` or `warning` with their install command (never an `info` one), the missing answers, the agent files to regenerate, the invalid customizations, the repositories to clone or that are behind, the files the installation still has to add, an `agf-method/.env` file tracked by git.
Read `info` too: when it says `manifest.toml` lists no installed paths (an installation older than G-122), offer the update in French, as the way to give the installation its footprint, and run it only on the user's « oui ».
A client (VS Code, Copilot CLI) is always at level `info`: never mention it, never ask for it, and never install, update or offer to install either; only the user installs a client, by hand, and a missing one never means the installation is incomplete.
Announce the installation as complete only when `complete` is true, and end with the one thing to do (`next`).
If the request is only « où en est l'installation ? », stop there.

### 2. Answers

Ask no question about repositories.
Ask the mode only in case A below.
Ask only what the user wants to change (a repository to add, for example).
An answer already given is not asked again and never changes by itself.

1. The check of the folder runs only when `config.missing` holds `mode` (a first installation); a vault that already has a mode, such as a colleague's clone, skips it silently and is never asked.
   Read `content.kind` of the status, never judge the folder yourself:
   - `bare` (case B) and `other` (case C): write `"mode": "external", "repositories": []` yourself, without asking.
     Say once, in French, that the user can document the product now and add a repository later by saying « ajoute un repository ».
     Case C ends with the move offered in step 4.
   - `codebase` (case A): ask, in French: « Il semblerait que vous essayiez d'installer la méthode directement dans le repository d'une application. Souhaitez-vous le mode embedded (la doc vit dans ce repository, à côté du code) ou le mode external (la doc vit dans un autre dossier, qui référence celui-ci) ? ».
     - Embedded: propose as the only entry the application itself, with the vault folder's name, the URL of `origin` (`git remote get-url origin`) and the current branch (`git branch --show-current`); the user confirms once or corrects, and the answers hold `"mode": "embedded"`.
       Then ask once, in French: « Quel est le rôle de ce repository (par exemple back end, front end, API) et que contient-il ? »; keep the answer for the hand-off in step 4 (« à préciser » when the user does not know).
     - External: do not go further and write nothing.
       Say in French: create a new folder for the method, run the installer on it, then say « ajoute un repository » with the application's URL.
       Name the installation's own files in this folder from the status's `installation` list (they are untracked, so the user can remove them), and delete nothing yourself.
     - An explicit request for embedded mode (for instance a user saying mode intégré) is answered as the embedded branch, whatever the folder holds.
2. When the user gives repository URLs (to add one later, for example), derive the name from each URL (the last path segment without `.git`) and the branch from the remote's default (`git ls-remote --symref <url> HEAD`), then show the result in French for one confirmation instead of asking the three fields one by one; a name or branch the user corrects wins.
   Then ask once per repository, in French: « Quel est le rôle de ce repository (par exemple back end, front end, API) et que contient-il ? »; keep the answer for the hand-off in step 4 (« à préciser » when the user does not know).
3. Write the answers to `{project-root}/agf-method/sessions/setup-answers.json` with the edit tool, never from a shell redirection (the company plugin forbids writing files from bash), a JSON object:

   ```json
   {"mode": "external", "repositories": [{"name": "…", "remote": "…", "branch": "…"}]}
   ```

   With no code repository yet (the first installation; embedded mode always declares the application):

   ```json
   {"mode": "external", "repositories": []}
   ```

   The answers hold `"factory": true` only when the user says the vault is the factory's (« référentiel d'usine »); it is never asked, written once, and absent otherwise.

   To add a repository to an already installed vault, the file holds only the repository to add, with the mode already configured.

### 3. Plan

Run `agf-method setup setup --answers {project-root}/agf-method/sessions/setup-answers.json` (without `--answers` when there is no answer to give).
Without `--apply` it writes nothing: it prints the plan.
If the `error` key is present, say it in French, fix the answers with the user and start again.
Summarize the plan in French:

- the version change, when there is one;
- the configuration written and the repositories to clone;
- the files added or replaced, as a count, and the agents regenerated;
- when `skipped` lists `README.md`, a file of the user already holds that name: never overwrite it, and ask in French « Un fichier README.md existe déjà ici : sous quel autre nom voulez-vous que j'écrive la présentation de la méthode ? », then run the command again with `--readme-name <name>` (a file name ending in `.md`, with no folder);
- when `skipped` lists `.vscode/settings.json`, the team's VS Code settings file was left as it is because setup cannot read it (a comment, a trailing comma, a root that is not an object, or another encoding than UTF-8): say it in French, say that the method's settings are not applied in it, and point to `agf-method/help/copilot.md` to add them by hand;
- when the plan holds a `merge-settings` item for `.vscode/settings.json`, say in French that the file is completed with the settings that are missing (`adds` lists them) and that no value of the team is changed;
- each file or skill removed, named one by one, since it is a deletion;
- on an update, the migrations: the `plan` items whose `op` is `migrate` (`migration`, `kind`, `path`, `changes`) are the operations of each version's migration, in order, and `creates`, `edits`, `removes` and `hypotheses` (a count) say what each would do to the vault's files; name the operations that change something and give the count of files created and edited, and name one by one the files in `removes` (a migration deletes them, and `notes` say what it did not carry over), since a migration moves and rewrites the vault's artefacts;
- the block of `.github/copilot-instructions.md`, the `.gitignore` entries and the `.gitattributes` block.

On a first installation, nothing is removed and nothing migrates: apply directly, without asking « oui ».
On an update, always show the dry run first (the version change, the migrations with the files each would create, the removals), then ask for the user's agreement; without an explicit « oui », apply nothing.
When `error` says a migration cannot run on the copy, nothing was changed: say so in French, with the reason, and stop; never run the operations by hand.

### 4. Apply

Run the same command again with `--apply` (after the « oui » of an update).
If `errors` is not empty (a clone that fails, for example), say in French what went wrong and offer to fix it and run again.
When `moved` lists the inbox (D79's old folder, which the update renamed to `inbox`), say in one French sentence: « Le dossier inbox a été déplacé à la racine du vault : `inbox/`. »; when `skipped` lists the old inbox folder, both folders exist: nothing moved, and say in French that the old folder was left as it is because `inbox/` already exists.
When `migrated` is in the result (an update that crossed a migration), tell the user in French, version by version and in this order:

1. What moved and what the migration did: the `summary` of each entry, then in plain words the `operations` (`kind` and `path`) and the count of `files_created` and `files_edited`, with the sentences of `{project-root}/agf-method/changelog.md` for the versions crossed (the sections between the installed version and the package's; read them, never quote a command).
2. How many lines the migration tagged `[hypothèse]` and in which files: group `hypotheses` (`path`, `text`) by `path`, say the count per file, and say these lines are a guess to confirm, brought up to date the next time the skill of the artefact changes it.
3. Which artefacts are outdated: run `agf-method check` and list the artefacts of its `template-outdated` findings; say nothing needs doing now, since the skill of each artefact updates it at its next change.
4. Two things the migration cannot do, said once, when the 0.8.0 migration is among the entries: a bare mention of a screen number that names no screen (the studio's `sc-017`, for example) is now a checked link, `agf-method check` reports it, and the owner of the experience (the UX designer) must reword it; and the rows of « Écarts » in the architecture carry the old free text until the architect splits the plan out.

An entry's `notes` are what the engine dropped or left: say them in one French sentence each; a note that names a file (the personas of a 0.3.x vault, say) is a hand step, so read it to the user as something left for them to do.
Then delete `{project-root}/agf-method/sessions/setup-answers.json`.
End with the result's `status` key: say whether the installation is complete and the one thing to do next.
Setup never commits itself: on a first installation and on an update the installation's files are saved through `agf-git`, without asking (below, D89), and later work is saved through `agf-git` too; the team chooses the rest of its git workflow.
When `git remote` shows no remote, say in French, with no command in it (the users are functional people): « Vous pourrez demander plus tard à votre tech lead de créer le repository sur GitLab (ou le faire directement si vous savez comment faire) ; vous me donnerez alors l'URL ».
When the user gives the URL, run `git remote add origin <url>` yourself and say in French that the vault is linked to the project; do not push, since agf-method never pushes and there is nothing to push yet.
Once the scripts exist, for each repository declared in this run (the embedded application, or each repository added), hand over to the skill `agf-architecture`, mode « Record a repository », with its name, the role and what it holds from step 2, with no voice change; it creates a `draft` architecture holding only the Repositories section when none exists.
Then, in this order:

1. Case C only (first installation, `content.kind` was `other`): ask in French « La méthode a été installée. Souhaitez-vous déplacer les dossiers déjà existants dans l'inbox ? Cela permettra aux agents de les qualifier puis de les exploiter dans le cadre du projet. ».
   On yes, run `agf-method setup move-to-inbox` (a dry run), show the `moves` and the `skipped` ones, and warn in French that the files listed in `ignored_after` are no longer tracked in the inbox, since it keeps only folders and `.md` files; then, once the user agrees, run it again with `--apply`.
   Configuration and CI files (`Jenkinsfile`, `LICENSE`, dotfiles) stay where they are.
2. On a first installation and on an update, never on a status-only check, hand over to `agf-git` for the installation's files without asking, then say in one French line that the installation's files were saved in git.
   Only the files that save leaves out stay with the team (an application's own `.gitignore` or README in embedded mode, for instance): list them in plain words, and never ask the user to commit.
3. On a first installation and on an update, never on a status-only check, say once, as the last line of the report and before the question « Quel est votre cas », verbatim: « Je vous conseille d'utiliser GPT-6 Luna pour les tâches simples (questions, statuts, petites corrections) et GPT-6.1 Sol pour les tâches complexes (PRD, capabilities, découpage, architecture). »
   The help topic `copilot.md` holds the date of this advice, two VS Code settings and the Copilot CLI permissions (`--allow-tool`); offer it only if the user asks, and point to it when the user says Copilot CLI asks before each command.

Then ask one question in French, in the supervisor's voice: « Voulez-vous une présentation de la méthode avec un exemple, ou préférez-vous commencer ? ».
« Presentation »: answer from the `README.md` at the vault root only (the file `agf-method setup` places there), the single overview of the method.
« Get started »: do not guess the product's state; go straight to the question below.
Once the presentation has been given, or when the user chose to get started, always ask one question in French, in the supervisor's voice, with three answers: « Quel est votre cas : un nouveau produit, un produit déjà existant, ou en discuter d'abord ? ».
Route the answer:

- « un nouveau produit »: the PM's start of a new product (`agf-onboarding`, « Démarrer un produit »), as `help/help.md` (« Par où commencer ») says.
- « un produit déjà existant »: the PM's start of an existing product (`progressive-documentation.md`, `agf-onboarding`, « Démarrer un produit »); say once, in French: « Vous pouvez déposer ce que vous avez dans `inbox/` si vous voulez que je l'analyse. ».
- « en discuter d'abord »: stay in conversation as the supervisor about the method or the product, and offer the three answers again when the user is ready.

Do not offer to customize the agents (an agent's `name` and `title` are locked).

## Add a repository (called)

A step run by another skill (`agf-onboarding`), with no voice change, no presentation, no save offer, no model line and no « Quel est votre cas » question.
Run step 2.2 (name and branch derived from the URL, one confirmation, then « Quel est le rôle de ce repository (par exemple back end, front end, API) et que contient-il ? »), write the answers file as step 2.3 says for an installed vault, then steps 3 and 4 up to the clone and the hand-off to `agf-architecture` (« Record a repository »).
It ends once the repository is cloned and its row recorded; report the result to the caller.

## Special cases

- **Update.** The installer (or `agf-method install` run from the unpacked package in a terminal, see `install.md`) refuses a package older than the installed version; this skill asks only the version's new questions, shows the dry run first (the migrations and the files each would create, then the removals), applies only after the user's « oui », tells what moved from `migrated` and `changelog.md` (step 4), then ends with the status.
  The presentation of what changed is the super-agent's, offered at the start of the next session from `agf-method/nouveautes.md` and recorded by `agf-method setup briefed --apply`: this skill never runs `briefed`, since an update that finds no `briefed_version` already records the version it replaces.
- **A colleague joins.** The vault is cloned with git and the installer only prepares the machine; in external mode the installer's `agf-method install --apply` clones the missing repositories; the skill only checks the status and reports any clone still missing, and runs the plan only if one is.
  The mode is never asked.
- **The Neurones token.** If `agf-method/.env` is tracked by git, tell the user not to save it in git and give the command `git rm --cached agf-method/.env`; never open that file.
- **Logs saved in git.** When the status says `logs_tracked` is true, the usage logs were committed: tell the user in plain words that they should stop saving the logs in git, and give the command as the `.env` entry does: `git rm --cached -r agf-method/logs`; the logs stay on the machine and are no longer saved in git.
- If the user asks for something else before the end, or abandons, return to the previous agent.

## Outcome

Record the outcome with `agf-method logs event --input '{"type": "outcome", "skill": "agf-setup", "agent": "agf-super-agent", "outcome": "finished|abandoned", "detail": "<court>"}'`; on friction (command error, failed clone, missing prerequisite) `{"type": "friction", "skill": "agf-setup", "detail": "<court>"}`.
Never record a path, a URL or the user's text.
