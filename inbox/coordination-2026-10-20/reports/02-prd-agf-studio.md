# Report 02 · PRD and product glossary rewritten for agf-studio (agf-prd, headless, Update)

## Headless result

```json
{
  "status": "partial",
  "intent": "update",
  "artefact": "prd",
  "files_written": [
    "product-knowledge/PRD.md",
    "product-knowledge/PRODUCT-GLOSSARY.md",
    "product-delivery/history/prd.md"
  ],
  "manual_gates": [
    "No placeholder or `[HYPOTHÈSE]` tag is left unresolved: each is confirmed, or moved to `## Questions ouvertes` with an owner.",
    "Purpose, users and scope in and out are filled, and the checklist passes."
  ],
  "blockers": [],
  "open_questions": ["prd#q8", "prd#q9", "prd#q10", "prd#q11", "prd#q12", "prd#q13"]
}
```

This is hand-composed from the run; I did not validate it against `agf-method/schemas/headless-result.json`.
The PRD stays `draft`: `transition.py set prd active --check-only` returns two `to_confirm` lines and no error.

## Files written

- `product-knowledge/PRD.md`: title « agf-studio », `status: draft`, rewritten on the template. Sections: Finalité (with « Ce que le produit fait aujourd'hui » and « D'où vient le code »), Vision, Utilisateurs (with Non-utilisateurs), Périmètre in and out, Décisions, Questions ouvertes. Differentiation is left out because no source supports it.
- `product-knowledge/PRODUCT-GLOSSARY.md`: all 15 terms of the old direction removed, 8 terms added.
- `product-delivery/history/prd.md`: written by `entries.py` (q1 to q7 dropped, d1, d3 replaced).
- `agf-method/sessions/prd.memlog.md` and the usage log: session log and outcome event.
- Nothing else touched, nothing committed.

## Decisions created (`entries.py`, all `[déclaré]`, `by: exécution headless`)

- `prd#d2`: reorientation from BMAD-IHM to agf-studio (framing decision 1). Replaces `prd#d1`, which is now in history.
- `prd#d9`: name `agf-studio` (decision 2), alternatives agf-trame and agf-atlas. It replaces `prd#d3`; see « What I could not settle ».
- `prd#d4`: light technical base, Angular and Spring Boot kept, the rest of the inherited stack only if needed, the Architect to record it (decision 5).
- `prd#d5`: a vault is read through agf-method's scripts, and a script gap goes back to agf-method as feedback (decision 6).
- `prd#d6`: design system « Agentic Factory » by exception instead of Propulsion, answering `design#q1` (decision 8).
- `prd#d7`: super agent chat in the PRD scope but out of the first feature (decision 7).
- `prd#d8`: the review verdict (checklist walker then adversarial lens), `bon`, no critical or high finding. Not `[déclaré]`: it is the verdict entry the Finalize step requires.
- `product-glossary#d1`: removal of the old terms and addition of the new ones.

## Questions

Dropped, with a reason naming `prd#d2` (now in `product-delivery/history/prd.md`): `prd#q1` to `prd#q7`.

Created (all non-blocking):

