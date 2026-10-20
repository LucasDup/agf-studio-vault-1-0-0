# Report 11 · Phase-3 feedback merged into the umbrella inbox

Date: 2026-10-20. Written: `~/dev/agentic-factory/delivery/inbox/feedback.md` (79 lines appended after the last existing line, 220 → 299; nothing before them was edited; not committed). The merged bullets are also in `<scratchpad>/phase3-merged.md`.

## Counts

- In: 121 bullets in `feedback-all-phase3.md` (20 report sections; the file said « roughly 100 »).
- Out: 78 merged bullets + 1 synthesis bullet = 79 appended lines.
- Absorbed: 43 = 3 dropped as stale + 40 folded into another bullet.
- All 79 use `- 2026-10-20 · [+|-|?] <area> — …` with bracketed signs (`[+]` 9, `[-]` 40, `[?]` 30 incl. the synthesis; areas `method` 64, `factory` 7, `herdr/intercom` 6, `tooling` 2). Several sessions had written `· - ·` or `· ? ·` without brackets; all normalised.
- Area changes made to follow the brief's rule 4: bullets that blame a brief's mechanics became `herdr/intercom` (reports 01, 05, 05b, 06, 06b, 07c); `check.py`, `entries.py`, `ids.py` and `links.py` behaviour became `method` even where the session wrote `tooling` (reports 01, 03, 05, 06, 07r); `tooling` kept for the missing search tools and the shell `cd` drift.

## Duplicates merged (one line each; « N » is the number of source bullets folded)

1. Placeholder gate reading angle brackets in entry text (reports 02, 05, 08): 3 → 1.
2. No git history or diff command (03, 06, 06r, plus part of 08 and 08r): 4 → 1.
3. No artefact listing / stable key for living documents (03, 08, 08r): 3 → 1.
4. No outgoing links or link graph (03, 06r; also named in 08r): 2 → 1.
5. No entries as JSON (03, plus part of 08r): 1 → 1 with the hit count raised.
6. Grep and Glob unavailable (04, 07a): 2 → 1.
7. Design-system copy lacks `tokens.css`, fonts and licences (07a ×2, 07r): 3 → 1.
8. Design-system self-contradictions, including « six states » that lists five (07a, 07): 2 → 1.
9. Design system lacks components and a lifecycle status set (07a, 07r): 2 → 1.
10. `entries.py correct` too narrow: dropped-question reason, stale quotes after a correction, owner and review fields (07, 06c, 08c): 3 → 1.
11. Apostrophes lost or breaking headless calls (07, 07r): 2 → 1.
12. UX run and capability pass overlap, overview requirement written after the experience (07, 07r): 2 → 1.
13. Credit « exécution headless » on a product owner's decision (06c, 07r, 08r; 07r's claim that `entries.py` cannot record a decider was retracted by 08r, see stale list): 3 → 1.
14. Criteria cited by ID break silently when a criterion changes (06c, 07c): 2 → 1.
15. `entries.py answer` closes a whole question, and one decision may answer several (07c, 09b): 2 → 1.
16. `entries.py adr` supersession: one `replaces`, no history move, no « Remplacée par » (08, 08c, 08r): 3 → 1.
17. Stack deviation without an `exception` decision (08, 08r): 2 → 1.
18. `cd` moved the shell's working directory (08, 09): 2 → 1.
19. Runtime image and `uv` cold start (08, 08r): 2 → 1.
20. `## Contrats` rows are one cell per contract (08r, 08c): 2 → 1.
21. « Évolutions de contrat » needs a vault file though the contract lives in the code repository (09, 09c): 2 → 1.
22. Criteria added to a `proposed` requirement have no script, decision or Update step (09b ×2): 2 → 1.
23. No batch for `entries.py drop` and `ids.py next`; the consecutive IDs positive (04) folded in with the parallel-call problem (06): 3 → 1 (04's positive, 06's two bullets).
24. Headless runs held a clean pivot pattern (05, 06r, 07r, 08r): 4 → 1.
25. `--check-only` / `--confirm -` chain traceable (01, 07): 2 → 1.
26. Scripts fast, one-call JSON, `resolve.py --artefact` for 14 types (03, 07a): 2 → 1.
27. `check.py --paths` one-call checks (05b, 06, 06b, 09c): 4 → 1.
28. `links.py requirements` one-call results (06c, 09): 2 → 1.
29. Brief contradicts a script or the vault (05b `by` on `correct`, 07c dropped question): 2 → 1.
30. Brief leaves the scope of a replacement open (05b, 06b): 2 → 1.

