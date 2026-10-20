# Brief 11 · Merge the phase-3 feedback into the umbrella's inbox

## Note for a Claude Code session

You run inside the vault but this task writes **one file of the umbrella repository**: `~/dev/agentic-factory/delivery/inbox/feedback.md`. Do not touch anything else there, and do not commit (the coordinator commits). Read `~/dev/agentic-factory/docs/working-loop.md` (the Feedback section) for the inbox's format.

## Goal

The file `<scratchpad>/feedback-all-phase3.md` holds the feedback bullets of every session of phase 3 (the reorientation of the sandbox vault to agf-studio: wipe, PRD, opportunities, analyses, capabilities, UX, architecture, reviews, corrections), grouped by report. Merge them into the inbox.

## Steps

1. Read the inbox file to the end: the bullets of phases 1 and 2 are already there, below the `---` line; the format is one bullet per line, `- YYYY-MM-DD · [+|-|?] <area: method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`. Note the exact form of the sign (`[+]`, `[-]`, `[?]` in brackets).
2. Normalise every phase-3 bullet to that format (some sessions wrote `· - ·` or `· ? ·` without brackets, some wrapped areas differently).
3. Merge duplicates: two bullets that report the same fact become one, keeping the strongest evidence and a « hit by N sessions » note; keep every distinct fact. Drop a bullet only if it is stale (it reports a problem that a later report of the same batch says was fixed) and say which in the report. Expect roughly 100 bullets in, 60 to 80 out.
4. Keep each bullet's area; a bullet about agf-method's scripts, skills, templates or conventions is `method`; about the design system, the inherited code or the coordination routine `factory`; about Herdr or the briefs' mechanics `herdr/intercom`; about Claude Code, the shell or the checks `tooling`.
5. Append the merged bullets to the inbox file, after the last line, then one synthesis bullet `[?] factory` that says « Phase 3 synthesis of the bmad-ihm sandbox: reorientation to agf-studio » and gives the top 3 positives and the top 3 problems, with the vault's commit range as evidence (`git -C ~/dev/agentic-factory/sandbox/bmad-ihm-vault log --oneline` gives it: from the « Réorientation en agf-studio » commit to the last one).
6. Run `cd ~/dev/agentic-factory && uv run tools/loop/backlog.py check` and paste the output; fix a format error in a bullet you wrote if it reports one.

## Rules

- No person's name (the bullets name none; keep it so). English. Do not reorder or edit the bullets already in the inbox.

## Report

Write `<scratchpad>/reports/11-feedback-merge.md` in English: counts in and out, the duplicates merged (one line each), the stale bullets dropped, the synthesis bullet, the `backlog.py check` output, and end with your own feedback bullets in the same format.
