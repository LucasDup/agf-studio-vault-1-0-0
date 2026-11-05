# Plan 06-fix-bug-005-wide-entry

- Cause: the home page's own button "Ouvrir la conversation" (`src/app/artifacts/vault-page.component.ts:28`, inside `main`) is only hidden with the panel open in the compact layout, where `main` gets `display:none` (workspace-layout.css `.chat-open main`). At 1400 px the reader stays beside the panel, so the button remains visible (test expects 0).
- Fix: in `src/app/workspace/workspace-layout.css`, hide `.primary-action` of the page while `.workspace.home.chat-open` (the panel is the entry then; the button is back after "Masquer").
- Proves: `AGF_KARMA_PROFILE=wide ng test --include=workspace-chat-layout.spec.ts` green; `ci/unit` (both profiles), `ci/lint`, `ci/build` exit 0.
- non_goals: no change to existing test expectations, `karma.ci.conf.js`, compact layout, nor the files owned by the story branches.
