# Report 04 · Opportunities for agf-studio (agf-opportunity, headless, Create)

## Headless result

```json
{
  "status": "complete",
  "intent": "create",
  "artefacts": ["opp-013", "opp-014", "opp-015", "opp-016", "opp-017", "opp-018", "opp-019", "opp-020"],
  "manual_gates": [],
  "blockers": [],
  "open_questions": []
}
```

Composed by hand, not validated against `agf-method/schemas/headless-result.json`.

## Opportunities (all `new`, requester « Product owner d'agf-studio, équipe Agentic Factory », dated 2026-10-20, `[déclaré]`)

| ID | Title | Capabilities |
|---|---|---|
| opp-013 | Lire le frontmatter d'un artefact en tags et en pastilles de statut | cap-consultation `[hypothèse]` |
| opp-014 | Voir les artefacts reliés à celui qu'on lit, avec un graphe local | cap-consultation `[hypothèse]` |
| opp-015 | Voir le graphe global de tous les artefacts du vault | cap-consultation `[hypothèse]` |
| opp-016 | Voir l'historique d'un artefact et ses changements en diff en ligne | cap-consultation `[hypothèse]` |
| opp-017 | Voir le journal des décisions d'un produit | none |
| opp-018 | Voir les repositories liés au produit | none |
| opp-019 | Discuter avec le super agent à côté d'un artefact | none |
| opp-020 | Ouvrir un vault agf-method dans l'application | cap-consultation `[hypothèse]` |

The `[hypothèse]` tag sits in the Besoin text, since frontmatter cannot carry it. `kpis` is empty everywhere.
For opp-017, 018 and 019 the Besoin says no existing capability fits, tagged `[hypothèse]`: the remaining ones come from the previous direction.
opp-015 states the low stake in the requester's words (« plus pour le plaisir qu'autre chose »).
opp-018 records « Autre point très important ».
opp-019 records that the framing puts the chat out of the first feature.
opp-017 records the framing's rule that a method gap goes to the umbrella inbox as a gap.

## Merged or split

- **Not merged:** the eight needs are distinct. The two readings of the history (git history of an artefact, opp-016; decision journal from `product-delivery/history/`, opp-017) are kept apart because the source names them separately and the sources differ.
- **opp-016** holds two requests: the transcript and decision 3 of section 2 (who and when). Same need, so one file.
- **opp-020 (implicit need):** kept as its own opportunity, not folded into opp-013. The request is a real quote (« qu'ils s'y connectent pour voir la connaissance du produit… ») tagged `[déclaré]`; the need « ouvrir un vault » is the `[hypothèse]` in the Besoin.
- **No duplicates** with opp-001 to opp-012, whose needs concern the proof chain and governance of the previous direction. I did not read their status field: the Grep tool was not available, so the brief's statement that they are `dropped` is taken as given.

## Glossary

No term added. The terms used (pastille de statut, graphe local, graphe global, historique d'un artefact, diff en ligne, journal des décisions, repository lié, super agent) are already in `PRODUCT-GLOSSARY.md`. No defect described, so no `agf-ticket` call.

## `check.py` output

Each file was checked after its write with no finding. Final run on the eight files:

```
{"findings": [], "counts": {"error": 0, "warning": 0, "info": 0}, "checked": 8}
```

## Other

- Session log `2026-10-20-opportunities-agf-studio`, closed with `captured`; outcome event written.
- Excerpts are faithful quotes of the transcript or of section 2; no personal data to strip.
- `cap-consultation` (the only fit) still describes the previous direction (Lecteur, dépôt Git, approvals history): the link is a weak hypothesis until the capabilities are rewritten.
- Nothing committed, no other file touched.

## Feedback

- 2026-10-20 · ? · method — an opportunity's `capabilities` field cannot carry an origin tag, so the `[hypothèse]` of the link goes in the Besoin text — `.github/skills/agf-opportunity/artefacts/opportunity/template.md` — allow a tag convention for link fields, or say in the skill where to write it
- 2026-10-20 · - · method — the capabilities of the previous direction remain `active`, so a new need can only link to a capability whose text contradicts it (`cap-consultation`) — `product-knowledge/capabilities/cap-consultation/capability.md` — retire or rewrite the old capabilities before new opportunities are linked to them
- 2026-10-20 · - · tooling — the Grep tool is not available in this session, and the skill forbids `grep` in the shell, so the status of the old opportunities could not be checked — session tool list — provide a read-only search tool, or allow a bounded `grep` for `uv run`-less reads
- 2026-10-20 · + · tooling — `ids.py next opportunity` returned consecutive IDs (opp-013 to opp-020) when each file was written right after — `ids.py next opportunity` — none
