# Brief 07a · Analysis: fitting the Agentic Factory design system into the inherited Angular front

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. This is an **analysis**: you change no file; your only output is the report named at the end. Paths are relative to the vault root unless absolute.

## Context

agf-studio keeps the Angular 20 front of the inherited code (`repositories/bmad-ihm/frontend/`) and adopts, by exception, the Agentic Factory design system copied in `inbox/design-system-agentic-factory.md` (tokens, type, spacing, radii, six components documented as guidelines with CSS classes in `bundle.css`, no runnable bundle). The UX designer will rewrite `product-knowledge/DESIGN.md` and `EXPERIENCE.md` on it, and the architect decides what of the front's token pipeline stays. Your previous report `<scratchpad>/reports/03-analysis-code-and-history.md` (part A1) already inventoried the front: do not repeat it, build on it.

## Questions

1. **Token pipeline.** How the current front defines and consumes tokens (`frontend/src/styles/tokens/*.scss`, `theme-colors.scss`, `styles.scss`, `tokens.md`): CSS custom properties, SCSS maps, Material `mat.theme()`. Could the design system's tokens (the `color`, `type`, `spacing`, `radius`, `borderWidth` lists of the copy) replace the current values in that pipeline with no structural change, or does the pipeline assume Material 3 roles (`md-sys-color-*`)? Name the files to change and what breaks.
2. **Angular Material.** Which Material components the artefact pages actually use (list, detail, shell, chips, buttons, dialogs, tables, menus; count per component from the templates). For each, is it compatible with the design system's rules (borders not shadows, radii 4 and 8 px, no yellow status, the six badge states, Hanken Grotesk and JetBrains Mono, focus ring navy 2 px)? Give three options with their cost: keep Material and theme it with the design system's tokens; keep Material only for behaviour (CDK: overlay, a11y, virtual scroll) and write the visible components from the design system's classes; drop Material entirely. Recommend one.
3. **Fonts.** The copy names three font files hosted in the design system artifact (`fonts/*.woff2`); the front cannot fetch them from there. What the front needs (self-hosted woff2 under `frontend/public/` or `src/assets/`, an `@font-face` per family), and the licence question to record as an open point (Bricolage Grotesque, Hanken Grotesk and JetBrains Mono are open-licence fonts: say what you can verify from the files available to you, and mark the rest « non vérifié »).
4. **Status badges.** The design system has six badge states for roadmap health (not started, on track, at risk, blocked, done, plus hollow) and says lifecycle states are not health statuses. The method's statuses per type come from `uv run agf-method/scripts/resolve.py --artefact <type>` (run it for feature, requirement, capability, opportunity, journey, story, kpi, prd, design, experience, architecture, product-glossary, spike, bug; list every status). Propose a mapping from the method's statuses to a small set of neutral badge families using only the design system's tokens (`ink`, `ink-muted`, `line-strong`, `navy-tint`, `photon-tint`, `surface`…), with the rule that no status uses the health colours of the roadmap unless the meaning is the same (`blocked` is the one candidate). Give the mapping as a table: status, family, badge ground token, badge text token, dot or hollow.
5. **Components the design system lacks** for agf-studio's screens: a tag or chip for a frontmatter field, a side panel, a graph node and edge style for the local and global graphs (does `ArchNode` fit or not?), a diff presentation (added and removed text colours: which tokens, since red is « blocked » and green is « photon »), a timeline for the history and the decision log, a tree or list of artefacts by type. For each, say whether the design system's rules give enough to design it (which tokens and rules) or whether the UX designer must record an open question.
6. **Markdown rendering.** Which design system type styles map to the rendered markdown elements (h1 to h3, body, code, tables, blockquotes) and what the current renderer's CSS (`markdown-polymorphic-renderer`) assumes.

## Rules

- Read with the read tool, search with the search tool (Grep, Glob are available in this session; if not, say so and use a bounded `grep -rn` in the shell and report it as feedback). Shell only for read-only `uv run agf-method/scripts/resolve.py --artefact …`. Change nothing.
- Quote only paths you opened, as `bmad-ihm:<path>`; no person's name.
- English report; French only when quoting the sources.

## Report

Write `<scratchpad>/reports/07a-analysis-design-system-fit.md`: the six answers, the status mapping table, a « What the UX designer should record as open questions » list and a « What the architect should decide » list, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