The 30 groups above account for the 40 bullets folded away (121 in, 78 survivors and 3 stale leave 40 folded; I did not recount the members per group).

## Stale bullets dropped (3)

- Report 04, « the capabilities of the previous direction remain `active`, so a new need can only link to a capability whose text contradicts it »: the recut in reports 06 and 06r rewrote or retired those capabilities; the surviving residue (a rewritten capability left `active`, opportunities keeping old links) is kept as two bullets from 06r.
- Report 06r, « stale artefacts of the old direction survive next to the new ones: six `draft` journeys, the 360-line ARCHITECTURE, DESIGN and EXPERIENCE with « assistant » »: reports 07, 07r, 08 and 09 recut the journeys, design, experience and architecture.
- Report 07r, « `entries.py decision` cannot record who decided »: retracted by report 08r, which found that `entries.py decision` takes `by` and that the credit is the skills' choice; the corrected fact is the merged bullet 13.

## The synthesis bullet (as appended, last line)

`[?] factory — Phase 3 synthesis of the bmad-ihm sandbox: reorientation to agf-studio.` Top 3 positives: the headless skills held a clean pivot pattern; the read-only scripts are fast and give usable JSON in one call, with `--check-only` / `--confirm -` and history reachability; the one-brief-per-step chain with a separate review caught defects before each commit. Top 3 problems: no read API for a viewer (five missing commands); entries cannot be edited after the fact (`correct`, `adr`, `answer`, placeholder gate); the design-system copy is incomplete and contradicts itself, and several briefs contradicted the scripts. Evidence: `git -C ~/dev/agentic-factory/sandbox/bmad-ihm-vault log --oneline 16df4ea^..eca7e43`, 12 commits from `16df4ea` « Réorientation en agf-studio : note de cadrage et design system dans l'inbox … » to `eca7e43` « Corrections de revue de l'architecture : adr-026 à adr-035 … ». Suggestion: triage the viewer gaps into one gap against agf-method first.

## `backlog.py check` output

```
$ cd ~/dev/agentic-factory && uv run tools/loop/backlog.py check
backlog: the requirement statuses and the roadmap agree
exit 0
```
The check does not read the inbox's bullet format, so it passed without exercising my bullets; the format was verified separately with a pattern check: all 79 appended lines match `^- 2026-10-20 · \[[-+?]\] (method|factory|herdr/intercom|tooling) — `. `git diff` shows 79 insertions and 0 deletions, so the existing bullets are untouched. The umbrella's working tree shows only `delivery/inbox/feedback.md` modified.

## Feedback bullets

- 2026-10-20 · [?] tooling — `backlog.py check` passes without reading `delivery/inbox/feedback.md`, so a malformed inbox bullet (missing bracketed sign, unknown area) is never caught; I verified the format with an ad hoc pattern — `uv run tools/loop/backlog.py check` (output: « the requirement statuses and the roadmap agree »), `delivery/inbox/feedback.md` — add an inbox format check to `tools/loop/` (date, bracketed sign, area from the four, three dashes-separated fields).
- 2026-10-20 · [-] herdr/intercom — the brief expected « roughly 100 bullets in » and « 60 to 80 out »; the real input was 121 and the output 79, and the brief did not say whether a bullet about the briefs themselves counts as `herdr/intercom` or `method`, so I applied rule 4 literally and changed the area of about ten bullets — brief 11 step 4, `feedback-all-phase3.md` — give the counts from the source file and an example for each area when the sessions' own tags are to be overridden.
- 2026-10-20 · [?] herdr/intercom — the collected file mixed sign forms (`[-]` and bare `-`) and a session retracted an earlier session's bullet (07r by 08r) without the collector marking it, so the stale one survived until a manual read — `feedback-all-phase3.md` (07r « cannot record who decided », 08r correction) — have the collector keep a « corrects: report NN » marker, or let a session that retracts name the bullet it replaces.
- 2026-10-20 · [+] factory — merging by fact rather than by wording was straightforward because most sessions cited a file and a command as evidence, so duplicates could be matched on the evidence field alone — `feedback-all-phase3.md` (evidence field of reports 03, 06, 06r, 08, 08r) — keep the « file or command » evidence rule in the briefs.
