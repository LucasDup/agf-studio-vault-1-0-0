# Report 00-accept-ftr-028

- Brief: 00-accept-ftr-028
- Outcome: blocked (stopped before any write; nothing recorded, nothing transitioned, nothing saved)
- Vault commit hash: none (no save; HEAD unchanged at 92357bb)

## Why I stopped

ftr-028#d20 (Architect, 2026-11-05, newer than the d19 the brief names) removes `dependency-unavailable` from `Capabilities.reason`, carried by sty-124. It says the drafts are "à reprendre par l'Analyst":
- sty-124 gains a criterion (the conversations contract no longer declares the value and the back end still emits none) and, in its Limites, the exception to the overview contract;
- sty-123#c2 and #c3 no longer cite `dependency-unavailable` as a declared value.

The stories are not reworked. `grep dependency-unavailable` on the story files shows:
- sty-123 line 27 (c2) still lists it as a value read as declared;
- sty-123 line 35 (c3) still says "`dependency-unavailable` reste déclarée : l'émettre ou la retirer est le choix de l'Architect (ftr-028#d14)", which contradicts d20;
- sty-124 has no removal criterion (it has only Description, Critères, Limites, Références and no Questions ouvertes entries).

If I accepted now, sty-124 would go `in-progress` without the work that d20 gives it. sty-123#c3 would stay as written and contradict the feature. Fixing it means editing story text, which the brief puts out of scope, and no stop condition in the brief covers this case. I did not weigh the verdict myself: it is for the coordinator or the PM, as a refusal or an accept with a finding.

## Evidence

| Command | Exit | Summary |
|---|---|---|
| `agf-method transition --vault <v> set ftr-028 ready --check-only` | 1 | Still blocked only by the missing `Verdict : acceptée`; same result as the brief's premise. |
| `agf-method entries --vault <v> list ftr-028` | 0 | Last decisions in force: d19, d20. Premise: d17-d19 (the brief does not mention d20). |
| `grep -n dependency-unavailable` on sty-*.md | 0 | sty-123 (l.27, 35, 46), sty-126 (l.41); nothing in sty-124. |
| `git -C <v> status --short product-delivery` | 0 | Clean; I wrote nothing. |

## Findings that changed the plan

- d20 postdates the brief's premise, and the Analyst follow-up it asks for (sty-124 criterion and Limites, sty-123#c2/#c3 rewording) has not been made. The line « Évolutions d'interface » already says the removal is carried by sty-124 and the Story column is already « sty-123, sty-124 » as d20 asks.
- Everything else in the premise holds. The feature has no open question (« Questions ouvertes » is empty). sty-125#d1 is a tagged `[hypothèse]` decision (see below), which the gate allows (D110). The five wave stories have `depends_on: []`.

## Proposed way forward

1. The Analyst (`agf-ticket` or `agf-breakdown` update) applies d20 to sty-123 (c2, c3, Références) and sty-124 (new criterion, Limites). The stories stay `draft`, which is allowed.
2. Rerun this brief. Steps 2-8 are unchanged: confirmations of the `conversations` and `vault-overview` rows by Developer, UX designer and PM, then the verdict. The verdict must also review d20.

Alternatively the coordinator may decide to accept as is and send the d20 rework to the Analyst after, but then sty-124 and sty-123 would be `in-progress` on stale text.

## Hypotheses for the product owner

- sty-125#d1: « [hypothèse] Pour un statut, « le sens que la méthode donne » (req-105#ac2) est ce que la route des cycles de vie renvoie : le genre du statut (`kind`), les conditions pour y entrer (`gates`, tirées de `gates_fr`) et les statuts atteignables depuis lui ; la méthode installée ne donne pas de phrase de définition par statut. Le front n'ajoute aucune phrase. »
- Feature-level `[hypothèse]` (not stories): ftr-028#d1 and #d3, plus two items in « Hypothèses » and the KPI and screen statements in the body. Already known to the product owner.
- No other story carries a `[hypothèse]` decision (grep over the ten files).

## Limitations

- I did not run the stories' `--check-only`, since the brief records it. I read the ten stories' front matter and sty-123 and sty-124 in full, but not every criterion of sty-125 to sty-132.
- `by` roles seen in the vault for the planned entries: « PM », « UX designer », « Developer » / « developer » (both spellings exist), with the delegation mention as the brief says.

## Feedback

- `agf-method <cmd> --vault` takes the flag after the subcommand; the wave instructions put it right after `agf-method`, which fails with « unknown command '--vault' ».
- A decision that asks the Analyst to rework drafts (d20) is easy to miss: no command lists « follow-ups owed to draft stories ».
