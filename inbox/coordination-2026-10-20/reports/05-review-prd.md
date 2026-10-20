# Review 05 · PRD and product glossary of agf-studio

Reviewed: `product-knowledge/PRD.md` (117 lines) and `product-knowledge/PRODUCT-GLOSSARY.md`, against `inbox/cadrage-agf-studio-2026-10-20.md`, the method and `repositories/bmad-ihm/`. Nothing was changed.

## Verdict: accept with corrections

The direction is clean, every cited `bmad-ihm:` path exists, `check.py` is clean, and old q1 to q7 are in `product-delivery/history/prd.md`. The corrections are small. Two decisions of the cadrage are not in the PRD, and the Finalité repeats the scope.

## Findings

### Medium

**M1 · Cadrage decisions 4 and 10 are absent; decision 9 is only implicit.**
- Location: the whole file; the Décisions section (lines 63-90) has d2, d4 to d9 only.
- What: the brief asks that every decision of section 2 appear as a decision or a scope line.
  - Decision 1 → d2, decision 2 → d9, decision 3 → lines 42, 51, 52, 58, decision 5 → d4, decision 6 → d5, decision 7 → d7 and line 54, decision 8 → d6: covered, all `[déclaré]`.
  - Decision 4 (delivery reset: ftr-001 to ftr-004 `dropped`, requirements `retired`) has no trace.
  - Decision 9 (`inbox/prd-suggestion.md` is `[document]` evidence only) is applied in lines 48, 59 and 61 but never stated as a rule.
  - Decision 10 (the PRD stays `draft` until the product owner answers the open questions) has no trace.
  - The second half of decision 3 is also missing: if git history suits the decision journal badly, a gap is opened in the umbrella's inbox rather than worked around in the product.
- Why: a reader of the PRD alone cannot learn that the earlier delivery work was dropped, or that a gap path exists for the journal.
- Suggestion: add one decision for decision 4, a short one for decision 10, and a clause in the line 52 scope item for the gap rule. Decision 9 is acceptable as is.

**M2 · The Finalité repeats the scope instead of staying high level.**
- Location: line 14.
- What: one sentence lists tags, status pastilles, local and global graph, inline diff, decision journal, linked repositories and the later super-agent chat. Lines 48-54 list the same things.
- Why: checklist « High level held ». The product's own d8 flags it as « à la limite du haut niveau » and keeps it.
- Suggestion: see readability (point 7).

**M3 · Technology and script names inside the PRD.**
- Location: d4 (line 71: Angular, Spring Boot, PostgreSQL, Vault, WORM S3), d5 (line 74: `links.py`, `resolve.py`, `vault_git.py`, `catalogue.py`), d7 (line 80: Claude Agent SDK, Copilot SDK, LiteLLM).
- What: the checklist says no technology choice creeps in. These are recorded as `[déclaré]` decisions from the cadrage, which gives a defensible reason.
- Why: they may belong to the architecture later.
- Suggestion: keep them, but move them to the Architect's ADRs when the architecture is written, and note in d4 that it is provisional.

**M4 · d9 carries process noise.**
- Location: line 87.
- What: « Cette entrée remplace prd#d3 pour en retirer un texte entre chevrons que le contrôle de gate lit comme un texte à remplacer. »
- Why: this describes a tooling workaround, not a product decision. The naming decision itself is fine.
- Suggestion: drop the sentence on the next pass, or keep it only in history. Feedback bullet 1 below covers the tooling side.

**M5 · d8 records a review verdict as a PRD decision.**
- Location: line 83.
- What: « Revue critique du PRD ... verdict bon » is a state of the document, not a decision about the product. It also repeats the d1 entry already in history.
- Why: it adds nothing to the PRD's readers beyond what the open questions say.
- Suggestion: this follows the skill's own rule (the verdict is « recorded as a decision of the validated artefact »), so it is not an error. It is only worth a feedback bullet.

### Low

**L1 · q11 brings the bank back.**
- Location: line 106: « agf-studio doit-il tourner dans le réseau de la banque ».
- What: the cadrage never mentions a bank network for agf-studio. The bank appears in the PRD only here and in « D'où vient le code ».
- Why: it is a direction check miss, a mild one. The question is the run's own inference and is not tagged `[hypothèse]`.
- Suggestion: reword as « le réseau de l'entreprise » (the cadrage speaks of « proxy LiteLLM de l'entreprise » and the « design system de l'entreprise »), or tag the premise `[hypothèse]`.

**L2 · Status values written in French.**
- Location: line 49 « (actif, en cours…) », glossary « Pastille de statut » (« par exemple actif ou en cours »).
- What: `agf-method/glossary.md` (« Statuts ») says statuses are written as their English values (`active`, `in-progress`).
- Why: it is the transcript's wording, but the method wins for method words.
- Suggestion: write « (`active`, `in-progress`…) ».