- `prd#q8` (owner: product owner d'agf-studio): the north star KPI. The skill requires it as a question; two sentences give an example outcome (the time to find why an artefact says what it says).
- `prd#q9` (product owner): which vaults agf-studio opens first. Its own vault is the first, tagged `[hypothèse]`.
- `prd#q10` (Architect): runtime of the super agent chat (Claude Agent SDK, Copilot SDK, LiteLLM proxy).
- `prd#q11` (product owner): must the product run inside the bank's network.
- `prd#q12` (product owner): reads only agf-method vaults, no BMAD artefacts.
- `prd#q13` (product owner): UX designer, architect and PM as readers.

q12 and q13 turn the two `[hypothèse]` tags that blocked the `active` gate into questions, as the triage step says.

## `[hypothèse]` tags placed

1. Utilisateurs: the UX designer, architect and PM read agf-studio too (see q13).
2. Utilisateurs: « Le succès pour eux » (finding an artefact, its links, its history and its decisions in a few gestures). Not covered by a question of its own; it relates to q8.
3. Hors périmètre: reading BMAD artefacts is out, deduced from the framing (see q12).
4. The first-vault hypothesis lives in the text of q9, not in the PRD body.

Tags 1 to 3 remain in the PRD body (tag 1 in the second user bullet).
The `active` gate asks that none remain; they stay because the PRD stays `draft`.

## `check.py` output

```
uv run agf-method/scripts/check.py --paths product-knowledge/PRD.md product-knowledge/PRODUCT-GLOSSARY.md
{"findings": [], "counts": {"error": 0, "warning": 0, "info": 0}, "checked": 2}
```

No errors and no warnings.

## Code references

Every `bmad-ihm:` path was opened before it was cited:

- `frontend/src/app/app.routes.ts`
- `frontend/src/app/features/artifacts/artifact-detail/artifact-detail.component.ts`
- `frontend/src/app/shared/components/frontmatter-sidebar/frontmatter-sidebar.component.ts`
- `frontend/src/app/shared/components/markdown-polymorphic-renderer/markdown-polymorphic-renderer.component.ts`
- `frontend/src/app/shared/components/project-tile/project-tile.component.ts`
- `backend/src/main/java/tech/bank/bmadihm/application/indexing/ArtifactIndexingService.java`
- `backend/src/main/java/tech/bank/bmadihm/adapter/out/git/GitCloneAdapter.java`
- `ForensicExportController.java`, `S3ObjectLockWormWriterAdapter.java` and `ChangeRequestController.java`, reused from the old PRD and re-opened (first 30 lines each)
- `_bmad-output/planning-artifacts/product-brief-ProjetBMADIHM.md` (first 15 lines), and `prd.md` in the same folder (checked to exist, not opened)

`_bmad-output/planning-artifacts/prd.md` is cited as origin only, on the strength of the old PRD's own reference to it.

## What I could not settle

- **Glossary scope.** The brief asks for « product knowledge » and « product delivery » as terms, and for vault, artefact, frontmatter and lien.
  The skill's glossary rules say method terms are absent from the product glossary, and `agf-method/glossary.md` already owns them (« connaissance produit », « suivi de livraison », « artefact », « lien »).
  I followed the skill: the 8 entries are the agf-studio nouns only (Diff en ligne, Graphe global, Graphe local, Historique d'un artefact, Journal des décisions, Pastille de statut, Repository lié, Super agent).
  Adding the method words is a one-line decision for the coordinator.
- **« Super agent ».** The method glossary calls the agent « Supervisor ».
  The entry defines the super agent as the Supervisor, with « assistant » and « chatbot » to avoid.
- **« Historique ».** The method uses it for the `history/` files, and the brief for the git history of an artefact.
  The entry « Historique d'un artefact » says the two differ, and « Journal des décisions » covers the method's history files.
- **A placeholder in an entry.** `prd#d3` carried a `<mot>` in its reason (from « agf-<mot> »), which the active gate reads as a placeholder.
  `entries.py correct` only fixes the text, so I replaced it by `prd#d9`.
  The name decision therefore appears twice in history.
- **The `by` credit.** `by: exécution headless` is used everywhere, including on decisions that record the product owner's choices.
  The reasons name the framing note.
- **`design#q1`.** I did not touch it, as instructed. `prd#d6` points at it for the UX designer to answer.
- **Differentiation.** Left out: no source compares agf-studio with alternatives.
- **Editing excluded.** The exclusion of hand-editing markdown rests on `inbox/prd-suggestion.md`, written for another kit; the framing note does not state it.
  This is a medium finding of the review, with no question of its own.

## Feedback

- 2026-10-20 · - · method — `entries.py correct` fixes only the text of a decision, so a placeholder-like string (`<mot>`) in a reason cannot be corrected, and `transition.py … --check-only` flags it as an error — `transition.py set prd active --check-only` (error `placeholder left: <mot>`) — let `correct` take `reason`, or have the placeholder rule ignore text inside entries
- 2026-10-20 · - · method — the glossary rules say method terms are absent from the product glossary, yet briefs for a new product direction ask for them (vault, artefact, lien, product knowledge) — `.github/skills/agf-prd/references/glossary.md` vs brief 02 — say in the skill that a product glossary may list a method word only as a pointer, or state that the brief should not ask for them
- 2026-10-20 · ? · method — « super agent » is the product owner's word but the method glossary says « Supervisor » (`agf-super-agent`); the product glossary now maps one to the other — `product-knowledge/PRODUCT-GLOSSARY.md`, `agf-method/glossary.md` — confirm whether « super agent » should be a recognised alias in the method glossary
- 2026-10-20 · + · tooling — `entries.py drop`, `decision … replaces` and `links.py resolve` kept every old entry reachable (`prd#q7`, `prd#d1` resolve to `product-delivery/history/prd.md`) — `links.py resolve prd#q7` — none
- 2026-10-20 · ? · method — the closed session `prd` was reopened by a new entry, which keeps one log for two successive PRD directions and makes `memlog.py init` fail on the name — `memlog.py init --session prd` (error: already exists) — consider a documented way to start a new round on a closed session name, or a dated session name for each Update
