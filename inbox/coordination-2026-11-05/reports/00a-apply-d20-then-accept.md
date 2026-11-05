# Report 00a-apply-d20-then-accept

- Brief: 00a-apply-d20-then-accept (corrects 00-accept-ftr-028)
- Outcome: answered
- Vault commits: step A `500a2c5` ("Aligne sty-123 et sty-124 sur ftr-028#d20 (agf-ticket)"); step B `84f94a1` ("Accepte ftr-028 pour le build et passe ses stories en ready (agf-feature, agf-ticket)")

## Evidence

| Command | Exit | Summary |
|---|---|---|
| Edit of sty-123 (c2, c3, Références) and sty-124 (c3, Limites, Références), markdown sections edited directly (agf-ticket has no command for criteria) | 0 | grep -c `dependency-unavailable`: sty-123 = 2 (c3, Références), sty-124 = 5 (c3 x3, Limites, Références) |
| `agf-method entries --vault <v> decision sty-123` / `sty-124` | 0 | sty-123#d1, sty-124#d1, `by` analyst |
| `agf-method check --vault <v> --paths <2 stories>` | 0 | 0 error, 0 warning, 0 info |
| `agf-method vault-git --vault <v> save ...` (note: `--vault` goes between `vault-git` and `save`) | 0 | commit 500a2c5 |
| `agf-method entries decision ftr-028` x6 | 0 | confirmations d21 to d26 (Developer, UX designer, PM, for `conversations` and `vault-overview`) |
| `agf-method entries decision ftr-028` (verdict accepted) | 0 | d27, `Verdict : acceptée`, global "bon", reviews d18, d19, d20, d21-d26, sty-123#d1, sty-124#d1 |
| `agf-method transition set ftr-028 ready` then `--confirm -` | 0 | validated -> ready, written true, 3 review lines confirmed |
| `agf-method transition stories ftr-028 ready --check-only` then `--confirm -` | 0 | no script_failed; all 10 stories `ready`, none pending |
| `agf-method transition set <id> in-progress` x5 (sty-123, 124, 125, 129, 132) | 0 | each ready -> in-progress, written true |
| `grep -h '^status:' sty-*.md \| sort \| uniq -c` | 0 | `5 status: in-progress`, `5 status: ready`; feature.md `status: ready` |
| `agf-method check --vault <v> --paths <folder>` | 0 | 0 error, 1 warning, 1 info (see Findings) |
| `agf-method vault-git --vault <v> save --paths <folder>` | 0 | commit 84f94a1; `git status --short` shows nothing outside untracked `inbox/` |

## Rework applied

sty-123#c2 now reads: Étant donné une découverte qui répond `reason` `runtime-disabled` ou `activation-incomplete`, ou `reason` nul / Quand le front lit la découverte / Alors il retient la valeur telle que le back end l'écrit / Mais (unchanged) une découverte `ready` qui porte une cause, ou dont `mode` ou `activation` est hors des valeurs déclarées, reste refusée comme avant.

sty-123#c3, last line: « **Et** le front traite `dependency-unavailable` comme une cause inconnue, et son retrait du contrat revient à `sty-124` (`ftr-028#d20`) ». Références: the `ftr-028#d14` line was replaced by « ftr-028#d20 — `dependency-unavailable` retirée du contrat par sty-124 ; le front la traite comme une cause inconnue ».

sty-124#c3 « Le contrat des conversations ne déclare plus `dependency-unavailable` »: Étant donné le contrat des conversations du back end (`agf-studio-back:contracts/conversations-v2.json`, schéma `Capabilities`, champ `reason`) / Quand cette story est livrée / Alors `dependency-unavailable` n'y est plus déclarée / Et le back end n'émet toujours aucune `dependency-unavailable` : `RuntimeV2Controller` renvoie `runtime-disabled` ou `activation-incomplete` (`ftr-028#d20`).

sty-124 Limites, new text of the second line: « À ne pas modifier : les autres opérations du contrat de l'aperçu ; seule exception, le retrait de `dependency-unavailable` du contrat des conversations (`sty-124#c3`, `ftr-028#d20`). » Références gained the `ftr-028#d20` line.

## Findings that changed the plan

- `vault-git` takes `--vault` between `vault-git` and `save`, not after `save` (the brief's form failed with exit 2 once, nothing written).
- `agf-method check` warning `criterion-text-changed` on sty-126 line 22: it cites `req-102#ac2` under the old title ("... et « Actualiser »"), whereas the requirement's title is now "... et « Actualiser » est proposé". Not fixed (out of scope: other stories' text). It does not block anything; the Analyst should reread that citation.
- Info: ftr-028 is `ready` without KPI (recommended, never blocking).
- Roles in `by`: the transition confirmations used "PM (délégation du product owner, 2026-11-05)" for the feature, "analyst (délégation ...)" for the stories set; both were accepted.

## Hypotheses for the product owner

- sty-125#d1: « [hypothèse] Pour un statut, « le sens que la méthode donne » (req-105#ac2) est ce que la route des cycles de vie renvoie : le genre du statut (`kind`), les conditions pour y entrer (`gates`, tirées de `gates_fr`) et les statuts atteignables depuis lui ; la méthode installée ne donne pas de phrase de définition par statut. Le front n'ajoute aucune phrase. »
- Feature level (not stories): ftr-028#d1 and #d3 plus two items in « Hypothèses ». No other story carries a `[hypothèse]` decision. The sty-123#d1 and sty-124#d1 I wrote carry the `[déclaré]` tag, not `[hypothèse]`.

## Limitations

- I read sty-123 and sty-124 in full and the feature's decisions; I did not re-read every criterion of sty-125 to sty-132 before confirming the set's six review lines (delegated, relying on the script gates and report 00).
- The confirmation decisions d21 to d26 are mine, written under the product owner's delegation; the text mentions "de la « Évolutions d'interface »" which is slightly clumsy French and could be corrected with `agf-method entries correct` (feature is no longer `draft`, so only identifiers may change; not attempted).
- Nothing pushed, no code repository touched.

## Feedback

- `vault-git`'s `--vault` position differs from other subcommands (`vault-git --vault <v> save`).
- No command applies a decision's follow-up to draft story criteria (sty-123, sty-124); the analyst edits markdown by hand, as the skill implies.