**L3 · Inconsistent or avoided words.**
- « business analyste » (line 31) against « business analysts » elsewhere.
- « UX designer », « architect » (lines 38, 114) against the titles `UX Designer` and `Architect` in `agf-method/glossary.md`.
- « une expérience fluide » (line 31): « expérience » is on the avoid list for the `experience` type. Here it means the feel of the app, not the artefact, so it is acceptable, but « une utilisation fluide » avoids doubt.
- Suggestion: align the three.

**L4 · Invented content in glossary definitions.**
- Location: « Graphe local » (« d'où vient cet artefact, et qu'est-ce qui en dépend ? ») and « Pastille de statut » (À éviter « badge de santé »).
- What: neither comes from a source. A glossary definition carries no origin tag, but these read as product claims.
- Suggestion: acceptable as definitions; remove the « À éviter » of the pastille if nobody said it.

**L5 · « Super agent » definition.**
- Location: glossary lines 65-69.
- What: « pour interagir directement avec lui » is ambiguous (the agent or the artefact?). It also mixes the user's term « super agent » with the method title Supervisor. The method glossary (`agf-super-agent` → Supervisor) is not wrong, but the glossary rule says method terms stay out and the product term needs justifying.
- Suggestion: « ... avec lequel un utilisateur discutera à côté d'un artefact pour agir sur cet artefact ».

**L6 · Evidence citation is thin in one place.**
- Location: line 19 cites only `GitCloneAdapter.java` for « indexe les fichiers markdown et analyse leur frontmatter ». The clone and read-only part is in that file; the indexing is in `ArtifactIndexingService.java`.
- Suggestion: add the service path to line 19, or drop the claim there.

**L7 · The auth and role model of the current code is not mentioned.**
- Location: lines 17-23 « Ce que le produit fait aujourd'hui ».
- What: `app.routes.ts` shows role guards (`VALIDATOR`, `AUDITOR`, `READER`, `admin`) and onboarding screens. The text says only « ce n'est plus la direction ».
- Suggestion: one phrase saying the current app requires login and roles, so the Architect knows what must go.

## Checks

1. **Direction: pass.** The proof chain, the bank and auditors appear only in « D'où vient le code », « Hors périmètre », « Non-utilisateurs », line 23 (« ce n'est plus la direction du produit »), d2, d4 (legacy stack), q11 (see L1), and in the glossary's « À éviter » of « Journal des décisions » and d1.
2. **Evidence: pass with notes.**
   - `[déclaré]` is used only for statements found in the cadrage; I checked each against its section 1 and 2.
   - `[observé]` always carries an existing `bmad-ihm:` path.
   - `[document]` lines 48, 59 and 61 match `inbox/prd-suggestion.md` (item titles, type, status and source path; « Non-goals »: no editing, no Jira sync). Line 50 matches `agf-method/help/artefacts.md:62` for inverse links computed by a script; « par ID » and « dans les deux sens » are not literally there but follow from it.
   - `[hypothèse]` is used three times (lines 37, 38, 60), and each is backed by q12 or q13; the success sentence in line 37 has no question behind it, only the KPI q8.
   - Lines 26 and 66 are `[document]` / `[déclaré]` correctly.
3. **Entries: pass.** Shapes `dN`/`qN`, « Raison », « Décidé par : exécution headless », « Posée par », « Responsable », « Bloquante » are right. d2 `Remplace : prd#d1` and d9 `Remplace : prd#d3` match `history/prd.md` (d1, d3 are there as `replaced`). Old q1 (both `corrected` and `dropped`) and q2 to q7 (`dropped`, each with a Raison) are in history. Line 69 « _2 décisions remplacées_ » is consistent. Open questions q8 to q13 are all `open`. d8 counts (« six questions », « trois tags ») are correct.
4. **Glossary: pass with notes.**
   - Eight terms in alphabetical order, one definition each.
   - None of the old terms (Admin, Approbation, Auditeur, ...) is left except in the d1 decision.
   - None of the method's avoid-list words appears in the PRD or glossary text (grep of « opportunité », « exigence », « capacité », « coffre », « référentiel produit », « fonctionnalité », « mode intégré »: zero hits; « dépôt lié » appears only as an « À éviter »).
   - The PRD uses all eight terms (« diff en ligne », « graphe local », « graphe global », « historique », « journal des décisions », « pastilles de statut », « repositories liés », « super agent »). The glossary has a term only if the PRD uses it: pass.
   - Plural or capital differences are normal.
5. **People: pass.** `grep -rnE "<noms>"` over `product-knowledge/` and `product-delivery/` returned nothing. Only roles and organisations are named. The source brief does name a person (« Phil »); the PRD does not copy it.
6. **check.py: see below.**
7. **Readability: see below.**

## `check.py` output

```
$ uv run agf-method/scripts/check.py --paths product-knowledge/PRD.md product-knowledge/PRODUCT-GLOSSARY.md
{"findings": [], "counts": {"error": 0, "warning": 0, "info": 0}, "checked": 2}
```

