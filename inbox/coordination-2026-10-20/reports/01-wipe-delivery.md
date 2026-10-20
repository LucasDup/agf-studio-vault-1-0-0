# Report 01 · Wipe the old delivery work of the vault

Vault: `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. Nothing committed; no file touched outside the ones named in the brief.

Result: all steps done. No script failure, no blocked gate. Every status change went through `transition.py`, every decision through `entries.py`. Credited `coordinateur` throughout.

## Artefacts and new status

| Artefact | Kind | Status before | Status now | Decision written |
|---|---|---|---|---|
| ftr-001 | feature | validated | dropped | ftr-001#d4 |
| ftr-002 | feature | draft | dropped | ftr-002#d2 |
| ftr-003 | feature | draft | dropped | ftr-003#d2 |
| ftr-004 | feature | draft | dropped | ftr-004#d2 |
| sty-001 … sty-006 | story (folder of ftr-001) | draft | dropped | sty-00N#d1 each |
| req-001 … req-014 | requirement | proposed | retired | none (gate satisfied by the dropped features) |
| opp-001 … opp-012 | opportunity | new | dropped | none (« Disposition » section added by hand) |

Requirements retired, by feature named in `follow_ups`:
- ftr-001: req-001, req-002, req-003, req-004
- ftr-002: req-005, req-006, req-007, req-008
- ftr-003: req-009, req-010, req-011
- ftr-004: req-012, req-013, req-014

## Gate lines confirmed (once per type)

- Feature, `dropped` (ftr-001 to ftr-004):
  - « A decision records why the feature is dropped. »
  - « Requirements that only this feature implements are retired by the capability skill. »
- Story, `dropped` (sty-001 to sty-006), confirmed after a decision was written for each:
  - « A decision records why the ticket is dropped (cut from the feature, won't fix, duplicate). »
- Requirement, `retired` (req-001 to req-014):
  - « Either replaced by an `active` requirement (that requirement names it in `replaces`), or every feature in `features` is `dropped`, or the behaviour was removed by a `done` feature. »
  - « The file is kept, never deleted. »
- Opportunity, `dropped` (opp-001 to opp-012):
  - « The Disposition section gives the reason. »

All confirmations were passed with `"by": "coordinateur"`.

## Choices and deviations

- **Story decisions.** The brief's step 2 says « the same way » as the features, but the story gate line requires that a decision records the drop, and the brief names no decision step for stories. I wrote one `entries.py decision` per story before its check, with the same text as the features' decisions, adapted to « Story abandonnée », and credited to `coordinateur`. Without it, confirming the line would have been a false confirmation.
- **Disposition sections.** Added by appending a `## Disposition` block after the « Demandes » list of each opportunity, with the brief's text, exactly the template's heading and shape. The opportunities had no « Pistes » or « Décisions » section, so the block sits last. Verified: one `## Disposition` per file, twelve files.
- Each status change had a `--check-only` pass before its `--confirm -` write, except opp-001: its check ran first, but I sent the confirm in the same batch as the other opportunity checks.

## `check.py` (whole vault)

Counts: 0 error, 77 warning, 0 info, 56 files checked.

No error. The 77 warnings are all pre-existing text: none comes from the decisions or Disposition sections written in this run, which contain no flagged word. Three of the flagged files were written in this run only by appending a decision or the Disposition block (`ftr-001`, `sty-004` to `sty-006`, `ftr-003`, the opportunities): their flagged lines are in the body, not in the appended text. No opportunity or requirement written in this run carries a warning except `req-010` and `req-003` / `req-004`, whose « signature » lines are in their bodies.

Rule summary:
- `glossary-avoid` (warning): 76
- `size` (warning): 1, `product-knowledge/ARCHITECTURE.md` at 360 lines, above the 300-line target

Full list (file, line, term):

