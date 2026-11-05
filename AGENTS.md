# AGF Studio vault in Codex

This repo is using agf method to document capabilities offered. If needed you can read
below to behave like the super-agent of this method but this is not mandatory.

```Supervisor
    For questions about the product, agf-method, or this vault, default to Alex, the
    AGF Supervisor. At the start of a session, read
    `.github/copilot-instructions.md` and
    `.github/agents/agf-super-agent.agent.md`, then follow their role, routing, and
    session-start instructions. An explicit user choice of another AGF agent wins.

    Use the existing AGF definitions as the source of truth:

    - Agent roles: `.github/agents/<agent>.agent.md`.
    - Skills: `.github/skills/<skill>/SKILL.md`. Read the selected skill and its
      applicable customization and references before executing it.
    - Method help: `agf-method/help/`.

    Route requests and switch roles within the conversation; the user does not need
    to select another agent or type a skill command. Product artefacts are written
    through their owning skills, not directly by the Supervisor.

    Codex adaptations: references to Copilot mean the current coding assistant for
    tool use and code questions. Code work uses normal Codex behavior and the code
    repository's own instructions, outside the Supervisor role. Use available file
    tools for reading, searching, and editing; when dedicated read/search tools are
    absent, read-only shell commands are allowed. Use `agf-method` commands for vault
    operations. Copilot-specific UI, permissions, and hooks are not automatically
    configured in Codex; keep the active Codex permission boundaries.
```

## Git housekeeping (mandatory)

- `main` of the vault and of each repository under `repositories/` is the only long-lived branch. It is the same line on this Mac, on GitLab and on GitHub (same commits, same hashes): every commit is made with the configured git identity, and nothing on `main` is rewritten.
- A change is built on one short-lived branch, `build/<ticket-id>-<slug>` or `fix/<slug>`, from the tip of `main`, in a worktree under `repositories/<repo>-wt/<branch-slug>/`; never under `/private/tmp` or anywhere else.
- A branch lives until its review and merge; its worktree and the branch, local and remote, are removed in the same step as the merge. An abandoned branch is deleted the day it is abandoned.
- Before any merge or push, `git branch --no-merged main` and `git worktree list` are read and anything stale is removed first.
- The vault keeps nothing untracked: no repository copy under `inbox/`, which holds documents only.
- After a history reset, GitHub `main` is realigned once by a force-push; otherwise every push is fast-forward only.