## `bmad-ihm:` references

| Path | Exists | Says what the PRD claims |
|---|---|---|
| `frontend/src/app/app.routes.ts` | exists | Yes: no graph or chat route; routes for dashboards, artifacts, changes, admin, about |
| `backend/.../application/indexing/ArtifactIndexingService.java` | exists | Yes: `BMAD_ARTIFACT_PATH_PREFIX = "_bmad-output/"`, BMAD convention |
| `backend/.../adapter/out/git/GitCloneAdapter.java` | exists | Yes: ephemeral shallow read-only JGit clone; the markdown listing is here, the frontmatter parsing is elsewhere (L6) |
| `frontend/.../project-tile/project-tile.component.ts` | exists | Yes (project list) |
| `frontend/.../artifact-detail/artifact-detail.component.ts` | exists | Yes (artifact page) |
| `frontend/.../frontmatter-sidebar/frontmatter-sidebar.component.ts` | exists | Yes (side panel) |
| `frontend/.../markdown-polymorphic-renderer/markdown-polymorphic-renderer.component.ts` | exists | Yes: `KNOWN_TYPES` with BMAD types, `isKnownType` |
| `backend/.../adapter/in/web/auditor/ForensicExportController.java` | exists | Yes (forensic export) |
| `backend/.../adapter/out/worm/S3ObjectLockWormWriterAdapter.java` | exists | Yes (WORM copy) |
| `backend/.../adapter/in/web/artifact/ChangeRequestController.java` | exists | Yes (change requests) |
| `_bmad-output/planning-artifacts/product-brief-ProjetBMADIHM.md` | exists | Yes: created 2026-05-09, updated 2026-05-10 |
| `_bmad-output/planning-artifacts/prd.md` | exists | Yes: updated 2026-10-14 |

All 12 exist. Also checked: d6's `design#q1` exists in `product-knowledge/DESIGN.md` (line 171) and says the company design system is not used and no exception is written, so d6 correctly answers it. The Angular and Spring Boot claim rests on the repository layout (`backend/` with `mvnw`, Java sources), not on a cited path.

## Readability for a product owner (point 7)

The Finalité is understandable in one read: the first two sentences say who it is for, what it does and why. It loses the reader at line 14, then recovers in the « Ce que le produit fait aujourd'hui » block, which is clear and honest about the gap. Three sentences to simplify:

1. Line 14, the long list of seven displays. Cut it to « Le frontmatter s'affiche en tags et en pastilles de statut, les artefacts reliés se voient en graphe, et l'historique d'un artefact se lit comme un diff en ligne » and leave the rest to Périmètre.
2. Line 21, « l'indexation ne retient que les fichiers sous `_bmad-output/`, convention de BMAD, et le rendu ne connaît que les types d'artefacts de BMAD ». Say « Il ne lit que des projets BMAD, pas un vault agf-method », with the technical detail left to the evidence tag.
3. Line 23, the very long sentence with three controller paths. Split it in two: the list of what remains, then « ce n'est plus la direction du produit ».

## Feedback bullets

- 2026-10-20 · - · method — `agf-prd` has the headless run replace a decision (d3 → d9) only to remove an angle-bracket text that the gate check reads as a placeholder; the replacement then carries process noise in its « Raison » — `product-knowledge/PRD.md` line 87 and `product-delivery/history/prd.md` d3 — let the gate check ignore `agf-<mot>` inside a decision, or let `entries.py` correct an entry without a replacement chain
- 2026-10-20 · ? · method — the skill records the critical review verdict as a PRD decision (d8), so a document's state sits among product decisions and grows with each pass — `product-knowledge/PRD.md` line 83 — ask whether the verdict belongs in `logs.py` only, or in a dedicated section
- 2026-10-20 · ? · method — the headless run covered cadrage decisions 1, 2, 3, 5, 6, 7 and 8 but not 4, 9 and 10, which concern delivery and process, not the PRD; the brief expected all ten — `inbox/cadrage-agf-studio-2026-10-20.md` section 2 against the PRD — decide whether delivery-reset decisions are recorded in the PRD or only in the features' history, and say so in `agf-prd`
- 2026-10-20 · + · method — the headless run kept the old direction inside « D'où vient le code » and « Hors périmètre », separated `[observé]` from `[déclaré]`, and moved old q1 to q7 into history with a reason each; `check.py` was clean — `uv run agf-method/scripts/check.py --paths product-knowledge/PRD.md product-knowledge/PRODUCT-GLOSSARY.md` — keep this pattern for a pivot
- 2026-10-20 · ? · tooling — `check.py` does not flag status values written in French (« actif, en cours ») or role titles in lowercase (« architect », « UX designer »), though `agf-method/glossary.md` fixes them — `product-knowledge/PRD.md` lines 38, 49, 114 — consider an info-level check for the « Statuts » and « Agents » tables
