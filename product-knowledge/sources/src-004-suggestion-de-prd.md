---
id: src-004
type: source
title: "Suggestion de PRD"
status: active
template_version: 1
origin: document
dated: 2026-10-21
from: "inbox/prd-suggestion.md"
sha256: "82fb22fd0ba6190c36a0ae925cf963ee3d378047b0760b34f9aed85b0d47448e"
author: "responsable produit, Agentic Factory"
replaces: null
---

# src-004 · Suggestion de PRD

## Résumé

### Ce que dit le document

- à préciser

### Pistes

- à préciser

### Questions ouvertes

- à préciser

## Texte promu

```text
# Workspace MVP · PRD

Draft · 20 Oct 2026 · Owner: Lucas · For: the coding agent building the MVP

## 1. Purpose

The kit in this repository (4 agents, 6 skills, 23 workflows, 12 artefact types) is complete, but only someone willing to read TOML and markdown can understand it. The MVP is a read-only web view that lets a non-technical product person understand it in minutes. It has three views:

1. **Team**: who the agents are, which skills they carry, and what they can do.
2. **Guide**: what the kit is, what each artefact is for, and how the artefacts interact.
3. **Product**: one product repository, split into **Knowledge** (what the product does today) and **Delivery** (what is changing).

It is the first slice of the workspace's Team and Product areas. The rest of the workspace comes later (§9).

**User value.** POs, BAs, PMs and Architects joining the SDLC harness pilot (about ten products) learn the kit without a briefing, and see what their product already holds. KPI: time to a trustworthy answer. Adoption: weekly active product teams.

**Measure.** Before the MVP ships, run a reader test with 3 pilot POs or BAs on the questions in §2. Record their time to answer and their success rate as the baseline. Targets come later, as the pitch requires.

**Cost.** Small: read-only, with no runtime, no authentication and no writes. Risks are in §8.

## 2. Questions the MVP must answer

| Who | Question |
|---|---|
| PO | Which agent turns a meeting note into something usable, and what does it produce? |
| BA | Where do requirements and acceptance scenarios live, and which feature changes them? |
| PM | How does a feature connect to a KPI, and when is a feature finished? |
| Architect | Which records do I own, and which workflows need my review? |
| Expert contributor | What does each skill do, and where is it defined? |

## 3. Scope

### 3.1 Team

- One card per agent (front door, PM, analyst, architect), showing its identity, the artefact types it owns, its principles and its skill.
- Under each agent, the workflows it owns. Each workflow shows its trigger (one line, taken from `workflow.md`), what it needs, what it produces and the artefact types it touches.
- The two shared skills (`sdlc-artefacts`, `sdlc-workflows`) are shown as used by every agent.

Acceptance:
- The counts are read from the kit, and they show 4 agents, 6 skills and 23 workflows.
- Each workflow appears under exactly one agent: its `owner`.
- If a test adds a workflow to the kit, the workflow appears after a rebuild with no code change.

### 3.2 Guide

- The repository `README.md`, rendered, as the guide's landing page.
- The 12 artefact types, each with:
  - its name in plain words as well as its code;
  - its purpose and owner;
  - its lifecycle states and allowed transitions;
  - the workflows that touch it.
- One diagram of how the artefacts interact, built only from the forward links stated in `protocol.md`: FTR → ARE and KPI, KPI → ARE, ACC → FR, STY → FTR and requirements, UJ → PSN and FR, ISN → FTR, FR → contract (ARC). FR and NFR appear inside their area.
- The feature lifecycle, which shows how the artefacts interact over time: insight → feature → delta and stories → shipped → measured → evaluated, with the reviews each gate requires.

Acceptance:
- Every type listed in `kit.toml` has a page.
- The diagram has no link that the protocol doesn't state.
- Selecting a type in the diagram opens its page.

### 3.3 Product: Knowledge and Delivery

The view reads one product repository, laid out as the kit README describes under "Product repository layout".

| View | Contents |
|---|---|
| Knowledge: current truth | `product/`, `personas/`, `journeys/`, `kpis/`, `areas/` (with their FR, NFR and acceptance scenarios), `architecture/`, `memlog/` |
| Delivery: changes in progress | `features/FTR-*/` with `FTR.md`, `delta/` and `stories/`; `insights/` (default, see §10) |

- Items are listed by business title, type and status, grouped by type, never as a raw file tree. Each item shows its file path as its source, on a secondary line.
- Opening an item shows:
  - its rendered content;
  - its outgoing links;
  - its incoming links, which are computed and never read from the target (protocol rule).
- Each feature in Delivery shows its status, the areas and KPIs it targets, and its stories. A summary of its delta comes before any detail ("3 requirements modified, 1 added"), computed from the operations in `delta/manifest.md`.
- `views/`, `inbox/` and `.sdlc-local/` are ignored.

Acceptance, on the fixture repository (§6):
- Every record appears exactly once, in the right view.
- Every link resolves, or is shown as broken.
- Each feature's summary counts match its delta manifest.

## 4. Non-goals

The MVP has no editing, no Ask, no Reviews or approvals and no running of workflows. It also has no Jira sync, no autonomy levels, no quality scores (the evaluation loop doesn't exist yet), no access rights and no navigation between products.

## 5. Constraints

- **No local setup for readers**, as settled in the pitch: the MVP opens in a browser. Hosting and stack are your call; propose them before building.
- **Read-only.** Never write into the kit or the product repository.
- **Derived, not hardcoded.** Agents, skills, workflows, artefact types, lifecycles and links all come from the kit's files. Contributors change the kit, never the UI.
- **Kit location:** `skills/sdlc-workflows/references/product-kit/`. The root README points to a `product-kit/` folder that doesn't exist in this checkout. Don't create it, and don't edit the generated files under `skills/`.
- Build in `workspace/`, separate from the kit.

## 6. Data

- **Kit:**
  - the root `README.md`;
  - in the kit folder: `kit.toml`, `README.md`, `protocol.md` and `support/views.md`;
  - `agents/*.toml` and `*.md`;
  - `workflows/*/workflow.toml` and `workflow.md`;
  - `artefacts/*/artefact.toml` and their templates;
  - the frontmatter of each `skills/*/SKILL.md`.
- **Product:** no real product repository exists yet. Build a small fixture repository from `examples/expense-claims.md`, and label it fictional everywhere it appears. It needs at least one record of each type, and one feature with a delta and two stories. Configuration should let the pilot product replace it later.

## 7. Design

- Use the Agentic Factory design system: https://claude.ai/artifact/SVc3XYsNxyt4LmsM85qubg. Read its README and component cards before building. The rules that matter most here:
  - borders, not shadows;
  - one highlight per view;
  - the photon on agent nodes;
  - `ArchNode` for the artefact diagram;
  - `StatusBadge` for statuses.
- Follow the workspace's design rules:
  - no git or markdown words in the UI;
  - summaries before detail;
  - every item shows its source.
- Lifecycle states (idea, planned, committed…) are not health statuses. Show them as neutral labels, without the design system's on-track and at-risk colours.
- Don't present the agents as independent or autonomous: the kit states that one assistant can play several roles.

## 8. Risks

- The kit format is at v0.2 and still changing, so reading its files directly couples the UI to it. Keep all parsing in one place.
- Readers could mistake the fixture for a real product, which is why it must be labelled.
- A folder view tends to expose files. The business grouping in §3.3 guards against that.
- Language: the design system requires French (fr-FR) for every output, but the kit is written in English (§10).

## 9. Later, not now

The workspace has six areas: product, backlog, sources, ask, reviews and team. This MVP is a partial Team area and the read-only base of the Product area. Structure the code so the item page and its links can grow into the Product wiki, but build nothing for that now.

## 10. Open questions

1. Insights: do they belong in Delivery, as the front of the change funnel (the default), or in Knowledge?
2. UI language: French interface with English kit content until the kit is translated (the default), or all English for the MVP?
3. Naming: "Knowledge" collides with "company knowledge" (doctrines) in the pitch and in the kit's `check-conformance` workflow. Should we keep it, or say « Le produit aujourd'hui » / « En cours »?
4. The Guide isn't one of the six areas. Is it help, onboarding, or part of Team?
5. Which pilot product replaces the fixture, and where does its repository live?

## 11. Done when

1. Every acceptance criterion in §3 passes, with checks that can be rerun.
2. The counts derived from the kit match (4 agents, 6 skills, 23 workflows, 12 types), and a test that adds a dummy workflow sees it appear.
3. The fixture repository renders, and every unresolved link is shown as broken.
```
