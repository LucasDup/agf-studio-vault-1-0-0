# Brief 09 · The first feature of agf-studio, a walking skeleton (agf-feature, headless, Create)

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. Only the vault's rules apply: `agf-method/conventions.md`, `agf-method/headless.md`, the skill `.github/skills/agf-feature/SKILL.md` and the skills it invokes (`agf-capability` for the Group step, `agf-review` for the lens). Paths are relative to the vault root unless absolute. The headless result follows `agf-method/schemas/headless-result.json`: read it before writing the result.

## Goal

Run `agf-feature` **headless** (explicit flag), intent **Create**: the first feature of agf-studio, the thinnest end-to-end slice that proves the whole chain, from a configured vault to one artefact page with its frontmatter badges, its body, its source, its links both ways and the list of who changed it and when. Everything else (graphs, the inline diff, the decision log, the repositories view, the chat) is for later features: name them in « Hors périmètre ».

## Sources

- `product-knowledge/PRD.md`, `PRODUCT-GLOSSARY.md`, `inbox/cadrage-agf-studio-2026-10-20.md` (section 2).
- The capabilities and the `proposed` requirements under `product-knowledge/capabilities/` (not `retired`), `product-knowledge/EXPERIENCE.md` and `DESIGN.md` (rewritten today, `draft`), `product-knowledge/ARCHITECTURE.md` (updated today, `draft`: its « Contrats » section lists the REST surface and its « Pile technique » what is kept).
- The code `~/dev/agentic-factory/sandbox/bmad-ihm-vault/repositories/bmad-ihm/` for what exists (`[observé]`, only paths you opened).

## The requirements the feature groups (all `proposed` today)

req-028 (ouvrir l'un des vaults configurés), req-015 (lister les artefacts par type, titre et statut), req-016 (ouvrir la page d'un artefact), req-017 (frontmatter en tags et pastilles), req-018 (corps markdown rendu), req-019 (fichier source), req-020 (liens sortants), req-021 (liens entrants calculés), req-024 (liste des modifications avec date et auteur). Read each one; if one of them does not fit a thin first slice (too wide, or dependent on a decision still open), leave it out and say why in the report and in « Hors périmètre ».

## Expected

- `product-delivery/features/ftr-<nnn>-<slug>/feature.md` from the template, `draft`: why (the product owner's framing), the outcome in words (a product owner opens the product's own vault in agf-studio and reads one artefact with its badges, links and history, without a markdown editor or a terminal), the scope in and out, the constraints (the architecture's decisions: no database, scripts as processes, JGit for history, the design system by exception), 3 to 6 « terminé quand » checks each citing criteria `req-<nnn>#ac<n>`, `kpis: []` (no KPI exists: say so, do not invoke `agf-prd` for one), `depends_on: []`.
- Group step: through `agf-capability`, set this feature in the `features` field of the grouped requirements.
- Review: `agf-review` under `edge-case-hunter`, verdict recorded as a decision of the feature.
- `transition.py set <ftr-id> validated --check-only`: the `to_confirm` lines copied verbatim into `manual_gates`; the status stays `draft` (the coordinator confirms the gate afterwards).
- A missing domain term goes to `agf-prd` only if absent from the glossary.

## Rules

- Follow the Headless section step by step; the Group step is mandatory. No greeting, no question, no `agf-git`, no commit.
- Scripts only for IDs, entries and statuses; one `uv run …` per shell call; JSON through `--input -`.
- Never invent a code reference; never a person's name; French in the artefact (per `agf-method/glossary.md`), English report.
- Do not touch files other than the feature and the grouped requirements.

## Report

Write `<scratchpad>/reports/09-feature-walking-skeleton.md` in English: the headless result JSON, the feature ID and title, the requirements grouped and the ones left out with why, the « terminé quand » checks, the review verdict and its findings, the `to_confirm` lines, the `check.py` output, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