```
features/ftr-001 feature.md          16,30,54,59,67,75,80  « signature »
features/ftr-001 sty-004             13,17,22,24,34,40     « signature »
features/ftr-001 sty-005             13,17,25,27,32,38,41,45,49  « signature »
features/ftr-001 sty-006             17,28,29,30,41,43     « signature »
features/ftr-003 feature.md          36                    « signature »
product-knowledge/ARCHITECTURE.md    size: 360 lines (> 300)
product-knowledge/ARCHITECTURE.md    22,37,67,68,69,175,176,261,269,291 « signature »
product-knowledge/ARCHITECTURE.md    93,105,117,123,128,129,141,153,189,335 « change-proposal » + « change »
product-knowledge/ARCHITECTURE.md    121,140,188,295                « change »
product-knowledge/PRD.md             31                    « change »
capabilities/cap-acces/capability.md 54                    « change »
capabilities/cap-administration/req-010 60                 « signature »
capabilities/cap-audit/capability.md 47                    « ACR »
capabilities/cap-journal-preuve/capability.md 48           « signature »
capabilities/cap-journal-preuve/req-003 18,22,26,37,59     « signature »
capabilities/cap-journal-preuve/req-004 23,37              « signature »
capabilities/cap-nfr/capability.md 55                      « ACR »
```

Blocking question reported by the scripts (not in the brief, left as it is): `design#q1`, the enterprise design system (Propulsion) not used by the product. Its status is `draft`, so it does not block the check.

## `links.py overview`

```json
{"counts": {"architecture": {"draft": 1}, "capability": {"active": 9}, "design": {"draft": 1}, "experience": {"draft": 1}, "feature": {"dropped": 4}, "journey": {"draft": 6}, "opportunity": {"dropped": 12}, "prd": {"draft": 1}, "product-glossary": {"active": 1}, "requirement": {"retired": 14}, "story": {"dropped": 6}}, "blocking_questions": [{"artefact": "design", "id": "design#q1", "file": "product-knowledge/DESIGN.md", "line": 171, "text": "Le design system de l'entreprise (Propulsion 8.1.0, déclaré obligatoire pour toute UI dans ck:6-developpement-frontend-angular@7599d1c) n'est pas utilisé : le produit s'appuie sur Angular Material 20.2 avec des tokens propres (bmad-ihm:frontend/package.json, bmad-ihm:frontend/src/styles.scss). Le produit relève-t-il de ce standard ? Si oui, quelle exception acter, avec sa raison et une date de revue, ou quelle migration prévoir ?"}], "validated_features": [], "ready_features": [], "promoted_opportunities": [], "tickets_to_start": []}
```

## Feedback

- 2026-10-20 · [-] method — The story gate line « A decision records why the ticket is dropped » has no decision step in the brief, so the story pass would have confirmed a line with nothing behind it — brief 01 step 2 — `transition.py set sty-001 dropped --check-only` returned that line, `to_confirm` — Name the `entries.py decision` step for stories in the brief, or make the gate fail when no decision is found.
- 2026-10-20 · [?] method — Requirement retirement gate is satisfied by the features being dropped, with no decision needed — `transition.py set req-001 retired --check-only`, `to_confirm` — Confirm this is intended: retirement leaves no trace of why beyond the dropped feature, so the reason sits only on the feature.
- 2026-10-20 · [-] tooling — `check.py` raises 76 `glossary-avoid` warnings on « signature », « change » and « ACR » across ARCHITECTURE.md, PRD.md, capabilities and features, none written in this run — `uv run agf-method/scripts/check.py` — Review whether the product glossary should still avoid these words for agf-studio's reoriented vault, since the warnings are noise for the status change this run made.
- 2026-10-20 · [?] tooling — The opportunity « Disposition » section has no script; it is a hand edit, allowed by the brief — `.github/skills/agf-opportunity/artefacts/opportunity/template.md`, « Disposition » — A `transition.py` option to write the reason would keep the hand-edit rule intact; not blocking.
- 2026-10-20 · [+] method — The `--check-only` / `--confirm -` pair and the `follow_ups` list made the whole retirement chain traceable with no surprise — `transition.py set ftr-001 dropped --check-only` then `--confirm -` — none.
